#!/usr/bin/env python3
"""Audit strict Sculta logs for the 21 right-side MX seat cuts."""

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out"
SOURCE = ROOT / "native/porta-right-seats.sculta"


def read_metric(text: str, pattern: str, label: str) -> str:
    match = re.search(pattern, text)
    if not match:
        raise SystemExit(f"missing {label} in Sculta log")
    return match.group(1)


operations = re.findall(r"^right_body = right_body \| cut\(_seat_(\d+)\)", SOURCE.read_text(), re.M)
expected = [str(k["position"]) for k in json.loads((ROOT.parent / "layout/firmware-geometry.json").read_text())["keys"] if k["hand"] == "right"]
if len(operations) != 21 or len(set(operations)) != 21 or set(operations) != set(expected):
    raise SystemExit(f"right seat mismatch: found {operations}, expected {expected}")

stage_out = OUT / "thumb-first"
blank_log = (stage_out / "right-blank.log").read_text()
previous = float(read_metric(blank_log, r"vol=([\d.]+)", "blank volume"))
stages = []
for number, position in enumerate(operations, start=1):
    log_path = stage_out / f"right-seat-stage-{number}.log"
    if not log_path.exists():
        raise SystemExit(f"missing {log_path.name}")
    text = log_path.read_text()
    if "ERR:" in text:
        raise SystemExit(f"stage {number} failed for seat {position}")
    parts = int(read_metric(text, r"parts=(\d+)", "part count"))
    watertight = read_metric(text, r"WT=(\w+)", "watertight status")
    nonmanifold = int(read_metric(text, r"NM=(\d+)", "nonmanifold count"))
    boundaries = int(read_metric(text, r"B=(\d+)", "boundary count"))
    volume = float(read_metric(text, r"vol=([\d.]+)", "volume"))
    removed = previous - volume
    if parts != 1 or watertight != "ok" or nonmanifold or boundaries:
        raise SystemExit(f"stage {number} seat {position}: invalid solid metrics")
    if removed < 100:
        raise SystemExit(f"stage {number} seat {position}: removed only {removed:.3f} mm^3")
    stages.append({"stage": number, "position": int(position), "removed_mm3": round(removed, 3), "volume_mm3": round(volume, 3), "parts": parts, "watertight": watertight, "nonmanifold": nonmanifold, "boundaries": boundaries})
    previous = volume

report = {"status": "strict Sculta stage-log audit", "source": SOURCE.relative_to(ROOT).as_posix(), "stage_count": len(stages), "solid_count": stages[-1]["parts"], "final_volume_mm3": stages[-1]["volume_mm3"], "stages": stages}
target = ROOT / "generated/right-seat-audit.json"
target.parent.mkdir(exist_ok=True)
target.write_text(json.dumps(report, indent=2) + "\n")
print(f"PASS: {len(stages)} unique right seats; each removed >100 mm^3; one watertight solid at every stage")
print(f"Final volume: {previous:.3f} mm^3; report: {target.relative_to(ROOT)}")
