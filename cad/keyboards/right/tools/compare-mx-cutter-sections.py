#!/usr/bin/env python3
"""Compare the native Sculta MX cutter against its original STEP at thumb seats."""

import json
import tempfile
from pathlib import Path

import cadquery as cq
import matplotlib.pyplot as plt
import numpy as np
import trimesh
from shapely import hausdorff_distance
from shapely.affinity import affine_transform, rotate, translate
from shapely.geometry import GeometryCollection
from shapely.ops import unary_union


ROOT = Path(__file__).resolve().parents[1]
NATIVE_STL = ROOT / "generated/mx-native-cutter.stl"
CAD_ROOT = ROOT.parents[1]
EXACT_STEP = CAD_ROOT / "reference/step/original-v3/key-tool-hot-swap.step"
NATIVE_SOURCE = CAD_ROOT / "keycaps/reference/mx-cutter/mx-native-fixed.sculta"
REPORT = ROOT / "generated/mx-cutter-sections.json"
PLOT = ROOT / "generated/mx-cutter-sections.png"
Z_LEVELS = (0.5, 1.0, 2.0, 3.2)


def polygons_at(mesh: trimesh.Trimesh, z: float):
    section = mesh.section(plane_origin=(0, 0, z), plane_normal=(0, 0, 1))
    if section is None:
        return GeometryCollection()
    planar, to_3d = section.to_2D()
    geometry = unary_union(planar.polygons_full)
    # `Path3D.to_2D()` centers each slice independently. Restore world XY
    # coordinates before comparing STEP and native sections.
    matrix = [to_3d[0, 0], to_3d[0, 1], to_3d[1, 0], to_3d[1, 1], to_3d[0, 3], to_3d[1, 3]]
    return affine_transform(geometry, matrix)


def transform_for_key(geometry, key):
    return translate(rotate(geometry, key["rotation"], origin=(0, 0)), key["x"], key["y"])


def boundaries(geometry):
    if geometry.geom_type == "Polygon":
        return [geometry]
    return list(getattr(geometry, "geoms", []))


def draw_geometry(ax, geometry, color, label):
    first = True
    for polygon in boundaries(geometry):
        if polygon.geom_type != "Polygon":
            continue
        x, y = polygon.exterior.xy
        ax.plot(x, y, color=color, linewidth=1.25, label=label if first else None)
        first = False
        for interior in polygon.interiors:
            x, y = interior.xy
            ax.plot(x, y, color=color, linewidth=1.0, linestyle="--")


if not NATIVE_STL.exists():
    raise SystemExit("Run ./cad/build.sh part --name mx-native-cutter --format stl --output cad/keyboards/right/generated/mx-native-cutter.stl first")

exact = cq.importers.importStep(str(EXACT_STEP)).solids().val()
if not exact.isValid():
    raise SystemExit("original MX cutter STEP is invalid")
with tempfile.TemporaryDirectory(prefix="porta-mx-section-") as temp_dir:
    exact_mesh_path = Path(temp_dir) / "exact-cutter.stl"
    cq.exporters.export(exact, str(exact_mesh_path), tolerance=0.02, angularTolerance=0.15)
    exact_mesh = trimesh.load(exact_mesh_path, force="mesh", process=True)
native_mesh = trimesh.load(NATIVE_STL, force="mesh", process=True)

keys = [k for k in json.loads((ROOT.parent / "layout/firmware-geometry.json").read_text())["keys"] if k["hand"] == "right" and k.get("thumb")]
keys.sort(key=lambda k: k["position"])
if len(keys) != 3:
    raise SystemExit(f"expected three right thumb keys, found {len(keys)}")

exact_local = {z: polygons_at(exact_mesh, z) for z in Z_LEVELS}
native_local = {z: polygons_at(native_mesh, z) for z in Z_LEVELS}
rows = []
fig, axes = plt.subplots(len(keys), len(Z_LEVELS), figsize=(14, 10), constrained_layout=True)
fig.suptitle("Thumb-seat cutter sections: original STEP (blue) vs native Sculta (orange)")
for row, key in enumerate(keys):
    for col, z in enumerate(Z_LEVELS):
        exact_world = transform_for_key(exact_local[z], key)
        native_world = transform_for_key(native_local[z], key)
        delta = hausdorff_distance(exact_world.boundary, native_world.boundary, densify=0.25)
        symmetric_area = exact_world.symmetric_difference(native_world).area
        rows.append({
            "position": key["position"], "label": key.get("label"), "rotation_deg": key["rotation"],
            "center_mm": [key["x"], key["y"]], "z_mm": z,
            "step_section_area_mm2": round(exact_world.area, 4),
            "native_section_area_mm2": round(native_world.area, 4),
            "symmetric_difference_area_mm2": round(symmetric_area, 4),
            "boundary_hausdorff_mm": round(delta, 4),
        })
        ax = axes[row, col]
        draw_geometry(ax, exact_world, "#2457a6", "Original STEP")
        draw_geometry(ax, native_world, "#d97920", "Native Sculta")
        bounds = np.vstack((np.asarray(exact_world.bounds).reshape(2, 2), np.asarray(native_world.bounds).reshape(2, 2)))
        lo, hi = bounds.min(axis=0) - 0.8, bounds.max(axis=0) + 0.8
        ax.set_xlim(lo[0], hi[0]); ax.set_ylim(lo[1], hi[1]); ax.set_aspect("equal")
        ax.set_title(f"key {key['position']} · z={z:g} mm\nΔA={symmetric_area:.2f} mm² · H={delta:.2f} mm")
        ax.grid(alpha=0.18)
        if row == 0 and col == 0:
            ax.legend(loc="upper right", fontsize=8)

REPORT.parent.mkdir(exist_ok=True)
REPORT.write_text(json.dumps({
    "status": "section and boundary-distance comparison",
    "coordinate_frame": "Each trimesh section is transformed from its centered to_2D frame back to world XY before comparison.",
    "reference_step": "references/mx-sculta/key-tool-hot-swap.step",
    "native_mesh": "generated/mx-native-cutter.stl",
    "step_solid_valid": bool(exact.isValid()),
    "step_volume_mm3": round(float(exact.Volume()), 4),
    "native_mesh_volume_mm3": round(float(native_mesh.volume), 4),
    "samples": rows,
}, indent=2) + "\n")
fig.savefig(PLOT, dpi=200)
print(f"Wrote {REPORT.relative_to(ROOT)} and {PLOT.relative_to(ROOT)}")
print(f"Maximum section boundary distance: {max(r['boundary_hausdorff_mm'] for r in rows):.4f} mm")
