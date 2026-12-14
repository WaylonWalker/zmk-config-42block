#!/usr/bin/env python3
"""Build and audit Porta John CAD with the pinned Sculta release."""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CAD = ROOT / "cad"
GENERATED = CAD / "generated"
PARTS = {
    "right-blank": CAD / "keyboards/right/native/porta-right-blank.sculta",
    "right-deck": CAD / "keyboards/right/native/porta-right-deck.sculta",
    "right-seats": CAD / "keyboards/right/native/porta-right-seats.sculta",
    "mx-native-cutter": CAD / "keycaps/reference/mx-cutter/mx-native-fixed.sculta",
    "standard-cap": CAD / "keycaps/native/mx-cap-standard.sculta",
    "saddle-cap": CAD / "keycaps/native/mx-cap-saddle.sculta",
    "left-keywell": CAD / "keyboards/left/native/porta-left-keywell.sculta",
    "left-section-body": CAD / "keyboards/left/experimental/porta-section-left_body.sculta",
    "center-traces": CAD / "keyboards/center/history/porta-center-traces.sculta",
    "center-returns": CAD / "keyboards/center/native/porta-center-returns.sculta",
    "nice-nano-v2": CAD / "hardware/native/nice-nano-v2.sculta",
    "durock-mx-socket": CAD / "hardware/native/durock-mx-socket.sculta",
    "mx-switch-envelope": CAD / "hardware/native/mx-switch-envelope.sculta",
    "chanzon-slide-switch": CAD / "hardware/native/chanzon-slide-switch.sculta",
    "chanzon-reset-button": CAD / "hardware/native/chanzon-reset-button.sculta",
    "left-plate": CAD / "accessories/native/porta-plate-left.sculta",
    "right-plate": CAD / "accessories/native/porta-plate-right.sculta",
    "battery-door": CAD / "accessories/native/porta-battery-door.sculta",
    "key-tool-hot-swap": CAD / "accessories/native/key-tool-hot-swap.sculta",
    "nrf-micro-holder-v3": CAD / "accessories/native/nrf-micro-holder-v3.sculta",
    "power-switch-tool": CAD / "accessories/native/power-switch-tool.sculta",
    "reset-button-tool": CAD / "accessories/native/reset-button-tool.sculta",
    "left-cover-inner": CAD / "accessories/native/porta-section-left_cover_inner.sculta",
    "left-cover-outer": CAD / "accessories/native/porta-section-left_cover_outer.sculta",
    "right-cover-inner": CAD / "accessories/native/porta-section-right_cover_inner.sculta",
    "right-cover-outer": CAD / "accessories/native/porta-section-right_cover_outer.sculta",
    "right-cover-rect": CAD / "accessories/native/porta-section-right_cover_rect.sculta",
    "right-electronics-holder": CAD / "accessories/native/porta-section-right_electronics_holder.sculta",
}
FORMATS = ("glb", "stl", "step")
VIEWS = ("quad", "front", "back", "right", "left", "top", "iso")


def sculta_binary() -> str:
    configured = os.environ.get("SCULTA_BIN")
    binary = configured or shutil.which("sculta")
    if not binary:
        raise RuntimeError("Sculta is not installed; see cad/README.md for the pinned install command")
    result = subprocess.run([binary, "--version"], text=True, capture_output=True, check=False)
    if result.returncode:
        raise RuntimeError(f"cannot run Sculta at {binary}: {result.stderr.strip() or result.stdout.strip()}")
    expected = (CAD / "SCULTA_VERSION").read_text().strip()
    actual = result.stdout.strip()
    if actual != f"sculta {expected}" and not actual.startswith(f"sculta {expected} "):
        raise RuntimeError(f"expected Sculta {expected}, found {actual!r}")
    return binary


def run(command: list[str], *, json_result: dict | None = None) -> int:
    result = subprocess.run(command, cwd=ROOT, text=True, capture_output=True, check=False)
    if result.stdout:
        print(result.stdout, file=sys.stderr, end="" if result.stdout.endswith("\n") else "\n")
    if result.stderr:
        print(result.stderr, file=sys.stderr, end="" if result.stderr.endswith("\n") else "\n")
    if result.returncode:
        return result.returncode
    if json_result is not None:
        print(json.dumps(json_result, sort_keys=True))
    return 0


def output_path(value: str | None, default: Path) -> Path:
    path = Path(value) if value else default
    if not path.is_absolute():
        path = ROOT / path
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def build_part(args: argparse.Namespace) -> int:
    source = PARTS[args.name]
    if not source.is_file():
        print(f"error: model source is missing: {source.relative_to(ROOT)}", file=sys.stderr)
        return 1
    try:
        binary = sculta_binary()
    except RuntimeError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 127
    destination = output_path(args.output, GENERATED / f"{args.name}.{args.format}")
    command = [binary, "eval", "--strict", "--scene", "--unit", "mm", "--out", str(destination)]
    preview_path = None
    if args.preview_size:
        preview_path = GENERATED / f"{args.name}-{args.preview_size}-{args.view}.png"
        preview_path.parent.mkdir(parents=True, exist_ok=True)
        command.extend(["--render", str(preview_path), "--size", str(args.preview_size), "--view", args.view])
    command.append(str(source))
    result = run(command)
    if result:
        return result
    payload = {"status": "PASS", "part": args.name, "format": args.format, "output": str(destination.relative_to(ROOT))}
    if preview_path:
        payload["preview"] = str(preview_path.relative_to(ROOT))
    if args.json:
        print(json.dumps(payload, sort_keys=True))
    else:
        print(f"Built {args.name}: {destination.relative_to(ROOT)}")
        if preview_path:
            print(f"Preview: {preview_path.relative_to(ROOT)}")
    return 0


def preview(args: argparse.Namespace) -> int:
    source = PARTS[args.name]
    if not source.is_file():
        print(f"error: model source is missing: {source.relative_to(ROOT)}", file=sys.stderr)
        return 1
    try:
        binary = sculta_binary()
    except RuntimeError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 127
    destination = output_path(args.output, GENERATED / f"{args.name}-{args.size}-{args.view}.png")
    result = run([
        binary, "render", "--strict", "--scene", "--unit", "mm", "--size", str(args.size),
        "--view", args.view, "--render", str(destination), str(source),
    ])
    if result:
        return result
    payload = {"status": "PASS", "part": args.name, "size": args.size, "view": args.view, "output": str(destination.relative_to(ROOT))}
    print(json.dumps(payload, sort_keys=True) if args.json else f"Preview: {destination.relative_to(ROOT)}")
    return 0


def validate(args: argparse.Namespace) -> int:
    names = list(PARTS) if args.name == "all" else [args.name]
    try:
        binary = sculta_binary()
    except RuntimeError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 127
    failures = []
    for name in names:
        source = PARTS[name]
        result = subprocess.run([binary, "eval", "--strict", "--scene", "--unit", "mm", str(source)], cwd=ROOT, text=True, capture_output=True, check=False)
        if result.stdout:
            print(result.stdout, file=sys.stderr, end="" if result.stdout.endswith("\n") else "\n")
        if result.stderr:
            print(result.stderr, file=sys.stderr, end="" if result.stderr.endswith("\n") else "\n")
        if result.returncode:
            failures.append({"part": name, "exit_code": result.returncode})
        elif not args.json:
            print(f"PASS: {name}")
    payload = {"status": "FAIL" if failures else "PASS", "parts": names, "failures": failures}
    if args.json:
        print(json.dumps(payload, sort_keys=True))
    return 1 if failures else 0


def audit_layout(args: argparse.Namespace) -> int:
    script = CAD / "scripts/audit-layout-integrity.py"
    report = output_path(args.report, GENERATED / "layout-integrity-audit.json")
    command = [sys.executable, str(script), "--report", str(report)]
    if args.json:
        command.append("--json")
    result = subprocess.run(command, cwd=ROOT, text=True, capture_output=True, check=False)
    if args.json and result.stdout:
        print(result.stdout, end="" if result.stdout.endswith("\n") else "\n")
    elif result.stdout:
        print(result.stdout, file=sys.stderr, end="" if result.stdout.endswith("\n") else "\n")
    if result.stderr:
        print(result.stderr, file=sys.stderr, end="" if result.stderr.endswith("\n") else "\n")
    if result.returncode:
        return result.returncode
    if not args.json:
        print(f"PASS: layout audit ({report.relative_to(ROOT)})")
    return 0


def assembly(args: argparse.Namespace) -> int:
    status_path = CAD / "STATUS.json"
    status = json.loads(status_path.read_text())
    state = status.get("assembly", {})
    blockers = state.get("blocking_inputs", [])
    if state.get("native_full_keyboard") and not blockers:
        print("error: assembly generation is not configured for the current CAD status", file=sys.stderr)
        return 4
    payload = {
        "status": "BLOCKED",
        "mode": "capped" if args.caps else "uncapped",
        "view": args.view,
        "format": args.format,
        "outputs_written": [],
        "blocking_inputs": blockers,
    }
    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(f"BLOCKED: {payload['mode']} {args.view} assembly needs complete native source inputs.")
        for blocker in blockers:
            print(f"\nMissing: {blocker['component']} ({blocker['missing']})")
            print(f"Current: {blocker['current']}")
            print(f"Next: {blocker['next_step']}")
        print("\nNo generated files were written.")
    return 4


def right_mode(args: argparse.Namespace) -> int:
    script = CAD / "keyboards/right/build.sh"
    return run(["bash", str(script), args.mode])


def make_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="cad/build.sh",
        description="Build and audit Porta John CAD with Sculta 0.4.6 in strict mode.",
        epilog="Examples: cad/build.sh part --name right-seats --format step; cad/build.sh preview --name right-seats --size 4096 --view iso; cad/build.sh right stages",
    )
    parser.add_argument("--version", action="version", version="portajohn-cad 0.1.0")
    sub = parser.add_subparsers(dest="command", required=True)

    part = sub.add_parser("part", help="export one native part as GLB, STL, or STEP")
    part.add_argument("--name", required=True, choices=sorted(PARTS))
    part.add_argument("--format", choices=FORMATS, default="glb")
    part.add_argument("--output", help="output file; default: cad/generated/<name>.<format>")
    part.add_argument("--preview-size", type=int, choices=(2048, 4096), help="also render a preview at this size")
    part.add_argument("--view", choices=VIEWS, default="quad")
    part.add_argument("--json", action="store_true", help="print the result as JSON")
    part.set_defaults(func=build_part)

    image = sub.add_parser("preview", help="render a strict 2048- or 4096-pixel preview")
    image.add_argument("--name", required=True, choices=sorted(PARTS))
    image.add_argument("--size", type=int, choices=(2048, 4096), default=2048)
    image.add_argument("--view", choices=VIEWS, default="quad")
    image.add_argument("--output", help="output PNG path")
    image.add_argument("--json", action="store_true", help="print the result as JSON")
    image.set_defaults(func=preview)

    check = sub.add_parser("validate", help="strictly validate one native part or every registered part")
    check.add_argument("--name", required=True, choices=[*sorted(PARTS), "all"])
    check.add_argument("--json", action="store_true", help="print results as JSON")
    check.set_defaults(func=validate)

    audit = sub.add_parser("audit", help="run a project data or geometry audit")
    audit_sub = audit.add_subparsers(dest="audit_name", required=True)
    layout = audit_sub.add_parser("layout", help="check firmware, caps, terminal IDs, nets, and the ZMK visual layout")
    layout.add_argument("--report", help="JSON report path")
    layout.add_argument("--json", action="store_true", help="write the report JSON to stdout")
    layout.set_defaults(func=audit_layout)

    assembly_parser = sub.add_parser("assembly", help="build a capped or uncapped full keyboard assembly")
    cap_mode = assembly_parser.add_mutually_exclusive_group(required=True)
    cap_mode.add_argument("--caps", action="store_true", help="request the 42-cap assembly")
    cap_mode.add_argument("--uncapped", action="store_true", help="request the housing and hardware without caps")
    assembly_parser.add_argument("--view", choices=("assembled", "exploded", "underside", "exploded-underside"), default="assembled")
    assembly_parser.add_argument("--format", choices=FORMATS, default="glb")
    assembly_parser.add_argument("--size", type=int, choices=(2048, 4096), default=2048, help="preview size for future assembly renders")
    assembly_parser.add_argument("--output", help="output path for future assembly builds")
    assembly_parser.add_argument("--json", action="store_true", help="print blocker details as JSON")
    assembly_parser.set_defaults(func=assembly)

    right = sub.add_parser("right", help="run the right-housing stage, mesh, or strict build workflow")
    right.add_argument("mode", choices=("all", "blank", "deck", "first-two", "stages", "mesh", "layout", "help"))
    right.set_defaults(func=right_mode)
    return parser


def main() -> int:
    parser = make_parser()
    args = parser.parse_args()
    try:
        return args.func(args)
    except OSError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
