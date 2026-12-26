"""Check the two fixed power-lead interfaces against the verified 01B fixture."""

import argparse
from dataclasses import asdict
from itertools import combinations
import json
import math
import os
from pathlib import Path
import platform
import resource
import subprocess
import sys

import cadquery as cq
import numpy as np
import OCP
from OCP.OSD import OSD_ThreadPool

CAD = Path(__file__).resolve().parents[1]
ROOT = CAD.parents[1]
RECOVERY = "c7b72671158e3559565af6817d16e29675121dab"
SERIAL = CAD / "dec26-nrf-sled-serial-mount-supports"
COVER = CAD / "dec26-macro15-reset-cover-capture"
PORT_X = -20.0
APPROACH_BOUNDS = (-60.0, PORT_X, -97.0, -38.0, -10.0, 18.0)
VOLUME_TOL = 1e-6  # mm³ for zero/common material.
REPLAY_TOL = 5e-4  # mm³ for historical BRep intersection controls.
LENGTH_TOL = 1e-6  # mm for bounds, gap and section-center comparisons.
POWER = {"B−": "battery-negative-direct", "Switched B+": "switch-positive-return"}
CONTACTS = {"B-": "battery-negative-direct", "B+": "switch-positive-return",
            "RST": "reset-RST", "GND": "reset-GND"}


def source_inputs():
    """Compare the source consumers with recovery, then load their pinned helpers."""
    sys.path.insert(0, str(CAD / "overnight-nrf-withdrawal"))
    import replay as prior

    hashes = {}

    def record(path):
        rel = str(path.relative_to(ROOT))
        blob = subprocess.check_output(["git", "-C", str(ROOT), "show", f"{RECOVERY}:{rel}"])
        assert blob == path.read_bytes(), f"Changed recovery input: {rel}"
        hashes[rel] = prior.digest(blob)
        return blob

    record(Path(prior.__file__))
    sys.path[:0] = [str(path) for path in (
        prior.REFERENCE, prior.HEADERS, prior.HARNESS / "source", prior.COLD,
        prior.HOLDER, COVER, CAD / "dec26-hardware-family-review/reset-positive",
    )]
    return prior, hashes, record


def load_verified(prior, replay_dir, record):
    """Use the STEP from the clean replay and verify the referenced sources."""
    path = replay_dir / "replay.json"
    replay = json.loads(path.read_bytes())
    assert replay["source_commit"] == prior.BASE
    assert replay["travel_world_z_mm"] == [-10, 0]
    assert replay["numeric_box_padding_mm"] == prior.PADDING
    assert replay["archive_sha256"] == prior.ARCHIVE_SHA256
    assert replay["archive_crop_raw_stl_audit_matches_source"]
    assert replay["raw_stl"]["topology_pass"] and replay["raw_stl"]["triangles"] == 892
    assert replay["raw_stl"]["duplicate_faces"] == 0
    assert len(replay["archive_native_step_comparisons"]) == 8
    assert all(max(row["max_source_minus_step_mm3"], row["max_step_minus_source_mm3"])
               < VOLUME_TOL for row in replay["archive_native_step_comparisons"].values())
    for name, expected in replay["source_sha256"].items():
        assert prior.digest(record(ROOT / name)) == expected, name

    input_hashes = {"replay.json": prior.digest(path.read_bytes())}

    def load_step(relative, expected, solids):
        path = replay_dir / relative
        input_hashes[relative] = prior.digest(path.read_bytes())
        assert input_hashes[relative] == expected, f"Changed replay input: {path}"
        return prior.valid(cq.importers.importStep(str(path)).val(), solids)

    file = "withdrawal-keepout.step"
    keepout = load_step(file, replay["keepout_export_sha256"][file], 1)
    assert abs(keepout.Volume() - replay["keepout_volume_mm3"]) < VOLUME_TOL
    assert np.allclose(prior.bounds(keepout), replay["keepout_bounds_mm"], rtol=0, atol=LENGTH_TOL)
    fixed = {name: load_step(f"recovered/{name}.step", replay["archive_step_sha256"][name],
                             result["solids"])
             for name, result in replay["fixed_obstacles"].items() if name != "solder-tail-guards"}
    return replay, keepout, fixed, input_hashes


def box(bounds):
    x0, x1, y0, y1, z0, z1 = bounds
    return cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, cq.Vector(x0, y0, z0))


def section(shape, plane, origin):
    return cq.Workplane(plane, origin=origin).newObject([shape]).section().val()


def split_at_port(prior, shape, points, radius):
    """The port is a cut through a straight portion of the native swept lead."""
    for p, q in zip(points, points[1:]):
        if min(p[0], q[0]) < PORT_X < max(p[0], q[0]):
            p, q = cq.Vector(*p), cq.Vector(*q)
            center = p + (q - p) * ((PORT_X - p.x) / (q.x - p.x))
            outward = (q - p).normalized()
            if outward.x < 0:
                outward = outward.multiply(-1)
            break
    else:
        raise AssertionError("No straight source span crosses the port")

    approach = prior.valid(shape.intersect(box(APPROACH_BOUNDS)), 1)
    _, xmax, ymin, ymax, zmin, zmax = prior.bounds(shape)
    retained = prior.valid(shape.intersect(box((PORT_X, xmax + 1, ymin - 1, ymax + 1,
                                               zmin - 1, zmax + 1))), 1)
    assert abs(shape.Volume() - approach.Volume() - retained.Volume()) < VOLUME_TOL
    profile = section(shape, "YZ", (PORT_X, 0, 0))
    area = sum(face.Area() for face in profile.Faces())
    assert len(profile.Faces()) == 1
    assert (profile.Center() - center).Length < LENGTH_TOL
    assert abs(area - math.pi * radius ** 2 / outward.x) < VOLUME_TOL
    return approach, retained, {"center_mm": center.toTuple(),
                                "unit_tangent_towards_egress": outward.toTuple(),
                                "cut_profile_area_mm2": area}


def check_mount(prior, case, stations):
    """Probe the native serial pilots and required insert stock in the historical crop."""
    from native_internal_m4_mounts import InternalM4, pilot

    params = InternalM4()
    rows = []
    for station in stations:
        x, y = station["xy"]
        base = cq.Vector(x, y, params.nrf_top)
        outer = cq.Solid.makeCylinder(params.insert_radius + params.guard_wall,
                                      params.insert_length, base)
        inner = cq.Solid.makeCylinder(params.pilot_radius, params.insert_length, base)
        pilot_overlap = prior.common(case, pilot(params, x, y, base.z, params.nrf_insert_depth))
        missing_stock = prior.volume(outer.cut(inner).cut(case))
        assert max(pilot_overlap, missing_stock) < VOLUME_TOL, (x, y, pilot_overlap, missing_stock)
        rows.append({"xy_mm": [x, y], "pilot_overlap_mm3": pilot_overlap,
                     "insert_ring_missing_mm3": missing_stock})
    return rows


def check_contacts(prior, audit, keepout, fixed, tails, native_pins, guards):
    """Require each nominal stripped proxy to touch just its own female metal."""
    from wire_geometry_helper import piece

    reservations = fixed["solder-tail-guards"].Solids()
    joints = {}
    report = {}
    for label, name in CONTACTS.items():
        center = audit["bare_contact"][label]["native_contact_proxy_center"]
        points = audit["paths"][name]["points"]
        lead_end = points[0] if label == "B+" else points[-1]
        tail_index = next(i for i, row in enumerate(tails) if row["xyz"][:2] == center[:2])
        joint = joints[label] = piece(lead_end, center, 0.1275)
        pin = native_pins[tail_index]
        contact = joint.intersect(pin)
        contact_mm3 = prior.volume(contact)
        assert abs(contact_mm3 - audit["bare_contact"][label]["joint_overlaps"]["female-metal"]) < VOLUME_TOL
        outside = prior.volume(contact.cut(reservations[tail_index]))
        assert outside < VOLUME_TOL
        other_metal = [pin for i, pin in enumerate(native_pins) if i != tail_index]
        other_reservations = [guard for i, guard in enumerate(reservations)
                              if i != tail_index]
        obstacles = {
            "other-female-metal": cq.Compound.makeCompound(other_metal),
            "other-tail-reservations": cq.Compound.makeCompound(other_reservations),
            "withdrawal-keepout": keepout,
            **{key: shape for key, shape in fixed.items()
               if key not in {"female-metal", "solder-tail-guards"}},
            **{key: shape for key, shape in guards.items() if key != name},
        }
        overlaps = {key: prior.common(joint, shape) for key, shape in obstacles.items()}
        gaps = {key: joint.distance(shape) for key, shape in obstacles.items()}
        assert max(overlaps.values()) < VOLUME_TOL and min(gaps.values()) > LENGTH_TOL
        assert prior.common(joint, guards[name]) < VOLUME_TOL
        own_gap = joint.distance(guards[name])
        assert own_gap < LENGTH_TOL, (label, own_gap)
        report[label] = {
            "tail": tails[tail_index], "bare_center_mm": center, "jacket_end_mm": lead_end,
            "stripped_length_mm": (cq.Vector(*lead_end) - cq.Vector(*center)).Length,
            "intended_metal_contact_mm3": contact_mm3,
            "intended_contact_outside_source_reservation_mm3": outside,
            "proxy_to_own_jacket_gap_mm": own_gap,
            "other_obstacle_overlap_mm3": overlaps, "other_obstacle_gap_mm": gaps,
        }
    assert all(prior.common(a, b) < VOLUME_TOL and a.distance(b) > LENGTH_TOL
               for a, b in combinations(joints.values(), 2))
    return joints, report


def render(path, case, keepout, guards, joints, fixed, nominal_battery):
    """Plot BRep sections at the terminal, port and battery egress planes."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, (tail_ax, port_ax, battery_ax) = plt.subplots(
        1, 3, figsize=(14, 4.5), gridspec_kw={"width_ratios": [2.2, 1.35, 1]})
    fig.subplots_adjust(left=0.06, right=0.98, top=0.91, bottom=0.27, wspace=0.34)
    colors = {"B−": "#007c78", "Switched B+": "#d47a00"}
    cases = [(case, "Historical case crop", "#596068"),
             (keepout, "01B withdrawal keep-out", "#985769")]
    leads = [(guards[name], label, colors[label]) for label, name in POWER.items()]
    tail_shapes = cases + [
        (fixed["female-metal"], "Stationary female metal", "#3c56a2"),
        (fixed["solder-tail-guards"], "Tail reservations", "#7a69bb"),
        (cq.Compound.makeCompound(list(joints.values())), "Nominal stripped contacts", "#b52e23"),
    ] + leads
    battery_shapes = [
        leads[0], (guards["battery-positive-feed"], "Battery positive feed", "#ad552a"),
        (cq.Compound.makeCompound(nominal_battery), "Nominal Ø0.7 mm jackets", "#555555"),
    ]
    legend = {}
    for ax, plane, origin, axis, shapes in (
        (tail_ax, "XZ", (0, -87.14, 0), "x", tail_shapes),
        (port_ax, "YZ", (PORT_X, 0, 0), "y", leads),
        (battery_ax, "XZ", (0, -67, 0), "x", battery_shapes),
    ):
        for shape, label, color in shapes:
            for edge in section(shape, plane, origin).Edges():
                points, _ = edge.sample(0.001)
                if edge.IsClosed():
                    points.append(points[0])
                artist, = ax.plot([getattr(p, axis) for p in points], [p.z for p in points],
                                  color=color, linestyle="--" if label.startswith("Nominal Ø") else "-")
                legend[label] = artist
        ax.set(xlabel=f"World {axis.upper()} (mm)", ylabel="World Z (mm)", aspect="equal")
        ax.grid(alpha=0.18)
    tail_ax.set(title="Female terminals at Y = −87.14 mm", xlim=(-50, -22), ylim=(-2, 15))
    port_ax.set(title="Egress ports at X = −20 mm", xlim=(-79, -68), ylim=(-2.5, 3.55))
    battery_ax.set(title="Battery egress at Y = −67 mm", xlim=(-12, -9.7), ylim=(0.45, 1.95))
    fig.legend(legend.values(), legend.keys(), loc="lower center", ncols=3,
               fontsize=8, bbox_to_anchor=(0.5, 0.04))
    fig.savefig(path, dpi=160)
    plt.close(fig)


def main():
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verified-replay", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    output = args.output.resolve()
    replay_dir = args.verified_replay.resolve()
    if output.is_relative_to(ROOT) or output.is_relative_to(replay_dir):
        parser.error("Use a separate private output directory outside the checkout and replay.")
    output.mkdir(mode=0o700, parents=True, exist_ok=True)
    os.chdir(output)
    Path("power-harness").mkdir(exist_ok=True)  # Historical helper import uses this scratch parent.
    OSD_ThreadPool.DefaultPool_s().SetNbDefaultThreadsToLaunch(1)
    prior, hashes, record = source_inputs()
    replay, keepout, fixed, replay_hashes = load_verified(prior, replay_dir, record)

    from narrow_merged import Hardware, Narrow, mounts
    from native_internal_m4_mounts import InternalM4
    import nrf_reference_13_position as reference
    from socket_sled_native_v2 import Header, Sled
    from round_header_native_v2 import female_pin
    from wire_geometry_helper import native_path, sweep

    def read(path):
        return json.loads(record(path))

    harness_path = prior.HARNESS / "audit"
    audit = read(harness_path / "mechanical-removable-sled-power-reset-candidate.json")
    tail_rows = read(prior.HEADERS / "actual-solder-tail-guard-map.json")["rows"]
    fit = read(prior.HEADERS / "native-sled-fit-audit.json")
    ref_fit = read(prior.REFERENCE / "reference13-fit.json")
    wire_parts = read(prior.HARNESS / "WIRE-PARTS.json")["owner_confirmed_materials"]
    serial = read(SERIAL / "full-mount-local-equivalence.json")
    full_mount_wire_audit = read(harness_path / "actual-full-mount-power-reset-guard.json")
    reset_motion = read(COVER / "reset-cover-capture-motion.json")
    keeper = read(prior.HEADERS / "keeper-insertion-alternate.json")
    for path in (SERIAL / "full_sled_mount_case_serial.py", SERIAL / "full_sled_mount_guard.py",
                 prior.HARNESS / "source/removable_sled_power_reset_candidate.py",
                 CAD / "dec26-macro15-original-plate-recess/source/macro15_original_recess_successor.py",
                 COVER / "reset_capture_motion_proof.py", COVER / "RESET-CAPTURE-README.md"):
        record(path)
    for module in tuple(sys.modules.values()):
        if (file := getattr(module, "__file__", None)) and Path(file).resolve().is_relative_to(CAD):
            path = Path(file).resolve()
            if path.parent != Path(__file__).resolve().parent:
                record(path)

    h = Header(mating_face_gap=0.75)
    assert asdict(h) == fit["header_params"] and asdict(Sled()) == fit["native_sled_params"]
    assert len(tail_rows) == h.positions * len(h.xs)
    pins = []
    fixed["solder-tail-guards"] = []
    for row in tail_rows:
        x, y, z = row["xyz"]
        assert x == h.xs[row["row"]] and y == h.ys[row["index"]]
        assert np.allclose(row["tail_z"], [h.female_top, h.tail_tip], rtol=0, atol=LENGTH_TOL)
        z0, z1 = row["guard_z"]
        assert abs((z0 + z1) / 2 - z) < LENGTH_TOL
        pins.append(female_pin(h, x, y))
        fixed["solder-tail-guards"].append(cq.Solid.makeCylinder(
            row["guard_d_mm"] / 2, z1 - z0, cq.Vector(x, y, z0)))
    # Match the individual source pins to the verified metal STEP before contact attribution.
    prior.compare_step(replay_dir / "recovered/female-metal.step", pins)
    case = fixed["sled-M4-reinforced-case-crop"]
    mount_checks = check_mount(prior, case, fit["candidate_mounts"])
    fixed["solder-tail-guards"] = cq.Compound.makeCompound(fixed["solder-tail-guards"])

    radius = wire_parts["flexible_insulated_lead"]["mechanical_guard_OD_mm"] / 2
    nominal_radius = wire_parts["flexible_insulated_lead"]["CAD_assumed_insulated_OD_mm"] / 2
    assert 2 * radius == replay["historical_insulated_guard_diameter_mm"]
    guards, wires = {}, {}
    for name, path in audit["paths"].items():
        wire, radii = native_path(path["points"], 2.0)
        assert abs(wire.Length() - path["native_length_mm"]) < LENGTH_TOL
        assert abs(min(radii) - path["min_radius_mm"]) < LENGTH_TOL
        wires[name], guards[name] = wire, prior.valid(sweep(wire, radius), 1)
        common = prior.common(keepout, guards[name])
        assert abs(common - replay["historical_leads"][name]["keepout_overlap_mm3"]) < REPLAY_TOL
        if name not in POWER.values():
            assert common < VOLUME_TOL

    pairs = {}
    for (name, a), (other, b) in combinations(guards.items(), 2):
        common, gap = prior.common(a, b), a.distance(b)
        assert common < VOLUME_TOL, (name, other, common, gap)
        pairs[f"{name} / {other}"] = {"overlap_mm3": common, "surface_gap_mm": gap}

    battery_pair = ("battery-positive-feed", "battery-negative-direct")
    battery_guard_gap = pairs[" / ".join(battery_pair)]["surface_gap_mm"]
    assert battery_guard_gap < LENGTH_TOL
    nominal_battery = [prior.valid(sweep(wires[name], nominal_radius), 1) for name in battery_pair]
    battery_nominal_gap = nominal_battery[0].distance(nominal_battery[1])
    assert abs(battery_nominal_gap - 0.1) < LENGTH_TOL
    print(f"Battery egress: guard gap {battery_guard_gap:.6f} mm, "
          f"nominal jacket gap {battery_nominal_gap:.6f} mm", flush=True)

    joints, contacts = check_contacts(prior, audit, keepout, fixed, tail_rows, pins, guards)
    ref_labels = {tuple(row["xy_mm"]): row["label"] for row in ref_fit["pad_proxy_centers"]}
    expected_labels = {"B-": "B−/GND", "B+": "B+", "RST": "RESET", "GND": "GND"}
    for label, contact in contacts.items():
        identity = ref_labels[tuple(contact["bare_center_mm"][:2])]
        assert identity == expected_labels[label], (label, identity)
        contact["source_reference_pad_label"] = identity

    board_parts = {name: (reference.holder_pose(shape).translate((-180, 60, 0))
                          .rotate((0, 0, 0), (0, 0, 1), -90).translate((-36, -91, 0)))
                   for name, shape, group in reference.build()
                   if group == "pcb" or name == "midmount-USB-C-shell"}
    pcb = board_parts["matte-black-PCB"]
    usb = board_parts["midmount-USB-C-shell"]
    assert np.allclose(prior.bounds(pcb), replay["pcb_dielectric_installed_bounds_mm"],
                       rtol=0, atol=LENGTH_TOL)
    results = {}
    exports = {}
    for label, name in POWER.items():
        points = audit["paths"][name]["points"]
        approach, retained, port = split_at_port(prior, guards[name], points, radius)
        common = prior.common(keepout, approach)
        assert common > 1 and abs(common - replay["historical_leads"][name]["keepout_overlap_mm3"]) < REPLAY_TOL
        retained_common, retained_gap = prior.common(keepout, retained), retained.distance(keepout)
        assert retained_common < VOLUME_TOL and retained_gap > LENGTH_TOL
        pcb_pose_common = {dz: prior.common(pcb.translate((0, 0, float(dz))), approach)
                           for dz in replay["historical_leads"][name]["pcb_sample_overlap_mm3"]}
        assert all(abs(common_mm3 - replay["historical_leads"][name]["pcb_sample_overlap_mm3"][dz])
                   < REPLAY_TOL for dz, common_mm3 in pcb_pose_common.items())
        nominal = prior.common(keepout, sweep(wires[name], nominal_radius))
        assert nominal > 1
        stationary = {key: prior.common(approach, shape) for key, shape in fixed.items()}
        assert max(stationary.values()) < VOLUME_TOL, (label, stationary)
        results[label] = {
            "port": port, "source_egress_terminal_mm": points[0 if label == "B−" else -1],
            "historical_approach_keepout_overlap_mm3": common,
            "historical_nominal_jacket_keepout_overlap_mm3": nominal,
            "historical_approach_pcb_pose_overlap_mm3": pcb_pose_common,
            "retained_egress_keepout_overlap_mm3": retained_common,
            "retained_egress_keepout_gap_mm": retained_gap,
            "historical_approach_fixed_overlap_mm3": stationary,
        }
        exports[f"{name}-historical-approach"] = approach
        exports[f"{name}-retained-egress"] = retained
        print(f"{label}: approach {common:.6f} mm³, egress gap {retained_gap:.6f} mm", flush=True)

    exports.update({"stationary-fixture": cq.Compound.makeCompound(list(fixed.values())),
                    "nominal-stripped-contacts": cq.Compound.makeCompound(list(joints.values()))})
    output_hashes = {}
    for name, shape in exports.items():
        path = output / f"{name}.step"
        cq.exporters.export(shape, str(path))
        output_hashes[path.name] = prior.digest(path.read_bytes())
    image = output / "fixture-sections.png"
    render(image, case, keepout, guards, joints, fixed, nominal_battery)
    output_hashes[image.name] = prior.digest(image.read_bytes())

    hw = Hardware()
    report = {
        "status": "Diagnostic verified. Routed assembly blocked.",
        "source_commit": RECOVERY, "source_sha256": hashes,
        "verified_replay": str(replay_dir), "verified_replay_sha256": replay_hashes,
        "versions": {"python": platform.python_version(), "cadquery": cq.__version__,
                     "ocp": OCP.__version__, "numpy": np.__version__},
        "approach_bounds_mm": APPROACH_BOUNDS,
        "travel_world_z_mm": replay["travel_world_z_mm"],
        "fixed_bounds_mm": {name: prior.bounds(shape) for name, shape in fixed.items()},
        "serial_mount": {"axes_xy_mm": [row["xy"] for row in fit["candidate_mounts"]],
                         "parameters": asdict(InternalM4()), "historical_equivalence": serial,
                         "historical_crop_mount_checks": mount_checks,
                         "historical_full_mount_harness_audit": full_mount_wire_audit},
        "cover": {"panel_world_z_mm": [hw.cover_bottom, 0], "m4_axes_xy_mm": mounts(Narrow()),
                  "m4_seat_and_boss_z_mm": [hw.seat_z, hw.boss_top],
                  "harness_cover": "original-plate-recess-successor/bottom-cover.step",
                  "harness_cover_reset_opening_d_mm": 12.8,
                  "local_sled_fit_cover": "internal-m4-native-candidate/reset-cover-positive-capture.step",
                  "capture_reset_center_xy_mm": [-5, -80.5],
                  "capture_reset_access_d_mm": 2 * InternalM4().reset_cover_button_r,
                  "capture_reset_entry_chamfer_mm": InternalM4().reset_cover_entry_chamfer,
                  "capture_probe_samples": reset_motion["tool_approach"]},
        "service": {"usb_shell_world_bounds_mm": prior.bounds(usb), "usb_shell_outward": [0, -1, 0],
                    "pcb_pad_fit_reference": ref_fit["scope"],
                    "keeper_sampled_insertion": keeper},
        "wire": wire_parts["flexible_insulated_lead"],
        "battery_egress_insulation": {"guard_gap_mm": battery_guard_gap,
                                     "nominal_jacket_gap_mm": battery_nominal_gap,
                                     "tolerance_budget_verified": False},
        "approaches": results, "bare_contacts": contacts, "guard_pairs": pairs,
        "numerical_gates": {"volume_mm3": VOLUME_TOL, "replay_volume_mm3": REPLAY_TOL,
                            "length_mm": LENGTH_TOL},
        "required_evidence": [
            "Serial-mount body crop or matching STEP with signed material equivalence in this region",
            "Specified original or capture cover, door, locator, screws and tools in service poses",
            "Local pack, switch, retained leads and detachable matrix clearance envelopes",
            "USB plug and cable envelope, cover/board release trajectory and hand/tool access",
            "Measured maximum jacket and solder, minimum installed bend radius, and retained slack",
            "A positive tolerance budget and pin identities on the actual hardware",
        ],
        "peak_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "outputs_sha256": output_hashes,
    }
    (output / "diagnostic.json").write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    main()
