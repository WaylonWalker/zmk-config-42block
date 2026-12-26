"""Separate Macro9 wireless modules, M4 join, cover and service hatch."""
from dataclasses import replace
import sys

import cadquery as cq

from macro9_common import (
    HARDWARE, V22, bounds, box, cover_pilot, cover_station, cut, cylinder,
    deliver_housing_assembly, deliver_part, fuse, intersect, nine_key_stock, overlap, require,
    require_clear, roundtrip, rounded, screw_envelope, single_solid, stock,
)
from plate_m4_recess import PlateRecess, plate_m4_recess

INTERFACE_Z = 11
JOIN_STATIONS = [(-38, 34), (38, 34), (-10, -35), (38, -34)]
SERVICE_STATIONS = {
    "battery-door": [(9, -31.5), (9, 33.5)],
    "bottom-cover": [(-34, 14), (40, -10), (40, 10)],
}


def battery_guards(scratch):
    sys.path.insert(0, str(V22 / "dec26-measured-eemb"))
    from measured_eemb import build

    generated = build()
    pack, clearance, terminal = (
        roundtrip(generated[name], scratch, f"eemb-{name}")
        for name in ("pack", "clearance", "terminal_guard")
    )

    def center(shape):
        bb = shape.BoundingBox()
        return shape.translate((9 - (bb.xmin + bb.xmax) / 2, -(bb.ymin + bb.ymax) / 2, 0.4 - bb.zmin))

    installed_pack = center(pack)
    return {
        "measured-pack": installed_pack,
        "noncompression": center(clearance),
        "terminal": terminal.translate(installed_pack.Center() - pack.Center()),
    }


def hatch(z, height, allowance=0):
    def lobe(width, depth, radius, y):
        return rounded(width + 2 * allowance, depth + 2 * allowance, radius + allowance,
                       z, height, 9, y)

    return single_solid(fuse(
        lobe(36, 50, 3, 0),
        lobe(16.5, 19, 2, 29.6),
        lobe(16.5, 17, 2, -29),
    ).clean(), "battery hatch outline")


def join_modules(top, base, guards):
    # The blind upper pilot and deep lower M4×8 recess are complementary.
    profile = [(0, 10.9), (2.8, 10.9), (2.8, 15.5), (0.05, 18.25), (0, 18.25)]
    pilot = cq.Workplane("XZ").polyline(profile).close().revolve(360, (0, 0), (0, 1)).val()
    screws = []
    stations = []
    for x, y in JOIN_STATIONS:
        lower_tool = plate_m4_recess(PlateRecess(plate_bottom=0, seat_z=7, boss_top=11), (x, y))
        upper_tool = pilot.translate((x, y, 0))
        tool = cq.Compound.makeCompound([lower_tool, upper_tool])
        stock_checks = {
            "lower_stock_missing": cut(cylinder(6, 11, x, y, 0), base).Volume(),
            "upper_stock_missing": cut(cylinder(6, 7.3, x, y, INTERFACE_Z), top).Volume(),
        }
        keepouts = {name: overlap(tool, shape) for name, shape in guards.items()}
        require_clear(stock_checks)
        require_clear(keepouts)
        base = single_solid(cut(base, lower_tool), "deep body join recess")
        top = single_solid(cut(top, upper_tool), "upper body join pilot")
        fastener = screw_envelope(x, y, replace(HARDWARE, seat_z=7))
        driver = cylinder(3.6, 7, x, y, 0)
        clearance = {
            "screw/lower": overlap(fastener, base),
            "screw/upper": overlap(fastener, top),
            "driver/lower": overlap(driver, base),
        }
        require_clear(clearance)
        screws.append(fastener)
        stations.append({
            "xy_mm": [x, y], "stock_mm3": stock_checks, "tool_guard_overlap_mm3": keepouts,
            "clearance_overlap_mm3": clearance,
        })
    return top, base, cq.Compound.makeCompound(screws), stations


def service_panels(top, base, hidden_joins, guards):
    panels = {
        "battery-door": hatch(-2, 2),
        "bottom-cover": single_solid(cut(stock(-2, 2), hatch(-2.1, 2.2, 0.2)), "hatch aperture"),
    }
    screws = []
    stations = []
    upper_half = box(-50, -50, INTERFACE_Z, 100, 100, 10)
    for role, positions in SERVICE_STATIONS.items():
        for x, y in positions:
            pilot = cover_pilot(x, y)
            upper_tool = intersect(pilot, upper_half)
            checks = {
                "lower_stock_missing": cut(cylinder(6, 11, x, y, 0), base).Volume(),
                "upper_pilot_stock_missing": upper_tool.Volume() - overlap(upper_tool, top),
                "pilot/hidden_join": overlap(pilot, hidden_joins),
                **{f"pilot/{name}": overlap(pilot, shape) for name, shape in guards.items()},
            }
            if role == "bottom-cover":
                panel_guard = cylinder(HARDWARE.boss_radius, 2, x, y, -2)
                checks["cover_panel_stock_missing"] = cut(panel_guard, panels[role]).Volume()
            require_clear(checks)
            base = single_solid(cut(base, pilot), "lower service pilot")
            top = single_solid(cut(top, pilot), "upper service pilot finish")
            panels[role] = cover_station(panels[role], x, y)
            screws.append(screw_envelope(x, y))
            stations.append({"role": role, "xy_mm": [x, y], "stock_and_tool_overlap_mm3": checks})
    return top, base, panels, screws, stations


def build(output, scratch):
    guards = battery_guards(scratch)
    pack_cavity = box(-8, -24, -0.1, 34, 48, 11.2)
    rebate = box(-9, -25, 9.5, 36, 50, 1.6)
    barrier = box(-8.8, -24.8, 9.6, 35.6, 49.6, 1)
    guards["barrier-envelope"] = barrier
    bay = box(-44, -42, -0.1, 22, 39, 14.1)

    # The full V9a cutter extends below the local stock floor. Cut the
    # independent key slab at Z0 before moving the slab alone to Z11.
    top = nine_key_stock(scratch, 8.9).translate((0, 0, INTERFACE_Z))
    top = single_solid(cut(top, bay), "upper controller reserve")
    base = single_solid(cut(stock(0, INTERFACE_Z), pack_cavity, rebate, bay), "lower electronics base")
    top = roundtrip(top, scratch, "upper-module")
    base = roundtrip(base, scratch, "lower-module")
    top, base, joins, join_stations = join_modules(top, base, guards)
    top = roundtrip(top, scratch, "upper-module-m4")
    base = roundtrip(base, scratch, "lower-module-m4")
    joins = roundtrip(joins, scratch, "join-screw-envelopes")
    top, base, panels, screws, service_stations = service_panels(top, base, joins, guards)

    parts = {"upper-key-module": top, "lower-electronics-base": base, **panels}
    mating = {
        "upper/base": overlap(top, base),
        "cover/door": overlap(panels["bottom-cover"], panels["battery-door"]),
        "barrier/controller-bay": overlap(barrier, bay),
        **{f"{name}/{label}": overlap(panel, shape) for name, panel in panels.items()
           for label, shape in (("upper", top), ("base", base), ("hidden-joins", joins))},
        **{f"{part}/{guard}": overlap(shape, reserve) for part, shape in parts.items()
           for guard, reserve in guards.items()},
        **{f"barrier/{name}": overlap(barrier, shape) for name, shape in guards.items()
           if name != "barrier-envelope"},
    }
    require_clear(mating)
    terminal_gap = bounds(barrier)[2] - bounds(guards["terminal"])[5]
    require(terminal_gap > 0, "No nominal terminal-to-barrier vertical clearance")
    final_screw_checks = [
        {name: overlap(fastener, shape) for name, shape in (parts | guards | {"hidden-joins": joins}).items()}
        for fastener in screws
    ]
    for clearance in final_screw_checks:
        require_clear(clearance)

    samples = []
    for z in (0, -0.25, -0.5, -1, -2, -4, -8, -15):
        door = panels["battery-door"].translate((0, 0, z))
        clearance = {
            name: overlap(door, target)
            for name, target in ({"base": base, "cover": panels["bottom-cover"], "hidden-joins": joins}
                                 | guards).items()
        }
        require_clear(clearance)
        samples.append({"z_shift_mm": z, "overlap_mm3": clearance})

    part_reports = {
        name: deliver_part(output, name, shape, marker_offset=INTERFACE_Z if name == "upper-key-module" else None)
        for name, shape in parts.items()
    }
    barrier_report = deliver_part(output, "barrier-envelope", barrier)
    return {
        "scope": "Wireless mechanical modules and M4 service panels with a nominal insulating barrier envelope",
        "assembled_external_mm": [92, 84, 31],
        "upper_module_bottom_world_z_mm": INTERFACE_Z,
        "guard_bounds_mm": {name: bounds(shape) for name, shape in guards.items()},
        "terminal_to_barrier_vertical_gap_mm": terminal_gap,
        "m4_join_stations": join_stations,
        "m4_service_stations": service_stations,
        "service_screw_overlap_mm3": final_screw_checks,
        "static_overlap_mm3": mating,
        "door_downward_samples": samples,
        "parts": part_reports | {"barrier-envelope": barrier_report},
        "mechanical_housing_assembly": deliver_housing_assembly(output, part_reports),
    }
