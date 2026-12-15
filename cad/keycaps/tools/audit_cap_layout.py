#!/usr/bin/env python3
"""Audit firmware geometry, cap assignments, and emitted Sculta instances."""

from __future__ import annotations

import argparse
import json
import math
import sys
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
CAD = ROOT / "cad"
DEFAULT_FIRMWARE = CAD / "keyboards/layout/firmware-geometry.json"
DEFAULT_PLACEMENTS = CAD / "keycaps/layout/cap-placements.json"
DEFAULT_BUILD_REPORT = CAD / "generated/reports/cap-layout-build.json"
DEFAULT_JSON = CAD / "generated/reports/cap-layout-audit.json"
DEFAULT_MARKDOWN = CAD / "generated/reports/cap-layout-audit.md"
POSITION_TOLERANCE_MM = 0.01
TRANSFORM_TOLERANCE_MM = 1e-6
ROTATION_TOLERANCE_DEG = 1e-6


def identity(record: dict) -> tuple[str, int] | None:
    hand, key = record.get("hand"), record.get("key")
    if hand not in {"left", "right"} or not isinstance(key, int):
        return None
    return hand, key


def key_name(record: dict) -> str:
    return f"{record.get('hand', '?')}:{record.get('key', '?')} ({record.get('label', 'unlabeled')})"


def read_json(path: Path) -> dict:
    try:
        value = json.loads(path.read_text())
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read JSON from {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError(f"expected a JSON object in {path}")
    return value


def compare(firmware: dict, placement_doc: dict, build: dict) -> dict:
    firmware_keys = firmware.get("keys", [])
    placements = placement_doc.get("placements", [])
    if not isinstance(firmware_keys, list) or not isinstance(placements, list):
        raise ValueError("firmware keys and cap placements must be arrays")

    firmware_by_id: dict[tuple[str, int], dict] = {}
    duplicate_firmware_ids: list[str] = []
    for key in firmware_keys:
        key_id = identity(key)
        if key_id is None:
            duplicate_firmware_ids.append(f"invalid identity: {key!r}")
        elif key_id in firmware_by_id:
            duplicate_firmware_ids.append(f"{key_id[0]}:{key_id[1]}")
        else:
            firmware_by_id[key_id] = key

    placements_by_id: dict[tuple[str, int], dict] = {}
    duplicate_placement_ids: list[str] = []
    invalid_placement_ids: list[str] = []
    for row in placements:
        key_id = identity(row)
        if key_id is None:
            invalid_placement_ids.append(str(row))
        elif key_id in placements_by_id:
            duplicate_placement_ids.append(f"{key_id[0]}:{key_id[1]}")
        else:
            placements_by_id[key_id] = row

    firmware_ids = set(firmware_by_id)
    placement_ids = set(placements_by_id)
    missing = sorted(firmware_ids - placement_ids)
    orphaned = sorted(placement_ids - firmware_ids)

    profile_mismatches = []
    transform_mismatches = []
    saddle_assignments = []
    thumb_assignments = []
    thumb_assignment_errors = []
    expected_profile_counts = defaultdict(int)
    actual_profile_counts = defaultdict(int)
    for key in firmware_by_id.values():
        profile = key.get("cap")
        if profile in {"standard", "saddle"}:
            expected_profile_counts[profile] += 1
        if profile == "saddle":
            saddle_assignments.append({"hand": key["hand"], "key": key["key"], "label": key.get("label")})
        if isinstance(key.get("thumb"), (int, float)) and key["thumb"] > 0:
            key_id = identity(key)
            thumb_assignments.append({
                "hand": key["hand"],
                "key": key["key"],
                "thumb_index": key["thumb"],
                "label": key.get("label"),
                "firmware_profile": profile,
            })
            placement = placements_by_id.get(key_id)
            if profile != "saddle" or not placement or placement.get("profile") != "saddle":
                thumb_assignment_errors.append({
                    "key": f"{key_id[0]}:{key_id[1]}",
                    "firmware_profile": profile,
                    "placement_profile": placement.get("profile") if placement else None,
                })

    for key_id, row in placements_by_id.items():
        actual_profile_counts[row.get("profile", "<missing>")] += 1
        key = firmware_by_id.get(key_id)
        if not key:
            continue
        if row.get("profile") != key.get("cap"):
            profile_mismatches.append({
                "key": f"{key_id[0]}:{key_id[1]}",
                "firmware": key.get("cap"),
                "placement": row.get("profile"),
            })
        differences = {}
        for field in ("x", "y", "rotation"):
            expected = key.get(field)
            actual = row.get(field)
            tolerance = ROTATION_TOLERANCE_DEG if field == "rotation" else TRANSFORM_TOLERANCE_MM
            if not isinstance(actual, (int, float)) or not isinstance(expected, (int, float)) or not math.isfinite(actual) or abs(actual - expected) > tolerance:
                differences[field] = {"firmware": expected, "placement": actual}
        if "z" in key:
            expected = key["z"]
            actual = row.get("z")
            if not isinstance(actual, (int, float)) or not isinstance(expected, (int, float)) or not math.isfinite(actual) or abs(actual - expected) > TRANSFORM_TOLERANCE_MM:
                differences["z"] = {"firmware": expected, "placement": actual}
        if differences:
            transform_mismatches.append({"key": f"{key_id[0]}:{key_id[1]}", "differences": differences})

    coordinate_groups: dict[tuple[int, int, int], list[str]] = defaultdict(list)
    invalid_transforms = []
    for row in placements:
        if not all(isinstance(row.get(field), (int, float)) and math.isfinite(row[field]) for field in ("x", "y", "z")):
            invalid_transforms.append(str(identity(row)))
            continue
        # Quantize for stable duplicate detection at the stated tolerance.
        bucket = tuple(round(float(row[field]) / POSITION_TOLERANCE_MM) for field in ("x", "y", "z"))
        coordinate_groups[bucket].append(f"{row['hand']}:{row['key']}")
    duplicate_positions = [sorted(ids) for ids in coordinate_groups.values() if len(ids) > 1]

    instances = build.get("instances", {})
    if isinstance(instances, dict):
        emitted_total = instances.get("total")
        emitted_standard = instances.get("standard")
        emitted_saddle = instances.get("saddle")
    else:
        emitted_total = emitted_standard = emitted_saddle = None
    expected_saddles = sorted(f"{hand}:{key}" for (hand, key), row in firmware_by_id.items() if row.get("cap") == "saddle")
    actual_saddles = sorted(f"{hand}:{key}" for (hand, key), row in placements_by_id.items() if row.get("profile") == "saddle")

    errors = []
    if duplicate_firmware_ids:
        errors.append("firmware geometry contains invalid or duplicate key IDs")
    if duplicate_placement_ids or invalid_placement_ids:
        errors.append("cap placements contain invalid or duplicate key IDs")
    if missing:
        errors.append("one or more firmware positions have no cap placement")
    if orphaned:
        errors.append("one or more cap placements do not map to firmware geometry")
    if duplicate_positions:
        errors.append("multiple cap placements occupy the same position")
    if invalid_transforms:
        errors.append("one or more cap placements have invalid coordinates")
    if profile_mismatches or transform_mismatches:
        errors.append("cap profile or transform differs from firmware geometry")
    if len(firmware_keys) != 42 or len(firmware_by_id) != 42:
        errors.append("firmware geometry must contain 42 unique keys")
    if len(placements) != 42 or len(placements_by_id) != 42:
        errors.append("cap layout must contain 42 unique placements")
    if dict(expected_profile_counts) != {"standard": 36, "saddle": 6}:
        errors.append("firmware profile assignment is not 36 standard and 6 saddle")
    if dict(actual_profile_counts) != {"standard": 36, "saddle": 6}:
        errors.append("placement profile assignment is not 36 standard and 6 saddle")
    if expected_saddles != actual_saddles:
        errors.append("the saddle key IDs do not match firmware geometry")
    if len(thumb_assignments) != 6 or thumb_assignment_errors:
        errors.append("all six firmware thumb keys must use saddle cap placements")
    if emitted_total != 42 or emitted_standard != 36 or emitted_saddle != 6:
        errors.append("strict Sculta output does not report 42 instances split 36 standard and 6 saddle")

    return {
        "status": "PASS" if not errors else "FAIL",
        "tolerance": {"coordinate_duplicate_mm": POSITION_TOLERANCE_MM, "transform_mm": TRANSFORM_TOLERANCE_MM, "rotation_deg": ROTATION_TOLERANCE_DEG},
        "counts": {
            "firmware_layout_keys": len(firmware_keys),
            "unique_firmware_geometry_positions": len(firmware_by_id),
            "cap_placements": len(placements),
            "emitted_cap_instances": emitted_total,
            "standard_firmware": expected_profile_counts.get("standard", 0),
            "saddle_firmware": expected_profile_counts.get("saddle", 0),
            "standard_placements": actual_profile_counts.get("standard", 0),
            "saddle_placements": actual_profile_counts.get("saddle", 0),
            "standard_emitted": emitted_standard,
            "saddle_emitted": emitted_saddle,
        },
        "saddle_key_ids": saddle_assignments,
        "thumb_key_ids": thumb_assignments,
        "thumb_assignment_errors": thumb_assignment_errors,
        "z_datum_mm": sorted({float(row["z"]) for row in placements if isinstance(row.get("z"), (int, float)) and math.isfinite(row["z"])}),
        "z_datum_status": "PROVISIONAL; firmware geometry does not define installed switch seating height",
        "unassigned_firmware_positions": [f"{hand}:{key}" for hand, key in missing],
        "orphan_cap_placements": [f"{hand}:{key}" for hand, key in orphaned],
        "duplicate_firmware_ids": duplicate_firmware_ids,
        "duplicate_cap_ids": duplicate_placement_ids,
        "invalid_cap_ids": invalid_placement_ids,
        "duplicate_cap_positions": duplicate_positions,
        "invalid_transforms": invalid_transforms,
        "profile_mismatches": profile_mismatches,
        "transform_mismatches": transform_mismatches,
        "errors": errors,
    }


def markdown(report: dict) -> str:
    counts = report["counts"]
    lines = [
        "# Cap layout audit",
        "",
        f"Status: **{report['status']}**",
        "",
        "## Counts",
        "",
        "| Measure | Count |",
        "|---|---:|",
        f"| Firmware layout keys | {counts['firmware_layout_keys']} |",
        f"| Unique geometry positions | {counts['unique_firmware_geometry_positions']} |",
        f"| Cap placements | {counts['cap_placements']} |",
        f"| Sculta emitted instances | {counts['emitted_cap_instances']} |",
        f"| Standard caps | {counts['standard_placements']} |",
        f"| Saddle caps | {counts['saddle_placements']} |",
        "",
        "## Saddle assignment",
        "",
    ]
    for row in report["saddle_key_ids"]:
        lines.append(f"- `{row['hand']}:{row['key']}` — {row.get('label') or 'unlabeled'}")
    lines.extend(["", "## Thumb assignment", ""])
    lines.append(f"Thumb keys: {len(report['thumb_key_ids'])}; all assigned saddle: {'yes' if not report['thumb_assignment_errors'] else 'no'}")
    for row in report["thumb_key_ids"]:
        lines.append(f"- `{row['hand']}:{row['key']}` — {row.get('label') or 'unlabeled'} (thumb {row['thumb_index']}; {row['firmware_profile']})")
    if report["thumb_assignment_errors"]:
        lines.append(f"- Assignment errors: `{json.dumps(report['thumb_assignment_errors'], sort_keys=True)}`")
    lines.extend(["", "## Placement integrity", ""])
    integrity_fields = [
        ("Unassigned firmware positions", "unassigned_firmware_positions"),
        ("Orphan cap placements", "orphan_cap_placements"),
        ("Duplicate cap positions", "duplicate_cap_positions"),
        ("Profile mismatches", "profile_mismatches"),
        ("Transform mismatches", "transform_mismatches"),
    ]
    for label, field in integrity_fields:
        value = report[field]
        lines.append(f"- {label}: " + (json.dumps(value, sort_keys=True) if value else "none"))
    lines.extend(["", "This audit checks cap placement against firmware geometry. It does not certify physical cap-to-switch fit or the provisional Z datum.", ""])
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--firmware-geometry", type=Path, default=DEFAULT_FIRMWARE)
    parser.add_argument("--cap-placements", type=Path, default=DEFAULT_PLACEMENTS)
    parser.add_argument("--build-report", type=Path, default=DEFAULT_BUILD_REPORT)
    parser.add_argument("--json-out", type=Path, default=DEFAULT_JSON)
    parser.add_argument("--markdown-out", type=Path, default=DEFAULT_MARKDOWN)
    args = parser.parse_args()
    try:
        report = compare(read_json(args.firmware_geometry), read_json(args.cap_placements), read_json(args.build_report))
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    report["inputs"] = {
        "firmware_geometry": str(args.firmware_geometry.relative_to(ROOT)) if args.firmware_geometry.is_relative_to(ROOT) else str(args.firmware_geometry),
        "cap_placements": str(args.cap_placements.relative_to(ROOT)) if args.cap_placements.is_relative_to(ROOT) else str(args.cap_placements),
        "strict_build_report": str(args.build_report.relative_to(ROOT)) if args.build_report.is_relative_to(ROOT) else str(args.build_report),
    }
    for path in (args.json_out, args.markdown_out):
        if not path.is_absolute():
            path = ROOT / path
        path.parent.mkdir(parents=True, exist_ok=True)
        content = json.dumps(report, indent=2) + "\n" if path.suffix == ".json" else markdown(report)
        path.write_text(content)
    print(f"{report['status']}: {report['counts']['firmware_layout_keys']} firmware keys, {report['counts']['emitted_cap_instances']} emitted caps; {report['counts']['standard_placements']} standard + {report['counts']['saddle_placements']} saddle")
    print(f"Report: {args.json_out}")
    if report["errors"]:
        for error in report["errors"]:
            print(f"error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
