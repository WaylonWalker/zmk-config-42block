"""Replay two real loopback jobs and measure the exported native openings."""

import argparse
from collections import Counter, defaultdict
import hashlib
import json
import math
from pathlib import Path
import shutil
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
from time import monotonic, sleep
from urllib.error import HTTPError
from urllib.request import Request, urlopen

import cadquery as cq

STUDIO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(STUDIO.parent / "overnight-mesh-qa"))
from audit_stl import audit  # noqa: E402

FACET = struct.Struct("<12x9f2x")


def request(base, route, payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    with urlopen(Request(base + route, data=data, headers={"Content-Type": "application/json"}), timeout=5) as connection:
        return connection.status, connection.read()


def wait_for(read, timeout):
    deadline = monotonic() + timeout
    while monotonic() < deadline:
        result = read()
        if result:
            return result
        sleep(0.1)
    raise TimeoutError("Studio proof timed out")


def near(actual, expected, tolerance=1e-4):
    assert math.isclose(actual, expected, rel_tol=0, abs_tol=tolerance), (actual, expected)


def check_openings(bounds, pitch, width):
    assert len(bounds) == 3, bounds
    outline = max(bounds, key=lambda box: box[1] - box[0])
    for endpoint, expected in zip(outline, (-25, 25, -15, 15), strict=True):
        near(endpoint, expected)
    openings = sorted(box for box in bounds if box != outline)
    centers = []
    for (xmin, xmax, ymin, ymax), expected_x in zip(openings, (-pitch / 2, pitch / 2), strict=True):
        x = (xmin + xmax) / 2
        near(x, expected_x)
        near((ymin + ymax) / 2, 0)
        near(xmax - xmin, width)
        near(ymax - ymin, width)
        centers.append(x)
    return centers


def step_openings(solid, z, pitch, width, radius):
    (face,) = [f for f in solid.Faces() if f.geomType() == "PLANE" and abs(f.Center().z - z) < 1e-6]
    for wire in face.innerWires():
        arcs = [edge for edge in wire.Edges() if edge.geomType() == "CIRCLE"]
        assert len(arcs) == 4
        for arc in arcs:
            near(arc.radius(), radius)
    boxes = [w.BoundingBox() for w in face.Wires()]
    return check_openings([(box.xmin, box.xmax, box.ymin, box.ymax) for box in boxes], pitch, width)


def mesh_openings(raw, z, pitch, width):
    # Edges used by exactly one triangle of the horizontal surface are its boundaries.
    edges = Counter()
    for coordinates in FACET.iter_unpack(raw[84:]):
        a, b, c = (coordinates[i:i + 3] for i in (0, 3, 6))
        if all(abs(vertex[2] - z) < 1e-6 for vertex in (a, b, c)):
            edges.update(tuple(sorted(edge)) for edge in ((a, b), (b, c), (c, a)))

    neighbors = defaultdict(set)
    for (a, b), count in edges.items():
        assert count in (1, 2)
        if count == 1:
            neighbors[a].add(b)
            neighbors[b].add(a)
    assert all(len(adjacent) == 2 for adjacent in neighbors.values())

    bounds = []
    unvisited = set(neighbors)
    while unvisited:
        loop = [unvisited.pop()]
        for point in loop:
            next_points = neighbors[point] & unvisited
            unvisited.difference_update(next_points)
            loop.extend(next_points)
        xs, ys, _ = zip(*loop)
        bounds.append((min(xs), max(xs), min(ys), max(ys)))
    return check_openings(bounds, pitch, width)


def verify_geometry(directory, pitch):
    step = directory / "plate.step"
    stl = directory / "plate.stl"
    report = json.loads((directory / "result.json").read_text())
    assert report["pitch_mm"] == pitch and report["mode"] == "rounded-coupon"
    assert report["keys"] == 2 and report["mesh_audit_passed"], report
    (solid,) = cq.importers.importStep(str(step)).solids().vals()
    assert solid.isValid() and solid.Volume() > 0
    near(solid.Volume(), report["volume_mm3"])
    topology = audit(stl, expected_components=1)
    assert topology["passed"], topology
    raw = stl.read_bytes()
    return {
        "pitch_mm": pitch,
        "step_sha256": hashlib.sha256(step.read_bytes()).hexdigest(),
        "step_volume_mm3": solid.Volume(),
        "step_well_centers_x_mm": step_openings(solid, 16, pitch, 20, 4),
        "step_seat_centers_x_mm": step_openings(solid, 3.35, pitch, 14.5, 0.75),
        "stl_well_centers_x_mm": mesh_openings(raw, 16, pitch, 20),
        "stl_seat_centers_x_mm": mesh_openings(raw, 3.35, pitch, 14.5),
        "raw_topology": topology,
    }


def run_job(base, studio, out, pitch):
    directory = out / f"pitch-{pitch}"
    directory.mkdir()
    status, body = request(base, "/api/coupon", {"pitch_mm": pitch})
    assert status == 202, body
    job = json.loads(body)["job"]
    route = f"/jobs/{job}/"

    def finished():
        _, body = request(base, route + "status.json")
        state = json.loads(body)["state"]
        return body if state in ("failed", "ready") else None

    body = wait_for(finished, 45)
    (directory / "status.json").write_bytes(body)
    job_dir = studio / "jobs" / job
    for name in ("input.json", "generate.log"):
        shutil.copyfile(job_dir / name, directory / name)
    assert json.loads(body)["state"] == "ready", body
    shutil.copyfile(job_dir / "coupon-mesh.json", directory / "coupon-mesh.json")
    for name in ("plate.step", "plate.stl", "result.json"):
        status, body = request(base, route + name)
        assert status == 200 and body
        (directory / name).write_bytes(body)
    return {"job": job, **verify_geometry(directory, pitch)}


def replay(studio, out):
    log = out / "server.log"
    with log.open("w") as stream, subprocess.Popen(
        [sys.executable, "server.py", "--port", "0"], cwd=studio, stdout=stream, stderr=subprocess.STDOUT
    ) as server:
        try:
            def base_url():
                lines = log.read_text().splitlines()
                if lines and lines[0].startswith("Porta John local configurator at "):
                    return lines[0].rsplit(" ", 1)[-1]
                if server.poll() is not None:
                    raise RuntimeError(log.read_text())
                return None

            base = wait_for(base_url, 15)
            assert b'value="coupon"' in request(base, "/")[1]
            assert b"/api/coupon" in request(base, "/app.js")[1]
            invalid = ({}, {"pitch_mm": 20}, {"pitch_mm": 25}, {"pitch_mm": "21"}, {"pitch_mm": True},
                       {"pitch_mm": 21, "layout": {}})
            rejections = []
            for payload in invalid:
                try:
                    request(base, "/api/coupon", payload)
                except HTTPError as error:
                    assert error.code == 400, error.code
                    rejections.append({"input": payload, "error": json.load(error)["error"]})
                else:
                    raise AssertionError(f"Invalid coupon accepted: {payload}")
            assert not any((studio / "jobs").iterdir()), "Invalid requests queued jobs"
            builds = [run_job(base, studio, out, pitch) for pitch in (21, 24)]
            assert builds[0]["job"] != builds[1]["job"]
            near(builds[0]["step_volume_mm3"], builds[1]["step_volume_mm3"])
            return {"builds": builds, "rejected_requests": rejections}
        finally:
            server.terminate()
            server.wait(timeout=10)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, type=Path, help="New directory for downloads and verification")
    out = parser.parse_args().out.resolve()
    out.mkdir(parents=True)
    with TemporaryDirectory(prefix="porta-coupon-") as temp:
        studio = Path(temp) / "studio"
        shutil.copytree(STUDIO, studio, ignore=shutil.ignore_patterns("jobs", "__pycache__", ".venv"))
        report = replay(studio, out)
    (out / "verification.json").write_text(json.dumps(report, indent=2) + "\n")
    print(f"Two native STEP/STL pairs passed geometry and raw topology checks, {len(report['rejected_requests'])} inputs rejected.")
    print(out / "verification.json")


if __name__ == "__main__":
    main()
