"""Near-square USB-only Macro9 case and bottom cover from tracked source."""
from collections import defaultdict
import json
import sys

from macro9_common import (
    V22, bounds, box, cover_pilot, cover_station, cut, cylinder, deliver_housing_assembly, deliver_part,
    intersect, nine_key_stock, overlap, require, require_clear, roundtrip,
    screw_envelope, single_solid, stock,
)
import cadquery as cq


def bay_roof(y0, y1):
    outline = [(-44, 0), (-22, 0), (-22, 11), (-25, 14), (-41, 14), (-44, 11)]
    wire = cq.Wire.makePolygon([cq.Vector(x, y0, z) for x, z in outline], close=True)
    return single_solid(cq.Solid.extrudeLinear(wire, [], cq.Vector(0, y1 - y0, 0)), "USB bay roof")


def reference_controller(scratch):
    sys.path.insert(0, str(V22 / "dec26-nrf-reference13"))
    from nrf_reference_13_position import build, holder_pose

    groups = defaultdict(list)
    for _, shape, material in build():
        groups[material].extend(shape.Solids())

    result = {}
    for material, solids in groups.items():
        placed = holder_pose(cq.Compound.makeCompound(solids))
        placed = roundtrip(placed, scratch, f"ref13-installed-{material}")
        # Macro15 reference13_fit.pose, then original Macro9 shift (+3,+49,0).
        placed = placed.translate((-180, 60, 0)).rotate((0, 0, 0), (0, 0, 1), -90)
        placed = roundtrip(placed.translate((-36, -91, 0)), scratch, f"ref13-macro-{material}")
        result[material] = placed.translate((3, 49, 0))
    return result


def build(output, scratch):
    mounts = [(-38, 34), (35, 36), (-10, -36), (35, -36)]
    body = nine_key_stock(scratch, 8.9)
    body = roundtrip(body, scratch, "nine-key-layout")
    mouth = intersect(bay_roof(-42.2, -39.7), box(-39.5, -42.2, -0.1, 13, 3, 8))
    body = single_solid(cut(body, bay_roof(-40, -3), mouth), "USB access and shoulder bay")
    cover = stock(-2, 2)
    stations = []
    for x, y in mounts:
        missing = cut(cylinder(6, 12, x, y, 0), body).Volume()
        require_clear({f"M4 stock {(x, y)}": missing})
        body = single_solid(cut(body, cover_pilot(x, y)), "USB M4 pilot")
        cover = cover_station(cover, x, y)
        fastener = screw_envelope(x, y)
        checks = {"case": overlap(body, fastener), "cover": overlap(cover, fastener)}
        require_clear(checks)
        stations.append({"xy_mm": [x, y], "missing_stock_mm3": missing, "screw_overlap_mm3": checks})

    crop = intersect(body, box(-46, -42, 0, 24, 40, 15))
    board_groups = reference_controller(scratch)
    historical_bounds = json.loads(
        (V22 / "dec26-macro9-near-square-layout/audit/usb-only-bay14.json").read_text()
    )["source_board_positive_bounds"]
    board = {}
    for name, positive in board_groups.items():
        bbox = bounds(positive)
        old = historical_bounds[name]
        require(max(abs(a - b) for a, b in zip(bbox, [old[i] for i in (0, 2, 4, 1, 3, 5)], strict=True)) < 1e-6,
                f"Reference13 controller pose changed: {name}")
        board[name] = {"bounds_mm": bbox, "case_overlap_mm3": overlap(crop, positive),
                       "cover_overlap_mm3": overlap(cover, positive)}
        require_clear({f"reference13 {name}/{part}": board[name][f"{part}_overlap_mm3"]
                       for part in ("case", "cover")})

    mating = {"case/cover": overlap(body, cover)}
    require_clear(mating)
    parts = {
        "case": deliver_part(output, "case", body, marker_offset=0),
        "bottom-cover": deliver_part(output, "bottom-cover", cover),
    }
    return {
        "scope": "USB-only case and removable bottom cover with four nominal M4×8 stations",
        "assembled_external_mm": [92, 84, 20],
        "reference13_groups": board,
        "m4_stations": stations,
        "static_overlap_mm3": mating,
        "parts": parts,
        "mechanical_housing_assembly": deliver_housing_assembly(output, parts),
    }
