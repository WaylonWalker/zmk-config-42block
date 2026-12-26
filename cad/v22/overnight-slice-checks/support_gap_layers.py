"""Measure modeled layer separation in sliced native support-gap coupons.

Input is a Bambu Studio 3MF containing one untranslated-in-Z coupon and
Metadata/plate_1.gcode. The fixture's 28 mm opening and 4.8 mm central support
run parallel to Y. Only nominal layer positions are measured.
"""

import argparse
import hashlib
import json
from pathlib import Path
import re
from xml.etree import ElementTree
from zipfile import ZipFile


WORD = re.compile(r"([XYE])(-?(?:\d+(?:\.\d*)?|\.\d+))")
XML = {"core": "http://schemas.microsoft.com/3dmanufacturing/core/2015/02"}


def measure(project):
    with ZipFile(project) as archive:
        model = ElementTree.fromstring(archive.read("3D/3dmodel.model"))
        items = model.findall("core:build/core:item", XML)
        if len(items) != 1:
            raise ValueError("Expected one printable coupon instance")
        transform = [float(x) for x in items[0].get("transform", "").split()]
        if len(transform) != 12 or transform[:9] != [1, 0, 0, 0, 1, 0, 0, 0, 1] or transform[11] != 0:
            raise ValueError("Coupon must be placed using XY translation only")
        center_x, center_y = transform[9:11]
        gcode = archive.read("Metadata/plate_1.gcode")
    support = set()
    bridge = {}
    layer_z = layer_height = None
    feature = ""
    position = (0.0, 0.0)
    relative_e = False
    absolute_xy = True
    for line in gcode.decode().splitlines():
        if line.startswith("; Z_HEIGHT: "):
            layer_z = float(line.split()[-1])
            feature = ""
        elif line.startswith("; LAYER_HEIGHT: "):
            layer_height = float(line.split()[-1])
        elif line.startswith("; FEATURE: "):
            feature = line.removeprefix("; FEATURE: ")
        op, _, args = line.split(";", 1)[0].strip().partition(" ")
        if op in ("M82", "M83"):
            relative_e = op == "M83"
        elif op in ("G90", "G91"):
            absolute_xy = op == "G90"
        elif op in ("G0", "G1", "G2", "G3", "G92"):
            words = {axis: float(value) for axis, value in WORD.findall(args)}
            end = tuple(
                words.get(axis, old) if absolute_xy or op == "G92" else old + words.get(axis, 0)
                for axis, old in zip("XY", position)
            )
            if (layer_z and feature and feature != "Custom" and "E" in words
                    and words["E"] > 0 and op != "G92" and end != position):
                if not (relative_e and absolute_xy):
                    raise ValueError("Expected relative extrusion and absolute XY for coupon paths")
                if op == "G1" and feature == "Bridge" and (
                    min(position[0], end[0]) < center_x - 14
                    and max(position[0], end[0]) > center_x + 14
                ):
                    bridge.setdefault(layer_z, []).append((abs(end[0] - position[0]), layer_height))
                if all(abs(x - center_x) <= 2.5 and abs(y - center_y) <= 6.7
                       for x, y in (position, end)):
                    support.add(layer_z)
            position = end

    if not bridge:
        raise ValueError("No opening-spanning bridge paths found")
    first_bridge = min(bridge)
    preceding_support = [z for z in support if z < first_bridge]
    if not preceding_support:
        raise ValueError("No central support paths found below the first bridge")
    last_support = max(preceding_support)
    moves = bridge[first_bridge]
    heights = {height for _, height in moves}
    if len(heights) != 1 or None in heights:
        raise ValueError("First bridge layer has inconsistent layer-height metadata")
    bridge_height = heights.pop()
    return {
        "project": project.name,
        "gcode_sha256": hashlib.sha256(gcode).hexdigest(),
        "last_central_support_layer_z_mm": last_support,
        "first_opening_bridge_layer_z_mm": first_bridge,
        "first_bridge_layer_height_mm": bridge_height,
        "nominal_layer_gap_mm": round(first_bridge - bridge_height - last_support, 6),
        "first_layer_opening_spans": len(moves),
        "longest_opening_span_toolpath_dx_mm": round(max(dx for dx, _ in moves), 6),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("projects", type=Path, nargs="+")
    args = parser.parse_args()
    print(json.dumps([measure(project) for project in args.projects], indent=2))


if __name__ == "__main__":
    main()
