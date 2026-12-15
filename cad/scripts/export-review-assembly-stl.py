#!/usr/bin/env python3
"""Try the partial capped-scene STL export and record Sculta's face-budget result."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CAD = ROOT / "cad"
GENERATED = CAD / "generated"
REPORT = GENERATED / "reports/partial-assembly-stl-status.json"
EXPORTS = [
    ("assembled", GENERATED / "scenes/partial-assembly.sculta", GENERATED / "stl/partial-assembly-with-caps.stl"),
    ("exploded", GENERATED / "scenes/partial-exploded.sculta", GENERATED / "stl/partial-exploded-with-caps.stl"),
]


def main() -> int:
    binary = os.environ.get("SCULTA_BIN") or shutil.which("sculta")
    if not binary:
        print("Sculta is not installed or SCULTA_BIN is invalid", file=sys.stderr)
        return 2
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    results = {}
    for view, source, output in EXPORTS:
        if not source.is_file():
            print(f"partial {view} source is missing: {source.relative_to(ROOT)}", file=sys.stderr)
            return 2
        output.parent.mkdir(parents=True, exist_ok=True)
        result = subprocess.run([
            binary, "eval", "--strict", "--scene", "--unit", "mm", "--json",
            "--out", str(output), str(source),
        ], cwd=ROOT, text=True, capture_output=True, check=False)
        try:
            payload = json.loads(result.stdout)
        except json.JSONDecodeError:
            message = result.stderr.strip() or result.stdout.strip() or "Sculta returned no export report"
            print(message, file=sys.stderr)
            return result.returncode or 1

        if result.returncode == 0 and payload.get("ok") and not payload.get("boolean_approximate"):
            results[view] = {
                "status": "PASS",
                "path": str(output.relative_to(ROOT)),
                "source": str(source.relative_to(ROOT)),
                "strict": True,
                "geometry": payload.get("parts", {}),
            }
            print(f"PASS: partial {view} STL: {output.relative_to(ROOT)}")
            continue

        message = str(payload.get("error") or result.stderr.strip() or result.stdout.strip())
        if "STL exceeds max face budget" not in message:
            print(message, file=sys.stderr)
            return result.returncode or 1
        output.unlink(missing_ok=True)
        results[view] = {
            "status": "NOT_EXPORTED_FACE_BUDGET",
            "path": str(output.relative_to(ROOT)),
            "source": str(source.relative_to(ROOT)),
            "strict": True,
            "error": message,
        }
        print(f"Partial {view} STL exceeds the Sculta face budget. See {REPORT.relative_to(ROOT)}")
    all_pass = all(entry["status"] == "PASS" for entry in results.values())
    report = {
        "status": "PASS" if all_pass else "PARTIAL_EXPORT_LIMIT",
        "strict": True,
        "native_full_keyboard": False,
        "scope": "Review scenes contain partial native geometry. They do not represent a complete or fit-validated keyboard assembly.",
        "exports": results,
        "fallback_assets": [
            "cad/generated/stl/caps-only.stl",
            "cad/generated/stl/mx-cap-non-print.stl",
            "cad/generated/stl/mx-cap-saddle-non-print.stl",
            "cad/generated/stl/left-plate.stl",
            "cad/generated/stl/right-plate.stl",
        ],
    }
    REPORT.write_text(json.dumps(report, indent=2) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
