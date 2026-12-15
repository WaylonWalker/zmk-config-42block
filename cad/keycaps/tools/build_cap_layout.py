#!/usr/bin/env python3
"""Build a strict visual layout of the 36 standard and 6 saddle cap candidates."""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
CAD = ROOT / "cad"
CAPS = {
    "standard": (CAD / "keycaps/native/mx-cap-standard.sculta", "standard_cap", "_standard_cap_proto"),
    "saddle": (CAD / "keycaps/native/mx-cap-saddle.sculta", "saddle_cap", "_saddle_cap_proto"),
}


def number(value: float) -> str:
    return f"{value:.6f}".rstrip("0").rstrip(".") or "0"


def sculta_binary() -> str:
    binary = os.environ.get("SCULTA_BIN") or shutil.which("sculta")
    if not binary:
        raise RuntimeError("Sculta is not installed or SCULTA_BIN is invalid")
    result = subprocess.run([binary, "--version"], text=True, capture_output=True, check=False)
    expected = (CAD / "SCULTA_VERSION").read_text().strip()
    if result.returncode or not result.stdout.strip().startswith(f"sculta {expected}"):
        raise RuntimeError(f"expected Sculta {expected}, found {result.stdout.strip()!r}")
    return binary


def placements() -> dict[str, list[dict]]:
    data = json.loads((CAD / "keycaps/layout/cap-placements.json").read_text())
    records = data.get("placements", [])
    if len(records) != 42:
        raise RuntimeError(f"expected 42 cap positions, found {len(records)}")
    ids = [(row.get("hand"), row.get("key")) for row in records]
    if len(set(ids)) != 42:
        raise RuntimeError("cap placement contains duplicate hand/key positions")
    by_profile = {kind: [row for row in records if row.get("profile") == kind] for kind in CAPS}
    if len(by_profile["standard"]) != 36 or len(by_profile["saddle"]) != 6:
        raise RuntimeError("cap placement must contain exactly 36 standard and 6 saddle entries")
    for kind, rows in by_profile.items():
        if any(not all(k in row for k in ("x", "y", "z", "rotation")) for row in rows):
            raise RuntimeError(f"{kind} placement is missing a transform value")
    return by_profile


def profile_source(kind: str, final_part: str) -> str:
    path, expected_part, prototype = CAPS[kind]
    if not path.is_file():
        raise RuntimeError(f"native {kind} cap source is missing: {path.relative_to(ROOT)}")
    if expected_part != final_part:
        raise RuntimeError(f"unexpected final part name for {kind}")
    source = path.read_text()
    source = re.sub(r"\b_cap_layer_", f"_{kind}_cap_layer_", source)
    source = re.sub(r"\b_cap_body_", f"_{kind}_cap_body_", source)
    source, count = re.subn(rf"(?m)^{re.escape(expected_part)}\s*=", f"{prototype} =", source)
    if count != 1:
        raise RuntimeError(f"expected exactly one final {kind} cap definition in {path.relative_to(ROOT)}, found {count}")
    return source


def inst_line(kind: str, rows: list[dict]) -> str:
    _, _, proto = CAPS[kind]
    at = ",".join(f"({number(r['x'])},{number(r['y'])},{number(r['z'])})" for r in rows)
    rotations = ",".join(f"(0,0,{number(r['rotation'])})" for r in rows)
    return f'inst({proto}, at=[{at}], rot=[{rotations}], group="caps/{kind}", name="{kind}")'


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--format", choices=("glb", "stl", "step"), default="glb")
    parser.add_argument("--preview-size", type=int, choices=(2048, 4096))
    parser.add_argument("--view", choices=("iso", "top", "back"), default="iso")
    parser.add_argument("--output", type=Path, help="default: cad/generated/glb/caps-only.<format>")
    args = parser.parse_args()
    try:
        by_profile = placements()
        source_parts = [profile_source(kind, final_name) for kind, (_, final_name, _) in CAPS.items()]
        source_path = CAD / "generated/scenes/caps-only.sculta"
        output_path = args.output or CAD / f"generated/glb/caps-only.{args.format}"
        if not output_path.is_absolute():
            output_path = ROOT / output_path
        source_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        source = "\n".join(source_parts + [inst_line(kind, by_profile[kind]) for kind in CAPS]) + "\n"
        source_path.write_text(source)

        binary = sculta_binary()
        command = [binary, "eval", "--strict", "--scene", "--unit", "mm", "--json", "--out", str(output_path)]
        preview_path = None
        if args.preview_size:
            preview_path = CAD / f"generated/highres/caps-only-{args.view}-{args.preview_size}.png"
            preview_path.parent.mkdir(parents=True, exist_ok=True)
            command.extend(["--render", str(preview_path), "--size", str(args.preview_size), "--view", args.view])
        command.append(str(source_path))
        result = subprocess.run(command, cwd=ROOT, text=True, capture_output=True, check=False)
        if result.returncode:
            raise RuntimeError(result.stderr.strip() or result.stdout.strip() or "strict cap layout build failed")
        try:
            payload = json.loads(result.stdout)
        except json.JSONDecodeError as exc:
            raise RuntimeError(f"Sculta did not return JSON: {result.stdout[:400]}") from exc
        if not payload.get("ok") or payload.get("boolean_approximate"):
            raise RuntimeError(payload.get("error", "strict cap layout rejected an approximate Boolean"))
        text = payload.get("text", "")
        match = re.search(r"instances:\s*(\d+)", text)
        instance_count = int(match.group(1)) if match else 0
        if instance_count != 42:
            raise RuntimeError(f"expected 42 Sculta cap instances, found {instance_count}")
        visible_parts = payload.get("parts", {})
        if visible_parts:
            raise RuntimeError(f"cap prototypes leaked into the scene as visible parts: {sorted(visible_parts)}")
        report = {
            "status": "PASS",
            "strict": True,
            "instances": {"standard": 36, "saddle": 6, "total": instance_count},
            "placement_source": "cad/keycaps/layout/cap-placements.json",
            "z_datum_mm": sorted({row["z"] for rows in by_profile.values() for row in rows}),
            "z_datum_status": "PROVISIONAL; physical switch seating and travel are not tested",
            "physical_fit": "NOT_TESTED",
            "source": str(source_path.relative_to(ROOT)),
            "output": str(output_path.relative_to(ROOT) if output_path.is_relative_to(ROOT) else output_path),
            "preview": str(preview_path.relative_to(ROOT)) if preview_path else None,
        }
        report_path = CAD / "generated/reports/cap-layout-build.json"
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(json.dumps(report, indent=2) + "\n")
        print(f"PASS: strict cap layout with {instance_count} instances (36 standard, 6 saddle)")
        print(f"Built: {report['output']}")
        if preview_path:
            print(f"Preview: {preview_path.relative_to(ROOT)}")
        return 0
    except (OSError, RuntimeError, ValueError, KeyError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
