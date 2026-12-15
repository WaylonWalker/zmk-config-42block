#!/usr/bin/env python3
"""Build strict, native-only partial CAD review scenes and high-resolution renders."""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CAD = ROOT / "cad"
GENERATED = CAD / "generated"
OUT = GENERATED / "scenes"
GLB_OUT = GENERATED / "glb"
REPORT_OUT = GENERATED / "reports"
HIGHRES_OUT = GENERATED / "highres"
THUMB_OUT = GENERATED / "thumbnails"
HIGHRES_SIZES = (2048, 4096)
THUMB_SIZE = 512
UNDERSIDE_CAMERA_HEIGHT = 430

COMPONENTS = [
    {
        "slug": "left-keywell-partial",
        "source": "cad/keyboards/left/native/porta-left-keywell.sculta",
        "final": "left_keywell",
        "group": "NATIVE/left-keywell-partial",
        "exploded_z": 22,
        "strict_status": "PASS: partial keywell only",
        "fit_status": "NOT_TESTED",
    },
    {
        "slug": "center-returns-candidate",
        "source": "cad/keyboards/center/native/porta-center-returns.sculta",
        "final": "center_body",
        "group": "NATIVE/center-returns-candidate",
        "exploded_z": 12,
        "strict_status": "PASS: native return candidate",
        "fit_status": "NOT_TESTED",
    },
    {
        "slug": "right-housing-candidate",
        "source": "cad/keyboards/right/native/porta-right-seats.sculta",
        "final": "right_body",
        "group": "NATIVE/right-housing-candidate",
        "exploded_z": 28,
        "strict_status": "PASS: 21 switch seats; exterior remains provisional",
        "fit_status": "NOT_TESTED",
    },
    {
        "slug": "left-plate",
        "source": "cad/accessories/native/porta-plate-left.sculta",
        "final": "plate_left",
        "group": "NATIVE/left-plate",
        "exploded_z": -10,
        "strict_status": "PASS",
        "fit_status": "NOT_TESTED",
    },
    {
        "slug": "right-plate",
        "source": "cad/accessories/native/porta-plate-right.sculta",
        "final": "plate_right",
        "group": "NATIVE/right-plate",
        "exploded_z": -10,
        "strict_status": "PASS",
        "fit_status": "NOT_TESTED",
    },
]

DOOR = {
    "slug": "battery-door-unplaced-candidate",
    "source": "cad/accessories/native/porta-battery-door.sculta",
    "final": "battery_door",
}


def sculta_binary() -> str:
    binary = os.environ.get("SCULTA_BIN") or shutil.which("sculta")
    if not binary:
        raise RuntimeError("Sculta is not installed or SCULTA_BIN is invalid")
    result = subprocess.run([binary, "--version"], text=True, capture_output=True, check=False)
    expected = (CAD / "SCULTA_VERSION").read_text().strip()
    if result.returncode or not result.stdout.strip().startswith(f"sculta {expected}"):
        raise RuntimeError(f"expected Sculta {expected}, found {result.stdout.strip()!r}")
    return binary


def defined_symbols(source: str) -> set[str]:
    names: set[str] = set()
    for line in source.splitlines():
        match = re.match(r"\s*([A-Za-z_]\w*)\s*=", line)
        if match:
            names.add(match.group(1))
        match = re.match(r"\s*def\s+([A-Za-z_]\w*)\s*\(", line)
        if match:
            names.add(match.group(1))
    return names


def rename_source(source: str, mapping: dict[str, str]) -> str:
    """Rename model identifiers while preserving comments and string literals."""
    output: list[str] = []
    i = 0
    while i < len(source):
        char = source[i]
        if char == "#":
            end = source.find("\n", i)
            if end < 0:
                output.append(source[i:])
                break
            output.append(source[i:end + 1])
            i = end + 1
            continue
        if char in ("'", '"'):
            quote = char
            start = i
            i += 1
            while i < len(source):
                if source[i] == "\\":
                    i += 2
                    continue
                if source[i] == quote:
                    i += 1
                    break
                i += 1
            output.append(source[start:i])
            continue
        if char.isalpha() or char == "_":
            end = i + 1
            while end < len(source) and (source[end].isalnum() or source[end] == "_"):
                end += 1
            token = source[i:end]
            output.append(mapping.get(token, token))
            i = end
            continue
        output.append(char)
        i += 1
    return "".join(output)


def source_block(meta: dict, prefix: str, *, hidden_finals: set[str] | None = None) -> tuple[str, str]:
    path = ROOT / meta["source"]
    if not path.is_file():
        raise RuntimeError(f"native source is missing: {meta['source']}")
    source = path.read_text()
    symbols = defined_symbols(source)
    hidden_finals = hidden_finals or set()
    mapping = {}
    for name in symbols:
        if name in hidden_finals or name == meta["final"]:
            mapping[name] = f"_native_{prefix}_{name.lstrip('_')}"
        elif name.startswith("_"):
            mapping[name] = f"_{prefix}_{name.lstrip('_')}"
        else:
            mapping[name] = f"native_{prefix}_{name}"
    rewritten = rename_source(source, mapping)
    rewritten = "\n".join(line for line in rewritten.splitlines() if not re.match(r"\s*units\s*\(", line))
    final_name = mapping.get(meta["final"])
    if not final_name:
        raise RuntimeError(f"final model symbol {meta['final']!r} not found in {meta['source']}")
    return rewritten, final_name


def scene_source(*, exploded: bool) -> str:
    blocks = ['# Development review scene. Native Sculta components only.', 'units("mm")']
    for component in COMPONENTS:
        block, final = source_block(component, component["slug"].replace("-", "_"))
        blocks.append(f"\n# {component['group']}: {component['source']}")
        blocks.append(block)
        z = component["exploded_z"] if exploded else 0
        moved = f"({final}) | move(0,0,{z})" if z else final
        blocks.append(f"native_{component['slug'].replace('-', '_')} = {moved} | group(\"{component['group']}\")")

    caps_path = GENERATED / "scenes/caps-only.sculta"
    if not caps_path.is_file():
        raise RuntimeError("native cap layout source is missing; build it with cad/keycaps/tools/build_cap_layout.py")
    cap_meta = {"source": str(caps_path.relative_to(ROOT)), "final": "standard_cap"}
    cap_source = caps_path.read_text()
    cap_symbols = defined_symbols(cap_source)
    cap_mapping = {}
    for name in cap_symbols:
        if name in {"standard_cap", "saddle_cap"}:
            cap_mapping[name] = f"_native_caps_{name}"
        elif name.startswith("_"):
            cap_mapping[name] = f"_caps_{name.lstrip('_')}"
        else:
            cap_mapping[name] = f"native_caps_{name}"
    blocks.append("\n# NATIVE/caps: 36 standard and 6 saddle positions; Z datum is provisional.")
    cap_scene = rename_source(cap_source, cap_mapping)
    cap_scene = cap_scene.replace('group="caps/', 'group="NATIVE/caps/')
    blocks.append(cap_scene)

    if exploded:
        door_meta = {"source": DOOR["source"], "final": DOOR["final"]}
        door_block, door_final = source_block(door_meta, "battery_door_unplaced")
        blocks.extend([
            f"\n# UNPLACED/NATIVE/battery-door-candidate: separated for review; transform is not verified.",
            door_block,
            f"unplaced_native_battery_door = ({door_final}) | move(-265,-115,-5) | group(\"UNPLACED/NATIVE/battery-door-candidate\")",
        ])
    return "\n".join(blocks) + "\n"


def run_eval(binary: str, source_path: Path, *, output: Path | None = None, render_path: Path | None = None, view: str | None = None, size: int | None = None, camera_path: Path | None = None) -> dict:
    command = [binary, "eval", "--strict", "--scene", "--unit", "mm", "--json"]
    if output:
        command.extend(["--out", str(output)])
    if render_path:
        command.extend(["--render", str(render_path)])
    if view:
        command.extend(["--view", view])
    if size:
        command.extend(["--size", str(size)])
    if camera_path:
        raise RuntimeError("Sculta custom cameras require the render subcommand")
    command.append(str(source_path))
    result = subprocess.run(command, cwd=ROOT, text=True, capture_output=True, check=False)
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or result.stdout.strip() or f"strict Sculta evaluation failed: {source_path.name}")
    try:
        payload = json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"Sculta did not return JSON for {source_path.name}: {result.stdout[:400]}") from exc
    if not payload.get("ok") or payload.get("boolean_approximate"):
        raise RuntimeError(payload.get("error", f"strict Sculta evaluation failed: {source_path.name}"))
    return payload


def run_custom_render(binary: str, source_path: Path, render_path: Path, camera_path: Path) -> None:
    result = subprocess.run([
        binary, "render", "--scene", "--camera", str(camera_path), "--out", str(render_path), str(source_path),
    ], cwd=ROOT, text=True, capture_output=True, check=False)
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or result.stdout.strip() or f"custom-camera render failed: {render_path.name}")


def camera_file(name: str, size: int) -> Path:
    path = GENERATED / "cameras" / f"{name}-{size}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({
        "eye": [0, 0, -520],
        "target": [0, 0, 0],
        "up": [0, 1, 0],
        "width": size,
        "height": size,
        "ortho_height": UNDERSIDE_CAMERA_HEIGHT,
    }, indent=2) + "\n")
    return path


def render_record(binary: str, source_path: Path, filename: str, *, view: str, size: int, camera: bool = False) -> dict:
    base = THUMB_OUT if size == THUMB_SIZE else HIGHRES_OUT
    output = base / filename
    output.parent.mkdir(parents=True, exist_ok=True)
    camera_path = camera_file(filename.removesuffix(".png"), size) if camera else None
    if camera:
        run_custom_render(binary, source_path, output, camera_path)
        strict = True  # The same source passed strict evaluation before this render.
    else:
        payload = run_eval(binary, source_path, render_path=output, view=view, size=size)
        strict = bool(payload.get("ok")) and not payload.get("boolean_approximate")
    return {
        "path": str(output.relative_to(ROOT)),
        "view": view,
        "size_px": [size, size],
        "strict_source": strict,
        "camera": str(camera_path.relative_to(ROOT)) if camera_path else None,
    }


def run_scene(binary: str, name: str, source: str, *, kind: str) -> dict:
    for path in (OUT, GLB_OUT, REPORT_OUT):
        path.mkdir(parents=True, exist_ok=True)
    source_path = OUT / f"partial-{name}.sculta"
    source_path.write_text(source)
    glb_path = GLB_OUT / f"partial-{name}-with-caps.glb"
    strict_report_path = REPORT_OUT / f"partial-{name}-strict.json"
    payload = run_eval(binary, source_path, output=glb_path)
    strict_report_path.write_text(json.dumps(payload, indent=2) + "\n")

    renders = []
    if kind in {"assembly", "exploded"}:
        prefix = "assembly" if kind == "assembly" else "exploded"
        for view in ("top", "iso"):
            for size in HIGHRES_SIZES:
                renders.append(render_record(binary, source_path, f"{prefix}-{view}-{size}.png", view=view, size=size))
            if kind == "assembly" or view == "iso":
                renders.append(render_record(binary, source_path, f"thumb-{prefix}-{view}.png", view=view, size=THUMB_SIZE))
    else:
        prefix = "underside" if kind == "underside" else "exploded-underside"
        for size in (2048,):
            renders.append(render_record(binary, source_path, f"{prefix}-{size}.png", view=prefix, size=size, camera=True))

    return {
        "source": str(source_path.relative_to(ROOT)),
        "glb": str(glb_path.relative_to(ROOT)),
        "strict_report": str(strict_report_path.relative_to(ROOT)),
        "scene_parts": payload.get("parts", {}),
        "renders": renders,
        "geometry_scope": "strict component geometry only; overlaps, interfaces, and assembly fit are not validated",
    }


def render_caps_only(binary: str) -> list[dict]:
    source_path = GENERATED / "scenes/caps-only.sculta"
    if not source_path.is_file():
        raise RuntimeError("native cap layout source is missing; build it with cad/keycaps/tools/build_cap_layout.py")
    renders = []
    for view in ("iso", "top"):
        for size in HIGHRES_SIZES:
            renders.append(render_record(binary, source_path, f"caps-only-{view}-{size}.png", view=view, size=size))
        if view == "iso":
            renders.append(render_record(binary, source_path, "thumb-caps-only.png", view=view, size=THUMB_SIZE))
    return renders


def main() -> int:
    try:
        OUT.mkdir(parents=True, exist_ok=True)
        binary = sculta_binary()
        assembled = run_scene(binary, "assembly", scene_source(exploded=False), kind="assembly")
        exploded = run_scene(binary, "exploded", scene_source(exploded=True), kind="exploded")
        underside = run_scene(binary, "underside", scene_source(exploded=False), kind="underside")
        exploded_underside = run_scene(binary, "exploded-underside", scene_source(exploded=True), kind="exploded-underside")
        cap_renders = render_caps_only(binary)
        audit_path = REPORT_OUT / "cap-layout-audit.json"
        manifest = {
            "status": "PARTIAL_REVIEW_ONLY",
            "native_full_keyboard": False,
            "geometry_legend": {
                "native": "All scene solids are native Sculta geometry; component groups begin with NATIVE/.",
                "reference": "No STEP meshes, reference meshes, or reference solids are included in these scenes. Tracked FeatureScript and reference metadata are separate from native geometry; local STEP comparisons are not in this artifact.",
                "unplaced": "The exploded view shows the battery-door native candidate under UNPLACED/NATIVE at an arbitrary display offset; it is not an assembly transform.",
            },
            "reference_geometry_included": False,
            "reference_step_assets_committed": False,
            "caps": {
                "included_in_partial_assembly": True,
                "counts": {"standard": 36, "saddle": 6, "total": 42},
                "layout_audit": str(audit_path.relative_to(ROOT)),
                "prototype_parts_visible": 0,
                "z_datum_mm": 15,
                "z_datum_status": "PROVISIONAL; cap fit is not tested",
            },
            "components": [
                {
                    "classification": "NATIVE",
                    "name": c["slug"],
                    "source": c["source"],
                    "strict_status": c["strict_status"],
                    "physical_fit": c["fit_status"],
                }
                for c in COMPONENTS
            ] + [
                {
                    "classification": "NATIVE_UNPLACED_CANDIDATE",
                    "name": DOOR["slug"],
                    "source": DOOR["source"],
                    "strict_status": "PASS in reference-local coordinates",
                    "physical_fit": "NOT_TESTED; installed transform unresolved",
                    "included_in_assembled_views": False,
                    "included_in_exploded_views": True,
                }
            ],
            "views": {
                "assembled": assembled,
                "exploded": exploded,
                "underside": underside,
                "exploded_underside": exploded_underside,
                "caps_only_renders": cap_renders,
            },
            "preview_resolution_px": {"assembly_and_exploded": [2048, 4096], "underside": [2048], "thumbnails": THUMB_SIZE, "caps_only": [2048, 4096]},
            "preview_resolution_note": "The assembly is partial native geometry. Sculta limits custom-camera renders to 2048 pixels. Top and iso renders use 2048 and 4096 pixels.",
            "assembly_interference_and_fit": "NOT_AUDITED",
            "blockers": json.loads((CAD / "STATUS.json").read_text())["assembly"]["blocking_inputs"],
        }
        manifest_path = GENERATED / "reports/development-review-manifest.json"
        manifest_path.parent.mkdir(parents=True, exist_ok=True)
        manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
        print("Built four strict partial review scenes with 512px thumbnails, 2048/4096px top and iso views, and 2048px underside views.")
        print(f"Manifest: {manifest_path.relative_to(ROOT)}")
        return 0
    except (OSError, RuntimeError, ValueError, KeyError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
