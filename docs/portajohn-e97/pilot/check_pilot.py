#!/usr/bin/env python3
"""Compute pilot planning lengths and purchase allowances from the pinned layout."""

import csv
from decimal import Decimal
import json
from math import ceil, dist
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
LAYOUT = ROOT / "cad/v22/dec26-thumb-stacked-right/reports/firmware-native-layout-logical-map.json"


def bus_allowances(keys):
    lengths = []
    for hand in ("left", "right"):
        local = [key for key in keys if key["side"] == hand]
        assert len(local) == 21
        for axis, order in (("row", "column"), ("column", "row")):
            for index in sorted({key[axis] for key in local}):
                route = sorted((key for key in local if key[axis] == index), key=lambda key: key[order])
                coords = [(key["current_pose"]["x"], key["current_pose"]["y"]) for key in route]
                chord = sum(dist(a, b) for a, b in zip(coords, coords[1:]))
                # Round to 5 mm after a 20% routing allowance and 12 mm of end trim.
                lengths.append({"side": hand, "net": f"{axis[0].upper()}{index}",
                                "centers_mm": round(chord, 2), "reserve_mm": ceil((1.2 * chord + 12) / 5) * 5})
    return lengths


def main():
    document = json.loads(LAYOUT.read_text())
    keys = document["keys"]
    assert len(keys) == len({(key["row"], key["column"]) for key in keys}) == 42
    assert not document["physical_terminal_assignments_verified"]
    buses = bus_allowances(keys)
    bare = sum(bus["reserve_mm"] for bus in buses)
    assert len(buses) == 20 and 1.25 * bare <= 3000
    segments = {"left_pigtails_10_at_180_mm": 1800, "right_pigtails_13_at_250_mm": 3250,
                "center_row_estimates_240_205_175_245_mm": 865, "center_columns_6_at_125_mm": 750}
    assert 1.25 * sum(segments.values()) <= 10000
    with (HERE / "parts.csv").open(newline="") as stream:
        parts = list(csv.DictReader(stream))
    assert len(parts) == len({part["item"] for part in parts})
    costs = {}
    for stage in ("usb", "battery"):
        selected = [part for part in parts if part["stage"] == stage]
        costs[stage] = [sum(Decimal(part[key]) for part in selected) for key in ("low_usd", "high_usd")]
    costs["full"] = [sum(values) for values in zip(costs["usb"], costs["battery"])]
    for group, (low, high) in costs.items():
        assert 0 < low <= high
        print(f"{group}: ${low:.2f}–${high:.2f}")
    print(json.dumps({"bare_bus_reserve_mm": bare, "bare_buses": buses,
                      "insulated_wire_reserve_mm": sum(segments.values()), "segments": segments}, indent=2))


if __name__ == "__main__":
    main()
