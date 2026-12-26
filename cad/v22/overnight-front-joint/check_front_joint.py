"""Bounded native replay of the joined42 right front tapered joint."""

import argparse
from hashlib import file_digest
from importlib.metadata import version
import itertools
import json
import os
from pathlib import Path
import platform
import sys

import cadquery as cq
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common, BRepAlgoAPI_Cut, BRepAlgoAPI_Fuse
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
from OCP.TopTools import TopTools_ListOfShape

from source_replay import (
    CHECKPOINT,
    EXPORT_SHA,
    STATION,
    hardware,
    key_guards,
    rebuild_local_sources,
    source_imports,
    tapered_mask,
)

WALL_MM = 0.43364
VOLUME_TOL_MM3 = 1e-5
MARKER_TOL_MM3 = 1e-8
Y_OFFSETS = (-0.15, 0.0, 0.15)
X_OFFSETS = (0.0, 0.05, 0.15, 0.25, 0.30, 0.50, 0.75, 1.0, 2.0, 4.0, 8.0, 12.0)


def boolean(operation, base, *tools):
    arguments = TopTools_ListOfShape()
    arguments.Append(base.wrapped)
    operands = TopTools_ListOfShape()
    for tool in tools:
        operands.Append(tool.wrapped)
    builder = operation()
    builder.SetArguments(arguments)
    builder.SetTools(operands)
    builder.SetRunParallel(False)
    builder.Build()
    if not builder.IsDone() or builder.Shape().IsNull():
        raise RuntimeError(f"{operation.__name__} failed")
    result = cq.Shape.cast(builder.Shape())
    if not result.isValid():
        raise RuntimeError(f"{operation.__name__} returned an invalid BRep")
    return result


def cut(base, *tools):
    return boolean(BRepAlgoAPI_Cut, base, *tools)


def fuse(base, *tools):
    return boolean(BRepAlgoAPI_Fuse, base, *tools)


def common(base, other):
    return boolean(BRepAlgoAPI_Common, base, other)


def volume(shape):
    return sum(solid.Volume() for solid in shape.Solids())


def common_volume(base, other):
    if not base.Solids() or not other.Solids():
        return 0.0
    a, b = base.BoundingBox(), other.BoundingBox()
    if any(
        getattr(a, axis + "max") < getattr(b, axis + "min")
        or getattr(b, axis + "max") < getattr(a, axis + "min")
        for axis in "xyz"
    ):
        return 0.0
    return volume(common(base, other))


def distance(base, other):
    extrema = BRepExtrema_DistShapeShape(base.wrapped, other.wrapped)
    if not extrema.IsDone() or extrema.NbSolution() == 0:
        raise RuntimeError("OCC failed to measure BRep separation")
    one, two = extrema.PointOnShape1(1), extrema.PointOnShape2(1)
    return {
        "distance_mm": extrema.Value(),
        "first_xyz_mm": [one.X(), one.Y(), one.Z()],
        "second_xyz_mm": [two.X(), two.Y(), two.Z()],
    }


def measure_wall(diagonal, baseline_seam, loss_shapes):
    baseline = distance(diagonal, baseline_seam)
    losses = {}
    for label, shape in loss_shapes.items():
        if shape.Solids():
            losses[label] = {
                **distance(diagonal, shape),
                "common_mm3": common_volume(diagonal, shape),
            }
    minimum = min([baseline["distance_mm"]] + [row["distance_mm"] for row in losses.values()])
    baseline_common = common_volume(diagonal, baseline_seam)
    return {
        "threshold_mm": WALL_MM,
        "baseline": baseline,
        "baseline_common_mm3": baseline_common,
        "sources_of_loss": losses,
        "minimum_mm": minimum,
        "pass": minimum >= WALL_MM
        and baseline_common <= VOLUME_TOL_MM3
        and all(row["common_mm3"] <= VOLUME_TOL_MM3 for row in losses.values()),
    }


def poses(center, side):
    return [
        {
            "outward_x_mm": dx,
            "side_y_offset_mm": dy,
            "part_common_mm3": common_volume(center, side.translate((dx, dy, 0))),
        }
        for dy, dx in itertools.product(Y_OFFSETS, X_OFFSETS)
    ]


def read_joined42(path):
    manifest_path = path / "manifest.json"
    manifest = json.loads(manifest_path.read_text())
    expected = {
        "variant": "joined42",
        "scope": "full-lower",
        "source_sha": EXPORT_SHA,
        "lower_cuts": 42,
        "source_only": True,
    }
    if any(manifest.get(key) != value for key, value in expected.items()):
        raise ValueError("Expected the full, source-only joined42 proof from the recorded export commit")
    bodies = {}
    inputs = {}
    for label in ("center", "right"):
        record = manifest["meshes"][label]["step"]
        source = path / f"{label}-full-lower.step"
        with source.open("rb") as stream:
            digest = file_digest(stream, "sha256").hexdigest()
        if digest != record["sha256"] or source.stat().st_size != record["bytes"]:
            raise ValueError(f"{source.name} does not match the proof manifest")
        bodies[label] = read_solid(source)
        inputs[label] = {"name": source.name, "sha256": digest, "bytes": record["bytes"]}
    return bodies, inputs


def read_solid(path):
    solids = cq.importers.importStep(str(path)).solids().vals()
    if len(solids) != 1 or not solids[0].isValid() or solids[0].Volume() <= 0:
        raise ValueError(f"Expected one valid positive solid in {path}")
    return solids[0]


def save_shape(out, label, shape):
    if shape.Solids():
        cq.exporters.export(shape, str(out / f"{label}.step"))


def run(joined42, out):
    bodies, inputs = read_joined42(joined42)
    print("Verified joined42 STEP inputs", flush=True)
    local = rebuild_local_sources(bodies, common, cut, fuse, common_volume)
    center_source, side_source = local.center, local.side
    print("Rebuilt source tools and cropped actual center and right bodies", flush=True)
    for name, shape in (
        ("center-source-roi", center_source),
        ("right-source-roi", side_source),
        ("source-battery-diagonal", local.diagonal),
    ):
        save_shape(out, name, shape)

    nominal, receiving = (tapered_mask(clear) for clear in (False, True))
    head, shaft, pilot, boss, bearing, screw, driver, heater = hardware()
    clear_only = cut(cut(receiving, nominal), local.cap_protect, *local.low_wire_protect)
    clearance_loss = common(center_source, clear_only)
    transfer = common(center_source, nominal)
    restored_slit = common(common(local.stock, nominal), local.restoration_seam)
    restored_slit = cut(restored_slit, local.high_seam_protect, *local.voids.values())
    center_pre = cut(center_source, nominal, clear_only)
    side_pre = fuse(side_source, boss, transfer, restored_slit)
    print("Built pre-drill tapered ownership pair", flush=True)

    # Designated head and shaft cuts belong to the center. The pilot belongs to the side.
    center = cut(center_pre, head, shaft)
    side = cut(side_pre, pilot)
    center_drill_loss = common(center_pre, fuse(head, shaft))
    p_loss = common(side_pre, pilot)
    pilot_source_loss = common(p_loss, side_source)
    transfer_pilot_loss = common(p_loss, transfer)
    all_losses = {
        "mating_clearance": clearance_loss,
        "center_head_and_shaft": center_drill_loss,
        "pilot_source_side": pilot_source_loss,
        "pilot_source_transfer": transfer_pilot_loss,
    }
    wall = measure_wall(local.diagonal, local.baseline_seam, all_losses)
    print(f"Battery wall {wall['minimum_mm']:.9f} mm", flush=True)
    additions = {"restored_slit": restored_slit, "insert_boss": boss}
    void_overlaps = {
        label: {name: common_volume(positive, tool) for name, tool in local.voids.items()}
        for label, positive in additions.items()
    }
    protected_keys = []
    drill_loss = [shape for label, shape in all_losses.items()
                  if label != "mating_clearance" and shape.Solids()]
    for hand, number, guards in key_guards():
        protected_keys.append({
            "hand": hand,
            "key": number,
            "mating_clearance_mm3": {
                name: common_volume(clearance_loss, guard) for name, guard in guards.items()
            },
            "hardware_cut_mm3": {
                name: sum(common_volume(loss, guard) for loss in drill_loss)
                for name, guard in guards.items()
            },
        })
    print("Completed source key, cavity and material-loss checks", flush=True)
    fit = {
        "predrill_mating": common_volume(center_pre, side_pre),
        "bearing_guard_missing": volume(cut(bearing, center_pre)),
        "insert_guard_missing": volume(cut(boss, side_pre)),
    }
    for name, tool in (("screw", screw), ("driver", driver)):
        for part, body in (("center", center), ("right", side)):
            fit[f"{name}_{part}"] = common_volume(tool, body)
    fit["heater_right_before_assembly"] = common_volume(heater, side)
    seated = []
    for dy in Y_OFFSETS:
        moved_side = side.translate((0, dy, 0))
        interference = common(center, moved_side)
        save_shape(out, f"seated-interference-y{dy:+.2f}", interference)
        seated.append({
            "side_y_offset_mm": dy,
            "candidate_common_mm3": volume(interference),
            "source_common_mm3": common_volume(center_source, side_source.translate((0, dy, 0))),
            "screw_right_common_mm3": common_volume(screw, moved_side),
        })
    motion = poses(center, side)
    print(f"Completed M4 envelopes and {len(motion)} rigid source poses", flush=True)

    gates = {
        "battery_wall": wall["pass"],
        "m4": max(fit.values()) <= VOLUME_TOL_MM3 and all(
            row["screw_right_common_mm3"] <= VOLUME_TOL_MM3 for row in seated
        ),
        "sampled_mating": all(row["part_common_mm3"] <= VOLUME_TOL_MM3 for row in motion),
        "source_cavity_common": all(
            value <= VOLUME_TOL_MM3
            for row in void_overlaps.values()
            for value in row.values()
        ),
        "protected_key_material": all(
            value <= (MARKER_TOL_MM3 if name == "marker" else VOLUME_TOL_MM3)
            for row in protected_keys
            for measure in ("mating_clearance_mm3", "hardware_cut_mm3")
            for name, value in row[measure].items()
        ),
    }
    topology = {}
    source_right_topology = audit_local(out, "right-source-roi", side_source)
    review = {
        **all_losses, "restored_slit": restored_slit,
        "center-before-drill": center_pre, "right-before-drill": side_pre,
    }
    for name, shape in review.items():
        save_shape(out, name, shape)
    for name, shape in (("center", center), ("right", side)):
        label = f"{name}-taper-DIAGNOSTIC"
        save_shape(out, label, shape)
        topology[name] = audit_local(out, label, shape)
    gates["local_solid_and_topology"] = all(
        item["solid_count"] == 1 and item["step_reimport"] and item["raw"]["topology_pass"]
        for item in topology.values()
    )

    result = {
        "scope": "right front bounded native reconstruction on joined42 full-lower exports",
        "source_complete": False,
        "checkpoint": CHECKPOINT,
        "export_source_sha": EXPORT_SHA,
        "inputs": inputs,
        "versions": {
            "python": platform.python_version(), "cadquery": cq.__version__,
            "cadquery-ocp": version("cadquery-ocp"),
        },
        "station_world_mm": STATION,
        "source_replay": local.details,
        "battery_wall": wall,
        "loss_volumes_mm3": {name: volume(shape) for name, shape in all_losses.items()},
        "m4_guard_and_common_mm3": fit,
        "seated_offsets": seated,
        "sampled_poses": motion,
        "source_void_common_mm3": void_overlaps,
        "key_guards": protected_keys,
        "local_topology": topology,
        "source_right_topology": source_right_topology,
        "volume_tolerance_mm3": VOLUME_TOL_MM3,
        "gates": gates,
        "status": "blocked" if not all(gates.values()) else "local screen clear, exact stage evidence pending",
    }
    return result


def audit_local(out, label, shape):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "native-proof-ci"))
    from raw_audit import audit

    stl = out / f"{label}-RAW.stl"
    shape.exportStl(str(stl), 0.025, 0.1, relative=False)
    try:
        read_solid(out / f"{label}.step")
        roundtrip = True
    except ValueError:
        roundtrip = False
    return {
        "solid_count": len(shape.Solids()),
        "volume_mm3": volume(shape),
        "step_reimport": roundtrip,
        "raw": audit(stl),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--joined42", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path, help="new private output directory")
    args = parser.parse_args()
    inputs, out = args.joined42.resolve(), args.out.resolve()
    out.mkdir(mode=0o700, parents=True, exist_ok=False)
    os.chdir(out)
    source_imports()
    result = run(inputs, out)
    (out / "report.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "gates": result["gates"]}, indent=2))
    return 0 if all(result["gates"].values()) else 2


if __name__ == "__main__":
    sys.exit(main())
