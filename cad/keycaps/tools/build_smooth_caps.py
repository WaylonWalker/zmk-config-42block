#!/usr/bin/env python3
"""Write loft-based Sculta cap sources from the v7 FeatureScript dimensions."""

from __future__ import annotations

import argparse
import math
from pathlib import Path

from cap_parameters import DEFAULT, load, sections, validate


ROOT = Path(__file__).resolve().parents[3]
FEATURESCRIPT_STANDARD = "cad/reference/featurescript/v7-captures/Pasted text (3)(2).fs"
FEATURESCRIPT_SADDLE = "cad/reference/featurescript/v7-captures/Pasted text (4)(1).fs"
LOFT_ARC_SEGMENTS = 64
LOFT_SEGMENTS = 256
SPHERE_SEGMENTS = 96
SPHERE_RINGS = 48
CYLINDER_SEGMENTS = 128
SWEEP_SEGMENTS = 192


def fmt(value: float) -> str:
    return f"{value:.6f}"


def rounded_square(half_width: float, radius: float, arc_segments: int = LOFT_ARC_SEGMENTS) -> str:
    """Return one closed rounded-square contour sampled along true quarter arcs."""
    corners = [
        (half_width - radius, -half_width + radius, -90.0, 0.0),
        (half_width - radius, half_width - radius, 0.0, 90.0),
        (-half_width + radius, half_width - radius, 90.0, 180.0),
        (-half_width + radius, -half_width + radius, 180.0, 270.0),
    ]
    points = []
    for cx, cy, start, end in corners:
        for i in range(arc_segments + 1):
            angle = math.radians(start + (end - start) * i / arc_segments)
            points.append((cx + radius * math.cos(angle), cy + radius * math.sin(angle)))
    return "[" + ",".join(f"({fmt(x)},{fmt(y)})" for x, y in points) + "]"


def loft(sections: list[tuple[float, float, float]]) -> str:
    return "loft([" + ",".join(f"({fmt(z)},{rounded_square(h, r)})" for z, h, r in sections) + f"],segs={LOFT_SEGMENTS})"


def polygon(points: list[tuple[float, float]]) -> str:
    return "[" + ",".join(f"({fmt(x)},{fmt(y)})" for x, y in points) + "]"


def rounded_plus(arm_half_width: float, half_length: float, radius: float = 0.3, arc_segments: int = 36) -> list[tuple[float, float]]:
    """Fillet a dimensioned MX plus profile with sampled circular arcs."""
    w, h = arm_half_width, half_length
    sharp = [(-w, -h), (w, -h), (w, -w), (h, -w), (h, w), (w, w), (w, h), (-w, h), (-w, w), (-h, w), (-h, -w), (-w, -w)]
    output: list[tuple[float, float]] = []
    for index, vertex in enumerate(sharp):
        previous = sharp[index - 1]
        following = sharp[(index + 1) % len(sharp)]
        incoming = (vertex[0] - previous[0], vertex[1] - previous[1])
        outgoing = (following[0] - vertex[0], following[1] - vertex[1])
        in_len = math.hypot(*incoming)
        out_len = math.hypot(*outgoing)
        incoming = (incoming[0] / in_len, incoming[1] / in_len)
        outgoing = (outgoing[0] / out_len, outgoing[1] / out_len)
        turn = incoming[0] * outgoing[1] - incoming[1] * outgoing[0]
        p1 = (vertex[0] - radius * incoming[0], vertex[1] - radius * incoming[1])
        p2 = (vertex[0] + radius * outgoing[0], vertex[1] + radius * outgoing[1])
        center = (p1[0] - turn * radius * incoming[1], p1[1] + turn * radius * incoming[0])
        a1 = math.atan2(p1[1] - center[1], p1[0] - center[0])
        a2 = math.atan2(p2[1] - center[1], p2[0] - center[0])
        delta = (a2 - a1) % (2 * math.pi) if turn > 0 else -((a1 - a2) % (2 * math.pi))
        for step in range(arc_segments + 1):
            angle = a1 + delta * step / arc_segments
            output.append((center[0] + radius * math.cos(angle), center[1] + radius * math.sin(angle)))
    return output


def common_source(kind: str, parameters: dict | None = None) -> str:
    if kind not in ('standard', 'saddle'):
        raise ValueError(f'unknown cap kind: {kind}')
    parameters = load() if parameters is None else validate(parameters)
    sculpt = parameters['sculpt']
    stem = parameters['stem']
    saddle = parameters['saddle']
    dish_radius = sculpt['sphere_radius_mm']
    dish_z = sculpt['sphere_center_z_mm']
    saddle_radius = saddle['tool_radius_mm']
    path_radius = saddle['sweep_path_radius_mm']
    path_center = saddle['sweep_path_center_z_mm']
    path_arc = saddle['sweep_arc_deg']
    featurescript = FEATURESCRIPT_SADDLE if kind == "saddle" else FEATURESCRIPT_STANDARD
    final_name = "saddle_cap" if kind == "saddle" else "standard_cap"
    mx_cross = rounded_plus(stem[f"{kind}_arm_half_width_mm"], stem["socket_half_length_mm"], stem["socket_corner_radius_mm"])
    sweep_profile = "[" + ",".join(
        f"({fmt(saddle_radius * math.cos(2 * math.pi * i / SWEEP_SEGMENTS))},{fmt(-saddle_radius + saddle_radius * math.sin(2 * math.pi * i / SWEEP_SEGMENTS))})"
        for i in range(SWEEP_SEGMENTS + 1)
    ) + "]"
    sweep_path = "[" + ",".join(
        f"(0,{fmt(path_radius * math.sin(math.radians(path_arc * i / SWEEP_SEGMENTS)))},{fmt(path_center + path_radius * math.cos(math.radians(path_arc * i / SWEEP_SEGMENTS)))})"
        for i in range(SWEEP_SEGMENTS + 1)
    ) + "]"
    return "\n".join(
        [
            f"# Native loft reconstruction of the {kind} MX cap.",
            f"# Dimensions and feature sequence reference: {featurescript}",
            "# FeatureScript: 18 mm / R4 base, 14.5 mm / R6 top, 60 mm sculpt sphere, 2 mm shell.",
            "# MX fit: 5.4 mm boss, 4.1 mm cross, 4.8 mm boss reach; cross width is profile-specific.",
            "# Source uses lofts and curved subtraction tools. It does not use extrude2d profile stacks or mesh smoothing.",
            'units("mm")',
            f"_cap_outer = {loft(sections(parameters, 'outer_sections'))}",
            f"_outer_spherical_tool = sphere({dish_radius:g},segs={SPHERE_SEGMENTS},rings={SPHERE_RINGS}) | move(0,0,{dish_z:g})",
            "_cap_sculpt = _cap_outer | cut(_outer_spherical_tool)",
            f"_cavity_taper = {loft(sections(parameters, 'inner_sections'))}",
            f"_inner_spherical_tool = sphere({dish_radius + sculpt['inner_sphere_offset_mm']:g},segs={SPHERE_SEGMENTS},rings={SPHERE_RINGS}) | move(0,0,{dish_z:g})",
            "_cavity_tool = _cavity_taper | cut(_inner_spherical_tool)",
            "_shell_body = _cap_sculpt | cut(_cavity_tool)",
            f"_stem_boss = cyl({stem['boss_radius_mm']:g},{stem['boss_height_mm']:g},segs={CYLINDER_SEGMENTS},z0={stem['boss_z_mm']:g})",
            "_cap_with_stem_boss = _shell_body | add(_stem_boss)",
            f"_stem_cross = extrude2d({polygon(mx_cross)},{stem['socket_cut_bottom_mm']:g},{stem['socket_cut_top_mm']:g})",
            "_cap_with_mx_socket = _cap_with_stem_boss | cut(_stem_cross)",
        ]
        + ([
            "# FeatureScript saddle: 60 mm diameter swept profile, 25 mm extrude, 100 mm path radius, 18 degree arc.",
            f"_saddle_extrude_tool = cyl({saddle_radius:g},{saddle['cylinder_length_mm']:g},segs={CYLINDER_SEGMENTS},axis=y,at=(0,0,{dish_z:g}))",
            f"_saddle_sweep_profile = {sweep_profile}",
            f"_saddle_sweep_path = {sweep_path}",
            "_saddle_sweep_tool = sweep(_saddle_sweep_profile,_saddle_sweep_path)",
            f"{final_name} = _cap_with_mx_socket | cut(_saddle_extrude_tool) | cut(_saddle_sweep_tool)",
        ] if kind == "saddle" else [f"{final_name} = _cap_with_mx_socket"])
        + [""]
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parameters", type=Path, default=DEFAULT)
    parser.add_argument("--output-dir", type=Path)
    parser.add_argument("--check", action="store_true", help="verify generated sources without writing")
    args = parser.parse_args()
    if args.parameters.resolve() != DEFAULT.resolve() and args.output_dir is None:
        parser.error("custom parameters require an explicit --output-dir")
    try:
        parameters = load(args.parameters)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    output_dir = args.output_dir or ROOT / "cad/keycaps/native"
    output_dir = output_dir if output_dir.is_absolute() else ROOT / output_dir
    outputs = {
        "standard": output_dir / "mx-cap-standard.sculta",
        "saddle": output_dir / "mx-cap-saddle.sculta",
    }
    if not args.check:
        output_dir.mkdir(parents=True, exist_ok=True)
    mismatches = []
    for kind, path in outputs.items():
        source = common_source(kind, parameters)
        if args.check:
            if not path.is_file() or path.read_text() != source:
                mismatches.append(str(path))
        else:
            path.write_text(source)
            print(f"Wrote {path}")
    if mismatches:
        print("Generated sources differ: " + ", ".join(mismatches))
    return int(bool(mismatches))


if __name__ == "__main__":
    raise SystemExit(main())
