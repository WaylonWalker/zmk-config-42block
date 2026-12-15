#!/usr/bin/env python3
"""Independently audit the currently exported single-solid review STLs."""
import argparse
import json
from pathlib import Path

import numpy as np
import trimesh

PARTS = ("left-keywell", "center-returns", "right-seats", "standard-cap",
         "saddle-cap", "left-plate", "right-plate", "battery-door")


def audit(mesh):
    if not len(mesh.faces) or not np.isfinite(mesh.vertices).all():
        return {"status": "FAIL", "errors": ["empty or non-finite mesh"]}
    # Weld STL's repeated vertices without silently deleting defective faces.
    mesh = mesh.copy()
    mesh.merge_vertices()
    counts = np.bincount(mesh.edges_unique_inverse)
    degenerate = int(np.count_nonzero(mesh.area_faces <= 1e-12))
    duplicate = len(mesh.faces) - len(np.unique(np.sort(mesh.faces, axis=1), axis=0))
    components = mesh.split(only_watertight=False)
    boundary = int(np.count_nonzero(counts == 1))
    nonmanifold = int(np.count_nonzero(counts > 2))
    errors = []
    if len(components) != 1:
        errors.append("expected exactly one connected solid")
    if not mesh.is_watertight or boundary or nonmanifold:
        errors.append("open or non-manifold mesh")
    if not mesh.is_winding_consistent or mesh.volume <= 0:
        errors.append("inconsistent winding or non-positive volume")
    if degenerate or duplicate:
        errors.append("degenerate or duplicate triangles")
    normals = np.abs(mesh.face_normals[:, 2])
    axis_area = mesh.area_faces[(normals < 1e-6) | (normals > 1 - 1e-6)].sum()
    return {
        "status": "FAIL" if errors else "PASS",
        "errors": errors,
        "components": len(components),
        "component_volumes_mm3": sorted((float(p.volume) for p in components), reverse=True),
        "watertight": bool(mesh.is_watertight),
        "winding_consistent": bool(mesh.is_winding_consistent),
        "boundary_edges": boundary,
        "nonmanifold_edges": nonmanifold,
        "degenerate_faces": degenerate,
        "duplicate_faces": int(duplicate),
        "volume_mm3": float(mesh.volume),
        # Diagnostic only: flat mechanical parts may legitimately score 100%.
        "horizontal_or_vertical_area_fraction": float(axis_area / mesh.area) if mesh.area else None,
    }


def audit_file(path):
    try:
        return audit(trimesh.load(path, force="mesh", process=False))
    except Exception as exc:
        return {"status": "FAIL", "errors": [f"{type(exc).__name__}: {exc}"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    filenames = {"standard-cap": "mx-cap-non-print.stl", "saddle-cap": "mx-cap-saddle-non-print.stl"}
    results = {name: audit_file(args.directory / filenames.get(name, f"{name}.stl")) for name in PARTS}
    failures = [name for name, result in results.items() if result["status"] != "PASS"]
    report = {"status": "FAIL" if failures else "PASS",
              "scope": "exported single-solid review components; not fit or wall certification",
              "failures": failures, "parts": results}
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    for name, result in results.items():
        print(f"{name}: {result['status']} {', '.join(result['errors'])}")
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
