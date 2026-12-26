"""Reassemble the tracked source features that reach the right front station."""

from dataclasses import dataclass
from pathlib import Path
import sys

import cadquery as cq

ROOT = Path(__file__).resolve().parents[1]
CASE = ROOT / "dec25-swarm" / "case-full-42"
CHECKPOINT = "5c06cf089713b10c841704bac0fe0024cbde993d"
EXPORT_SHA = "7943b6cb7523f977fca008e6e2e74c3a9dc71219"
# Screw axis from front_vertical_world_x_section.py, after the earlier station moved.
STATION = (41.327271018279156, -14.0, 5.5)
ROI = (28, 64, -26, -2, -0.15, 23.15)


def source_imports():
    sys.path[:0] = [
        str(CASE),
        str(CASE / "lower-v9a"),
        str(ROOT / "dec25-swarm" / "m4-direct-registration"),
        str(ROOT / "dec26-front-vertical-source"),
        str(ROOT / "dec26-thumb-stacked-right" / "wiring-native"),
        str(ROOT / "dec26-front-transverse" / "wiring-native"),
        str(ROOT / "dec26-source-battery-corridor"),
        str(ROOT / "dec26-center-source-access"),
        str(ROOT / "dec26-right-rows" / "wiring-native"),
    ]


def box(x0, x1, y0, y1, z0, z1):
    return cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, cq.Vector(x0, y0, z0))


def station(shape):
    return shape.translate((STATION[0] + 4.75, STATION[1], 0))


def tapered_mask(clear):
    from front_vertical_lap_coupon import Lap, extrude_xz

    # Plan taper from front_vertical_world_x_taper.py. Its untracked world-X
    # parent is replaced by the publicly recorded station and Lap dimensions.
    lap = Lap(x=-4.75, side_reach=9.0)
    allowance = lap.clearance if clear else 0.0
    reach, end, land = lap.side_reach + allowance, 9 + allowance, 5.4 + allowance
    z0, top = lap.interface - allowance, lap.upper + allowance
    inner = lap.inner_rail - allowance
    foot = 0.2 - allowance
    profile = [(8, 0), (8, top), (-reach, top), (-reach, z0), (foot, 0)]
    rails = [extrude_xz(profile, y0, y1) for y0, y1 in [(-end, -inner), (inner, end)]]
    shelf = box(-reach, 8, -end, end, z0, top)
    upper = extrude_xz([(-reach, top), (8, top), (8, 22.8), (foot, 22.8)], -end, end)
    taper = (
        cq.Workplane("XY").workplane(offset=-0.2)
        .polyline([(-reach, -land), (8, -end), (8, end), (-reach, land)])
        .close().extrude(23.3).val()
    )
    shape = rails[0].fuse(rails[1], shelf, upper).clean().intersect(taper).clean()
    if clear:
        pads = [
            box(lap.x - 2.5, lap.x + 1.8, y0, y1, lap.interface - allowance - 0.08, lap.interface)
            for y0, y1 in [(-3.8, -2.75), (2.75, 3.8)]
        ]
        shape = shape.cut(*pads).clean()
    if not shape.isValid() or len(shape.Solids()) != 1:
        raise RuntimeError("The native tapered mask must be one valid solid")
    return station(shape)


def hardware():
    from front_vertical_lap_coupon import Lap, hardware as lap_hardware

    return tuple(station(tool) for tool in lap_hardware(Lap(x=-4.75, side_reach=9.0)))


def key_guards():
    from lower_integration_v9 import layout, marker, placing
    from seat_upper import Seat, extrude, round_wire

    seat = Seat()

    def square(width, z0, z1):
        half = width / 2
        return box(-half, half, -half, half, z0, z1)

    def ring(width, radius, z0, z1):
        return extrude(width + 2, radius + 1, z0, z1).cut(extrude(width, radius, z0, z1))

    def shoulder(extra):
        return cq.Solid.makeLoft([
            round_wire(seat.switch_width + 2 * extra, seat.switch_radius + extra, seat.transition_bottom),
            round_wire(seat.clip_width + 2 * extra, seat.clip_radius + extra, seat.clip_bottom),
        ], ruled=True)

    base = {
        "installed_switch_box": square(14, seat.switch_bottom, seat.housing_bottom),
        "lower_switch_wall_ring": ring(seat.switch_width, seat.switch_radius, seat.switch_bottom, seat.transition_bottom),
        "transition_shoulder_ring": shoulder(1).cut(shoulder(0)),
        "clip_capture_ring": ring(seat.clip_width, seat.clip_radius, seat.clip_bottom, seat.housing_bottom),
        "housing_wall_ring": ring(seat.housing_width, seat.housing_radius, seat.housing_bottom, seat.cap_bottom),
        "cap_air_box": square(seat.cap_width, seat.cap_bottom, seat.cap_top),
        "cap_wall_ring": square(22, seat.cap_bottom, seat.cap_top).cut(square(20, seat.cap_bottom, seat.cap_top)),
        "upper_slab": square(22, 3, 3.15),
    }
    for hand in ("left", "right"):
        for index, key in enumerate(layout(), start=1):
            yield hand, index, {"marker": marker(key, hand), **{
                name: placing(guard, key, hand) for name, guard in base.items()
            }}


@dataclass
class LocalSources:
    center: cq.Shape
    side: cq.Shape
    stock: cq.Shape
    diagonal: cq.Shape
    baseline_seam: cq.Shape
    restoration_seam: cq.Shape
    cap_protect: cq.Shape
    high_seam_protect: cq.Shape
    low_wire_protect: list
    voids: dict
    details: dict


def low_wire_tiles(routes, common):
    # Exact local route slices drive the conservative XY tiles in the taper checkpoint.
    margin = 0.85
    for index in range(35):
        y0 = -24 + index * 0.6
        y1 = -24 + (index + 1) * 0.6
        slab = box(25, 65, y0 - margin, y1 + margin, -0.3, 3.1)
        slices = [common(route, slab) for route in routes]
        bounds = [shape.BoundingBox() for shape in slices if shape.Solids()]
        if bounds:
            yield box(
                min(b.xmin for b in bounds) - margin,
                max(b.xmax for b in bounds) + margin,
                y0, y1, -0.2, 4.1,
            )


def rebuild_local_sources(bodies, common, cut, fuse, common_volume):
    from cap_well_round import tool as cap_tool
    from case_outer import build as build_stock
    from center_return_native import tool as center_row
    from center_thumb_return_native import tool as center_thumb
    from lower_integration_v9 import layout, placing, variant_tool
    from right_regular_miter_all import make_tool as right_row
    from seam_native import Seam, tool as seam
    from sketch67_native_access import Access67, final_case_source
    from source_battery_corridor import branch, connector, curved
    from source_front_transverse_groove import tool as front_groove
    from thumb_stacked_native import tools as stacked_thumb

    roi = box(*ROI)
    source_seam = seam()
    stock = common(build_stock()[0], roi)
    diagonal = branch()[0]
    groove, method = front_groove()
    if method.get("fillet_edges") != 6 or method.get("chamfer_edges") != 2:
        raise RuntimeError("The authored front groove failed its native fillet/chamfer build")
    access = Access67()
    stack = stacked_thumb("right")[2]
    center_thumb_route = center_thumb()
    center_features = {
        "battery_connector": connector(),
        "battery_curved": curved()[0],
        "battery_diagonal": diagonal,
        "front_groove": groove,
        "sketch67": access.world(final_case_source(access)),
        "center_thumb_return": center_thumb_route,
        "right_thumb_crossover": stack,
        **{f"center_regular_return_{i}": center_row(i) for i in range(3)},
        **{f"right_regular_crossover_{i}": right_row(i)[0] for i in range(3)},
    }
    side_features = {name: center_features[name] for name in ("front_groove", "sketch67")}
    local_bodies = {}
    removed = {}
    for name, features in (("center", center_features), ("right", side_features)):
        region = common(bodies[name], roi)
        intersecting = {label: tool for label, tool in features.items()
                        if common_volume(region, tool) > 1e-8}
        local_bodies[name] = cut(region, *intersecting.values()) if intersecting else region
        if len(local_bodies[name].Solids()) != 1:
            raise RuntimeError(f"Source {name} ROI did not produce one solid")
        removed[name] = {
            "mm3": region.Volume() - local_bodies[name].Volume(),
            "cut_tools": list(intersecting),
        }

    # Clip the center thumb union to the native original center stock. The wide
    # right-side route remains a separate operand for the checkpoint's wire tiles.
    partition = cut(stock, source_seam).Solids()
    if len(partition) != 2:
        raise RuntimeError("The native seam must divide the stock ROI into center and right")
    center_stock = min(partition, key=lambda solid: solid.Center().x)
    thumb_union = fuse(center_thumb_route, stack)
    center_thumb_clipped = common(thumb_union, center_stock)

    # Source void operands for the proposed positive slit restoration and boss.
    # The underlying joint model used exact same-handed V9a negatives for all keys.
    neg = variant_tool(regen=True)
    keys = layout()
    exclusions = dict(center_features)
    exclusions["rounded_cap_wells"] = cap_tool()[0]
    exclusions.update({
        f"right_v9a_key_{index}": placing(neg, key, "right")
        for index, key in enumerate(keys, start=1)
    })
    voids = {}
    for label, shape in exclusions.items():
        clipped = common(shape, roi)
        if clipped.Solids():
            voids[label] = clipped
    cap_protect = placing(box(-11.2, 11.2, -11.2, 11.2, 10, 23.3), keys[20], "right")
    tiles = list(low_wire_tiles((stack, center_thumb_clipped), common))
    return LocalSources(
        local_bodies["center"], local_bodies["right"], stock, diagonal, source_seam,
        seam(Seam(gap=0.2)), cap_protect, station(box(-15, 12, -12, 12, 14.1, 23.2)),
        tiles, voids,
        {
            "roi_world_bounds_mm": ROI,
            "source_material_removed": removed,
            "front_groove": method,
            "wire_tile_count": len(tiles),
            "cap_protect": "recorded right key 21 full-cap box. Untracked protection helper unavailable",
            "scope_limit": "joined42 source parts plus listed features. Later full functional source bodies and original taper STEP unavailable",
        },
    )
