#!/usr/bin/env python3
"""Independently validate solid STEP files, raw binary STL, and artifact closure."""

import argparse
import json
import math
from pathlib import Path
import re
from zipfile import BadZipFile

import closure_check


def positive_count(text):
    value = int(text)
    if value < 1:
        raise argparse.ArgumentTypeError("expected a positive integer")
    return value


def tolerance(text):
    value = float(text)
    if not math.isfinite(value) or value < 0:
        raise argparse.ArgumentTypeError("expected a finite, nonnegative tolerance")
    return value


def sha256(text):
    if not re.fullmatch(r"[a-fA-F0-9]{64}", text):
        raise argparse.ArgumentTypeError("expected a 64-digit SHA-256 digest")
    return text.lower()


def check_file(args, result):
    if args.sha256 is not None:
        result["sha256_matches"] = args.sha256 == result["sha256"]
        result["passed"] &= result["sha256_matches"]
    return result


def run_step(args):
    before = closure_check.digest(args.input)
    if args.sha256 is not None and args.sha256 != before:
        return check_file(args, {"sha256": before, "passed": False,
                                 "error": "input STEP hash mismatch"})

    import step_check

    result = step_check.audit(args.input, args.expected_solids, {
        "bounds_mm": args.bounds_tol_mm,
        "volume_abs_mm3": args.volume_abs_tol_mm3,
        "volume_rel": args.volume_rel_tol,
    })
    if closure_check.digest(args.input) != before:
        raise ValueError("input STEP changed during the audit")
    return check_file(args, {"sha256": before, **result})


def run_stl(args):
    import raw_check

    return check_file(args, raw_check.audit(args.input, args.expected_components))


def run_closure(args):
    return closure_check.audit(args.input, args.manifest, args.sha256)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="check", required=True)
    step = subparsers.add_parser("step", help="check solid BRep and re-export/reimport STEP")
    step.add_argument("--expected-solids", type=positive_count)
    step.add_argument("--bounds-tol-mm", type=tolerance, default=1e-4)
    step.add_argument("--volume-abs-tol-mm3", type=tolerance, default=1e-3)
    step.add_argument("--volume-rel-tol", type=tolerance, default=1e-6)
    step.set_defaults(run=run_step)

    stl = subparsers.add_parser("stl", help="check untouched binary STL geometry and topology")
    stl.add_argument("--expected-components", type=positive_count)
    stl.set_defaults(run=run_stl)

    closure = subparsers.add_parser("closure", help="check exact file inventory and SHA-256")
    closure.set_defaults(run=run_closure)

    for command in (step, stl, closure):
        command.add_argument("input", type=Path)
        command.add_argument("--sha256", type=sha256, help="expected SHA-256 of input file")
    closure.add_argument("manifest", type=Path, help="trusted UTF-8 SHA256SUMS file")
    args = parser.parse_args()

    report = {"schema": 1, "check": args.check, "input": str(args.input)}
    try:
        report.update(args.run(args))
    except (BadZipFile, ImportError, MemoryError, OSError, OverflowError, RuntimeError, ValueError) as error:
        report.update(passed=False, error=str(error) or type(error).__name__)
        status = 2
    else:
        status = 0 if report["passed"] else 1
    print(json.dumps(report, indent=2, allow_nan=False))
    return status


if __name__ == "__main__":
    raise SystemExit(main())
