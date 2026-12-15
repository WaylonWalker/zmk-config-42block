#!/usr/bin/env python3
"""Export one standard and one saddle native cap as a compact STL family sample."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from build_cap_layout import CAD, ROOT, profile_source, sculta_binary


def main() -> int:
    output_dir = CAD / "generated"
    scene_dir = output_dir / "scenes"
    stl_dir = output_dir / "stl"
    report_dir = output_dir / "reports"
    source_path = scene_dir / "cap-family.sculta"
    output_path = stl_dir / "caps-only.stl"
    report_path = report_dir / "cap-family-stl-strict.json"
    for path in (scene_dir, stl_dir, report_dir):
        path.mkdir(parents=True, exist_ok=True)

    source = "\n".join([
        'units("mm")',
        profile_source("standard", "standard_cap"),
        profile_source("saddle", "saddle_cap"),
        "standard_cap_sample = _standard_cap_proto | move(-12,0,0) | group(\"NATIVE/cap-family/standard\")",
        "saddle_cap_sample = _saddle_cap_proto | move(12,0,0) | group(\"NATIVE/cap-family/saddle\")",
        "",
    ])
    source_path.write_text(source)
    command = [
        sculta_binary(), "eval", "--strict", "--scene", "--unit", "mm", "--json",
        "--out", str(output_path), str(source_path),
    ]
    result = subprocess.run(command, cwd=ROOT, text=True, capture_output=True, check=False)
    if result.returncode:
        print(result.stderr.strip() or result.stdout.strip() or "strict cap family STL export failed", file=sys.stderr)
        return result.returncode or 1
    try:
        payload = json.loads(result.stdout)
    except json.JSONDecodeError:
        print(f"Sculta did not return JSON: {result.stdout[:400]}", file=sys.stderr)
        return 1
    if not payload.get("ok") or payload.get("boolean_approximate"):
        print(payload.get("error", "strict cap family STL export failed"), file=sys.stderr)
        return 1
    visible_parts = payload.get("parts", {})
    expected = {"standard_cap_sample", "saddle_cap_sample"}
    if set(visible_parts) != expected:
        print(f"expected only the standard and saddle sample parts, found {sorted(visible_parts)}", file=sys.stderr)
        return 1
    report = {
        "status": "PASS",
        "strict": True,
        "path": str(output_path.relative_to(ROOT)),
        "source": str(source_path.relative_to(ROOT)),
        "contents": [
            {"name": "standard_cap_sample", "placement": [-12, 0, 0], "classification": "NATIVE"},
            {"name": "saddle_cap_sample", "placement": [12, 0, 0], "classification": "NATIVE"},
        ],
        "scope": "One copy of each native cap profile, arranged side by side. This is not the 42-position keyboard layout.",
        "geometry": visible_parts,
    }
    report_path.write_text(json.dumps(report, indent=2) + "\n")
    print(f"PASS: strict native cap-family STL: {output_path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
