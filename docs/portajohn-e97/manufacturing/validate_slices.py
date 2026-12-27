#!/usr/bin/env python3
"""Validate all five replayed Bambu 3MF exports and their effective settings."""
from __future__ import annotations

import json
import pathlib
import re
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path(sys.argv[1])
manifest = json.loads((ROOT / "native-gallery-manifest.json").read_text())
results = json.loads((ROOT / "slice-results.json").read_text())
assert manifest["source_sha"] == "e97e3485e274074e3a7dd338a504ae193193461f"
assert manifest["run_id"] == "52038115222"
assert results["source_commit"] == manifest["source_sha"]
assert results["source_run"]["artifact_id"] == "17946968790"

manifest_hashes = {}
for role, item in manifest["meshes"].items():
    manifest_hashes[item["mesh"]["name"]] = item["mesh"]["sha256"]
for item in manifest["render_inputs"]:
    manifest_hashes[item["name"]] = item["sha256"]
for line in (ROOT / "model-sha256.txt").read_text().splitlines():
    expected, name = line.split(maxsplit=1)
    assert manifest_hashes[name] == expected, (name, expected, manifest_hashes.get(name))

expected_area = ["0x0", "256x0", "256x256", "0x256"]
expected_parts = {part["source_file"]: part for part in results["sliced_parts"]}
assert len(expected_parts) == 5
assert results["aggregate"]["blocked_part_count"] == 0
assert results["aggregate"]["sliced_part_count"] == 5
assert results["aggregate"]["filament_g"] == round(
    sum(part["filament_g"] for part in results["sliced_parts"]), 2
)

for filename, part in expected_parts.items():
    assert manifest_hashes[filename] == part["sha256"], filename
    name = filename.removesuffix(".stl")
    name = {
        "right-full-lower.stl": "right",
        "left-full-lower.stl": "left",
        "center-full-lower.stl": "center",
        "power-holder-installed.stl": "power-holder",
        "power-grip-installed.stl": "power-grip",
    }[filename]
    effective = json.loads((OUT / f"{name}-effective-settings.json").read_text())
    with zipfile.ZipFile(OUT / f"{name}.3mf") as archive:
        config = json.loads(archive.read("Metadata/project_settings.config"))
        gcode = archive.read("Metadata/plate_1.gcode").decode("utf-8", "replace")
        assert archive.testzip() is None
    for source in (effective, config):
        assert source["printable_area"] == expected_area
        assert source["printable_height"] == "256"
        assert source["printer_model"] == "Bambu Lab A1"
        assert source["printer_variant"] == "0.4"
        assert source["nozzle_diameter"] == ["0.4"]
        assert source["layer_height"] == "0.2"
        assert source["sparse_infill_density"] == "15%"
        assert source["filament_density"] == ["1.26"]
        assert source["enable_support"] == "0"
        assert source["brim_type"] == "auto_brim"
    assert abs(gcode.count("; FEATURE: Bridge") - part["bridge_feature_sections"]) <= 1
    time_line = next(line for line in gcode.splitlines() if line.startswith("; model printing time: "))
    replay_time = time_line.split("; model printing time: ", 1)[1].split(";", 1)[0].strip()
    def seconds(value: str) -> int:
        matches = re.findall(r"(\d+)\s*([hms])", value)
        return sum(int(n) * {"h": 3600, "m": 60, "s": 1}[unit] for n, unit in matches)
    assert abs(seconds(replay_time) - seconds(part["model_time"])) <= 60, (
        filename, replay_time, part["model_time"]
    )
    weight_line = next(line for line in gcode.splitlines() if line.startswith("; total filament weight [g] : "))
    replay_weight = float(weight_line.rsplit(":", 1)[1].strip())
    assert abs(replay_weight - part["filament_g"]) <= 0.01, (filename, replay_weight, part["filament_g"])

assert results["physical_status"].startswith("No physical print")
print("PASS: pinned CI hashes, all five valid 3MFs, complete effective A1 settings, supports off, bridge tags, measurements, and physical-status disclosure")
