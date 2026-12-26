#!/usr/bin/env python3
"""Rebuild and measure the native Macro15 battery-exit lead pair."""

import argparse
from contextlib import chdir
import hashlib
import json
import math
from pathlib import Path
import platform
import sys
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
CAD = HERE.parent
ROOT = CAD.parents[1]
HARNESS = CAD / "dec26-macro15-removable-sled-power-reset"
ROUTE_AUDIT = HARNESS / "audit/mechanical-removable-sled-power-reset-candidate.json"
WIRE_PARTS = HARNESS / "WIRE-PARTS.json"
BASE = "7943b6cb7523f977fca008e6e2e74c3a9dc71219"
RECOVERY = "ce3680345cecb24c7087e3f4bd0f74d18ecd1892"
PAIR = ("battery-negative-direct", "battery-positive-feed")
EXIT_Y = -67.0
HALF_SPAN = 0.5  # Diagnostic crop on the source's shared straight lead span.
LENGTH_TOL = 1e-6  # mm
AREA_TOL = 1e-6  # mm²
VOLUME_TOL = 1e-6  # mm³


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_sources():
    pins = {}
    for line in (HERE / "battery-exit-sources.sha256").read_text().splitlines():
        expected, name = line.split()
        if sha256(ROOT / name) != expected:
            raise ValueError(f"Source SHA-256 mismatch: {name}")
        pins[name] = expected
    return pins


def require_close(label, value, expected, tolerance=LENGTH_TOL):
    if not math.isclose(value, expected, rel_tol=0, abs_tol=tolerance):
        raise ValueError(f"{label}: got {value}, expected {expected} ± {tolerance}")


def positive_mm(raw):
    value = float(raw)
    if not math.isfinite(value) or value <= 0:
        raise argparse.ArgumentTypeError("expected a positive finite number in mm")
    return value


def measured_budget(negative_od, positive_od, center_spacing):
    if negative_od is None:
        return {"status": "unmeasured"}
    gap = math.fsum((center_spacing, -negative_od / 2, -positive_od / 2))
    return {
        "status": "positive" if gap > LENGTH_TOL else "blocked",
        "negative_max_od_mm": negative_od,
        "positive_max_od_mm": positive_od,
        "min_center_spacing_mm": center_spacing,
        "residual_gap_mm": gap,
    }


def build_report(output, pins, budget):
    import cadquery as cq
    import OCP
    from OCP.OSD import OSD_ThreadPool

    OSD_ThreadPool.DefaultPool_s().SetNbDefaultThreadsToLaunch(1)
    sys.dont_write_bytecode = True
    sys.path[:0] = [str(path) for path in (
        CAD / "overnight-nrf-withdrawal",
        CAD / "overnight-mesh-qa",
        HARNESS / "source",
        CAD / "dec26-macro15-latest-cold-source",
    )]
    from audit_stl import audit
    from replay import bounds, common, compare_step, valid

    # The tracked harness helper creates scratch subdirectories on import.
    with TemporaryDirectory(prefix="macro15-battery-exit-") as scratch, chdir(scratch):
        Path("power-harness").mkdir()
        from wire_geometry_helper import native_path, sweep

    for module in tuple(sys.modules.values()):
        filename = getattr(module, "__file__", None)
        if filename and (path := Path(filename).resolve()).is_relative_to(CAD):
            if path.parent != HERE and str(path.relative_to(ROOT)) not in pins:
                raise ValueError(f"Unpinned CAD import: {path.relative_to(ROOT)}")

    routes = json.loads(ROUTE_AUDIT.read_text())["paths"]
    materials = json.loads(WIRE_PARTS.read_text())["owner_confirmed_materials"]
    lead = materials["flexible_insulated_lead"]
    centerlines = {}
    for name in PAIR:
        route = routes[name]
        wire, radii = native_path(route["points"], 2.0)
        require_close(f"{name} source length", wire.Length(), route["native_length_mm"])
        require_close(f"{name} source minimum bend", min(radii), route["min_radius_mm"])
        centerlines[name] = wire

    profiles = {}
    outputs = {}
    results = {"guard": (lead["mechanical_guard_OD_mm"], 0.0),
               "nominal": (lead["CAD_assumed_insulated_OD_mm"], 0.1)}
    for model, (diameter, expected_gap) in results.items():
        radius = diameter / 2
        full = [valid(sweep(centerlines[name], radius), 1) for name in PAIR]
        solids = []
        centers = []
        for name, wire in zip(PAIR, full):
            xmin, xmax, _, _, zmin, zmax = bounds(wire)
            clip = cq.Solid.makeBox(xmax - xmin + 2, 2 * HALF_SPAN, zmax - zmin + 2,
                                    cq.Vector(xmin - 1, EXIT_Y - HALF_SPAN, zmin - 1))
            segment = valid(wire.intersect(clip), 1)
            profile = cq.Workplane("XZ", origin=(0, EXIT_Y, 0)).newObject([segment]).section().val()
            faces = profile.Faces()
            if len(faces) != 1 or [edge.geomType() for edge in faces[0].Edges()] != ["CIRCLE"]:
                raise ValueError(f"{name} battery-exit profile is not a single circle")
            if sorted(face.geomType() for face in segment.Faces()) != ["CYLINDER", "PLANE", "PLANE"]:
                raise ValueError(f"{name} battery-exit crop is not a straight cylinder")
            require_close(f"{name} section area", faces[0].Area(), math.pi * radius**2, AREA_TOL)
            require_close(f"{name} crop volume", segment.Volume(),
                          2 * HALF_SPAN * math.pi * radius**2, VOLUME_TOL)
            solids.append(segment)
            centers.append(faces[0].Center())

        spacing = (centers[0] - centers[1]).Length
        require_close("source center spacing", spacing, 0.8)
        require_close("source modeled spacing minus diameter", spacing - diameter, expected_gap)
        gap = solids[0].distance(solids[1])
        overlap = common(*solids)
        full_gap = full[0].distance(full[1])
        full_overlap = common(*full)
        require_close(f"{model} battery-exit BRep gap", gap, expected_gap)
        require_close(f"{model} full source pair BRep gap", full_gap, expected_gap)
        require_close(f"{model} battery-exit common volume", overlap, 0.0, VOLUME_TOL)
        require_close(f"{model} full source pair common volume", full_overlap, 0.0, VOLUME_TOL)

        step = output / f"battery-exit-{model}.step"
        cq.exporters.export(cq.Compound.makeCompound(solids), str(step))
        outputs[step.name] = sha256(step)
        roundtrip = compare_step(step, solids)

        # A tangent pair has two separate wire surfaces. Audit each mesh independently.
        raw = {}
        for name, solid in zip(PAIR, solids):
            mesh = output / f"battery-exit-{model}-{name}-RAW.stl"
            if not solid.exportStl(str(mesh), 0.01, 0.1, relative=False):
                raise ValueError(f"Could not tessellate {mesh.name}")
            result = audit(mesh, expected_components=1)
            if not result["passed"]:
                raise ValueError(f"Raw topology failed for {mesh.name}: {result}")
            result["input"] = mesh.name
            outputs[mesh.name] = result["sha256"]
            raw[name] = result
        profiles[model] = {
            "diameter_mm": diameter,
            "centers_xyz_mm": {name: center.toTuple() for name, center in zip(PAIR, centers)},
            "center_spacing_mm": spacing,
            "crop_gap_mm": gap,
            "full_source_pair_gap_mm": full_gap,
            "crop_common_mm3": overlap,
            "full_source_pair_common_mm3": full_overlap,
            "positive_gap": gap > LENGTH_TOL,
            "step_roundtrip": roundtrip,
            "raw_topology": raw,
        }

    return {
        "schema_version": 1,
        "status": "historical_battery_exit_reproduced",
        "source_baseline": BASE,
        "recovery_baseline": RECOVERY,
        "source_sha256": pins,
        "versions": {"python": platform.python_version(), "cadquery": cq.__version__,
                     "ocp": OCP.__version__},
        "section_world_y_mm": EXIT_Y,
        "crop_world_y_mm": [EXIT_Y - HALF_SPAN, EXIT_Y + HALF_SPAN],
        "length_tolerance_mm": LENGTH_TOL,
        "zero_common_tolerance_mm3": VOLUME_TOL,
        "models": profiles,
        "measured_local_gap_budget": budget,
        "service_release_status": "blocked",
        "open_evidence": [
            "Installed jacket diameters, restrained minimum spacing and their measurement bounds.",
            "Matching serial-mounted body, cover and local hardware envelopes in service poses.",
            "New lead approaches clear of the withdrawal envelope, with solder and bend allowances.",
            "Installed cover, USB plug and cable, tool access and full removal trajectories.",
            "Pin identities, electrical isolation and physical service fit.",
        ],
        "outputs_sha256": outputs,
    }


def main():
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path, help="new or empty output directory")
    parser.add_argument("--negative-max-od", type=positive_mm, help="measured negative jacket upper bound, mm")
    parser.add_argument("--positive-max-od", type=positive_mm, help="measured positive jacket upper bound, mm")
    parser.add_argument("--min-center-spacing", type=positive_mm, help="measured installed spacing lower bound, mm")
    args = parser.parse_args()
    measurements = (args.negative_max_od, args.positive_max_od, args.min_center_spacing)
    if any(v is not None for v in measurements) and any(v is None for v in measurements):
        parser.error("provide all three measured dimensions together")
    output = args.output.resolve()
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        parser.error("--output must be new or empty")
    pins = verify_sources()
    output.mkdir(parents=True, exist_ok=True)
    report = build_report(output, pins, measured_budget(*measurements))
    report_path = output / "battery-exit.json"
    report_path.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    print(report_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
