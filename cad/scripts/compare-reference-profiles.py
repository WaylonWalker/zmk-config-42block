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

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import trimesh
from OCP.BRepBndLib import BRepBndLib
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRepGProp import BRepGProp
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.Bnd import Bnd_Box
from OCP.IFSelect import IFSelect_RetDone
from OCP.STEPControl import STEPControl_Reader
from OCP.StlAPI import StlAPI_Writer
from OCP.GProp import GProp_GProps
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
ACCEPTANCE = {
    "dimensional_accuracy": {
        "directed_p95_mm_max": 0.15,
        "directed_max_mm_max": 0.25,
        "absolute_brep_volume_delta_percent_max": 1.0,
        "bounding_box_delta_mm_max": 0.10,
    },
    "surface_normal_continuity": {
        "non_sharp_edge_p95_degrees_max": 5.0,
        "non_sharp_edge_max_degrees_max": 15.0,
        "intentional_sharp_edge_cutoff_degrees": 45.0,
    },
    "surface_smoothness": {
        "maximum_profile_stack_extrusions": 1,
        "description": "Curved outer and sculpted surfaces use loft/curved subtraction operations; repeated extrude2d profile stacks fail.",
    },
}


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


def normal_continuity(mesh: trimesh.Trimesh) -> dict[str, float | int]:
    """Measure adjacent triangle-normal jumps; sharp design edges are reported separately."""
    angles = np.degrees(mesh.face_adjacency_angles)
    cutoff = ACCEPTANCE["surface_normal_continuity"]["intentional_sharp_edge_cutoff_degrees"]
    non_sharp = angles[angles < cutoff]
    sharp = angles[angles >= cutoff]
    if not len(non_sharp):
        raise RuntimeError("native mesh has no non-sharp adjacent face pairs")
    return {
        "adjacent_face_pairs": int(len(angles)),
        "intentional_sharp_edge_pairs_ge_45deg": int(len(sharp)),
        "non_sharp_edge_p50_degrees": float(np.percentile(non_sharp, 50)),
        "non_sharp_edge_p95_degrees": float(np.percentile(non_sharp, 95)),
        "non_sharp_edge_max_degrees": float(np.max(non_sharp)),
        "non_sharp_edge_pairs_over_5deg_percent": float(np.mean(non_sharp > 5.0) * 100),
    }


def brep_volume(shape) -> float:
    props = GProp_GProps()
    BRepGProp.VolumeProperties_s(shape, props)
    return float(props.Mass())


def source_operation_counts(path: Path) -> dict[str, int]:
    source = path.read_text()
    return {
        "loft": source.count("loft("),
        "sweep": source.count("sweep("),
        "sphere": source.count("sphere("),
        "extrude2d": source.count("extrude2d("),
        "curved_subtractions": source.count("| cut("),
    }


def draw_section_comparison(kind: str, reference: trimesh.Trimesh, native: trimesh.Trimesh, output: Path) -> None:
    planes = [
        ("XY section at z = 0 mm", (0.0, 0.0, 0.0), (0.0, 0.0, 1.0), (0, 1)),
        ("Top sculpt at z = 5.0 mm", (0.0, 0.0, 5.0), (0.0, 0.0, 1.0), (0, 1)),
        ("Front section at y = 0 mm", (0.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0, 2)),
        ("Side section at x = 0 mm", (0.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1, 2)),
    ]
    fig, axes = plt.subplots(2, 2, figsize=(16, 16), constrained_layout=True)
    for ax, (title, origin, normal, dims) in zip(axes.flat, planes):
        for mesh, label, color in ((reference, "Original STEP", "#2563eb"), (native, "Native loft", "#e86c25")):
            section = mesh.section(plane_origin=origin, plane_normal=normal)
            if section is None:
                continue
            for path in section.discrete:
                points = np.asarray(path)
                ax.plot(points[:, dims[0]], points[:, dims[1]], color=color, linewidth=1.05, label=label)
                label = "_nolegend_"
        ax.set_title(title)
        ax.set_aspect("equal", adjustable="datalim")
        ax.set_xlabel(("x" if dims[0] == 0 else "y") + " (mm)")
        ax.set_ylabel(("z" if dims[1] == 2 else "y") + " (mm)")
        ax.grid(True, color="#d1d5db", linewidth=0.5)
    handles = [
        plt.Line2D([0], [0], color="#2563eb", linewidth=1.5, label="Original STEP"),
        plt.Line2D([0], [0], color="#e86c25", linewidth=1.5, label="Native loft"),
    ]
    fig.legend(handles=handles, loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.04), frameon=False)
    fig.suptitle(f"{kind.title()} cap sections: original STEP vs native loft", fontsize=18)
    output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, dpi=256)
    plt.close(fig)


def render_mx_closeup(binary: str, source: Path, output: Path, camera_path: Path) -> None:
    camera = {
        "eye": [0, 0, -20],
        "target": [0, 0, -0.6],
        "up": [0, 1, 0],
        "width": 2048,
        "height": 2048,
        "ortho_height": 9,
    }
    camera_path.parent.mkdir(parents=True, exist_ok=True)
    camera_path.write_text(json.dumps(camera, indent=2) + "\n")
    output.parent.mkdir(parents=True, exist_ok=True)
    result = subprocess.run(
        [binary, "render", "--camera", str(camera_path), "--out", str(output), str(source)],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or result.stdout.strip() or f"MX underside render failed for {source.name}")


def compare_one(kind: str, binary: str, workdir: Path, *, sections_dir: Path | None = None, renders_dir: Path | None = None) -> dict:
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

    command = [binary, "eval", "--strict", "--unit", "mm", "--json", "--out", str(native_stl)]
    iso_render = None
    if renders_dir:
        renders_dir.mkdir(parents=True, exist_ok=True)
        iso_render = renders_dir / f"{kind}-native-closeup-4096.png"
        command.extend(["--render", str(iso_render), "--view", "iso", "--size", "4096"])
    command.append(str(config["source"]))
    result = subprocess.run(
        command,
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
    distances = {
        "reference_to_native": distance_summary(reference, native),
        "native_to_reference": distance_summary(native, reference),
    }
    distance_gate = ACCEPTANCE["dimensional_accuracy"]
    brep_volume_mm3 = brep_volume(step_shape)
    native_volume_mm3 = float(metrics.get("volume", native.volume))
    volume_delta = (native_volume_mm3 - brep_volume_mm3) / brep_volume_mm3 * 100
    native_bounds = np.asarray(native.bounds).reshape(-1)
    reference_bounds = np.asarray(bounds(step_shape), dtype=float)
    bbox_delta = np.abs(native_bounds - reference_bounds)
    max_distance = max(row["max_mm"] for row in distances.values())
    p95_distance = max(row["p95_mm"] for row in distances.values())
    dimensions_pass = (
        p95_distance <= distance_gate["directed_p95_mm_max"]
        and max_distance <= distance_gate["directed_max_mm_max"]
        and abs(volume_delta) <= distance_gate["absolute_brep_volume_delta_percent_max"]
        and float(np.max(bbox_delta)) <= distance_gate["bounding_box_delta_mm_max"]
    )
    operations = source_operation_counts(config["source"])
    is_profile_stack = operations["extrude2d"] > ACCEPTANCE["surface_smoothness"]["maximum_profile_stack_extrusions"]
    normals = normal_continuity(native)
    normal_gate = ACCEPTANCE["surface_normal_continuity"]
    normal_pass = (
        normals["non_sharp_edge_p95_degrees"] <= normal_gate["non_sharp_edge_p95_degrees_max"]
        and normals["non_sharp_edge_max_degrees"] <= normal_gate["non_sharp_edge_max_degrees_max"]
    )
    if sections_dir:
        draw_section_comparison(kind, reference, native, sections_dir / f"{kind}-step-vs-native-sections-4096.png")
    mx_closeup = None
    if renders_dir:
        mx_closeup_path = renders_dir / f"{kind}-mx-socket-underside-2048.png"
        camera_path = renders_dir / f"{kind}-mx-socket-camera.json"
        render_mx_closeup(binary, config["source"], mx_closeup_path, camera_path)
        mx_closeup = str(mx_closeup_path.relative_to(ROOT) if mx_closeup_path.is_relative_to(ROOT) else mx_closeup_path)
    result = {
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
        "reference_brep_volume_mm3": brep_volume_mm3,
        "native_strict_geometry": {
            "status": "PASS",
            "watertight": bool(metrics.get("watertight")),
            "components": metrics.get("components"),
            "non_manifold_edges": metrics.get("non_manifold_edges"),
            "boundary_edges": metrics.get("boundary_edges"),
            "volume_mm3": native_volume_mm3,
            "bounds_mm": metrics.get("bbox_min", []) + metrics.get("bbox_max", []),
        },
        "dimensional_accuracy": {
            "status": "PASS" if dimensions_pass else "FAIL",
            "directed_vertex_to_surface_distance_mm": distances,
            "maximum_symmetric_distance_mm": max_distance,
            "maximum_symmetric_p95_mm": p95_distance,
            "reference_brep_volume_delta_percent": volume_delta,
            "bounding_box_absolute_delta_mm": bbox_delta.tolist(),
            "thresholds": distance_gate,
        },
        "surface_smoothness": {
            "status": "FAIL" if is_profile_stack else "PASS",
            "native_operation_counts": operations,
            "legacy_stacked_extrusions_detected": is_profile_stack,
            "thresholds": ACCEPTANCE["surface_smoothness"],
        },
        "surface_normal_continuity": {
            "status": "PASS" if normal_pass else "FAIL",
            "native_mesh_edge_dihedral": normals,
            "thresholds": normal_gate,
        },
        "acceptance_status": "PASS" if dimensions_pass and not is_profile_stack and normal_pass else "REVIEW_REQUIRED",
        "review_artifacts": {
            "native_isometric_4096": str(iso_render.relative_to(ROOT) if iso_render and iso_render.is_relative_to(ROOT) else iso_render) if iso_render else None,
            "native_mx_socket_underside_2048": mx_closeup,
            "step_section_comparison_4096": str((sections_dir / f"{kind}-step-vs-native-sections-4096.png").relative_to(ROOT) if sections_dir and (sections_dir / f"{kind}-step-vs-native-sections-4096.png").is_relative_to(ROOT) else sections_dir / f"{kind}-step-vs-native-sections-4096.png") if sections_dir else None,
        },
        "physical_fit": "NOT_TESTED",
        "method": "STEP B-rep tessellated at 0.03 mm; distances are symmetric vertex-to-triangle-surface; volume is measured from the STEP B-rep; native geometry exported by pinned Sculta in strict mode",
    }
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kind", choices=["standard", "saddle", "caps", "plate-left", "plate-right", "plates", "battery-door", "all"], default="caps")
    parser.add_argument("--report", type=Path, help="output report path")
    parser.add_argument("--sections-dir", type=Path, help="write 4096-pixel section overlays against the STEP reference")
    parser.add_argument("--renders-dir", type=Path, help="write native 4096-pixel isometric and 2048-pixel MX socket renders")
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
        sections_dir = args.sections_dir if args.sections_dir and args.sections_dir.is_absolute() else ROOT / args.sections_dir if args.sections_dir else None
        renders_dir = args.renders_dir if args.renders_dir and args.renders_dir.is_absolute() else ROOT / args.renders_dir if args.renders_dir else None
        with tempfile.TemporaryDirectory(prefix="portajohn-cap-compare-") as temp:
            results = {kind: compare_one(kind, binary, Path(temp), sections_dir=sections_dir, renders_dir=renders_dir) for kind in kinds}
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
            "status": "PASS" if all(x["acceptance_status"] == "PASS" for x in results.values()) else "REVIEW_REQUIRED",
            "acceptance_criteria": ACCEPTANCE,
            "distance_method": "symmetric vertex-to-triangle-surface distance; source STEP B-rep volume; adjacent native triangle-normal angles; this is not physical-fit validation",
            group: results,
        }
        report_path.write_text(json.dumps(payload, indent=2) + "\n")
        print(f"Wrote {report_path.relative_to(ROOT) if report_path.is_relative_to(ROOT) else report_path}")
        for kind, data in results.items():
            maximum = data["dimensional_accuracy"]["maximum_symmetric_distance_mm"]
            normals = data["surface_normal_continuity"]["native_mesh_edge_dihedral"]
            print(f"{kind}: strict PASS; dimensions {data['dimensional_accuracy']['status']}; smoothness {data['surface_smoothness']['status']}; normal continuity {data['surface_normal_continuity']['status']}; max distance {maximum:.4f} mm; p95 normal jump {normals['non_sharp_edge_p95_degrees']:.3f} deg")
        return 0 if payload["status"] == "PASS" else 2
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
