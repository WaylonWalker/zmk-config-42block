#!/usr/bin/env python3
"""Check an STL for watertightness and connectivity.

Usage: audit-right-mesh.py [mesh.stl] [report.json]
"""

import json
import sys
from pathlib import Path

import trimesh


ROOT = Path(__file__).resolve().parents[1]
mesh_path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "out/right-seats.stl"
target = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "generated/right-seat-mesh-audit.json"
mesh = trimesh.load(mesh_path, force="mesh", process=True)
components = mesh.split(only_watertight=False)
components.sort(key=lambda part: abs(part.volume), reverse=True)
keys = [k for k in json.loads((ROOT.parent / "layout/firmware-geometry.json").read_text())["keys"] if k["hand"] == "right"]

details = []
for index, part in enumerate(components):
    center = part.bounds.mean(axis=0)
    nearest = min(keys, key=lambda k: ((center[0] - k["x"]) ** 2 + (center[1] - k["y"]) ** 2) ** 0.5)
    details.append({
        "component": index,
        "faces": len(part.faces),
        "volume_mm3": round(float(part.volume), 3),
        "watertight": bool(part.is_watertight),
        "bounds_mm": part.bounds.round(3).tolist(),
        "nearest_key_position": nearest["position"],
        "distance_to_key_center_mm": round(float(((center[0] - nearest["x"]) ** 2 + (center[1] - nearest["y"]) ** 2) ** 0.5), 3),
    })

report = {
    "status": "PASS" if len(components) == 1 and mesh.is_watertight else "BLOCKED: disconnected or open STL geometry",
    "mesh": mesh_path.name,
    "watertight": bool(mesh.is_watertight),
    "component_count": len(components),
    "total_volume_mm3": round(float(mesh.volume), 3),
    "components": details,
}
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(json.dumps(report, indent=2) + "\n")
print(f"{report['status']}: {len(components)} mesh components; watertight={mesh.is_watertight}; report: {target}")
if len(components) != 1 or not mesh.is_watertight:
    raise SystemExit(1)
