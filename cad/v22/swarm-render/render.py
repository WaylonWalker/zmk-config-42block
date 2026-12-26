"""Headless engineering views from native binary STL artifacts."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import platform
import re
import shutil
import struct
import subprocess
import tempfile
import zlib

import numpy as np
from PIL import Image, ImageDraw, ImageFont, __version__ as pillow_version

HERE = Path(__file__).resolve().parent
RASTER = HERE.parent / "native-gallery-ci" / "raster.cpp"
VIEWS = ("top", "underside", "front", "rear", "iso")
COLORS = ((109, 199, 204), (222, 170, 91), (157, 179, 227), (199, 146, 190),
          (150, 196, 134), (220, 142, 130))
FACET = np.dtype([("normal", "<f4", (3,)), ("vertices", "<f4", (3, 3)),
                  ("attribute", "<u2")])
MAX_FACETS = 10_000_000  # Same binary STL limit as the gallery rasterizer.


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def load_scene(path, input_dir):
    if path is None:
        parts = {p.name: None for p in input_dir.iterdir()
                 if p.is_file() and p.suffix.lower() == ".stl"}
        return None, parts, None

    scene = json.loads(path.read_text(encoding="utf-8"))
    revision = scene["source_revision"]
    if not isinstance(revision, str) or not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("source_revision must be a full lowercase Git SHA")
    parts = scene["stls"]
    if not isinstance(parts, dict) or not parts:
        raise ValueError("stls must map component filenames to SHA-256 digests")
    for name, digest in parts.items():
        if Path(name).name != name or Path(name).suffix.lower() != ".stl":
            raise ValueError(f"expected an STL basename: {name!r}")
        if not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest):
            raise ValueError(f"expected a SHA-256 digest for {name}")
    exploded = scene.get("exploded")
    if exploded is not None:
        validate_explosion(exploded, parts)
    return revision, parts, exploded


def validate_explosion(exploded, parts):
    offsets = exploded["offsets"]
    evidence = exploded["matching_evidence"]
    if not isinstance(evidence, str) or not evidence.strip():
        raise ValueError("exploded views require evidence of matched assembly coordinates")
    if len(parts) < 2 or len(set(parts.values())) != len(parts) or set(offsets) != set(parts):
        raise ValueError("exploded views require distinct input STLs and one offset per part")
    for offset in offsets.values():
        if (not isinstance(offset, list) or len(offset) != 3
                or not all(type(v) in (int, float) and math.isfinite(v) for v in offset)):
            raise ValueError("each exploded offset must contain three finite numbers")
    if len({tuple(offset) for offset in offsets.values()}) != len(parts):
        raise ValueError("exploded offsets must differ for each component")


def inspect_stl(path, label):
    with path.open("rb") as stream:
        stream.seek(80)
        count_bytes = stream.read(4)
    count = struct.unpack("<I", count_bytes)[0] if len(count_bytes) == 4 else 0
    if not 0 < count <= MAX_FACETS or path.stat().st_size != 84 + FACET.itemsize * count:
        raise ValueError(f"{label}: expected a nonempty binary STL with an exact facet count")
    facets = np.memmap(path, dtype=FACET, offset=84, mode="r", shape=(count,))
    points = facets["vertices"]
    lower, upper = points.min(axis=(0, 1)), points.max(axis=(0, 1))
    if not np.isfinite([lower, upper]).all():
        raise ValueError(f"{label}: non-finite vertex coordinates")
    return count, [lower.tolist(), upper.tolist()]


def section_segments(triangles, plane):
    """Intersect an XZ plane with STL facets, omitting coplanar triangle interiors."""
    y = triangles[:, :, 1]
    low, high = y.min(axis=1), y.max(axis=1)
    vertices = triangles[(low <= plane) & (high >= plane) & (low != high)].astype(float)
    distance = vertices[:, :, 1] - plane
    following = np.roll(vertices, -1, axis=1)
    next_distance = np.roll(distance, -1, axis=1)
    crosses = ((distance < 0) & (next_distance > 0)) | ((distance > 0) & (next_distance < 0))
    hits = crosses | (distance == 0)
    ratio = np.zeros_like(distance)
    np.divide(distance, distance - next_distance, out=ratio, where=crosses)
    points = vertices + ratio[:, :, None] * (following - vertices)
    two = hits.sum(axis=1) == 2
    segments = points[two][hits[two]][:, [0, 2]].reshape(-1, 2, 2)
    return segments[np.any(segments[:, 0] != segments[:, 1], axis=1)]


def render_section(paths, parts, plane, output):
    bounds = np.array([part["bounds_xyz"] for part in parts])
    minimum, maximum = bounds[:, 0].min(axis=0), bounds[:, 1].max(axis=0)
    if plane is None:
        plane = float((minimum[1] + maximum[1]) / 2)

    traces = []
    for path, part in zip(paths, parts, strict=True):
        facets = np.memmap(path, dtype=FACET, offset=84, mode="r", shape=(part["triangles"],))
        traces.append(section_segments(facets["vertices"], plane))
    count = sum(map(len, traces))
    result = {"axis": "Y", "coordinate": plane, "facet_segments": count,
              "image": "section.png" if count else None}
    if not count:
        return result

    # Use the full scene's XZ bounds to keep the section spatially comparable to front.
    width, height = 1600, 850
    span = (maximum - minimum)[[0, 2]]
    center = ((minimum + maximum) / 2)[[0, 2]]
    scale = min(np.divide([1530, 720], span, out=np.full(2, np.inf), where=span != 0))
    image = Image.new("RGB", (width, height), "#162733")
    draw = ImageDraw.Draw(image)
    draw.text((35, 25), f"STL section at Y = {plane:.8g} | X horizontal, Z vertical",
              fill="#d8ebf2", font=ImageFont.load_default(size=23))
    for trace, part in zip(traces, parts, strict=True):
        pixels = (trace - center) * [scale, -scale] + [width / 2, (height + 65) / 2]
        for x0, z0, x1, z1 in pixels.reshape(-1, 4):
            draw.line((x0, z0, x1, z1), fill=tuple(part["color_rgb"]), width=2)
    image.save(output / result["image"])
    return result


def raster_args(paths, parts, offsets):
    args = []
    for path, part in zip(paths, parts, strict=True):
        shift = offsets.get(part["file"], (0, 0, 0))
        args.extend([str(path), *map(str, part["color_rgb"]), *map(str, shift)])
    return args


def build(input_dir, output, scene, plane, compiler):
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        raise ValueError("output must be a new or empty directory")
    revision, expected, exploded = load_scene(scene, input_dir)
    if not expected:
        raise ValueError("no STL inputs found")
    output.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix=".swarm-render-", dir=output.parent) as temporary:
        work = Path(temporary)
        views = work / "views"
        views.mkdir()
        paths, parts = [], []
        for index, (name, expected_digest) in enumerate(sorted(expected.items())):
            snapshot = work / f"part-{index}.stl"
            shutil.copyfile(input_dir / name, snapshot)
            digest = sha256(snapshot)
            if expected_digest is not None and digest != expected_digest:
                raise ValueError(f"{name}: SHA-256 mismatch (got {digest})")
            count, bounds = inspect_stl(snapshot, name)
            paths.append(snapshot)
            parts.append({"file": name, "sha256": digest, "triangles": count,
                          "bounds_xyz": bounds, "color_rgb": COLORS[index % len(COLORS)]})

        executable = work / "raster"
        subprocess.run([compiler, "-O3", "-std=c++17", "-ffp-contract=off",
                        str(HERE / "raster.cpp"), "-o", str(executable)], check=True)
        subprocess.run([str(executable), "standard", *raster_args(paths, parts, {})],
                       cwd=work, check=True)
        names = list(VIEWS)
        if exploded is not None:
            subprocess.run([str(executable), "exploded",
                            *raster_args(paths, parts, exploded["offsets"])], cwd=work, check=True)
            names.append("exploded")
        for name in names:
            with Image.open(work / f"{name}.ppm") as image:
                image.save(views / f"{name}.png")

        section = render_section(paths, parts, plane, views)
        manifest = {
            "schema": 1,
            "source_revision": revision,
            "input_hashes_verified": scene is not None,
            "input_parts": parts,
            "camera_direction_from_object": {
                "top": [0, 0, 1], "underside": [0, 0, -1], "front": [0, -1, 0],
                "rear": [0, 1, 0], "iso": [1, -1, 1],
            },
            "section": section,
            "exploded": exploded,
            "renderer_sha256": {
                "render.py": sha256(HERE / "render.py"),
                "raster.cpp": sha256(HERE / "raster.cpp"),
                "requirements.txt": sha256(HERE / "requirements.txt"),
                "../native-gallery-ci/raster.cpp": sha256(RASTER),
            },
            "runtime": {
                "machine": platform.machine(), "python": platform.python_version(),
                "numpy": np.__version__, "pillow": pillow_version,
                "zlib": zlib.ZLIB_RUNTIME_VERSION,
                "compiler": subprocess.check_output([compiler, "--version"], text=True).splitlines()[0],
            },
            "images": {p.name: sha256(p) for p in sorted(views.glob("*.png"))},
        }
        (views / "render-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n",
                                                    encoding="utf-8")
        views.replace(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path, help="directory of native binary STLs")
    parser.add_argument("--output", required=True, type=Path, help="new or empty output directory")
    parser.add_argument("--scene", type=Path, help="JSON with exact source revision and input hashes")
    parser.add_argument("--section-y", type=float, help="section coordinate in source units")
    parser.add_argument("--compiler", default="g++", help="C++17 compiler executable (default: g++)")
    args = parser.parse_args()
    if args.section_y is not None and not math.isfinite(args.section_y):
        parser.error("--section-y must be finite")
    try:
        build(args.input.resolve(), args.output.resolve(), args.scene, args.section_y, args.compiler)
    except (KeyError, TypeError, ValueError, OSError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"render: {error}\n")


if __name__ == "__main__":
    main()
