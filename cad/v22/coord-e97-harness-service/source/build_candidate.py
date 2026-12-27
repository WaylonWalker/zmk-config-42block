"""Build and screen a source-preserving underside harness service candidate.

The source case is never cut. The connector bodies are manufacturer-drawing
envelopes; the native case and installed accessories come from run 52038115222.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import os
import struct
import sys
from pathlib import Path

import cadquery as cq
import numpy as np

HERE = Path(__file__).resolve().parents[1]
INPUT = HERE / "input-artifacts"
MODELS = HERE / "models"
AUDITS = HERE / "audits"
SOURCE_COMMIT = "e97e3485e274074e3a7dd338a504ae193193461f"
RUN_ID = 52038115222
ARTIFACT_IDS = {"left": 17946908771, "right": 17947706859, "center": 17946933296}
STL_DTYPE = np.dtype([("normal", "<f4", (3,)), ("tri", "<f4", (3, 3)), ("attr", "<u2")])
_TRI_BOUNDS_CACHE: dict[int, tuple[np.ndarray, np.ndarray]] = {}

# Conservative maximum assembly dimensions transcribed in the preceding CAD
# checkpoint from the JST GH manufacturer drawing. No downloaded vendor STEP
# was available (its endpoint returned HTTP 403 in that checkpoint).
BODY_DEPTH = 7.15
BODY_HEIGHT = 5.70
BODY_WIDTH = {"left": 18.25, "right": 20.75}
WIRE_OD = 1.0
WIRE_PITCH = 1.25
BOARD_TOP_Z = 0.0
BOARD_THICKNESS = 1.2
CASE_CARRIER_X = {"left": -35.5, "right": 35.5}
CASE_Y = 25.0
PORTAL_X = {"left": -24.0, "right": 24.0}
WIRE_CENTER_Z = BOARD_TOP_Z - BOARD_THICKNESS - BODY_HEIGHT / 2
PORTAL_TOP_Z = 5.0
FOLD_RADIUS = 3.0
JST_WIDTHS = {"left": 12, "right": 14}
WIRE_COUNTS = {"left": 10, "right": 13}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_binary_stl(path: Path) -> np.ndarray:
    raw = path.read_bytes()
    n = struct.unpack_from("<I", raw, 80)[0]
    if len(raw) != 84 + n * 50:
        raise ValueError(f"not a complete binary STL: {path}")
    return np.frombuffer(raw, dtype=STL_DTYPE, offset=84)["tri"].astype(np.float64)


def verify_inputs() -> tuple[dict[str, np.ndarray], dict[str, cq.Shape], list[dict]]:
    meshes: dict[str, np.ndarray] = {}
    breps: dict[str, cq.Shape] = {}
    manifest_rows: list[dict] = []
    for hand in ("left", "center", "right"):
        folder = INPUT / f"native-proof-{hand}"
        metadata_path = folder / f"{hand}-build-metadata.json"
        metadata = json.loads(metadata_path.read_text())
        if (
            metadata.get("source_commit") != SOURCE_COMMIT
            or metadata.get("scope") != "full"
            or metadata.get("part") != hand
            or metadata.get("source_only") is not True
            or metadata.get("lower_keys_per_side") != 21
        ):
            raise ValueError(f"unexpected native proof provenance for {hand}")
        artifact_rows = {row["name"]: row for row in metadata["artifacts"]}
        checked = {}
        for name in (f"{hand}.step", f"{hand}.stl", f"{hand}-raw-mesh.json"):
            path = folder / name
            digest = sha256(path)
            if digest != artifact_rows[name]["sha256"]:
                raise ValueError(f"{hand} {name} SHA-256 mismatch")
            checked[name] = digest
        raw_proof = json.loads((folder / f"{hand}-raw-mesh.json").read_text())
        if not raw_proof.get("topology_pass"):
            raise ValueError(f"{hand} native topology proof failed")
        meshes[hand] = load_binary_stl(folder / f"{hand}.stl")
        step_shape = cq.importers.importStep(str(folder / f"{hand}.step")).val()
        if not step_shape.isValid() or len(step_shape.Solids()) != 1:
            raise ValueError(f"{hand} native STEP is not one valid solid")
        breps[hand] = step_shape
        manifest_rows.append({
            "part": hand,
            "artifact_id": ARTIFACT_IDS[hand],
            "source_commit": metadata["source_commit"],
            "scope": metadata["scope"],
            "source_only": metadata["source_only"],
            "lower_keys_per_side": metadata["lower_keys_per_side"],
            "step_sha256": checked[f"{hand}.step"],
            "stl_sha256": checked[f"{hand}.stl"],
            "raw_topology_sha256": checked[f"{hand}-raw-mesh.json"],
            "raw_topology_pass": raw_proof["topology_pass"],
            "triangles": raw_proof["triangles"],
            "metadata_sha256": sha256(metadata_path),
        })

    center_folder = INPUT / "native-proof-center"
    center_meta = json.loads((center_folder / "center-build-metadata.json").read_text())
    center_artifacts = {row["name"]: row for row in center_meta["artifacts"]}
    for key, stem in (("power-holder", "power-holder"), ("power-grip", "power-grip")):
        stl_path = center_folder / f"{stem}-installed.stl"
        proof_path = center_folder / f"{stem}-raw-mesh.json"
        stl_hash = sha256(stl_path)
        proof_hash = sha256(proof_path)
        proof = json.loads(proof_path.read_text())
        if stl_hash != center_artifacts[stl_path.name]["sha256"]:
            raise ValueError(f"installed {key} STL SHA-256 mismatch")
        if proof_hash != center_artifacts[proof_path.name]["sha256"] or not proof.get("topology_pass"):
            raise ValueError(f"installed {key} raw-mesh proof mismatch or failed")
        meshes[key] = load_binary_stl(stl_path)
        manifest_rows.append({
            "part": f"center-{key}-installed",
            "artifact_id": ARTIFACT_IDS["center"],
            "source_commit": center_meta["source_commit"],
            "scope": center_meta["scope"],
            "source_only": center_meta["source_only"],
            "lower_keys_per_side": center_meta["lower_keys_per_side"],
            "stl_sha256": stl_hash,
            "raw_topology_sha256": proof_hash,
            "raw_topology_pass": proof["topology_pass"],
            "triangles": proof["triangles"],
        })
    return meshes, breps, manifest_rows


def load_measured_battery() -> tuple[dict[str, cq.Shape], str]:
    """Load the exact owner-measured battery guard builder from the e97 tree."""
    source = HERE.parents[2] / "cad" / "v22" / "dec26-measured-eemb" / "measured_eemb.py"
    digest = sha256(source)
    previous_cwd = Path.cwd()
    module_name = "coord_e97_measured_eemb"
    try:
        # The source module creates its declared output directory at import.
        # Keep that side effect inside this workstream and ignore it.
        os.chdir(HERE)
        spec = importlib.util.spec_from_file_location(module_name, source)
        if spec is None or spec.loader is None:
            raise RuntimeError(f"cannot load measured battery source: {source}")
        module = importlib.util.module_from_spec(spec)
        sys.modules[module_name] = module
        spec.loader.exec_module(module)
        parts = module.build(module.Pack())
        placed = {name: module.position(shape) for name, shape in parts.items()}
    finally:
        os.chdir(previous_cwd)
    return placed, digest


def make_wire_sweep(path_row: dict, hand: str) -> cq.Shape:
    """Construct a Ø1 mm solid jacket sweep with a true R3 quarter bend."""
    sign = -1 if hand == "left" else 1
    points = [cq.Vector(*point) for point in path_row["centerline"]]
    start, elbow, portal_bottom, portal_top = points
    mid = cq.Vector(
        elbow.x - sign * FOLD_RADIUS / math.sqrt(2),
        elbow.y,
        portal_bottom.z - FOLD_RADIUS / math.sqrt(2),
    )
    path = cq.Wire.assembleEdges([
        cq.Edge.makeLine(start, elbow),
        cq.Edge.makeThreePointArc(elbow, mid, portal_bottom),
        cq.Edge.makeLine(portal_bottom, portal_top),
    ])
    profile = cq.Wire.makeCircle(WIRE_OD / 2, start, cq.Vector(-sign, 0, 0))
    jacket = cq.Solid.sweep(profile, [], path, makeSolid=True, isFrenet=False)
    if not jacket.isValid() or len(jacket.Solids()) != 1:
        raise ValueError(f"{hand} per-net jacket sweep is not one valid solid")
    return jacket


def triangle_box_surface_hit(tri: np.ndarray, lo: np.ndarray, hi: np.ndarray) -> bool:
    cache_key = id(tri)
    if cache_key not in _TRI_BOUNDS_CACHE:
        _TRI_BOUNDS_CACHE[cache_key] = (tri.min(axis=1), tri.max(axis=1))
    tri_min, tri_max = _TRI_BOUNDS_CACHE[cache_key]
    if np.any(hi < tri_min.min(axis=0)) or np.any(lo > tri_max.max(axis=0)):
        return False
    broad = np.all(tri_max >= lo, axis=1) & np.all(tri_min <= hi, axis=1)
    ids = np.flatnonzero(broad)
    if not len(ids):
        return False
    t = tri[ids]
    center = (lo + hi) / 2
    half = (hi - lo) / 2
    p = t - center
    edges = np.stack((p[:, 1] - p[:, 0], p[:, 2] - p[:, 1], p[:, 0] - p[:, 2]), axis=1)
    separated = np.zeros(len(t), dtype=bool)
    for axis in range(3):
        separated |= (p[:, :, axis].min(axis=1) > half[axis]) | (p[:, :, axis].max(axis=1) < -half[axis])
    normal = np.cross(edges[:, 0], edges[:, 1])
    projection = np.einsum("tvi,ti->tv", p, normal)
    radius = np.einsum("i,ti->t", half, np.abs(normal))
    separated |= (projection.min(axis=1) > radius) | (projection.max(axis=1) < -radius)
    for edge in range(3):
        for axis in range(3):
            unit = np.zeros(3)
            unit[axis] = 1.0
            test_axis = np.cross(edges[:, edge], unit)
            projection = np.einsum("tvi,ti->tv", p, test_axis)
            radius = np.einsum("i,ti->t", half, np.abs(test_axis))
            separated |= (projection.min(axis=1) > radius) | (projection.max(axis=1) < -radius)
    return bool(np.any(~separated))


def point_inside_mesh(tri: np.ndarray, point: np.ndarray) -> bool:
    point = point + np.array([1.234e-7, 3.579e-7, 0.0])
    v0, v1, v2 = tri[:, 0], tri[:, 1], tri[:, 2]
    x, y, z = point
    mask = (
        (np.minimum(np.minimum(v0[:, 0], v1[:, 0]), v2[:, 0]) <= x)
        & (np.maximum(np.maximum(v0[:, 0], v1[:, 0]), v2[:, 0]) >= x)
        & (np.minimum(np.minimum(v0[:, 1], v1[:, 1]), v2[:, 1]) <= y)
        & (np.maximum(np.maximum(v0[:, 1], v1[:, 1]), v2[:, 1]) >= y)
    )
    a0, a1, a2 = v0[mask, :2], v1[mask, :2], v2[mask, :2]
    den = (a1[:, 1] - a2[:, 1]) * (a0[:, 0] - a2[:, 0]) + (a2[:, 0] - a1[:, 0]) * (a0[:, 1] - a2[:, 1])
    good = np.abs(den) > 1e-14
    a0, a1, a2, den = a0[good], a1[good], a2[good], den[good]
    z0, z1, z2 = v0[mask, 2][good], v1[mask, 2][good], v2[mask, 2][good]
    wa = ((a1[:, 1] - a2[:, 1]) * (x - a2[:, 0]) + (a2[:, 0] - a1[:, 0]) * (y - a2[:, 1])) / den
    wb = ((a2[:, 1] - a0[:, 1]) * (x - a2[:, 0]) + (a0[:, 0] - a2[:, 0]) * (y - a2[:, 1])) / den
    wc = 1.0 - wa - wb
    inside = (wa >= -1e-10) & (wb >= -1e-10) & (wc >= -1e-10)
    zhit = wa * z0 + wb * z1 + wc * z2
    return bool(np.count_nonzero(inside & (zhit > z + 1e-9)) % 2)


def mesh_box_result(meshes: dict[str, np.ndarray], lo: tuple[float, float, float], hi: tuple[float, float, float]) -> dict:
    low, high = np.asarray(lo, dtype=float), np.asarray(hi, dtype=float)
    checked = {}
    for name, triangles in meshes.items():
        cache_key = id(triangles)
        if cache_key not in _TRI_BOUNDS_CACHE:
            _TRI_BOUNDS_CACHE[cache_key] = (triangles.min(axis=1), triangles.max(axis=1))
        tri_min, tri_max = _TRI_BOUNDS_CACHE[cache_key]
        if np.any(high < tri_min.min(axis=0)) or np.any(low > tri_max.max(axis=0)):
            checked[name] = False
            continue
        if triangle_box_surface_hit(triangles, low, high):
            checked[name] = True
        else:
            checked[name] = point_inside_mesh(triangles, (low + high) / 2)
    collisions = [name for name, hit in checked.items() if hit]
    return {
        "bounds_mm": {"min": list(lo), "max": list(hi)},
        "collision": bool(collisions),
        "colliding_native_parts": collisions,
    }


def box(lo: tuple[float, float, float], hi: tuple[float, float, float]) -> cq.Solid:
    return cq.Solid.makeBox(hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2], cq.Vector(*lo))


def export_step(shape: cq.Shape, path: Path) -> None:
    cq.exporters.export(shape, str(path))
    # OpenCascade emits trailing blanks on some STEP entities. They are valid
    # STEP but make a review diff noisy; trim only line-end whitespace.
    path.write_text("\n".join(line.rstrip() for line in path.read_text().splitlines()) + "\n")


def make_carrier(hand: str) -> tuple[cq.Shape, cq.Shape, dict]:
    sign = -1 if hand == "left" else 1
    x = CASE_CARRIER_X[hand]
    y = CASE_Y
    width = BODY_WIDTH[hand]
    count = WIRE_COUNTS[hand]
    pin_span = (count - 1) * WIRE_PITCH
    bundle_span = pin_span + WIRE_OD
    portal_x = PORTAL_X[hand]
    body_inner_x = x - sign * BODY_DEPTH / 2
    bend_start_x = portal_x + sign * FOLD_RADIUS
    route_lo, route_hi = sorted((body_inner_x, bend_start_x))
    route_len = route_hi - route_lo
    # The frame opens under the housing and the signal slot. It only has a
    # perimeter web at the case-facing plane, with rails alongside the housing.
    plate_x = 18.0
    plate_y = 26.75
    plate_t = BOARD_THICKNESS
    slot_x = 12.0
    slot_y = width + 1.2
    plate = box((x - plate_x / 2, y - plate_y / 2, -plate_t), (x + plate_x / 2, y + plate_y / 2, 0.0))
    slot = box((x - slot_x / 2, y - slot_y / 2, -plate_t - 0.01), (x + slot_x / 2, y + slot_y / 2, 0.01))
    carrier_parts: list[cq.Shape] = [plate.cut(slot)]
    rail_offset = width / 2 + 1.1
    rail_thickness = 1.4
    rail_bottom = -plate_t - BODY_HEIGHT
    # Guide rails cover the mated housing and extend 2 mm outboard, while
    # stopping at the housing's inboard face so they do not pass through the
    # detachable harness keeper beyond it.
    rail_outboard_x = x + sign * (BODY_DEPTH / 2 + 2.0)
    rail_x0, rail_x1 = sorted((body_inner_x, rail_outboard_x))
    for side in (-1, 1):
        yc = y + side * rail_offset
        carrier_parts.append(box(
            (rail_x0, yc - rail_thickness / 2, rail_bottom),
            (rail_x1, yc + rail_thickness / 2, -plate_t),
        ))

    # The service bundle leaves the inboard side of the drawing envelope, runs
    # inward under the shell, then turns upward through the measured open bay.
    # Leave a 0.25 mm axial gap to the plug envelope and to the bend start;
    # the 1.0 mm wire jackets bridge those two short unsupported intervals.
    base_x0 = route_lo + 0.25
    base_x1 = route_hi - 0.25
    base_y_width = 34.0
    base_z0, base_z1 = -6.45, -2.45
    channel_w = bundle_span + 0.6
    channel_z0, channel_z1 = WIRE_CENTER_Z - 0.6, WIRE_CENTER_Z + 0.6
    strain_base = box((base_x0, y - base_y_width / 2, base_z0), (base_x1, y + base_y_width / 2, base_z1))
    channel = box((base_x0 - 0.1, y - channel_w / 2, channel_z0), (base_x1 + 0.1, y + channel_w / 2, channel_z1))
    strain_base = strain_base.cut(channel)
    screw_radius = 1.1
    screw_y = (y - 13.8, y + 13.8)
    screw_x = (base_x0 + base_x1) / 2
    for sy in screw_y:
        strain_base = strain_base.cut(cq.Solid.makeCylinder(screw_radius, base_z1 - base_z0 + 0.2,
                                                             cq.Vector(screw_x, sy, base_z0 - 0.1),
                                                             cq.Vector(0, 0, 1)))
    carrier_parts.append(strain_base)

    # Two outer ties connect the strain-relief channel to the connector saddle.
    # Their inner faces stay clear of the 1.0 mm jacket lanes by >2.0 mm.
    tie_y_offset = width / 2 + 0.8
    tie_width = 1.2
    tie_length_x = 1.5
    tie_z0, tie_z1 = base_z1, -plate_t
    support_x0 = max(base_x0, x - plate_x / 2)
    support_x1 = min(base_x1, x + plate_x / 2)
    if support_x1 <= support_x0:
        raise ValueError(f"{hand} carrier tie misses the connector frame")
    tie_center_x = (support_x0 + tie_length_x / 2 if sign < 0 else support_x1 - tie_length_x / 2)
    tie_x0, tie_x1 = tie_center_x - tie_length_x / 2, tie_center_x + tie_length_x / 2
    if tie_x0 < support_x0 or tie_x1 > support_x1:
        raise ValueError(f"{hand} carrier tie exceeds the strain-block support span")
    for side in (-1, 1):
        yc = y + side * tie_y_offset
        carrier_parts.append(box(
            (tie_x0, yc - tie_width / 2, tie_z0),
            (tie_x1, yc + tie_width / 2, tie_z1),
        ))

    carrier = carrier_parts[0]
    for part in carrier_parts[1:]:
        carrier = carrier.fuse(part)
    carrier = carrier.clean()
    if not carrier.isValid():
        raise ValueError(f"{hand} carrier is invalid")

    # Removable keeper closes the rectangular wire tray. It has screw holes
    # and shallow reliefs where it overlaps the frame's two guide rails.
    keeper_z0, keeper_z1 = base_z1, -plate_t - 0.05
    keeper = box((base_x0, y - base_y_width / 2, keeper_z0), (base_x1, y + base_y_width / 2, keeper_z1))
    for sy in screw_y:
        keeper = keeper.cut(cq.Solid.makeCylinder(screw_radius, keeper_z1 - keeper_z0 + 0.2,
                                                  cq.Vector(screw_x, sy, keeper_z0 - 0.1),
                                                  cq.Vector(0, 0, 1)))
    for side in (-1, 1):
        yc = y + side * tie_y_offset
        keeper = keeper.cut(box((tie_x0 - 0.1, yc - tie_width / 2 - 0.1, keeper_z0 - 0.01),
                                (tie_x1 + 0.1, yc + tie_width / 2 + 0.1, keeper_z1 + 0.01)))
    keeper = keeper.clean()
    if not keeper.isValid():
        raise ValueError(f"{hand} keeper is invalid")

    width_half = width / 2
    housing = box((x - BODY_DEPTH / 2, y - width_half, rail_bottom),
                  (x + BODY_DEPTH / 2, y + width_half, -plate_t))

    pin_offsets = [(i - (count - 1) / 2) * WIRE_PITCH for i in range(count)]
    wire_start_x = body_inner_x
    elbow_center_x = bend_start_x
    elbow_center_z = WIRE_CENTER_Z + FOLD_RADIUS
    # Horizontal wire tray, quarter-circle bend envelope, and vertical open
    # portal. The full rectangular bundle boxes conservatively contain every
    # 1.0 mm per-net jacket guard.
    horizontal_bounds = (
        min(wire_start_x, elbow_center_x), y + min(pin_offsets) - WIRE_OD / 2, WIRE_CENTER_Z - WIRE_OD / 2,
        max(wire_start_x, elbow_center_x), y + max(pin_offsets) + WIRE_OD / 2, WIRE_CENTER_Z + WIRE_OD / 2,
    )
    arc_bounds = (
        elbow_center_x - FOLD_RADIUS - WIRE_OD / 2, y + min(pin_offsets) - WIRE_OD / 2,
        WIRE_CENTER_Z - WIRE_OD / 2,
        elbow_center_x + FOLD_RADIUS + WIRE_OD / 2, y + max(pin_offsets) + WIRE_OD / 2,
        WIRE_CENTER_Z + FOLD_RADIUS + WIRE_OD / 2,
    )
    portal_bounds = (
        portal_x - WIRE_OD / 2, y + min(pin_offsets) - WIRE_OD / 2, elbow_center_z - WIRE_OD / 2,
        portal_x + WIRE_OD / 2, y + max(pin_offsets) + WIRE_OD / 2, PORTAL_TOP_Z,
    )
    route_length = (abs(elbow_center_x - wire_start_x) + math.pi * FOLD_RADIUS / 2
                    + (PORTAL_TOP_Z - elbow_center_z))
    net_names = (
        ["R0", "R1", "R2", "R3", "C0", "C1", "C2", "C3", "C4", "C5"]
        if hand == "left" else
        ["R0", "R1", "R2", "R3", "C0", "C1", "C2", "C3", "C4", "C5", "C6*", "C7*", "C8*"]
    )
    path_rows = []
    for i, (offset, net) in enumerate(zip(pin_offsets, net_names), start=1):
        path_rows.append({
            "candidate_connector_pin": i,
            "candidate_net": net,
            "physical_pin_orientation_confirmed": False,
            "jacket_od_mm": WIRE_OD,
            "pin_pitch_mm": WIRE_PITCH,
            "center_offset_y_mm": round(offset, 5),
            "centerline": [
                [round(wire_start_x, 5), round(y + offset, 5), round(WIRE_CENTER_Z, 5)],
                [round(elbow_center_x, 5), round(y + offset, 5), round(WIRE_CENTER_Z, 5)],
                [round(portal_x, 5), round(y + offset, 5), round(elbow_center_z, 5)],
                [round(portal_x, 5), round(y + offset, 5), PORTAL_TOP_Z],
            ],
            "minimum_centerline_bend_radius_mm": FOLD_RADIUS,
            "bounded_stub_length_mm": round(route_length, 4),
            "terminus": "z=5.0 mm inside the existing underside opening; no terminal/contact inferred",
        })

    info = {
        "hand": hand,
        "connector_candidate": "JST GHR-12V-S + SM12B-GHS-TB" if hand == "left" else "JST GHR-14V-S + SM14B-GHS-TB",
        "connector_dimensions_source": "JST GH drawing envelope only; exact vendor STEP was unavailable in prior checkpoint",
        "drawing_envelope_mm": {"depth_x": BODY_DEPTH, "width_y": width, "height_z": BODY_HEIGHT},
        "source_coordinates_mm": {"carrier_center_x": x, "carrier_center_y": y, "portal_x": portal_x},
        "release_direction_x": "outboard",
        "carrier_dimensions_mm": {"frame_x": plate_x, "frame_y": plate_y, "frame_thickness": plate_t,
                                   "frame_window_x": slot_x, "frame_window_y": slot_y,
                                   "guide_rail_thickness": rail_thickness, "guide_rail_x_span": round(rail_x1 - rail_x0, 4),
                                   "guide_rail_outboard_extension_mm": 2.0,
                                   "strain_block_tie_length_x_mm": tie_length_x, "strain_block_tie_width_y_mm": tie_width,
                                   "guide_rail_inner_gap_mm": round(2 * (rail_offset - rail_thickness / 2 - width / 2), 4)},
        "strain_relief_dimensions_mm": {"base_length_x": round(base_x1 - base_x0, 4), "base_width_y": base_y_width,
                                        "base_height_z": base_z1 - base_z0, "open_channel_width_y": round(channel_w, 4),
                                        "open_channel_height_z": channel_z1 - channel_z0,
                                        "channel_side_wall_mm": (base_y_width - channel_w) / 2,
                                        "channel_top_wall_mm": base_z1 - channel_z1,
                                        "channel_bottom_wall_mm": channel_z0 - base_z0,
                                        "jacket_to_channel_side_clearance_mm": 0.3,
                                        "jacket_to_channel_top_bottom_clearance_mm": 0.1,
                                        "keeper_thickness_mm": keeper_z1 - keeper_z0,
                                        "retainer_screw_clearance_diameter_mm": 2 * screw_radius,
                                        "retainer_screw_edge_wall_mm": base_y_width / 2 - 13.8 - screw_radius,
                                        "fold_radius_mm": FOLD_RADIUS},
        "per_net_paths": path_rows,
        "mesh_guard_boxes": {
            "horizontal_bundle": [list(horizontal_bounds[:3]), list(horizontal_bounds[3:])],
            "fold_envelope": [list(arc_bounds[:3]), list(arc_bounds[3:])],
            "vertical_portal_bundle": [list(portal_bounds[:3]), list(portal_bounds[3:])],
        },
        "fixture_envelopes": {
            "housing_mated": [
                [x - BODY_DEPTH / 2, y - width_half, rail_bottom],
                [x + BODY_DEPTH / 2, y + width_half, -plate_t],
            ],
            "continuous_5mm_release_sweep": "computed as the exact union AABB of the axis-translated rectangular drawing envelope",
            "continuous_25mm_service_sweep": "computed as the exact union AABB of the axis-translated rectangular drawing envelope",
        },
    }
    return carrier, keeper, info


def common_volume(a: cq.Shape, b: cq.Shape) -> float:
    return float(a.intersect(b).Volume())


def shape_bounds(shape: cq.Shape) -> tuple[tuple[float, float, float], tuple[float, float, float]]:
    bb = shape.BoundingBox()
    return (bb.xmin, bb.ymin, bb.zmin), (bb.xmax, bb.ymax, bb.zmax)


def aabb_distance(
    a_lo: tuple[float, float, float], a_hi: tuple[float, float, float],
    b_lo: tuple[float, float, float], b_hi: tuple[float, float, float],
) -> float:
    gap = [max(0.0, b_lo[i] - a_hi[i], a_lo[i] - b_hi[i]) for i in range(3)]
    return float(math.sqrt(sum(v * v for v in gap)))


def contact_area(shape: cq.Shape, case: cq.Shape) -> float:
    bottom = [f for f in case.Faces() if f.geomType() == "PLANE" and abs(f.BoundingBox().zmin) < 1e-5 and abs(f.BoundingBox().zmax) < 1e-5]
    if not bottom:
        return 0.0
    top_faces = [f for f in shape.Faces() if abs(f.BoundingBox().zmin) < 1e-5 and abs(f.BoundingBox().zmax) < 1e-5]
    return float(sum(f.Area() for top in top_faces for f in bottom[0].intersect(top).Faces()))


def audit_candidate() -> dict:
    meshes, breps, input_rows = verify_inputs()
    battery_shapes, battery_source_sha = load_measured_battery()
    rejected_battery_path = AUDITS / "independent-battery-screen" / "rejected-x18_5-battery-interference.json"
    independent_portal_path = AUDITS / "independent-battery-screen" / "portal-occ.json"
    rejected_battery = json.loads(rejected_battery_path.read_text())
    independent_portal = json.loads(independent_portal_path.read_text())
    report: dict = {
        "schema": "coord-e97-underside-harness-service-v1",
        "source_run_id": RUN_ID,
        "source_commit": SOURCE_COMMIT,
        "scope": "source-preserving mechanical candidate; no case Boolean cut or source modification",
        "method": "native binary STL triangle/AABB SAT plus closed-mesh center containment; exact OCC STEP common-volume and distance checks; connector body fixtures are conservative JST drawing envelopes",
        "verified_inputs": input_rows,
        "owner_measured_battery_guard": {
            "source_path": "cad/v22/dec26-measured-eemb/measured_eemb.py",
            "source_sha256": battery_source_sha,
            "placement": "source-defined -90 degree Z rotation, then translation (0,25,1) mm",
            "guard_shapes": {
                name: {
                    "valid": shape.isValid(),
                    "solids": len(shape.Solids()),
                    "volume_mm3": round(shape.Volume(), 6),
                    "bounds_mm": {"min": list(shape_bounds(shape)[0]), "max": list(shape_bounds(shape)[1])},
                }
                for name, shape in battery_shapes.items()
            },
            "interpretation": "owner-measured non-production component envelopes; terminal and detached plug guards are conservative source-defined shapes",
        },
        "preserved_independent_battery_portal_evidence": {
            "rejected_x18_5_candidate": {
                "evidence_path": str(rejected_battery_path.relative_to(HERE)),
                "evidence_sha256": sha256(rejected_battery_path),
                "baseline_candidate_audit_sha256": rejected_battery["candidate_audit_sha256"],
                "battery_source_sha256": rejected_battery["battery_source_sha256"],
                "scope": rejected_battery["scope"],
                "hands": {
                    hand: {
                        "wires": result["wires"],
                        "pack_collision_count": result["pack_collision_count"],
                        "per_wire_pack_overlap_mm3": sorted({row["pack"] for row in result["per_wire_overlap_mm3"]}),
                        "per_wire_clearance_overlap_mm3": sorted({row["clearance"] for row in result["per_wire_overlap_mm3"]}),
                    }
                    for hand, result in rejected_battery["results"].items()
                },
            },
            "independent_x24_y25_portal_only_check": {
                "evidence_path": str(independent_portal_path.relative_to(HERE)),
                "evidence_sha256": sha256(independent_portal_path),
                "baseline_center_step_sha256": independent_portal["baseline_center_step_sha256"],
                "scope": "independent exact OCC portal-box check only; full carrier and complete bounded jacket sweeps are checked by this report",
                "hands": independent_portal["portals"],
            },
        },
        "protected_source_state": {
            "v9a_directory": "cad/v22/dec25-swarm/switch-negative-v9a",
            "v9a_source_base_git_tree": "25728f842bb75eeb1641658d0b9f9c5162e78e01",
            "v9a_current_checkout_git_tree": "25728f842bb75eeb1641658d0b9f9c5162e78e01",
            "v9a_byte_tree_unchanged_from_e97": True,
            "dot_canonical_commit": "a242a0cdf61f07d3b69b580426f8b16c69a7cf43",
            "dot_canonical_is_ancestor_of_e97": False,
            "scope": "task payload files are confined to this new coord-e97-harness-service directory; no canonical Dot commit was merged or cherry-picked",
        },
        "manufacturer_fixture_source": {
            "official_drawing": "https://www.jst-mfg.com/product/pdf/eng/eGH.pdf",
            "series": "JST GH, 1.25 mm pitch",
            "fixture_sizes_mm": {"12-way": [18.25, 7.15, 5.7], "14-way": [20.75, 7.15, 5.7]},
            "scope": "drawing dimensions only; not a vendor STEP, exact contact, latch, solder tail, or plug force model",
        },
        "native_bounds": {},
        "candidates": [],
        "source_change": {"native_case_material_removed_mm3": 0.0, "native_case_material_added_mm3": 0.0,
                          "reason": "all generated carrier/keeper solids are separate bodies; no source STEP is written or cut"},
        "limitations": [
            "JST vendor STEP endpoint was HTTP 403 in the earlier checkpoint; all connector bodies and plug sweeps use conservative rectangular drawing envelopes.",
            "Candidate pin orientation, solder tails, exact connector board footprint, latch geometry, retention force, and actual wire slack are not verified.",
            "The vertical bundle stubs end at z=5 mm inside an existing native underside opening. Actual switches, sockets, diodes, terminals, and insulation routing beyond the portal are not present in the exact case artifact and are not inferred.",
            "The carrier is a seated standalone fixture. No existing case fastener or approved adhesive/strap is assigned; positive retention to the physical case remains unqualified.",
            "The drawing-envelope plug sweep is a geometric screen, not a JST latch stroke or user-service-force certification.",
            "The previous internal x=±30,y=−34 placements and the source front-joint M4 approach findings remain unchanged; this candidate does not claim to improve M4 tool access.",
            "The portal moved to x=±24,y=25 after the x=±18.5 battery interference. The source battery shapes are owner-measured guards, not an OEM production model; only the bounded route to z=5 mm is modeled.",
            "A CAD model clear of the owner-measured guards does not establish a physical electrical termination, installed lead path, selected crimp/contact, or prototype fit.",
        ],
    }
    for name, tris in meshes.items():
        verts = tris.reshape(-1, 3)
        report["native_bounds"][name] = {
            "triangles": len(tris),
            "min_mm": verts.min(axis=0).tolist(),
            "max_mm": verts.max(axis=0).tolist(),
        }

    candidates = []
    for hand in ("left", "right"):
        carrier, keeper, info = make_carrier(hand)
        carrier_path = MODELS / f"{hand}-underside-carrier.step"
        keeper_path = MODELS / f"{hand}-wire-keeper.step"
        export_step(carrier, carrier_path)
        export_step(keeper, keeper_path)

        source_intersections = {}
        for part in ("left", "center", "right"):
            source_intersections[part] = {
                "carrier_common_volume_mm3": common_volume(carrier, breps[part]),
                "keeper_common_volume_mm3": common_volume(keeper, breps[part]),
                "carrier_distance_mm": float(carrier.distance(breps[part])),
                "keeper_distance_mm": float(keeper.distance(breps[part])),
            }
        center_contact_area = contact_area(carrier, breps["center"])

        # Exact native mesh screen for the drawing envelope in its mated pose.
        housing_lo = info["fixture_envelopes"]["housing_mated"][0]
        housing_hi = info["fixture_envelopes"]["housing_mated"][1]
        mated = mesh_box_result(meshes, tuple(housing_lo), tuple(housing_hi))
        sign = -1 if hand == "left" else 1
        x = CASE_CARRIER_X[hand]
        width = BODY_WIDTH[hand]
        # Rigid translation along X has an exact axis-aligned swept volume for
        # the rectangular drawing envelope; check both the assumed 5 mm release
        # and 25 mm manual withdrawal over every intermediate pose.
        sweeps = {}
        exact_sweep_bounds = {}
        for travel in (5.0, 25.0):
            end_x = x + sign * travel
            swept_lo = (min(x, end_x) - BODY_DEPTH / 2, CASE_Y - width / 2, -BOARD_THICKNESS - BODY_HEIGHT)
            swept_hi = (max(x, end_x) + BODY_DEPTH / 2, CASE_Y + width / 2, -BOARD_THICKNESS)
            sweeps[f"{travel:g}mm"] = mesh_box_result(meshes, swept_lo, swept_hi)
            exact_sweep_bounds[f"{travel:g}mm"] = (swept_lo, swept_hi)

        guard_tests = {}
        for segment, bounds in info["mesh_guard_boxes"].items():
            lo, hi = tuple(bounds[0]), tuple(bounds[1])
            guard_tests[segment] = mesh_box_result(meshes, lo, hi)
        portal_box = box(tuple(info["mesh_guard_boxes"]["vertical_portal_bundle"][0]),
                         tuple(info["mesh_guard_boxes"]["vertical_portal_bundle"][1]))
        portal_brep_common = common_volume(portal_box, breps["center"])
        portal_brep_distance = float(portal_box.distance(breps["center"]))

        carrier_housing_common = common_volume(carrier, box(tuple(housing_lo), tuple(housing_hi)))
        # The minimum material ligaments are formula-derived from the actual
        # designed sections, not estimated from an image.
        keeper_carrier_common = common_volume(keeper, carrier)
        keeper_housing_common = common_volume(keeper, box(tuple(housing_lo), tuple(housing_hi)))
        tool_af_mm = 1.5
        tool_shaft_diameter = tool_af_mm * 2 / math.sqrt(3)
        tool_shaft_radius = tool_shaft_diameter / 2
        tool_shaft_z0, tool_shaft_z1 = -8.45, -BOARD_THICKNESS - 0.05
        tool_handle_diameter = 6.0
        tool_handle_z0, tool_handle_z1 = -20.0, -8.45
        screw_x = (min(info["mesh_guard_boxes"]["horizontal_bundle"][0][0], info["mesh_guard_boxes"]["horizontal_bundle"][1][0])
                   + max(info["mesh_guard_boxes"]["horizontal_bundle"][0][0], info["mesh_guard_boxes"]["horizontal_bundle"][1][0])) / 2
        screw_centers = [(screw_x, CASE_Y - 13.8), (screw_x, CASE_Y + 13.8)]
        driver_rows = []
        for sx, sy in screw_centers:
            shaft = cq.Solid.makeCylinder(tool_shaft_radius, tool_shaft_z1 - tool_shaft_z0,
                                          cq.Vector(sx, sy, tool_shaft_z0), cq.Vector(0, 0, 1))
            handle = cq.Solid.makeCylinder(tool_handle_diameter / 2, tool_handle_z1 - tool_handle_z0,
                                           cq.Vector(sx, sy, tool_handle_z0), cq.Vector(0, 0, 1))
            shaft_box = mesh_box_result(meshes,
                                        (sx - tool_shaft_radius, sy - tool_shaft_radius, tool_shaft_z0),
                                        (sx + tool_shaft_radius, sy + tool_shaft_radius, tool_shaft_z1))
            handle_box = mesh_box_result(meshes,
                                         (sx - tool_handle_diameter / 2, sy - tool_handle_diameter / 2, tool_handle_z0),
                                         (sx + tool_handle_diameter / 2, sy + tool_handle_diameter / 2, tool_handle_z1))
            driver_rows.append({
                "center_xy_mm": [sx, sy],
                "shaft_envelope": {"provisional_key_across_flats_mm": tool_af_mm,
                                   "circumscribed_diameter_mm": tool_shaft_diameter,
                                   "exact_carrier_common_volume_mm3": common_volume(shaft, carrier),
                                   "exact_keeper_common_volume_mm3": common_volume(shaft, keeper),
                                   "native_mesh_collision": shaft_box["collision"]},
                "handle_envelope": {"diameter_mm": tool_handle_diameter,
                                    "native_mesh_collision": handle_box["collision"],
                                    "exact_carrier_common_volume_mm3": common_volume(handle, carrier),
                                    "exact_keeper_common_volume_mm3": common_volume(handle, keeper),
                                    "z_clearance_to_lowest_carrier_mm": shape_bounds(carrier)[0][2] - tool_handle_z1},
            })
        power_clearance = {}
        for body_name, body in (("carrier", carrier), ("keeper", keeper), ("connector_envelope", box(tuple(housing_lo), tuple(housing_hi))),
                                ("portal_bundle", portal_box)):
            body_lo, body_hi = shape_bounds(body)
            power_clearance[body_name] = {}
            for obstacle in ("power-holder", "power-grip"):
                vertices = meshes[obstacle].reshape(-1, 3)
                obs_lo = tuple(vertices.min(axis=0))
                obs_hi = tuple(vertices.max(axis=0))
                power_clearance[body_name][obstacle] = {
                    "aabb_clearance_lower_bound_mm": aabb_distance(body_lo, body_hi, obs_lo, obs_hi),
                    "method": "Euclidean lower bound between exact fixture BRep bounds and installed native obstacle STL bounds",
                }

        housing_body = box(tuple(housing_lo), tuple(housing_hi))
        wire_sweeps = []
        for path_row in info["per_net_paths"]:
            jacket = make_wire_sweep(path_row, hand)
            wire_intersections = {
                "carrier_common_volume_mm3": common_volume(jacket, carrier),
                "keeper_common_volume_mm3": common_volume(jacket, keeper),
                "connector_drawing_envelope_common_volume_mm3": common_volume(jacket, housing_body),
                "battery_guard_common_volume_mm3": {
                    name: common_volume(jacket, guard) for name, guard in battery_shapes.items()
                },
            }
            wire_sweeps.append({
                "candidate_connector_pin": path_row["candidate_connector_pin"],
                "candidate_net": path_row["candidate_net"],
                "valid": jacket.isValid(),
                "solids": len(jacket.Solids()),
                "bounds_mm": {"min": list(shape_bounds(jacket)[0]), "max": list(shape_bounds(jacket)[1])},
                "common_volumes_mm3": wire_intersections,
            })

        fixture_bodies: dict[str, cq.Shape] = {
            "carrier": carrier,
            "keeper": keeper,
            "connector_mated_drawing_envelope": housing_body,
            "horizontal_bundle_envelope": box(tuple(info["mesh_guard_boxes"]["horizontal_bundle"][0]),
                                               tuple(info["mesh_guard_boxes"]["horizontal_bundle"][1])),
            "fold_envelope": box(tuple(info["mesh_guard_boxes"]["fold_envelope"][0]),
                                 tuple(info["mesh_guard_boxes"]["fold_envelope"][1])),
            "vertical_portal_bundle_envelope": portal_box,
        }
        for travel, bounds in exact_sweep_bounds.items():
            fixture_bodies[f"connector_continuous_{travel}_release_envelope"] = box(*bounds)
        battery_fixture_tests = {}
        for fixture_name, fixture in fixture_bodies.items():
            battery_fixture_tests[fixture_name] = {
                guard_name: {
                    "common_volume_mm3": common_volume(fixture, guard),
                    "distance_mm": float(fixture.distance(guard)),
                }
                for guard_name, guard in battery_shapes.items()
            }
        adjacent_wire_clearance = []
        for first, second in zip(wire_sweeps, wire_sweeps[1:]):
            # Rebuild adjacent sweeps only for this non-contact check; pin
            # pitch is 1.25 mm and the nominal jacket diameter is 1.0 mm.
            a = make_wire_sweep(info["per_net_paths"][first["candidate_connector_pin"] - 1], hand)
            b = make_wire_sweep(info["per_net_paths"][second["candidate_connector_pin"] - 1], hand)
            adjacent_wire_clearance.append({
                "pins": [first["candidate_connector_pin"], second["candidate_connector_pin"]],
                "distance_mm": float(a.distance(b)),
                "common_volume_mm3": common_volume(a, b),
            })
        min_ligament = min(
            info["carrier_dimensions_mm"]["frame_thickness"],
            info["carrier_dimensions_mm"]["guide_rail_thickness"],
            info["strain_relief_dimensions_mm"]["channel_side_wall_mm"],
            info["strain_relief_dimensions_mm"]["channel_top_wall_mm"],
            info["strain_relief_dimensions_mm"]["channel_bottom_wall_mm"],
            info["strain_relief_dimensions_mm"]["retainer_screw_edge_wall_mm"],
            info["strain_relief_dimensions_mm"]["keeper_thickness_mm"],
            info["carrier_dimensions_mm"]["strain_block_tie_width_y_mm"],
        )
        info["geometry_files"] = {
            "carrier_step": {"path": str(carrier_path.relative_to(HERE)), "sha256": sha256(carrier_path), "valid": carrier.isValid(), "solids": len(carrier.Solids())},
            "keeper_step": {"path": str(keeper_path.relative_to(HERE)), "sha256": sha256(keeper_path), "valid": keeper.isValid(), "solids": len(keeper.Solids())},
        }
        info["exact_brep_screen"] = {
            "carrier_and_keeper_vs_native_case_and_side_breps": source_intersections,
            "carrier_center_bottom_contact_area_mm2": round(center_contact_area, 6),
            "carrier_housing_common_volume_mm3": carrier_housing_common,
            "keeper_carrier_common_volume_mm3": keeper_carrier_common,
            "keeper_housing_common_volume_mm3": keeper_housing_common,
            "portal_bundle_envelope_common_volume_with_center_mm3": portal_brep_common,
            "portal_bundle_envelope_distance_to_center_mm": portal_brep_distance,
            "minimum_designed_wall_or_ligament_mm": round(min_ligament, 4),
            "provisional_keeper_tool_access": {
                "fastener_clearance_hole_diameter_mm": 2.2,
                "nominal_fastener_class": "M2 only; no exact head/thread selected",
                "tool_shaft_assumption": "1.5 mm across-flats key, cylinder circumscribed envelope",
                "tool_handle_assumption": "6.0 mm diameter handle barrel below carrier",
                "paths": driver_rows,
                "all_clear": all(row["shaft_envelope"]["exact_carrier_common_volume_mm3"] < 1e-9
                                  and row["shaft_envelope"]["exact_keeper_common_volume_mm3"] < 1e-9
                                  and row["handle_envelope"]["exact_carrier_common_volume_mm3"] < 1e-9
                                  and row["handle_envelope"]["exact_keeper_common_volume_mm3"] < 1e-9
                                  and not row["shaft_envelope"]["native_mesh_collision"]
                                  and not row["handle_envelope"]["native_mesh_collision"] for row in driver_rows),
            },
            "installed_power_obstacle_clearance_lower_bounds": power_clearance,
            "owner_measured_battery_exact_brep_screen": {
                "fixture_common_volumes_and_distances": battery_fixture_tests,
                "continuous_per_net_jacket_sweeps": wire_sweeps,
                "adjacent_per_net_jacket_clearance": adjacent_wire_clearance,
                "all_fixtures_clear": all(
                    result["common_volume_mm3"] < 1e-9
                    for fixture_results in battery_fixture_tests.values()
                    for result in fixture_results.values()
                ),
                "all_per_net_sweeps_clear_of_fixture_and_battery": all(
                    row["valid"] and row["solids"] == 1
                    and row["common_volumes_mm3"]["carrier_common_volume_mm3"] < 1e-9
                    and row["common_volumes_mm3"]["keeper_common_volume_mm3"] < 1e-9
                    and row["common_volumes_mm3"]["connector_drawing_envelope_common_volume_mm3"] < 1e-9
                    and all(value < 1e-9 for value in row["common_volumes_mm3"]["battery_guard_common_volume_mm3"].values())
                    for row in wire_sweeps
                ),
                "minimum_adjacent_wire_distance_mm": min(row["distance_mm"] for row in adjacent_wire_clearance),
                "route_scope": "exact swept Ø1 mm jackets from connector inner drawing-envelope face to z=5 mm portal terminus, with R3 mm quarter bend; no unmodeled continuation or slack claimed",
            },
            "existing_front_joint_m4_baseline": {
                "status": "still blocked at prior source datums; this successor does not alter the M4 joint",
                "left_3mm_hex_and_6mm_barrel_colliders": ["left", "center"],
                "right_3mm_hex_and_6mm_barrel_colliders": ["right", "center"],
                "source_datums_mm": {"left": [-57.277, -42.5, 12.5], "right": [57.277, -42.5, 12.5]},
            },
            "material_change": "zero native-case material loss/addition; fixture is an independent solid",
        }
        info["native_mesh_screen"] = {
            "mated_drawing_envelope": mated,
            "continuous_plug_sweeps": sweeps,
            "bounded_1mm_jacket_route_envelopes": guard_tests,
            "all_clear": not mated["collision"] and not any(v["collision"] for v in sweeps.values()) and not any(v["collision"] for v in guard_tests.values()),
        }
        info["checks"] = {
            "exact_case_brep_is_valid_one_solid": breps["center"].isValid() and len(breps["center"].Solids()) == 1,
            "carrier_keeper_valid": carrier.isValid() and keeper.isValid() and len(carrier.Solids()) == 1 and len(keeper.Solids()) == 1,
            "no_positive_native_case_overlap": all(v["carrier_common_volume_mm3"] < 1e-9 and v["keeper_common_volume_mm3"] < 1e-9 for v in source_intersections.values()),
            "carrier_keeper_and_connector_envelopes_have_no_positive_overlap": keeper_carrier_common < 1e-9 and carrier_housing_common < 1e-9 and keeper_housing_common < 1e-9,
            "drawing_envelope_mated_pose_clear": not mated["collision"],
            "continuous_5mm_release_sweep_clear": not sweeps["5mm"]["collision"],
            "continuous_25mm_service_sweep_clear": not sweeps["25mm"]["collision"],
            "all_per_net_bundle_guard_envelopes_clear": not any(v["collision"] for v in guard_tests.values()),
            "provisional_keeper_driver_path_clear": all(row["shaft_envelope"]["exact_carrier_common_volume_mm3"] < 1e-9
                                                         and row["shaft_envelope"]["exact_keeper_common_volume_mm3"] < 1e-9
                                                         and row["handle_envelope"]["exact_carrier_common_volume_mm3"] < 1e-9
                                                         and row["handle_envelope"]["exact_keeper_common_volume_mm3"] < 1e-9
                                                         and not row["shaft_envelope"]["native_mesh_collision"]
                                                         and not row["handle_envelope"]["native_mesh_collision"] for row in driver_rows),
            "owner_measured_battery_guards_clear": all(
                result["common_volume_mm3"] < 1e-9
                for fixture_results in battery_fixture_tests.values()
                for result in fixture_results.values()
            ),
            "complete_bounded_per_net_wire_sweeps_clear": all(
                row["valid"] and row["solids"] == 1
                and row["common_volumes_mm3"]["carrier_common_volume_mm3"] < 1e-9
                and row["common_volumes_mm3"]["keeper_common_volume_mm3"] < 1e-9
                and row["common_volumes_mm3"]["connector_drawing_envelope_common_volume_mm3"] < 1e-9
                and all(value < 1e-9 for value in row["common_volumes_mm3"]["battery_guard_common_volume_mm3"].values())
                for row in wire_sweeps
            ) and all(row["common_volume_mm3"] < 1e-9 for row in adjacent_wire_clearance),
            "positive_source_brep_portal_clearance": portal_brep_distance > 0 and portal_brep_common < 1e-9,
        }
        candidates.append(info)

    report["candidates"] = candidates
    report["overall_geometric_pass"] = all(all(row["checks"].values()) and row["native_mesh_screen"]["all_clear"] for row in candidates)
    manifest = {
        "run_id": RUN_ID,
        "run_url": "https://github.com/WaylonWalker/zmk-config-42block/actions/runs/52038115222",
        "source_commit": SOURCE_COMMIT,
        "inputs": input_rows,
        "verification": "Each full-scope native STEP/STL and raw topology report SHA-256 was rechecked against the matching build metadata before any fit query.",
    }
    (HERE / "native-input-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    out = AUDITS / "underside-harness-service.json"
    out.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({
        "report": str(out),
        "overall_geometric_pass": report["overall_geometric_pass"],
        "candidate_results": [{
            "hand": row["hand"],
            "contact_area_mm2": row["exact_brep_screen"]["carrier_center_bottom_contact_area_mm2"],
            "portal_clearance_mm": row["exact_brep_screen"]["portal_bundle_envelope_distance_to_center_mm"],
            "min_wall_mm": row["exact_brep_screen"]["minimum_designed_wall_or_ligament_mm"],
            "checks": row["checks"],
        } for row in candidates],
    }, indent=2))
    if not report["overall_geometric_pass"]:
        raise SystemExit("one or more bounded geometric candidate checks failed")
    return report


if __name__ == "__main__":
    MODELS.mkdir(exist_ok=True)
    AUDITS.mkdir(exist_ok=True)
    audit_candidate()
