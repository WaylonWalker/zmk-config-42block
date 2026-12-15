#!/usr/bin/env python3
"""Write loft-based Sculta cap sources from the v7 FeatureScript dimensions."""

from __future__ import annotations

import argparse
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
FEATURESCRIPT_STANDARD = "cad/reference/featurescript/v7-captures/Pasted text (3)(2).fs"
FEATURESCRIPT_SADDLE = "cad/reference/featurescript/v7-captures/Pasted text (4)(1).fs"
OUTER_SECTIONS = [(-2.0, 8.0, 7.8), (-1.8, 8.55, 3.6), (-1.0, 9.0, 4.0), (2.0, 8.41, 5.0), (5.6215, 7.25, 6.0)]
INNER_SECTIONS = [(-2.2, 8.05, 7.9), (-2.0, 7.95, 7.8), (-1.8, 7.35, 2.5), (-1.0, 7.0, 2.0), (2.0, 6.34, 3.0), (3.6215, 5.78, 3.4)]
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


def common_source(kind: str) -> str:
    featurescript = FEATURESCRIPT_SADDLE if kind == "saddle" else FEATURESCRIPT_STANDARD
    final_name = "saddle_cap" if kind == "saddle" else "standard_cap"
    mx_cross = rounded_plus(0.585 if kind == "saddle" else 0.71, 2.05)
    sweep_profile = "[" + ",".join(
        f"({fmt(30 * math.cos(2 * math.pi * i / SWEEP_SEGMENTS))},{fmt(-30 + 30 * math.sin(2 * math.pi * i / SWEEP_SEGMENTS))})"
        for i in range(SWEEP_SEGMENTS + 1)
    ) + "]"
    sweep_path = "[" + ",".join(
        f"(0,{fmt(100 * math.sin(math.radians(18 * i / SWEEP_SEGMENTS)))},{fmt(-95.2 + 100 * math.cos(math.radians(18 * i / SWEEP_SEGMENTS)))})"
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
            f"_cap_outer = {loft(OUTER_SECTIONS)}",
            f"_outer_spherical_tool = sphere(30,segs={SPHERE_SEGMENTS},rings={SPHERE_RINGS}) | move(0,0,34.8)",
            "_cap_sculpt = _cap_outer | cut(_outer_spherical_tool)",
            f"_cavity_taper = {loft(INNER_SECTIONS)}",
            f"_inner_spherical_tool = sphere(32,segs={SPHERE_SEGMENTS},rings={SPHERE_RINGS}) | move(0,0,34.8)",
            "_cavity_tool = _cavity_taper | cut(_inner_spherical_tool)",
            "_shell_body = _cap_sculpt | cut(_cavity_tool)",
            f"_stem_boss = cyl(2.7,4.8,segs={CYLINDER_SEGMENTS},z0=-1.2)",
            "_cap_with_stem_boss = _shell_body | add(_stem_boss)",
            f"_stem_cross = extrude2d({polygon(mx_cross)},-1.21,3.6)",
            "_cap_with_mx_socket = _cap_with_stem_boss | cut(_stem_cross)",
        ]
        + ([
            "# FeatureScript saddle: 60 mm diameter swept profile, 25 mm extrude, 100 mm path radius, 18 degree arc.",
            f"_saddle_extrude_tool = cyl(30,25,segs={CYLINDER_SEGMENTS},axis=y,at=(0,0,34.8))",
            f"_saddle_sweep_profile = {sweep_profile}",
            f"_saddle_sweep_path = {sweep_path}",
            "_saddle_sweep_tool = sweep(_saddle_sweep_profile,_saddle_sweep_path)",
            f"{final_name} = _cap_with_mx_socket | cut(_saddle_extrude_tool) | cut(_saddle_sweep_tool)",
        ] if kind == "saddle" else [f"{final_name} = _cap_with_mx_socket"])
        + [""]
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=ROOT / "cad/keycaps/native")
    args = parser.parse_args()
    output_dir = args.output_dir if args.output_dir.is_absolute() else ROOT / args.output_dir
    output_dir.mkdir(parents=True, exist_ok=True)
    outputs = {
        "standard": output_dir / "mx-cap-standard.sculta",
        "saddle": output_dir / "mx-cap-saddle.sculta",
    }
    outputs["standard"].write_text(common_source("standard"))
    outputs["saddle"].write_text(common_source("saddle"))
    for path in outputs.values():
        print(f"Wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
