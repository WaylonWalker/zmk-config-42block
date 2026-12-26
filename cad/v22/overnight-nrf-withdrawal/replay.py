"""Build the native Macro15 withdrawal keep-out and replay the historical lead failures."""

import argparse
from dataclasses import asdict
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import resource
from struct import iter_unpack
import subprocess
import sys
from zipfile import ZipFile

import cadquery as cq
import numpy as np
import OCP
from OCP.OSD import OSD_ThreadPool


BASE = "7943b6cb7523f977fca008e6e2e74c3a9dc71219"
ARCHIVE_SHA256 = "a5b293ea2f72d1ce8100d325d23e252e9853b4914da191350b9a2314e03661b8"
STROKE = 10.0
PADDING = 0.001  # Numerical margin in mm, independent of physical tolerances.
START = Path(__file__).resolve().parent
CAD = START.parent
ROOT = CAD.parent.parent
REFERENCE = CAD / "dec26-nrf-reference13"
HEADERS = CAD / "dec26-nrf-four-strip-sled"
HARNESS = CAD / "dec26-macro15-removable-sled-power-reset"
COLD = CAD / "dec26-macro15-latest-cold-source"
HOLDER = CAD / "dec26-hardware-family-review/right-controller-positive"
ARCHIVE_PREFIX = "out-capture-gap-v2/"
ROUTES = {"battery-negative-direct": (7.7983, 14.8080),
          "switch-positive-return": (3.8767, 6.6891)}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def pinned(path):
    relative = str(path.relative_to(ROOT))
    blob = subprocess.check_output(["git", "-C", str(ROOT), "show", f"{BASE}:{relative}"])
    if path.read_bytes() != blob:
        raise ValueError(f"Source differs from {BASE}: {relative}")
    return blob


def bounds(shape):
    b = shape.BoundingBox()
    return [b.xmin, b.xmax, b.ymin, b.ymax, b.zmin, b.zmax]


def volume(shape):
    return sum(s.Volume() for s in shape.Solids())


def valid(shape, count):
    assert shape.isValid() and len(shape.Solids()) == count
    assert all(s.Volume() > 0 for s in shape.Solids())
    return shape


def common(a, b):
    aa, bb = bounds(a), bounds(b)
    if any(aa[i + 1] < bb[i] or bb[i + 1] < aa[i] for i in (0, 2, 4)):
        return 0.0
    return volume(a.intersect(b))


def swept_box(shape):
    box = bounds(shape)
    low = [box[i] - PADDING for i in (0, 2, 4)]
    high = [box[i] + PADDING for i in (1, 3, 5)]
    low[2] -= STROKE
    # At every dz in [-STROKE, 0], XY is fixed and the translated Z
    # interval is contained in [installed_zmin - STROKE, installed_zmax].
    return cq.Solid.makeBox(*(b - a for a, b in zip(low, high)), cq.Vector(*low))


def compare_step(path, source_solids):
    restored = valid(cq.importers.importStep(str(path)).val(), len(source_solids))
    # Sorting by bounds matches the spaced parts independently of STEP entity order.
    def order(solid):
        return tuple(round(v, 6) for v in bounds(solid))

    errors = []
    for original, imported in zip(sorted(source_solids, key=order),
                                  sorted(restored.Solids(), key=order)):
        error = max(abs(a - b) for a, b in zip(bounds(original), bounds(imported)))
        differences = [volume(original.cut(imported)), volume(imported.cut(original))]
        assert error < 1e-6 and max(differences) < 1e-5, (path.name, error, differences)
        errors.append((error, *differences))
    return dict(solids=len(source_solids), max_bounds_delta_mm=max(e[0] for e in errors),
                max_source_minus_step_mm3=max(e[1] for e in errors),
                max_step_minus_source_mm3=max(e[2] for e in errors))


def recover(archive_path, output):
    assert digest(archive_path.read_bytes()) == ARCHIVE_SHA256, "Review ZIP SHA-256 mismatch"
    recovered = output / "recovered"
    recovered.mkdir(exist_ok=True)
    with ZipFile(archive_path) as archive:
        assert archive.testzip() is None
        compared = {}
        for member in archive.namelist():
            local = HEADERS / Path(member).name
            if local.suffix not in {".py", ".json", ".md"}:
                continue
            if not local.is_file():
                compared[member] = "archive-only"
                continue
            source = pinned(local)
            payload = archive.read(member)
            if local.name == "SLED-README.md":
                assert source.startswith(payload)
                compared[member] = "archive is a prefix of the pinned README"
            else:
                assert payload == source, member
                compared[member] = "byte-identical"
        files = {}
        for stem in ("male-housing", "male-metal", "female-housing", "female-metal",
                     "sled-main-native-direct", "sled-keeper-native-direct",
                     "sled-M4--47", "sled-M4--25", "sled-M4-reinforced-case-crop"):
            name = stem + ".step"
            path = recovered / name
            path.write_bytes(archive.read(ARCHIVE_PREFIX + name))
            files[stem] = path
        raw_crop = "sled-M4-reinforced-case-crop.stl"
        (recovered / raw_crop).write_bytes(archive.read(ARCHIVE_PREFIX + raw_crop))
    return files, compared


def render_sections(path, keepout, pcb, crop, clashes):
    """Plot XZ sections of the actual BRep at a Y inside each collision witness."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D

    fig, axes = plt.subplots(1, 2, figsize=(11, 5.5), sharey=True)
    fig.subplots_adjust(top=0.9, bottom=0.24, left=0.08, right=0.98, wspace=0.13)
    legend = None
    labels = {"battery-negative-direct": "B−", "switch-positive-return": "Switched B+"}
    for ax, name in zip(axes, ROUTES):
        guard, hit = clashes[name]
        y = max(hit.Solids(), key=lambda solid: solid.Volume()).Center().y
        legend = []
        for shape, label, color in (
            (crop, "Historical case crop", "#777777"),
            (keepout, "Withdrawal keep-out", "#008594"),
            (pcb, "PCB at −2.5 mm", "#3151b0"),
            (guard, "Historical insulated guard", "#b57200"),
            (hit, "PCB–guard intersection", "#c11f39"),
        ):
            section = cq.Workplane("XZ", origin=(0, y, 0)).newObject([shape]).section().val()
            for edge in section.Edges():
                points, _ = edge.sample(0.02)
                ax.plot([p.x for p in points], [p.z for p in points], color=color)
            legend.append(Line2D([], [], color=color, label=label))
        ax.set(title=f"{labels[name]} at world Y = {y:.2f} mm", xlabel="World X (mm)",
               xlim=(-51, -21), ylim=(-9, 14), aspect="equal")
        ax.grid(alpha=0.2)
    axes[0].set_ylabel("World Z (mm)")
    fig.legend(handles=legend, loc="lower center", bbox_to_anchor=(0.5, 0.03), ncols=3)
    fig.savefig(path, dpi=160)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    archive_path = args.archive.resolve()
    output = args.output.resolve()
    if output.is_relative_to(ROOT):
        parser.error("Use a private output directory outside the checkout.")
    output.mkdir(parents=True, exist_ok=True, mode=0o700)
    files, compared = recover(archive_path, output)
    OSD_ThreadPool.DefaultPool_s().SetNbDefaultThreadsToLaunch(1)

    # The historical wire helper creates a relative directory on import.
    os.chdir(output)
    Path("power-harness").mkdir(exist_ok=True)
    sys.dont_write_bytecode = True
    sys.path[:0] = [str(p) for p in (REFERENCE, HEADERS, HARNESS / "source", COLD, HOLDER)]
    route_audit = HARNESS / "audit/mechanical-removable-sled-power-reset-candidate.json"
    source_inputs = [
        REFERENCE / "nrf_reference_13_position.py", REFERENCE / "reference13_fit.py",
        REFERENCE / "reference13-fit.json", HEADERS / "round_header_native_v2.py",
        HEADERS / "socket_sled_native_v2.py", HEADERS / "native-headers-audit.json",
        HEADERS / "actual-solder-tail-guard-map.json", HEADERS / "native-sled-fit-audit.json",
        HARNESS / "source/wire_geometry_helper.py", route_audit, COLD / "narrow_merged.py",
        COLD / "plate_m4_recess.py", COLD / "m4_shcs.py", COLD / "raw_mesh_audit_vector.py",
        HOLDER / "positive_v4_fit.py", HOLDER / "positive_holder.py",
    ]
    hashes = {str(p.relative_to(ROOT)): digest(pinned(p)) for p in source_inputs}
    import nrf_reference_13_position as reference
    from m4_shcs import M4, positive, pose
    from raw_mesh_audit_vector import audit
    from socket_sled_native_v2 import Header, Sled, build, core_and_keeper
    from wire_geometry_helper import native_path, sweep
    for module in tuple(sys.modules.values()):
        file = getattr(module, "__file__", None)
        if file and (path := Path(file).resolve()).is_relative_to(CAD) and path.parent != START:
            hashes[str(path.relative_to(ROOT))] = digest(pinned(path))

    board = {}
    pcb = None
    for name, shape, group in reference.build():
        installed = (reference.holder_pose(shape).translate((-180, 60, 0))
                     .rotate((0, 0, 0), (0, 0, 1), -90).translate((-36, -91, 0)))
        board[name] = installed
        if group == "pcb":
            pcb = valid(installed, 1)
    expected = json.loads((REFERENCE / "reference13-fit.json").read_text())
    assert np.allclose(bounds(pcb), expected["parts"]["pcb"]["bounds"], rtol=0, atol=1e-8)
    header = Header(mating_face_gap=0.75)
    archived_header = json.loads((HEADERS / "native-headers-audit.json").read_text())
    assert asdict(header) == archived_header["params"]
    headers = build(header)
    fixed = {name: solids for name, solids in headers.items() if name.startswith("female")}
    moving = {"populated-reference13": cq.Compound.makeCompound(list(board.values()))}
    moving.update({f"{group}-{i:02}": solid
                   for group in ("male-housing", "male-metal")
                   for i, solid in enumerate(headers[group])})
    assert len(headers["male-housing"]) == 2 and len(headers["male-metal"]) == 26
    assert len(moving["populated-reference13"].Solids()) == len(board)
    fit_audit = json.loads((HEADERS / "native-sled-fit-audit.json").read_text())
    installed = cq.Compound.makeCompound(list(moving.values()))
    assert np.allclose(bounds(installed), fit_audit["bounds"]["board_male"], rtol=0, atol=1e-6)

    archive_checks = {group: compare_step(files[group], solids)
                      for group, solids in headers.items()}
    sled = Sled()
    main_frame, keeper, _ = core_and_keeper(header, sled)
    fixed.update({"sled-main-native-direct": [main_frame], "sled-keeper-native-direct": [keeper]})
    screw = positive(M4())
    for x in (-47, -25):
        fixed[f"sled-M4-{x}"] = [pose(screw, (x, sled.mount_y, sled.mount_seat), (0, 0, 1))]
    for group, solids in fixed.items():
        if group not in archive_checks:
            archive_checks[group] = compare_step(files[group], solids)
    tail_map = json.loads((HEADERS / "actual-solder-tail-guard-map.json").read_text())["rows"]
    assert len(tail_map) == 26
    fixed["solder-tail-guards"] = [
        cq.Solid.makeCylinder(row["guard_d_mm"] / 2, row["guard_z"][1] - row["guard_z"][0],
                              cq.Vector(*row["xyz"][:2], row["guard_z"][0]))
        for row in tail_map
    ]
    crop = "sled-M4-reinforced-case-crop"
    fixed[crop] = [valid(cq.importers.importStep(str(files[crop])).val(), 1)]
    crop_stl = files[crop].with_suffix(".stl")
    crop_audit = audit(crop_stl)
    for key, target in fit_audit["new_case_crop_raw"].items():
        assert (math.isclose(crop_audit[key], target, abs_tol=1e-6)
                if key == "mesh_signed_volume_mm3" else crop_audit[key] == target), key
    print("Archive native parts verified. Historical case crop loaded.", flush=True)

    boxes = {name: swept_box(solids) for name, solids in moving.items()}
    board_box, *strip_boxes = boxes.values()
    keepout = valid(board_box.fuse(*strip_boxes).clean(), 1)
    for name, box in boxes.items():
        assert volume(box.cut(keepout)) < 1e-6, name
    step = output / "withdrawal-keepout.step"
    cq.exporters.export(keepout, str(step))
    roundtrip = compare_step(step, [keepout])
    stl = output / "withdrawal-keepout-RAW-REVIEW.stl"
    assert keepout.exportStl(str(stl), 0.025, 0.1, relative=False)
    raw = audit(stl)
    assert raw["topology_pass"]
    faces = {
        tuple(sorted((record[3:6], record[6:9], record[9:12])))
        for record in iter_unpack("<12fH", stl.read_bytes()[84:])
    }
    raw["duplicate_faces"] = raw["triangles"] - len(faces)
    assert raw["duplicate_faces"] == 0

    paths = json.loads(route_audit.read_text())["paths"]
    leads = {}
    clashes = {}
    for name, path in paths.items():
        wire, radii = native_path(path["points"], 2.0)
        assert math.isclose(wire.Length(), path["native_length_mm"], abs_tol=1e-8)
        assert math.isclose(min(radii), path["min_radius_mm"], abs_tol=1e-8)
        guard = valid(sweep(wire, 0.4), 1)
        overlap = common(keepout, guard)
        poses = [0, -2.1, -2.5, -10]
        samples = {dz: common(pcb.translate((0, 0, dz)), guard) for dz in poses}
        leads[name] = dict(keepout_overlap_mm3=overlap, pcb_sample_overlap_mm3=samples,
                           minimum_bend_radius_mm=min(radii), length_mm=wire.Length(),
                           points_mm=path["points"])
        if name in ROUTES:
            assert overlap > 1
            assert all(abs(samples[dz] - target) < 0.0005
                       for dz, target in zip((-2.1, -2.5), ROUTES[name]))
            collision = pcb.translate((0, 0, -2.5)).intersect(guard)
            clashes[name] = (guard, collision)
            cq.exporters.export(collision, str(output / f"{name}-pcb-collision.step"))
        print(f"{name}: keep-out common {overlap:.6f} mm³", flush=True)

    sections = output / "historical-collisions-section.png"
    render_sections(sections, keepout, pcb.translate((0, 0, -2.5)), fixed[crop][0], clashes)

    report = {
        "source_commit": BASE,
        "versions": {"python": platform.python_version(), "cadquery": cq.__version__,
                     "ocp": OCP.__version__, "numpy": np.__version__},
        "source_sha256": hashes, "archive_sha256": ARCHIVE_SHA256,
        "archive_source_comparisons": compared,
        "archive_step_sha256": {name: digest(p.read_bytes()) for name, p in files.items()},
        "archive_native_step_comparisons": archive_checks,
        "archive_crop_raw_stl_sha256": digest(crop_stl.read_bytes()),
        "archive_crop_raw_stl_audit_matches_source": True,
        "archive_crop_scope": "Historical reinforced local crop. No fresh source equivalence.",
        "travel_world_z_mm": [-STROKE, 0], "numeric_box_padding_mm": PADDING,
        "pcb_dielectric_installed_bounds_mm": bounds(pcb),
        "populated_reference13_solid_count": len(board),
        "component_swept_boxes_mm": {name: bounds(box) for name, box in boxes.items()},
        "keepout_bounds_mm": bounds(keepout), "keepout_volume_mm3": volume(keepout),
        "step_roundtrip": roundtrip, "raw_stl": raw,
        "keepout_export_sha256": {p.name: digest(p.read_bytes()) for p in (step, stl)},
        "historical_insulated_guard_diameter_mm": 0.8, "historical_leads": leads,
        "fixed_obstacles": {
            name: {"solids": len(solids),
                   "keepout_overlap_mm3": sum(common(keepout, s) for s in solids)}
            for name, solids in fixed.items()
        },
        "peak_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "route_status": "Blocked pending same-assembly obstacles, service exit, and physical dimensions.",
    }
    (output / "replay.json").write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    main()
