"""Verify the private Mac78 source snapshot with bounded, local checks."""

import argparse
from collections import Counter
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


PITCH = 19.05
MARGIN = 7
ROW_COUNTS = (14, 14, 14, 13, 13, 10)
STABILIZERS = {27: ("delete", 2, 11.9), 54: ("return", 2.25, 11.9),
               55: ("shift", 2.25, 11.9), 72: ("space", 6.25, 50)}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def close(actual, expected, tolerance=1e-8):
    return math.isclose(actual, expected, rel_tol=0, abs_tol=tolerance)


def verify_layout(spec, pitch=PITCH):
    keys = spec["keys"]
    require(close(spec["pitch_mm"], pitch), "unexpected layout pitch")
    require(close(spec["width_mm"], 16 * pitch + 2 * MARGIN), "stock width")
    require(close(spec["depth_mm"], 6 * pitch + 2 * MARGIN), "stock depth")
    require(Counter(k["row"] for k in keys) == dict(enumerate(ROW_COUNTS)),
            "unexpected row population")
    require([k["id"] for k in keys] == list(range(78)), "unexpected key IDs")

    ends = [0] * len(ROW_COUNTS)
    centers = set()
    candidates = {}
    for k in keys:
        row, start, width = k["row"], k["x_u"], k["width_u"]
        center = tuple(k["center_mm"])
        expected = (MARGIN + (start + width / 2) * pitch,
                    MARGIN + (row + 0.5) * pitch)
        require(center not in centers and len(center) == 2 and all(
            close(a, b, 0.000051) for a, b in zip(center, expected)
        ), f"duplicate or incorrect center for key {k['id']}")
        require(width in (1, 1.25, 1.5, 1.75, 2, 2.25, 6.25)
                and ends[row] <= start <= 16 - width and start * 4 % 1 == 0,
                f"overlapping or out-of-stock key {k['id']}")
        require(k["stabilizer_candidate"] is (width >= 2), "incorrect stabilizer flag")
        if k["stabilizer_candidate"]:
            candidates[k["id"]] = (k["label"], width)
        ends[row] = start + width
        centers.add(center)

    require(candidates == {i: info[:2] for i, info in STABILIZERS.items()},
            "unexpected ANSI wide-key stations")
    arrows = {k["label"]: (k["row"], k["x_u"], k["width_u"]) for k in keys
              if k["label"] in ("↑", "←", "↓", "→")}
    require(arrows == {"↑": (4, 14, 1), "←": (5, 13, 1),
                       "↓": (5, 14, 1), "→": (5, 15, 1)}, "incorrect arrow cluster")


def regenerate(mac, scratch, spec):
    # The upstream generator writes next to itself. Run its copy in scratch.
    generator = scratch / "layout.py"
    source = (mac / generator.name).read_text()
    for pitch in (PITCH, 19.15):
        require(source.count("P=19.05;") == 1, "layout pitch declaration changed")
        generator.write_text(source.replace("P=19.05;", f"P={pitch};"))
        subprocess.run([sys.executable, "-B", str(generator)], check=True,
                       stdout=subprocess.DEVNULL)
        fresh = json.loads((scratch / "layout.json").read_text())
        verify_layout(fresh, pitch)
        if pitch == PITCH:
            require(fresh == spec, "regenerated layout differs from snapshot")


def verify_guards(case, spec):
    folder = case / "out-front-wall"
    audit = json.loads((folder / "actual-stabilizer-guard.json").read_text())
    rows = audit["stabilizers"]
    require(len(rows) == 4 and {r["id"] for r in rows} == STABILIZERS.keys(),
            "incomplete stabilizer station audit")
    for r in rows:
        i = r["id"]
        require((r["key"], r["units"], r["offset"]) == STABILIZERS[i],
                f"incorrect stabilizer identity for {i}")
        x, y = spec["keys"][i]["center_mm"]
        require(close(r["xy"][0], x) and close(r["xy"][1], spec["depth_mm"] - y),
                f"incorrect world coordinates for {i}")
        require(r["actual_tool_count"] == 7, f"unexpected relief count for {i}")
        for field in ("seam_overlap_mm3", "own_marker_overlap_mm3"):
            require(len(r[field]) == 7 and all(close(v, 0) for v in r[field]), field)
        for field in ("neighbor_marker_overlap", "neighbor_clip_material_overlap",
                      "neighbor_stab_ledge_intrusion"):
            require(r[field] == [], field)
        for index in range(7):
            require((folder / f"stab-{i:02}-{index}.step").is_file(),
                    f"missing stabilizer tool {i}/{index}")


def verify_coupons(mac, scratch, out):
    import cadquery as cq

    for dirname, name in (("case-native", "wide_cap_native.py"),
                          ("stabilizer-research", "stabilizer_native.py")):
        shutil.copyfile(mac / dirname / name, scratch / name)
    negative = mac.parent / "negative-refinement/v9-final-checkpoint"
    for module in negative.glob("*.py"):
        shutil.copyfile(module, scratch / module.name)
    sys.path.insert(0, str(scratch))
    from assemble_negative_v9 import build as build_negative
    from stabilizer_native import Stabilizer, plate_coupon, raw_audit, solid_coupon
    from wide_cap_native import Wide, build

    for _, units, offset in STABILIZERS.values():
        require(close(Stabilizer(units=units).offset, offset), "housing spacing")
        require(Wide(units=units).stems == [-offset, 0, offset], "receiver spacing")
    for units in (1.25, 1.5, 1.75):
        require(Wide(units=units).stems == [0], "short modifier receiver count")

    def export(name, shape):
        require(shape.isValid() and len(shape.Solids()) == 1 and shape.Volume() > 0,
                f"invalid native BRep for {name}")
        step, stl = out / f"{name}.step", out / f"{name}.stl"
        cq.exporters.export(shape, str(step))
        restored = cq.importers.importStep(str(step)).val()
        require(restored.isValid() and len(restored.Solids()) == 1
                and math.isclose(restored.Volume(), shape.Volume(), rel_tol=1e-6),
                f"STEP roundtrip failed for {name}")
        require(shape.exportStl(str(stl), 0.025, 0.1, relative=False), "STL export failed")
        audit = raw_audit(stl)
        require(audit["pass"], f"raw STL topology failed for {name}: {audit}")
        print(f"{name}: {audit['triangles']} triangles, valid STEP and closed raw STL")

    for units in (2, 6.25):
        export(f"plate-{units:g}u", plate_coupon(Stabilizer(units=units, connected=False)))
    shape, _ = build(Wide(units=2.25))
    export("modifier-2.25u", shape)

    # Probe the V9a topology-only marker at its source datum in the solid coupon.
    shape, _ = solid_coupon(Stabilizer(clearance=0.1, connected=False),
                            build_negative(marker_diameter=0.05))
    marker = cq.Solid.makeCylinder(0.025, 0.5, cq.Vector(-0.635, 3.81, 2.2))
    retained = shape.intersect(marker).Volume()
    require(close(retained, math.pi * 0.025**2 * 0.5), "incorrect V9a marker volume")
    print(f"solid-2u: retained marker {retained:.16f} mm³")
    export("solid-2u", shape)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="private extraction root containing swarm/")
    parser.add_argument("out", type=Path, help="new private output directory")
    parser.add_argument("--coupons", action="store_true", help="run four bounded CAD exports")
    args = parser.parse_args()

    mac = args.source / "swarm/mac-style-wife"
    spec = json.loads((mac / "layout.json").read_text())
    verify_layout(spec)
    verify_guards(mac / "case-native", spec)
    args.out.mkdir(mode=0o700)
    with tempfile.TemporaryDirectory(dir=args.out) as tmp:
        scratch = Path(tmp)
        regenerate(mac, scratch, spec)
        print("78 centers regenerated and pitch perturbation verified; four guard records reconciled")
        if args.coupons:
            verify_coupons(mac, scratch, args.out)


if __name__ == "__main__":
    main()
