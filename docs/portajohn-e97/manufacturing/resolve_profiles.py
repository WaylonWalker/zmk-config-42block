#!/usr/bin/env python3
"""Flatten Bambu preset inheritance for the standalone CLI.

The desktop app resolves system preset parents by name. The CLI's --load-settings
does not reliably do that for a sparse user JSON, so merge the complete official
installed ancestry before passing a standalone profile to the CLI.
"""
from __future__ import annotations

import argparse
import json
import pathlib


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("profile_root", type=pathlib.Path)
    parser.add_argument("output_dir", type=pathlib.Path)
    parser.add_argument("profiles", nargs="+", type=pathlib.Path)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    by_name: dict[str, pathlib.Path] = {}
    for path in args.profile_root.rglob("*.json"):
        try:
            value = json.loads(path.read_text())
        except (UnicodeDecodeError, json.JSONDecodeError):
            continue
        if isinstance(value, dict) and isinstance(value.get("name"), str):
            by_name[value["name"]] = path

    def resolve(path: pathlib.Path, stack: tuple[str, ...] = ()) -> dict:
        value = json.loads(path.read_text())
        parent_name = value.get("inherits")
        if not parent_name:
            return value
        if parent_name in stack:
            raise ValueError(f"preset inheritance cycle: {' -> '.join((*stack, parent_name))}")
        parent_path = by_name.get(parent_name)
        if parent_path is None:
            raise ValueError(f"missing installed parent {parent_name!r} for {path}")
        merged = resolve(parent_path, (*stack, parent_name))
        merged.update(value)
        merged.pop("inherits", None)
        return merged

    for profile in args.profiles:
        flattened = resolve(profile)
        out = args.output_dir / profile.name
        out.write_text(json.dumps(flattened, indent=2, sort_keys=True) + "\n")
        print(f"{profile.name}: {len(flattened)} effective keys -> {out}")
        if profile.name == "a1-04-nozzle.json":
            expected = ["0x0", "256x0", "256x256", "0x256"]
            if flattened.get("printable_area") != expected:
                raise SystemExit(f"effective A1 printable_area mismatch: {flattened.get('printable_area')}")
            if flattened.get("printable_height") != "256":
                raise SystemExit(f"effective A1 printable_height mismatch: {flattened.get('printable_height')}")
        if profile.name in {"pla-basic-a1-installed.json", "pla-basic-a1-resolved.json"}:
            if flattened.get("filament_density") != ["1.26"]:
                raise SystemExit("installed PLA Basic parent density was not preserved")
        if profile.name in {"a1-020-standard.json", "a1-020-standard-resolved.json"}:
            if flattened.get("sparse_infill_density") != "15%":
                raise SystemExit("installed 0.20 mm process parent infill was not preserved")


if __name__ == "__main__":
    main()
