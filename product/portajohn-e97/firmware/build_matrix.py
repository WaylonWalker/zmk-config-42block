#!/usr/bin/env python3
"""Validate and build the isolated Porta John product firmware matrix."""

from __future__ import annotations

import argparse
import json
import os
import re
import shlex
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
MATRIX_PATH = Path(__file__).with_name("matrix.json")


def fail(message: str) -> None:
    raise SystemExit(f"matrix error: {message}")


def load_matrix() -> dict:
    matrix = json.loads(MATRIX_PATH.read_text())
    if matrix.get("schema_version") != 1:
        fail("unsupported schema_version")
    if matrix.get("source_revision") != "e97e3485e274074e3a7dd338a504ae193193461f":
        fail("source_revision does not match the requested base")
    targets = matrix.get("targets")
    if not isinstance(targets, list) or not targets:
        fail("targets must be a non-empty list")
    ids = [target["id"] for target in targets]
    shields = [target["shield"] for target in targets]
    if len(ids) != len(set(ids)) or len(shields) != len(set(shields)):
        fail("target ids and shields must be unique")
    return matrix


def count_bindings(path: Path) -> int:
    text = path.read_text()
    match = re.search(r"bindings\s*=\s*<(.*?)>", text, flags=re.S)
    if not match:
        fail(f"no bindings array in {path.relative_to(ROOT)}")
    return len(re.findall(r"&[A-Za-z0-9_]+", match.group(1)))


def validate(matrix: dict) -> None:
    expected = {
        "42-key.keymap": 42,
        "ironhorse-51.keymap": 51,
        "macro15.keymap": 15,
    }
    for name, count in expected.items():
        path = ROOT / "config/product/portajohn-e97" / name
        actual = count_bindings(path)
        if actual != count:
            fail(f"{path.relative_to(ROOT)} has {actual} bindings; expected {count}")

    physical_maps = {
        "config/boards/shields/42block/42block.overlay": 42,
        "config/boards/shields/porta_macro15/porta_macro15.overlay": 15,
        "config/boards/shields/ironhorse/ironhorse_view_transform.dtsi": 51,
    }
    for relative, count in physical_maps.items():
        actual = len(re.findall(r"RC\(\s*\d+\s*,\s*\d+\s*\)", (ROOT / relative).read_text()))
        if actual != count:
            fail(f"{relative} has {actual} physical matrix positions; expected {count}")

    for target in matrix["targets"]:
        shield = target["shield"]
        shield_dir = ROOT / "config/boards/shields" / shield
        for suffix in ("Kconfig.shield", "Kconfig.defconfig", f"{shield}.overlay", f"{shield}.keymap"):
            if not (shield_dir / suffix).is_file():
                fail(f"missing {shield_dir.relative_to(ROOT) / suffix}")
        basis = ROOT / target["physical_basis"]
        if not basis.is_file():
            fail(f"missing physical basis {target['physical_basis']}")
        keymap = ROOT / target["keymap"]
        if not keymap.is_file():
            fail(f"missing keymap {target['keymap']}")
        wrapper = (shield_dir / f"{shield}.keymap").read_text()
        if target["keymap"].split("config/", 1)[-1] not in wrapper and "../../../product/portajohn-e97/" not in wrapper:
            fail(f"{shield} keymap wrapper does not include the isolated product keymap")
    print(f"PASS: {len(matrix['targets'])} unique targets, 108 key bindings across {len(expected)} isolated maps, 108 physical transform positions, all shield wrappers and physical references resolve")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-only", action="store_true", help="validate targets without requiring west")
    parser.add_argument("--target", action="append", help="build only this matrix id (repeatable)")
    parser.add_argument("--output", type=Path, default=ROOT / "build/portajohn-e97-firmware")
    parser.add_argument("--west", default="west", help="west executable")
    parser.add_argument("--workspace", type=Path, default=ROOT, help="initialized west workspace root")
    args = parser.parse_args()

    matrix = load_matrix()
    validate(matrix)
    if args.check_only:
        return 0

    selected = matrix["targets"]
    if args.target:
        unknown = set(args.target) - {target["id"] for target in selected}
        if unknown:
            fail("unknown target id(s): " + ", ".join(sorted(unknown)))
        selected = [target for target in selected if target["id"] in args.target]
    west = shlex.split(args.west)
    try:
        zmk_app = Path(subprocess.check_output(west + ["list", "zmk", "-f", "{abspath}"], cwd=args.workspace, text=True).strip()) / "app"
    except (FileNotFoundError, subprocess.CalledProcessError) as error:
        print(f"BLOCKED: unable to locate initialized pinned ZMK workspace with {args.west!r}: {error}", file=sys.stderr)
        return 2
    if not (zmk_app / "CMakeLists.txt").is_file():
        print(f"BLOCKED: ZMK app not found at {zmk_app}", file=sys.stderr)
        return 2

    args.output.mkdir(parents=True, exist_ok=True)
    results = []
    for target in selected:
        build_dir = (args.output / target["id"]).resolve()
        command = west + [
            "build", "--pristine=always", "--build-dir", str(build_dir),
            "--board", matrix["board"], "--source-dir", str(zmk_app), "--",
            f"-DSHIELD={target['shield']}", f"-DZMK_CONFIG={ROOT / 'config'}",
        ]
        log_path = args.output / f"{target['id']}.log"
        print("BUILD " + target["id"] + ": " + shlex.join(command), flush=True)
        with log_path.open("w") as log:
            proc = subprocess.run(command, cwd=args.workspace, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            log.write(proc.stdout)
        status = "pass" if proc.returncode == 0 else "fail"
        print(f"{status.upper()} {target['id']} rc={proc.returncode} log={log_path}", flush=True)
        results.append({"id": target["id"], "status": status, "returncode": proc.returncode, "log": str(log_path)})
    result_path = args.output / "results.json"
    result_path.write_text(json.dumps({"board": matrix["board"], "results": results}, indent=2) + "\n")
    print(f"RESULTS {sum(item['status'] == 'pass' for item in results)}/{len(results)} passed; {result_path}")
    return 0 if all(item["status"] == "pass" for item in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
