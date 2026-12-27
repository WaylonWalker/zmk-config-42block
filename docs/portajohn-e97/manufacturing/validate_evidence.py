#!/usr/bin/env python3
"""Check pinned source hashes and internal slice-report consistency."""
from __future__ import annotations
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
manifest = json.loads((ROOT / "native-gallery-manifest.json").read_text())
results = json.loads((ROOT / "slice-results.json").read_text())
assert manifest["source_sha"] == "e97e3485e274074e3a7dd338a504ae193193461f"
assert manifest["run_id"] == "52038115222"
assert results["source_commit"] == manifest["source_sha"]

manifest_hashes = {}
for role, item in manifest["meshes"].items():
    manifest_hashes[item["mesh"]["name"]] = item["mesh"]["sha256"]
for item in manifest["render_inputs"]:
    manifest_hashes[item["name"]] = item["sha256"]
for line in (ROOT / "model-sha256.txt").read_text().splitlines():
    expected, name = line.split(maxsplit=1)
    assert manifest_hashes[name] == expected, (name, expected, manifest_hashes.get(name))

for part in results["sliced_parts"]:
    assert manifest_hashes[part["source_file"]] == part["sha256"]
    assert part["support_used"] is False
    assert part["bridge_feature_sections"] > 0
assert len(results["sliced_parts"]) == 4
assert len(results["blocked_parts"]) == 1
assert results["blocked_parts"][0]["id"] == "joined42-center-lower"
assert results["aggregate_for_sliced_parts_only"]["filament_g"] == round(
    sum(p["filament_g"] for p in results["sliced_parts"]), 2
)
assert results["aggregate_for_sliced_parts_only"]["model_time"] == "32h 18m 45s"
assert "No physical print" in results["physical_status"]

print("PASS: pinned source, model hashes, sliced-part records, supports, bridge tags, aggregate, and physical-status disclosure")
