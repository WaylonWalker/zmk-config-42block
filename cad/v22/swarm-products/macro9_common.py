"""Source geometry and proof helpers shared by the two Macro9 targets."""
import hashlib
import json
import math
from pathlib import Path
import sys

import cadquery as cq

V22 = Path(__file__).resolve().parents[1]
MACRO15 = V22 / "dec26-macro15-latest-cold-source"
# The source snapshots use bare sibling imports. Put the locked V9a
# directory first so its seat_upper and other cutter modules stay together.
sys.path[:0] = [
    str(folder)
    for folder in (
        V22 / "dec25-swarm/switch-negative-v9a",
        MACRO15,
        MACRO15 / "hardware",
        V22 / "native-proof-ci",
        V22 / "overnight-mesh-qa",
    )
]

from assemble_negative_v9 import build as build_v9a
from audit_stl import audit as audit_vertex_links
from battery import Battery
from door_m4 import Hardware, screw
from macro15 import rounded
from pilot_roof_native import roof_tip_tool
from plate_m4_recess import PlateRecess, plate_m4_recess
from raw_audit import audit as audit_raw
from serial_ops import cut, fuse, intersect

KEY_ROWS = tuple(tuple((x, y) for x in (-10, 9, 28)) for y in (-19, 0, 19))
MARKER_VOLUME = math.pi * 0.025**2 * 0.5
VOLUME_TOL = 1e-5
HARDWARE = Hardware()
BATTERY_DATUM = Battery()


def require(condition, label):
    if not condition:
        raise RuntimeError(label)


def single_solid(shape, label):
    require(shape.isValid() and len(shape.Solids()) == 1, f"Invalid solid: {label}")
    return shape


def box(x, y, z, width, depth, height):
    return cq.Solid.makeBox(width, depth, height, cq.Vector(x, y, z))


def cylinder(radius, height, x, y, z):
    return cq.Solid.makeCylinder(radius, height, cq.Vector(x, y, z))


def bounds(shape):
    bb = shape.BoundingBox()
    return [bb.xmin, bb.ymin, bb.zmin, bb.xmax, bb.ymax, bb.zmax]


def overlap(a, b):
    return intersect(a, b).Volume()


def require_clear(checks, tolerance=VOLUME_TOL):
    for label, volume in checks.items():
        require(math.isfinite(volume) and abs(volume) < tolerance, f"{label}: {volume} mm³")


def roundtrip(shape, scratch, name):
    """Replay the native STEP boundary from the checkpoint in this run."""
    path = scratch / f"{name}.step"
    cq.exporters.export(shape, str(path))
    parsed = cq.importers.importStep(str(path)).val()
    require(parsed.isValid() and len(parsed.Solids()) == len(shape.Solids()), name)
    require(abs(shape.Volume() - parsed.Volume()) < 1e-4, f"{name}: STEP changed volume")
    return parsed


def stock(z, height):
    return rounded(92, 84, 5, z, height)


def nine_key_stock(scratch, well_depth):
    cutter = roundtrip(build_v9a(), scratch, "v9a")
    well = rounded(60, 60, 3, 10.1, well_depth, 9, 0)
    body = single_solid(cut(stock(0, 18), well), "recessed Macro9 stock")
    for index, row in enumerate(KEY_ROWS, 1):
        tools = [cutter.translate((x, y, 0)) for x, y in row]
        body = single_solid(cut(body, *tools), f"V9a row {index}")
        print(f"Cut V9a row {index}/3", flush=True)
    return body


def marker_audit(body, z_offset):
    keys = [xy for row in KEY_ROWS for xy in row]
    marks = [cylinder(0.025, 0.5, x - 0.635, y + 3.81, z_offset + 2.2) for x, y in keys]
    # Associate the retained solid with its source center so a duplicate or
    # misplaced marker cannot pass just by matching count and total volume.
    retained = intersect(body, cq.Compound.makeCompound(marks)).Solids()
    require(len(retained) == len(keys), f"Expected nine markers, found {len(retained)}")
    retained.sort(key=lambda solid: (round(solid.Center().y, 6), solid.Center().x))
    result = []
    for (x, y), solid, expected in zip(keys, retained, marks, strict=True):
        require((solid.Center() - expected.Center()).Length < 1e-6, f"Marker center {(x, y)}")
        volume = solid.Volume()
        require(abs(volume - MARKER_VOLUME) < 1e-10, f"Marker volume {(x, y)}: {volume}")
        result.append({"xy_mm": [x, y], "retained_mm3": volume})
    return result


def cover_pilot(x, y):
    return roof_tip_tool(BATTERY_DATUM, HARDWARE).translate((x, y - BATTERY_DATUM.screw_y, 0))


def cover_station(plate, x, y):
    h = HARDWARE
    boss = cylinder(h.boss_radius, h.boss_top, x, y, 0)
    plate = single_solid(fuse(plate, boss).clean(), "M4 cover boss")
    recess = plate_m4_recess(PlateRecess(h.cover_bottom, h.seat_z, h.boss_top), (x, y))
    return single_solid(cut(plate, recess), "M4 cover recess")


def screw_envelope(x, y, hardware=HARDWARE):
    return screw(BATTERY_DATUM, hardware).translate((x, y - BATTERY_DATUM.screw_y, 0))


def export_raw_stl(path, shape):
    require(shape.exportStl(str(path), 0.025, 0.1), f"STL export: {path.name}")
    raw = audit_raw(path)
    links = audit_vertex_links(path, expected_components=1)
    require(raw["topology_pass"] and links["passed"], f"Raw mesh failed: {path.name}: {raw}, {links}")
    links.pop("input")
    return raw, links


def sha256_file(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def deliver_part(output, name, shape, marker_offset=None):
    """Export assembly-world STEP and direct raw STLs in both poses."""
    print(f"Export and audit {name}", flush=True)
    single_solid(shape, name)
    step = output / f"{name}.step"
    stl = output / f"{name}-RAW.stl"
    world_stl = output / f"{name}-WORLD-RAW.stl"
    cq.exporters.export(shape, str(step))
    delivered = single_solid(cq.importers.importStep(str(step)).val(), name)
    delta = abs(delivered.Volume() - shape.Volume())
    require(delta < 1e-4, f"{name}: STEP changed volume by {delta} mm³")
    print_shape = shape.translate((0, 0, -shape.BoundingBox().zmin))
    raw, links = export_raw_stl(stl, print_shape)
    world_raw, world_links = export_raw_stl(world_stl, shape)
    report = {
        "step": step.name,
        "step_sha256": sha256_file(step),
        "step_bounds_mm": bounds(delivered),
        "step_volume_mm3": delivered.Volume(),
        "step_roundtrip_volume_delta_mm3": delta,
        "raw_stl": stl.name,
        "raw_stl_sha256": links["sha256"],
        "raw_topology": raw,
        "raw_vertex_links": links,
        "world_raw_stl": world_stl.name,
        "world_raw_stl_sha256": world_links["sha256"],
        "world_raw_topology": world_raw,
        "world_raw_vertex_links": world_links,
    }
    if marker_offset is not None:
        report["retained_v9a_markers"] = marker_audit(delivered, marker_offset)
    return report


def deliver_housing_assembly(output, housing_parts):
    """Combine audited, named housing STEP parts at their existing world poses."""
    print("Export and reopen mechanical housing assembly", flush=True)
    title = "Macro9 mechanical housing assembly"
    path = output / "mechanical-housing-assembly.step"
    assembly = cq.Assembly(name=title)
    for name, evidence in housing_parts.items():
        shape = cq.importers.importStep(str(output / evidence["step"])).val()
        assembly.add(single_solid(shape, name), name=name)

    assembly.export(str(path))
    reopened = cq.Assembly.importStep(str(path))
    children = {child.name: child for child in reopened.children}
    require(reopened.name == title, "Housing STEP lost the mechanical assembly name")
    require(len(reopened.children) == len(housing_parts) and children.keys() == housing_parts.keys(),
            "Reopened housing STEP has unexpected part names or count")
    whole = reopened.toCompound()
    solid_count = len(whole.Solids())
    require(whole.isValid() and solid_count == len(housing_parts),
            f"Reopened housing STEP has {solid_count} solids, expected {len(housing_parts)} valid solids")

    reopened_parts = {}
    for name, evidence in housing_parts.items():
        actual = single_solid(children[name].toCompound().moved(reopened.loc), name)
        bbox = bounds(actual)
        error = max(abs(a - b) for a, b in zip(bbox, evidence["step_bounds_mm"], strict=True))
        delta = abs(actual.Volume() - evidence["step_volume_mm3"])
        require(error < 1e-6 and delta < 1e-4, f"{name}: housing STEP changed part bounds or volume")
        reopened_parts[name] = {
            "bounds_mm": bbox,
            "volume_mm3": actual.Volume(),
            "max_bounds_delta_mm": error,
            "volume_delta_mm3": delta,
        }
    return {
        "scope": "Mechanical housing subassembly only in nominal installed pose",
        "excluded": ["controller", "fasteners", "battery", "wiring", "switches", "barrier envelope"],
        "step": path.name,
        "step_sha256": sha256_file(path),
        "expected_solids": len(housing_parts),
        "reopened_solids": solid_count,
        "reopened_parts": reopened_parts,
    }


def write_audit(output, report):
    (output / "audit.json").write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
