#!/usr/bin/env python3
"""Audit firmware positions, cap placements, terminals, and logical nets."""

import argparse
import json
import math
import sys
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
TOLERANCE = 1e-6


def load_json(path: Path):
    try:
        return json.loads(path.read_text())
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read JSON input {path}: {exc}") from exc


def relative(path: Path) -> str:
    try:
        return path.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return str(path)


def audit(firmware: dict, caps: dict, source_comparisons: dict, zmk_layout: dict) -> dict:
    errors = []
    warnings = []
    errors.extend(f"firmware geometry differs from preserved source copy {path}" for path, matches in source_comparisons.items() if not matches)
    keys = firmware.get("keys", [])
    positions = [key.get("position") for key in keys]
    valid_positions = [position for position in positions if isinstance(position, int)]
    position_counts = Counter(valid_positions)

    if len(keys) != 42:
        errors.append(f"expected 42 firmware positions, found {len(keys)}")
    if sorted(valid_positions) != list(range(42)):
        errors.append("firmware positions must be unique integers from 0 through 41")
    if len(valid_positions) != len(positions):
        errors.append("one or more firmware positions are missing or not integers")

    hand_counts = Counter(key.get("hand") for key in keys)
    hand_key_ids = [(key.get("hand"), key.get("key")) for key in keys]
    if len(set(hand_key_ids)) != len(keys):
        errors.append("firmware hand/key pairs are not unique")
    if hand_counts != Counter({"left": 21, "right": 21}):
        errors.append(f"expected 21 positions per hand, found {dict(hand_counts)}")

    row_names = firmware.get("rows", [])
    column_names = firmware.get("columns", [])
    nets = firmware.get("nets", [])
    if len(row_names) != 4 or len(column_names) != 12:
        errors.append(f"expected 4 rows and 12 columns, found {len(row_names)} and {len(column_names)}")
    if len(nets) != 16:
        errors.append(f"expected 16 logical nets, found {len(nets)}")

    net_map = {net.get("id"): net for net in nets}
    if len(net_map) != len(nets):
        errors.append("logical net IDs are not unique")
    expected_net_ids = {f"R{i}" for i in range(4)} | {f"C{i}" for i in range(12)}
    if set(net_map) != expected_net_ids:
        errors.append("logical net IDs must be R0-R3 and C0-C11")

    row_ref_counts = Counter()
    column_ref_counts = Counter()
    for net_id, net in net_map.items():
        refs = net.get("positions", [])
        if len(refs) != len(set(refs)):
            errors.append(f"net {net_id} contains duplicate position references")
        target = row_ref_counts if net_id.startswith("R") else column_ref_counts
        target.update(refs)

    grid_cells = []
    for key in keys:
        position = key.get("position")
        row = key.get("row")
        column = key.get("col")
        if not isinstance(row, int) or not 0 <= row < len(row_names):
            errors.append(f"position {position} has an invalid logical row {row}")
            continue
        if not isinstance(column, int) or not 0 <= column < len(column_names):
            errors.append(f"position {position} has an invalid logical column {column}")
            continue
        grid_cells.append((row, column))
        if key.get("row_gpio") != row_names[row] or key.get("col_gpio") != column_names[column]:
            errors.append(f"position {position} GPIO labels do not match its row and column indices")
        if position not in net_map.get(f"R{row}", {}).get("positions", []):
            errors.append(f"position {position} is missing from row net R{row}")
        if position not in net_map.get(f"C{column}", {}).get("positions", []):
            errors.append(f"position {position} is missing from column net C{column}")
        if row_ref_counts[position] != 1 or column_ref_counts[position] != 1:
            errors.append(f"position {position} must occur in exactly one row net and one column net")

    if len(set(grid_cells)) != len(grid_cells):
        errors.append("two firmware positions share the same logical row/column cell")
    if sum(map(len, (net.get("positions", []) for net in nets))) != 84:
        errors.append("expected 84 logical net-position references (one row and one column per key)")

    try:
        visual_keys = zmk_layout["layouts"]["default_layout"]["layout"]
        visual_cells = [(entry.get("row"), entry.get("col")) for entry in visual_keys]
    except (KeyError, TypeError, AttributeError):
        visual_keys = []
        visual_cells = []
        errors.append("ZMK Porta John layout has no default_layout cell list")
    firmware_cells = [(key.get("row"), key.get("col")) for key in sorted(keys, key=lambda item: item.get("position", -1))]
    if len(visual_cells) != 42 or visual_cells != firmware_cells:
        errors.append("ZMK visual layout cells/order differ from the consolidated firmware geometry")

    cap_counts = Counter(key.get("cap") for key in keys)
    if cap_counts != Counter({"standard": 36, "saddle": 6}):
        errors.append(f"expected 36 standard and 6 saddle caps, found {dict(cap_counts)}")

    thumb_keys = [key for key in keys if key.get("thumb")]
    saddle_keys = [key for key in keys if key.get("cap") == "saddle"]
    thumb_positions = {key.get("position") for key in thumb_keys}
    saddle_positions = {key.get("position") for key in saddle_keys}
    if len(thumb_keys) != 6 or thumb_positions != saddle_positions:
        errors.append("the six saddle-cap positions must match the six thumb positions")

    terminal_ids = []
    unresolved_roles = 0
    for key in keys:
        position = key.get("position")
        reliefs = key.get("pin_reliefs", [])
        if len(reliefs) != 2:
            errors.append(f"position {position} must have exactly two terminal reliefs")
        ids = {relief.get("id") for relief in reliefs}
        expected_ids = {f"K{position:02d}_A", f"K{position:02d}_B"} if isinstance(position, int) else set()
        if ids != expected_ids:
            errors.append(f"position {position} terminal IDs do not match the Kxx_A/Kxx_B convention")
        for relief in reliefs:
            terminal_ids.append(relief.get("id"))
            if relief.get("role") is None:
                unresolved_roles += 1
    if len(terminal_ids) != 84 or len(set(terminal_ids)) != 84:
        errors.append(f"expected 84 unique terminal relief IDs, found {len(set(terminal_ids))}")
    if unresolved_roles:
        warnings.append(f"{unresolved_roles} terminal A/B roles are unresolved; geometry does not establish row/column polarity")

    placements = caps.get("placements", [])
    cap_map = {(entry.get("hand"), entry.get("key")): entry for entry in placements}
    if len(placements) != 42 or len(cap_map) != len(placements):
        errors.append(f"expected 42 unique cap placements, found {len(placements)}")
    firmware_map = {(key.get("hand"), key.get("key")): key for key in keys}
    if set(cap_map) != set(firmware_map):
        errors.append("cap placement hand/key pairs do not match the firmware geometry")
    transform_mismatches = []
    for identity, key in firmware_map.items():
        placement = cap_map.get(identity)
        if placement is None:
            continue
        expected_values = (key.get("x"), key.get("y"), key.get("rotation"))
        actual_values = (placement.get("x"), placement.get("y"), placement.get("rotation"))
        if any(not isinstance(a, (int, float)) or not isinstance(b, (int, float)) or abs(a - b) > TOLERANCE for a, b in zip(expected_values, actual_values)):
            transform_mismatches.append(identity)
        if placement.get("profile") != key.get("cap"):
            errors.append(f"cap profile mismatch for {identity}")
    if transform_mismatches:
        errors.append(f"cap placement transforms differ from firmware geometry for {len(transform_mismatches)} keys")

    cap_heights = sorted({entry.get("z") for entry in placements if isinstance(entry.get("z"), (int, float))})
    if any(not isinstance(entry.get("z"), (int, float)) or not math.isfinite(entry["z"]) for entry in placements):
        errors.append("one or more cap placements have an invalid z coordinate")

    return {
        "status": "PASS" if not errors else "FAIL",
        "units": firmware.get("units", "mm"),
        "checks": {
            "firmware_positions": {"count": len(keys), "unique": len(position_counts), "range": [min(valid_positions), max(valid_positions)] if valid_positions else None},
            "hands": dict(hand_counts),
            "logical_matrix": {"rows": len(row_names), "columns": len(column_names), "occupied_cells": len(set(grid_cells))},
            "caps": {"profiles": dict(cap_counts), "thumb_positions": len(thumb_positions), "saddle_positions_match_thumbs": thumb_positions == saddle_positions, "placements": len(placements), "transform_mismatches": len(transform_mismatches), "z_values_mm": cap_heights, "z_datum_verified": False},
            "terminals": {"count": len(terminal_ids), "unique_ids": len(set(terminal_ids)), "per_key": 2, "unresolved_roles": unresolved_roles},
            "logical_nets": {"count": len(nets), "row_nets": len(row_names), "column_nets": len(column_names), "position_references": sum(len(net.get("positions", [])) for net in nets)},
            "zmk_visual_layout": {"count": len(visual_cells), "matches_firmware_order": visual_cells == firmware_cells},
            "source_copies_match": source_comparisons,
        },
        "warnings": warnings,
        "errors": errors,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Check 42-key firmware, terminal, cap, and net data for consistency.")
    parser.add_argument("--firmware-geometry", type=Path, default=ROOT / "cad/keyboards/layout/firmware-geometry.json", help="Canonical firmware geometry JSON.")
    parser.add_argument("--cap-placements", type=Path, default=ROOT / "cad/keycaps/layout/cap-placements.json", help="Cap placement JSON.")
    parser.add_argument("--zmk-layout", type=Path, default=ROOT / "config/portajohn.json", help="ZMK layout visualization JSON.")
    parser.add_argument("--report", type=Path, default=ROOT / "cad/generated/layout-integrity-audit.json", help="Output report path.")
    parser.add_argument("--json", action="store_true", help="Print only the JSON report to stdout.")
    args = parser.parse_args()
    try:
        firmware = load_json(args.firmware_geometry)
        caps = load_json(args.cap_placements)
        zmk_layout = load_json(args.zmk_layout)
        source_comparisons = {}
        for rel in ("cad/reference/layout/firmware-geometry-v8.json", "cad/reference/layout/firmware-geometry-v9.json", "cad/reference/layout/firmware-geometry-v11.json"):
            source_comparisons[rel] = load_json(ROOT / rel) == firmware
        result = audit(firmware, caps, source_comparisons, zmk_layout)
    except ValueError as exc:
        parser.error(str(exc))

    result["inputs"] = {"firmware_geometry": relative(args.firmware_geometry), "cap_placements": relative(args.cap_placements), "zmk_layout": relative(args.zmk_layout)}
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(result, indent=2) + "\n")
    summary = result["checks"]
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"{result['status']}: {summary['firmware_positions']['count']} positions, {summary['terminals']['count']} terminals, {summary['logical_nets']['count']} nets, {summary['caps']['placements']} cap placements")
        print(f"Report: {args.report}")
    if result["warnings"]:
        print("Warnings: " + "; ".join(result["warnings"]), file=sys.stderr)
    if result["errors"]:
        for error in result["errors"]:
            print(f"error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
