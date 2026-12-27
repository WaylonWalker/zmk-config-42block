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


def binding_counts(text: str, source: Path | None = None) -> list[int]:
    matches = re.findall(r"bindings\s*=\s*<(.*?)>", text, flags=re.S)
    if not matches:
        location = source.relative_to(ROOT) if source else "generated DTS"
        fail(f"no bindings arrays in {location}")
    return [len(re.findall(r"&[A-Za-z0-9_]+", binding_list)) for binding_list in matches]


def count_bindings(path: Path) -> int:
    counts = binding_counts(path.read_text(), path)
    if len(counts) != 1:
        fail(f"expected one binding array in {path.relative_to(ROOT)}")
    return counts[0]


def validate(matrix: dict) -> None:
    expected_layers = {
        "42-key.keymap": [42, 42],
        "ironhorse-51.keymap": [51, 51],
        "macro15.keymap": [15],
    }
    for name, expected in expected_layers.items():
        path = ROOT / "config/product/portajohn-e97" / name
        actual = binding_counts(path.read_text(), path)
        if actual != expected:
            fail(f"{path.relative_to(ROOT)} has layer binding counts {actual}; expected {expected}")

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
        if not (ROOT / target["physical_basis"]).is_file():
            fail(f"missing physical basis {target['physical_basis']}")
        if not (ROOT / target["keymap"]).is_file():
            fail(f"missing keymap {target['keymap']}")
        wrapper = (shield_dir / f"{shield}.keymap").read_text()
        if "../../../product/portajohn-e97/" not in wrapper:
            fail(f"{shield} keymap wrapper does not include an isolated product keymap")
    total = sum(sum(counts) for counts in expected_layers.values())
    print(f"PASS: {len(matrix['targets'])} unique targets, {total} source bindings across every layer, 108 physical transform positions, all shield wrappers and physical references resolve")


def verify_builds(matrix: dict, output: Path) -> None:
    expected_positions = {
        "42block-42-key": 42,
        "portajohn-42-key": 42,
        "ironhorse-central-42-key": 51,
        "ironhorse-view-9-key": 51,
        "macro15-15-key": 15,
    }
    for target in matrix["targets"]:
        dts_files = list((output / target["id"]).rglob("zephyr.dts"))
        if len(dts_files) != 1:
            fail(f"{target['id']} expected one generated zephyr.dts")
        dts = dts_files[0].read_text()
        built_layers = binding_counts(dts)
        source_layers = binding_counts((ROOT / target["keymap"]).read_text(), ROOT / target["keymap"])
        if built_layers != source_layers:
            fail(f"{target['id']} generated layer binding counts {built_layers}, expected {source_layers}")
        chosen = re.search(r"zmk,matrix_transform\s*=\s*&([A-Za-z0-9_]+)", dts)
        if not chosen:
            fail(f"{target['id']} generated DTS has no selected matrix transform")
        node = None
        for candidate in re.finditer(r"((?:[A-Za-z0-9_]+:\s*)+matrix_transform\s*\{(.*?)\n\s*\};)", dts, flags=re.S):
            labels = re.findall(r"([A-Za-z0-9_]+):", candidate.group(1))
            if chosen.group(1) in labels:
                node = candidate.group(2)
                break
        map_match = re.search(r"\bmap\s*=\s*<(.*?)>", node, flags=re.S) if node else None
        positions = len(re.findall(r"0x[0-9a-fA-F]+", map_match.group(1))) if map_match else 0
        if positions != expected_positions[target["id"]]:
            fail(f"{target['id']} generated transform has {positions} positions, expected {expected_positions[target['id']]}")
        print(f"PASS mapping {target['id']}: generated layers {built_layers}, transform positions {positions}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-only", action="store_true", help="validate targets without requiring west")
    parser.add_argument("--verify-only", action="store_true", help="verify generated DTS from completed builds")
    parser.add_argument("--target", action="append", help="build only this matrix id (repeatable)")
    parser.add_argument("--output", type=Path, default=ROOT / "build/portajohn-e97-firmware")
    parser.add_argument("--west", default="west", help="west executable")
    parser.add_argument("--workspace", type=Path, default=ROOT, help="initialized west workspace root")
    args = parser.parse_args()

    matrix = load_matrix()
    validate(matrix)
    if args.verify_only:
        verify_builds(matrix, args.output)
        return 0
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
        zephyr_base = Path(subprocess.check_output(west + ["list", "zephyr", "-f", "{abspath}"], cwd=args.workspace, text=True).strip())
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
            f"-DZephyr_DIR={zephyr_base / 'share/zephyr-package/cmake'}",
        ]
        log_path = args.output / f"{target['id']}.log"
        print("BUILD " + target["id"] + ": " + shlex.join(command), flush=True)
        with log_path.open("w") as log:
            build_env = os.environ.copy()
            build_env["ZEPHYR_BASE"] = str(zephyr_base)
            proc = subprocess.run(command, cwd=args.workspace, env=build_env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            log.write(proc.stdout)
        status = "pass" if proc.returncode == 0 else "fail"
        print(f"{status.upper()} {target['id']} rc={proc.returncode} log={log_path}", flush=True)
        results.append({"id": target["id"], "status": status, "returncode": proc.returncode, "log": log_path.name})
    result_path = args.output / "results.json"
    result_path.write_text(json.dumps({"board": matrix["board"], "results": results}, indent=2) + "\n")
    print(f"RESULTS {sum(item['status'] == 'pass' for item in results)}/{len(results)} passed; {result_path}")
    if all(item["status"] == "pass" for item in results):
        verify_builds(matrix, args.output)
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

