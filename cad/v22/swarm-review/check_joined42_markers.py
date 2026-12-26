"""Measure exact joined42 V9a midsections on the delivered post-routing STEP."""

import argparse
import hashlib
import json
from pathlib import Path
import sys

import cadquery as cq

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "dec25-swarm/case-full-42"
sys.path.insert(0, str(SOURCE))
from lower_integration_v9 import intersect, layout, load, marker


def inspect_side(parts, side):
    path = parts / f"{side}.step"
    case = load(path)
    wanted = [marker(key, side) for key in layout()]
    if len(wanted) != 21:
        raise ValueError("Expected 21 authored marker positions per side")
    actual = intersect(case, cq.Compound.makeCompound(wanted)).Solids()
    rows = []
    for number, expected in enumerate(wanted, 1):
        matches = [solid for solid in actual if (solid.Center() - expected.Center()).Length < 0.1]
        captured = sum(solid.Volume() for solid in matches)
        rows.append({"key": number, "solids": len(matches), "retained_mm3": captured,
                     "expected_mm3": expected.Volume(), "fraction": captured / expected.Volume()})
    return {
        "input_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "solid_count": len(actual), "rows": rows,
        "passed": len(actual) == 21 and all(
            row["solids"] == 1 and abs(row["fraction"] - 1) < 1e-6 for row in rows
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cad", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    sides = {side: inspect_side(args.cad, side) for side in ("left", "right")}
    args.output.write_text(json.dumps({
        "scope": "Post-routing delivered STEP, authored Ø0.05 × 0.25 mm marker midsections",
        "sides": sides,
    }, indent=2) + "\n")
    if not all(side["passed"] for side in sides.values()):
        raise SystemExit("Delivered marker gate failed")


if __name__ == "__main__":
    main()
