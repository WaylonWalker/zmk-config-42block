#!/usr/bin/env python3
"""Check pinned source hashes, manufacturing records and profile snapshots."""
from __future__ import annotations

import hashlib
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
PROFILE_ROOT = ROOT / "profiles"
manifest = json.loads((ROOT / "native-gallery-manifest.json").read_text())
results = json.loads((ROOT / "slice-results.json").read_text())
estimates = json.loads((ROOT / "estimates.json").read_text())
assert manifest["source_sha"] == "e97e3485e274074e3a7dd338a504ae193193461f"
assert manifest["run_id"] == "52038115222"
assert results["source_commit"] == manifest["source_sha"]
assert results["source_run"]["artifact_id"] == "17946968790"

manifest_hashes = {}
for item in manifest["meshes"].values():
    manifest_hashes[item["mesh"]["name"]] = item["mesh"]["sha256"]
for item in manifest["render_inputs"]:
    manifest_hashes[item["name"]] = item["sha256"]
for line in (ROOT / "model-sha256.txt").read_text().splitlines():
    expected, name = line.split(maxsplit=1)
    assert manifest_hashes[name] == expected

parts = results["sliced_parts"]
assert len(parts) == 5
assert {part["source_file"] for part in parts} == {
    "right-full-lower.stl", "left-full-lower.stl", "center-full-lower.stl",
    "power-holder-installed.stl", "power-grip-installed.stl"
}
for part in parts:
    assert manifest_hashes[part["source_file"]] == part["sha256"]
    assert part["support_used"] is False
    assert part["bridge_feature_sections"] > 0
assert results["aggregate"]["blocked_part_count"] == 0
assert results["aggregate"]["filament_g"] == round(sum(p["filament_g"] for p in parts), 2)
assert results["aggregate"]["model_time"] == "9h 30m 16s"
assert results["slicer"]["effective_settings"]["printable_area"] == [
    "0x0", "256x0", "256x256", "0x256"
]
assert results["slicer"]["effective_settings"]["sparse_infill"] == "15%"
assert results["slicer"]["effective_settings"]["filament_density_g_cm3"] == 1.26
assert results["physical_status"].startswith("No physical print")

for name, expected in [
    ("a1-04-nozzle-resolved.json", {"printable_height": "256", "printer_model": "Bambu Lab A1", "nozzle_diameter": ["0.4"]}),
    ("a1-020-standard-resolved.json", {"sparse_infill_density": "15%", "layer_height": "0.2"}),
    ("pla-basic-a1-resolved.json", {"filament_density": ["1.26"]}),
    ("effective-cli-settings.json", {"printable_area": ["0x0", "256x0", "256x256", "0x256"], "filament_density": ["1.26"]}),
]:
    data = json.loads((PROFILE_ROOT / name).read_text())
    for key, value in expected.items():
        assert data[key] == value, (name, key, data.get(key), value)

for line in (ROOT / "profile-sha256.txt").read_text().splitlines():
    expected, relpath = line.split(maxsplit=1)
    actual = hashlib.sha256((ROOT.parents[2] / relpath).read_bytes()).hexdigest()
    assert actual == expected, (relpath, expected, actual)

assert estimates["material_cost"]["subtotal_grams"] == results["aggregate"]["filament_g"]
assert estimates["first_article_assembly_time"]["eventual_full_first_article_total_minutes"] == [135, 265]
print("PASS: pinned source, five slice records, effective profile snapshots, profile hashes, estimates and physical-status disclosure")
