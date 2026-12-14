#!/usr/bin/env python3
"""Build strict, native-only partial CAD review scenes and high-resolution renders."""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CAD = ROOT / "cad"
OUT = CAD / "generated/development-review"
SIZE = 4096
CAMERA_SIZE = 2048

COMPONENTS = [
    {
        "slug": "left-keywell-partial",
        "source": "cad/keyboards/left/native/porta-left-keywell.sculta",
        "final": "left_keywell",
        "group": "NATIVE/left-keywell-partial",
        "exploded_z": 22,
        "strict_status": "PASS: partial keywell only",
        "fit_status": "NOT_TESTED",
    },
    {
        "slug": "center-returns-candidate",
        "source": "cad/keyboards/center/native/porta-center-returns.sculta",
        "final": "center_body",
        "group": "NATIVE/center-returns-candidate",
        "exploded_z": 12,
        "strict_status": "PASS: native return candidate",
        "fit_status": "NOT_TESTED",
    },
    {
        "slug": "right-housing-candidate",
        "source": "cad/keyboards/right/native/porta-right-seats.sculta",
        "final": "right_body",
        "group": "NATIVE/right-housing-candidate",
        "exploded_z": 28,
        "strict_status": "PASS: 21 switch seats; exterior remains provisional",
        "fit_status": "NOT_TESTED",
    },
    {
        "slug": "left-plate",
        "source": "cad/accessories/native/porta-plate-left.sculta",
        "final": "plate_left",
        "group": "NATIVE/left-plate",
        "exploded_z": -10,
        "strict_status": "PASS",
        "fit_status": "NOT_TESTED",
    },
    {
        "slug": "right-plate",
        "source": "cad/accessories/native/porta-plate-right.sculta",
        "final": "plate_right",
        "group": "NATIVE/right-plate",
        "exploded_z": -10,
        "strict_status": "PASS",
        "fit_status": "NOT_TESTED",
    },
]

DOOR = {
    "slug": "battery-door-unplaced-candidate",
    "source": "cad/accessories/native/porta-battery-door.sculta",
    "final": "battery_door",
}


def sculta_binary() -> str:
    binary = os.environ.get("SCULTA_BIN") or shutil.which("sculta")
    if not binary:
        raise RuntimeError("Sculta is not installed or SCULTA_BIN is invalid")
    result = subprocess.run([binary, "--version"], text=True, capture_output=True, check=False)
    expected = (CAD / "SCULTA_VERSION").read_text().strip()
    if result.returncode or not result.stdout.strip().startswith(f"sculta {expected}"):
        raise RuntimeError(f"expected Sculta {expected}, found {result.stdout.strip()!r}")
    return binary


def defined_symbols(source: str) -> set[str]:
    names: set[str] = set()
    for line in source.splitlines():
        match = re.match(r"\s*([A-Za-z_]\w*)\s*=", line)
        if match:
            names.add(match.group(1))
        match = re.match(r"\s*def\s+([A-Za-z_]\w*)\s*\(", line)
        if match:
            names.add(match.group(1))
    return names


def rename_source(source: str, mapping: dict[str, str]) -> str:
    """Rename model identifiers while preserving comments and string literals."""
    output: list[str] = []
    i = 0
    while i < len(source):
        char = source[i]
        if char == "#":
            end = source.find("\n", i)
            if end < 0:
                output.append(source[i:])
                break
            output.append(source[i:end + 1])
            i = end + 1
            continue
        if char in ("'", '"'):
            quote = char
            start = i
            i += 1
            while i < len(source):
                if source[i] == "\\":
                    i += 2
                    continue
                if source[i] == quote:
                    i += 1
                    break
                i += 1
            output.append(source[start:i])
            continue
        if char.isalpha() or char == "_":
            end = i + 1
            while end < len(source) and (source[end].isalnum() or source[end] == "_"):
                end += 1
            token = source[i:end]
            output.append(mapping.get(token, token))
            i = end
            continue
        output.append(char)
        i += 1
    return "".join(output)


def source_block(meta: dict, prefix: str, *, hidden_finals: set[str] | None = None) -> tuple[str, str]:
    path = ROOT / meta["source"]
    if not path.is_file():
        raise RuntimeError(f"native source is missing: {meta['source']}")
    source = path.read_text()
    symbols = defined_symbols(source)
    hidden_finals = hidden_finals or set()
    mapping = {}
    for name in symbols:
        if name in hidden_finals or name == meta["final"]:
            mapping[name] = f"_native_{prefix}_{name.lstrip('_')}"
        elif name.startswith("_"):
            mapping[name] = f"_{prefix}_{name.lstrip('_')}"
        else:
            mapping[name] = f"native_{prefix}_{name}"
    rewritten = rename_source(source, mapping)
    rewritten = "\n".join(line for line in rewritten.splitlines() if not re.match(r"\s*units\s*\(", line))
    final_name = mapping.get(meta["final"])
    if not final_name:
        raise RuntimeError(f"final model symbol {meta['final']!r} not found in {meta['source']}")
    return rewritten, final_name


def scene_source(*, exploded: bool) -> str:
    blocks = ['# Development review scene. Native Sculta components only.', 'units("mm")']
    for component in COMPONENTS:
        block, final = source_block(component, component["slug"].replace("-", "_"))
        blocks.append(f"\n# {component['group']}: {component['source']}")
        blocks.append(block)
        z = component["exploded_z"] if exploded else 0
        moved = f"({final}) | move(0,0,{z})" if z else final
        blocks.append(f"native_{component['slug'].replace('-', '_')} = {moved} | group(\"{component['group']}\")")

    caps_path = CAD / "generated/porta-john-caps.sculta"
    if not caps_path.is_file():
        raise RuntimeError("native cap layout source is missing; build it with cad/keycaps/tools/build_cap_layout.py")
    cap_meta = {"source": str(caps_path.relative_to(ROOT)), "final": "standard_cap"}
    cap_source = caps_path.read_text()
    cap_symbols = defined_symbols(cap_source)
    cap_mapping = {}
    for name in cap_symbols:
        if name in {"standard_cap", "saddle_cap"}:
            cap_mapping[name] = f"_native_caps_{name}"
        elif name.startswith("_"):
            cap_mapping[name] = f"_caps_{name.lstrip('_')}"
        else:
            cap_mapping[name] = f"native_caps_{name}"
    blocks.append("\n# NATIVE/caps: 36 standard and 6 saddle positions; Z datum is provisional.")
    cap_scene = rename_source(cap_source, cap_mapping)
    cap_scene = cap_scene.replace('group="caps/', 'group="NATIVE/caps/')
    blocks.append(cap_scene)

    if exploded:
        door_meta = {"source": DOOR["source"], "final": DOOR["final"]}
        door_block, door_final = source_block(door_meta, "battery_door_unplaced")
        blocks.extend([
            f"\n# UNPLACED/NATIVE/battery-door-candidate: separated for review; transform is not verified.",
            door_block,
            f"unplaced_native_battery_door = ({door_final}) | move(-265,-115,-5) | group(\"UNPLACED/NATIVE/battery-door-candidate\")",
        ])
    return "\n".join(blocks) + "\n"


def run_scene(binary: str, name: str, source: str, *, view: str) -> dict:
    OUT.mkdir(parents=True, exist_ok=True)
    source_path = OUT / f"{name}.sculta"
    glb_path = OUT / f"{name}.glb"
    render_size = SIZE if view != "underside" else CAMERA_SIZE
    png_path = OUT / f"{name}-{render_size}.png"
    source_path.write_text(source)
    command = [binary, "eval", "--strict", "--scene", "--unit", "mm", "--json", "--out", str(glb_path)]
    if view == "underside":
        camera_path = OUT / "underside-camera.json"
        camera_path.write_text(json.dumps({
            "eye": [0, 0, -520],
            "target": [0, 0, 0],
            "up": [0, 1, 0],
            "width": CAMERA_SIZE,
            "height": CAMERA_SIZE,
            "ortho_height": 430,
        }, indent=2) + "\n")
        command.append(str(source_path))
    else:
        command.extend(["--render", str(png_path), "--size", str(SIZE), "--view", "iso"])
        command.append(str(source_path))
    result = subprocess.run(command, cwd=ROOT, text=True, capture_output=True, check=False)
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or result.stdout.strip() or f"strict review build failed: {name}")
    try:
        payload = json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"Sculta did not return JSON for {name}: {result.stdout[:400]}") from exc
    if not payload.get("ok") or payload.get("boolean_approximate"):
        raise RuntimeError(payload.get("error", f"strict review build failed: {name}"))
    if view == "underside":
        render = subprocess.run(
            [binary, "render", "--strict", "--scene", "--unit", "mm", "--render", str(png_path), "--camera", str(camera_path), str(source_path)],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        if render.returncode:
            raise RuntimeError(render.stderr.strip() or render.stdout.strip() or f"underside render failed: {name}")
    report_path = OUT / f"{name}-strict.json"
    report_path.write_text(json.dumps(payload, indent=2) + "\n")
    return {
        "source": str(source_path.relative_to(ROOT)),
        "glb": str(glb_path.relative_to(ROOT)),
        "preview": str(png_path.relative_to(ROOT)),
        "strict_report": str(report_path.relative_to(ROOT)),
        "scene_parts": payload.get("parts", {}),
        "geometry_scope": "strict component checks only; overlaps, interfaces, and assembly fit are not validated",
    }


def main() -> int:
    try:
        OUT.mkdir(parents=True, exist_ok=True)
        for stale in OUT.glob("partial-*-uncapped*"):
            if stale.is_file():
                stale.unlink()
        binary = sculta_binary()
        assembled = run_scene(binary, "partial-assembled-capped", scene_source(exploded=False), view="iso")
        exploded = run_scene(binary, "partial-exploded-capped", scene_source(exploded=True), view="iso")
        underside = run_scene(binary, "partial-underside-capped", scene_source(exploded=False), view="underside")
        exploded_underside = run_scene(binary, "partial-exploded-underside-capped", scene_source(exploded=True), view="underside")
        manifest = {
            "status": "PARTIAL_REVIEW_ONLY",
            "native_full_keyboard": False,
            "geometry_legend": {
                "native": "All scene solids are native Sculta geometry; component groups begin with NATIVE/.",
                "reference": "No STEP meshes, reference meshes, or reference solids are included in these scenes. Tracked FeatureScript and reference metadata are separate from native geometry; local STEP comparisons are not in this artifact.",
                "unplaced": "The exploded view shows the battery-door native candidate under UNPLACED/NATIVE at an arbitrary display offset; it is not an assembly transform.",
            },
            "reference_geometry_included": False,
            "reference_step_assets_committed": False,
            "caps": {
                "included_in_partial_assembly": True,
                "counts": {"standard": 36, "saddle": 6, "total": 42},
                "z_datum_mm": 15,
                "z_datum_status": "PROVISIONAL; cap fit is not tested",
            },
            "components": [
                {
                    "classification": "NATIVE",
                    "name": c["slug"],
                    "source": c["source"],
                    "strict_status": c["strict_status"],
                    "physical_fit": c["fit_status"],
                }
                for c in COMPONENTS
            ] + [
                {
                    "classification": "NATIVE_UNPLACED_CANDIDATE",
                    "name": DOOR["slug"],
                    "source": DOOR["source"],
                    "strict_status": "PASS in reference-local coordinates",
                    "physical_fit": "NOT_TESTED; installed transform unresolved",
                    "included_in_assembled_views": False,
                    "included_in_exploded_views": True,
                }
            ],
            "views": {
                "assembled": assembled,
                "exploded": exploded,
                "underside": underside,
                "exploded_underside": exploded_underside,
            },
            "preview_resolution_px": {"assembled": SIZE, "exploded": SIZE, "underside": CAMERA_SIZE, "exploded_underside": CAMERA_SIZE},
            "preview_resolution_note": "Sculta custom-camera renders cap width and height at 2048 pixels; underside views use that maximum. Standard iso views render at 4096 pixels.",
            "assembly_interference_and_fit": "NOT_AUDITED",
            "blockers": json.loads((CAD / "STATUS.json").read_text())["assembly"]["blocking_inputs"],
        }
        manifest_path = OUT / "review-manifest.json"
        manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
        print(f"Built four strict partial review scenes ({SIZE}px iso, {CAMERA_SIZE}px underside); full keyboard remains blocked.")
        print(f"Manifest: {manifest_path.relative_to(ROOT)}")
        return 0
    except (OSError, RuntimeError, ValueError, KeyError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
