#!/usr/bin/env python3
"""Strictly export native profiles and compare their surfaces to supplied STEP references."""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import trimesh
from OCP.BRepBndLib import BRepBndLib
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.Bnd import Bnd_Box
from OCP.IFSelect import IFSelect_RetDone
from OCP.STEPControl import STEPControl_Reader
from OCP.StlAPI import StlAPI_Writer
from trimesh.proximity import closest_point


ROOT = Path(__file__).resolve().parents[2]
PROFILES = {
    "standard": {
        "step": ROOT / "cad/keycaps/reference/mx-cap-non-print.step",
        "source": ROOT / "cad/keycaps/native/mx-cap-standard.sculta",
        "part": "standard-cap",
        "sculta_part": "standard_cap",
        "root_product": None,
    },
    "saddle": {
        "step": ROOT / "cad/keycaps/reference/mx-cap-saddle-non-print.step",
        "source": ROOT / "cad/keycaps/native/mx-cap-saddle.sculta",
        "part": "saddle-cap",
        "sculta_part": "saddle_cap",
        "root_product": None,
    },
    "plate-left": {
        "step": ROOT / "cad/reference/step/v7/porta-john-hotswap-with-plate.step",
        "source": ROOT / "cad/accessories/native/porta-plate-left.sculta",
        "part": "left-plate",
        "sculta_part": "plate_left",
        "root_product": "plate-left",
        "root_ordinal": None,
    },
    "plate-right": {
        "step": ROOT / "cad/reference/step/v7/porta-john-hotswap-with-plate.step",
        "source": ROOT / "cad/accessories/native/porta-plate-right.sculta",
        "part": "right-plate",
        "sculta_part": "plate_right",
        "root_product": "plate-right",
        "root_ordinal": None,
    },
    "battery-door": {
        "step": ROOT / "cad/accessories/reference/battery-tool.step",
        "source": ROOT / "cad/accessories/native/porta-battery-door.sculta",
        "part": "battery-door",
        "sculta_part": "battery_door",
        "root_product": "Part 1",
        "root_ordinal": 2,
    },
}
REFERENCE_MESH_DEFLECTION_MM = 0.03


def sculta_binary() -> str:
    binary = os.environ.get("SCULTA_BIN") or shutil.which("sculta")
    if not binary:
        raise RuntimeError("Sculta is not installed or SCULTA_BIN is invalid")
    result = subprocess.run([binary, "--version"], text=True, capture_output=True, check=False)
    expected = (ROOT / "cad/SCULTA_VERSION").read_text().strip()
    if result.returncode or not result.stdout.strip().startswith(f"sculta {expected}"):
        actual = result.stdout.strip() or result.stderr.strip()
        raise RuntimeError(f"expected Sculta {expected}, found {actual!r}")
    return binary


def load_step(path: Path, root_product: str | None = None, root_ordinal: int | None = None):
    reader = STEPControl_Reader()
    if reader.ReadFile(str(path)) != IFSelect_RetDone:
        raise RuntimeError(f"cannot read STEP reference: {path.relative_to(ROOT)}")
    if root_product is None:
        reader.TransferRoots()
        shape = reader.OneShape()
    else:
        shape = None
        matching_roots = 0
        for root_index in range(1, reader.NbRootsForTransfer() + 1):
            product_name = reader.RootForTransfer(root_index).Formation().OfProduct().Name().ToCString()
            if product_name == root_product:
                matching_roots += 1
                if root_ordinal is not None and matching_roots != root_ordinal:
                    continue
                if not reader.TransferRoot(root_index):
                    raise RuntimeError(f"cannot transfer STEP product: {root_product}")
                shape = reader.Shape(reader.NbShapes())
                break
        if shape is None:
            suffix = f" occurrence {root_ordinal}" if root_ordinal is not None else ""
            raise RuntimeError(f"STEP product not found: {root_product}{suffix}")
    if not BRepCheck_Analyzer(shape).IsValid():
        raise RuntimeError(f"STEP reference is not a valid B-rep: {path.relative_to(ROOT)}")
    return shape


def bounds(shape) -> list[float]:
    box = Bnd_Box()
    BRepBndLib.AddOptimal_s(shape, box, False, False)
    return [box.GetXMin(), box.GetYMin(), box.GetZMin(), box.GetXMax(), box.GetYMax(), box.GetZMax()]


def distance_summary(source: trimesh.Trimesh, target: trimesh.Trimesh) -> dict[str, float]:
    _, distances, _ = closest_point(target, source.vertices)
    return {
        "mean_mm": float(np.mean(distances)),
        "p95_mm": float(np.percentile(distances, 95)),
        "p99_mm": float(np.percentile(distances, 99)),
        "max_mm": float(np.max(distances)),
    }


def compare_one(kind: str, binary: str, workdir: Path) -> dict:
    config = PROFILES[kind]
    step_shape = load_step(config["step"], config["root_product"], config.get("root_ordinal"))
    ref_stl = workdir / f"{kind}-reference.stl"
    native_stl = workdir / f"{kind}-native.stl"

    mesh = BRepMesh_IncrementalMesh(step_shape, REFERENCE_MESH_DEFLECTION_MM, False, 0.3, True)
    mesh.Perform()
    if not mesh.IsDone():
        raise RuntimeError(f"failed to tessellate {kind} STEP reference")
    if not StlAPI_Writer().Write(step_shape, str(ref_stl)):
        raise RuntimeError(f"failed to write temporary {kind} STEP mesh")

    result = subprocess.run(
        [binary, "eval", "--strict", "--unit", "mm", "--json", "--out", str(native_stl), str(config["source"])],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or result.stdout.strip() or f"strict Sculta export failed for {kind}")
    try:
        strict = json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"Sculta did not return JSON for {kind}: {result.stdout[:400]}") from exc
    if not strict.get("ok") or strict.get("boolean_approximate"):
        raise RuntimeError(f"strict geometry failed for {kind}: {strict.get('error', 'approximate Boolean reported')}")
    metrics = strict.get("parts", {}).get(config["sculta_part"])
    if not metrics:
        raise RuntimeError(f"Sculta result omitted part {config['sculta_part']}")

    reference = trimesh.load(ref_stl, force="mesh", process=True)
    native = trimesh.load(native_stl, force="mesh", process=True)
    return {
        "reference_step": str(config["step"].relative_to(ROOT)),
        "native_sculta": str(config["source"].relative_to(ROOT)),
        "reference_brep_valid": True,
        "reference_bounds_mm": bounds(step_shape),
        "reference_mesh": {
            "deflection_mm": REFERENCE_MESH_DEFLECTION_MM,
            "vertices": len(reference.vertices),
            "faces": len(reference.faces),
            "watertight": bool(reference.is_watertight),
            "volume_mm3": float(reference.volume),
        },
        "native_strict_geometry": {
            "status": "PASS",
            "watertight": bool(metrics.get("watertight")),
            "components": metrics.get("components"),
            "non_manifold_edges": metrics.get("non_manifold_edges"),
            "boundary_edges": metrics.get("boundary_edges"),
            "volume_mm3": metrics.get("volume"),
            "bounds_mm": metrics.get("bbox_min", []) + metrics.get("bbox_max", []),
        },
        "directed_vertex_to_surface_distance_mm": {
            "reference_to_native": distance_summary(reference, native),
            "native_to_reference": distance_summary(native, reference),
        },
        "volume_delta_percent_vs_reference_mesh": float((native.volume - reference.volume) / reference.volume * 100),
        "physical_fit": "NOT_TESTED",
        "method": "STEP B-rep tessellated at 0.03 mm; symmetric vertex-to-triangle-surface distances; native geometry exported by pinned Sculta in strict mode",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kind", choices=["standard", "saddle", "caps", "plate-left", "plate-right", "plates", "battery-door", "all"], default="caps")
    parser.add_argument("--report", type=Path, help="output report path")
    args = parser.parse_args()
    try:
        binary = sculta_binary()
        if args.kind == "all":
            kinds = list(PROFILES)
        elif args.kind == "caps":
            kinds = ["standard", "saddle"]
        elif args.kind == "plates":
            kinds = ["plate-left", "plate-right"]
        else:
            kinds = [args.kind]
        with tempfile.TemporaryDirectory(prefix="portajohn-cap-compare-") as temp:
            results = {kind: compare_one(kind, binary, Path(temp)) for kind in kinds}
        default_report = {
            "plates": ROOT / "cad/accessories/reports/plate-surface-comparison.json",
            "plate-left": ROOT / "cad/accessories/reports/plate-surface-comparison.json",
            "plate-right": ROOT / "cad/accessories/reports/plate-surface-comparison.json",
            "battery-door": ROOT / "cad/accessories/reports/battery-door-surface-comparison.json",
        }.get(args.kind, ROOT / "cad/keycaps/reports/cap-surface-comparison.json" if args.kind in ("caps", "standard", "saddle") else ROOT / "cad/reports/native-surface-comparison.json")
        report_path = args.report if args.report and args.report.is_absolute() else ROOT / args.report if args.report else default_report
        report_path.parent.mkdir(parents=True, exist_ok=True)
        selected = set(kinds)
        group = "plates" if selected <= {"plate-left", "plate-right"} else "caps" if selected <= {"standard", "saddle"} else "accessories" if selected <= {"plate-left", "plate-right", "battery-door"} else "profiles"
        payload = {
            "status": "MEASURED",
            "distance_method": "symmetric vertex-to-triangle-surface distance; this is a mesh comparison, not physical-fit validation",
            group: results,
        }
        report_path.write_text(json.dumps(payload, indent=2) + "\n")
        print(f"Wrote {report_path.relative_to(ROOT) if report_path.is_relative_to(ROOT) else report_path}")
        for kind, data in results.items():
            distance = data["directed_vertex_to_surface_distance_mm"]
            maximum = max(row["max_mm"] for row in distance.values())
            print(f"{kind}: strict PASS; max surface distance {maximum:.4f} mm; volume delta {data['volume_delta_percent_vs_reference_mesh']:.4f}%")
        return 0
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
