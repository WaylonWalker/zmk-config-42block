"""Bounded native-mesh packaging and service-motion screen for the GH harness.

The source meshes are exact STEP-derived full-42 native proof outputs.  The
connector and tool fixtures are conservative drawing envelopes, not contact,
electrical, or purchased-driver geometry.  No source geometry is modified.
"""
from __future__ import annotations

import json
import hashlib
import struct
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
INPUT = HERE / "input-artifacts"
OUT = HERE / "native-screen-report.json"
DTYPE = np.dtype([("normal", "<f4", (3,)), ("tri", "<f4", (3, 3)), ("attr", "<u2")])


def load_stl(path: Path) -> np.ndarray:
    raw = path.read_bytes()
    n = struct.unpack_from("<I", raw, 80)[0]
    if len(raw) != 84 + n * 50:
        raise ValueError(f"not an exact binary STL: {path}")
    return np.frombuffer(raw, dtype=DTYPE, offset=84)["tri"].astype(np.float64)


def _tri_box_surface_hit(tri: np.ndarray, lo: np.ndarray, hi: np.ndarray) -> tuple[bool, int | None]:
    """Akenine-Möller triangle/AABB SAT; returns first intersecting triangle."""
    # Cheap broad phase first; exact in-box face overlap is checked below.
    broad = np.all(tri.max(axis=1) >= lo, axis=1) & np.all(tri.min(axis=1) <= hi, axis=1)
    ids = np.flatnonzero(broad)
    if not len(ids):
        return False, None
    t = tri[ids]
    c = (lo + hi) / 2
    h = (hi - lo) / 2
    p = t - c
    e = np.stack((p[:, 1] - p[:, 0], p[:, 2] - p[:, 1], p[:, 0] - p[:, 2]), axis=1)
    separated = np.zeros(len(t), dtype=bool)

    # Box face normals.
    for axis in range(3):
        separated |= (p[:, :, axis].min(axis=1) > h[axis]) | (p[:, :, axis].max(axis=1) < -h[axis])

    # Triangle plane normal.
    normal = np.cross(e[:, 0], e[:, 1])
    proj = np.einsum("tvi,ti->tv", p, normal)
    radius = np.einsum("i,ti->t", h, np.abs(normal))
    separated |= (proj.min(axis=1) > radius) | (proj.max(axis=1) < -radius)

    # Nine edge x box-axis SAT directions.
    for edge in range(3):
        for axis in range(3):
            unit = np.zeros(3)
            unit[axis] = 1.0
            a = np.cross(e[:, edge], unit)
            proj = np.einsum("tvi,ti->tv", p, a)
            radius = np.einsum("i,ti->t", h, np.abs(a))
            separated |= (proj.min(axis=1) > radius) | (proj.max(axis=1) < -radius)

    hit = np.flatnonzero(~separated)
    if len(hit):
        return True, int(ids[hit[0]])
    return False, None


def _inside_mesh(tri: np.ndarray, point: np.ndarray) -> bool:
    """Odd/even vertical ray test, prefiltered in the XY projection."""
    # Tiny deterministic jitter keeps the ray away from common source-grid edges.
    px, py, pz = point + np.array([1.234e-7, 3.579e-7, 0.0])
    v0, v1, v2 = tri[:, 0], tri[:, 1], tri[:, 2]
    mask = (
        (np.minimum(np.minimum(v0[:, 0], v1[:, 0]), v2[:, 0]) <= px)
        & (np.maximum(np.maximum(v0[:, 0], v1[:, 0]), v2[:, 0]) >= px)
        & (np.minimum(np.minimum(v0[:, 1], v1[:, 1]), v2[:, 1]) <= py)
        & (np.maximum(np.maximum(v0[:, 1], v1[:, 1]), v2[:, 1]) >= py)
    )
    q0, q1, q2 = v0[mask, :2], v1[mask, :2], v2[mask, :2]
    den = (q1[:, 1] - q2[:, 1]) * (q0[:, 0] - q2[:, 0]) + (q2[:, 0] - q1[:, 0]) * (q0[:, 1] - q2[:, 1])
    valid = np.abs(den) > 1e-14
    q0, q1, q2, den = q0[valid], q1[valid], q2[valid], den[valid]
    z0, z1, z2 = v0[mask, 2][valid], v1[mask, 2][valid], v2[mask, 2][valid]
    a = ((q1[:, 1] - q2[:, 1]) * (px - q2[:, 0]) + (q2[:, 0] - q1[:, 0]) * (py - q2[:, 1])) / den
    b = ((q2[:, 1] - q0[:, 1]) * (px - q2[:, 0]) + (q0[:, 0] - q2[:, 0]) * (py - q2[:, 1])) / den
    c = 1.0 - a - b
    inside = (a >= -1e-10) & (b >= -1e-10) & (c >= -1e-10)
    zhit = a * z0 + b * z1 + c * z2
    crossings = np.count_nonzero(inside & (zhit > pz + 1e-9))
    return int(crossings) % 2 == 1


def box_hit(tri: np.ndarray, lo: np.ndarray, hi: np.ndarray) -> dict:
    surface, index = _tri_box_surface_hit(tri, lo, hi)
    if surface:
        return {"collision": True, "reason": "triangle/AABB SAT surface intersection", "triangle_index": index}
    center_inside = _inside_mesh(tri, (lo + hi) / 2)
    return {
        "collision": center_inside,
        "reason": "box center inside closed native mesh" if center_inside else "separated from native mesh surface",
        "triangle_index": None,
    }


def make_meshes() -> tuple[dict[str, np.ndarray], list[dict]]:
    meshes = {}
    input_rows = []
    artifact_ids = {"left": 17946908771, "right": 17947706859, "center": 17946933296}
    expected_source = "e97e3485e274074e3a7dd338a504ae193193461f"
    for hand in ("left", "center", "right"):
        folder = INPUT / f"native-proof-{hand}"
        meta = json.loads((folder / f"{hand}-build-metadata.json").read_text())
        if (
            meta.get("source_commit") != expected_source
            or meta.get("scope") != "full"
            or meta.get("part") != hand
            or meta.get("source_only") is not True
            or meta.get("lower_keys_per_side") != 21
        ):
            raise ValueError(f"wrong native proof provenance for {hand}: {meta}")
        names = {row["name"]: row for row in meta["artifacts"]}
        stl_path = folder / f"{hand}.stl"
        expected_hash = names[stl_path.name]["sha256"]
        actual_hash = hashlib.sha256(stl_path.read_bytes()).hexdigest()
        if actual_hash != expected_hash:
            raise ValueError(f"{hand} STL hash mismatch: {actual_hash} != {expected_hash}")
        step_path = folder / f"{hand}.step"
        step_expected = names[step_path.name]["sha256"]
        step_actual = hashlib.sha256(step_path.read_bytes()).hexdigest()
        if step_actual != step_expected:
            raise ValueError(f"{hand} STEP hash mismatch: {step_actual} != {step_expected}")
        raw_proof_path = folder / f"{hand}-raw-mesh.json"
        raw_proof = json.loads(raw_proof_path.read_text())
        raw_expected = names[raw_proof_path.name]["sha256"]
        raw_actual = hashlib.sha256(raw_proof_path.read_bytes()).hexdigest()
        if raw_actual != raw_expected or not raw_proof.get("topology_pass"):
            raise ValueError(f"{hand} raw topology proof mismatch or failed gate")
        input_rows.append({
            "part": hand,
            "artifact_id": artifact_ids[hand],
            "source_commit": meta["source_commit"],
            "scope": meta["scope"],
            "source_only": meta["source_only"],
            "lower_keys_per_side": meta["lower_keys_per_side"],
            "native_step": {"path": str(step_path.relative_to(HERE)), "sha256": step_actual},
            "native_stl": {"path": str(stl_path.relative_to(HERE)), "sha256": actual_hash},
            "raw_mesh_proof": {
                "path": str(raw_proof_path.relative_to(HERE)),
                "sha256": raw_actual,
                "topology_pass": raw_proof["topology_pass"],
                "triangles": raw_proof["triangles"],
            },
            "build_metadata_sha256": hashlib.sha256((folder / f"{hand}-build-metadata.json").read_bytes()).hexdigest(),
        })
        meshes[hand] = load_stl(stl_path)
    # Include the source-native positive power holder and grip installed in
    # world coordinates, as separate obstacles beside the center shell.
    center_dir = INPUT / "native-proof-center"
    center_meta = json.loads((center_dir / "center-build-metadata.json").read_text())
    if (
        center_meta.get("source_commit") != expected_source
        or center_meta.get("scope") != "full"
        or center_meta.get("source_only") is not True
        or center_meta.get("lower_keys_per_side") != 21
    ):
        raise ValueError(f"wrong center accessory provenance: {center_meta}")
    center_names = {row["name"]: row for row in center_meta["artifacts"]}
    for key, stem in (("power-holder", "power-holder"), ("power-grip", "power-grip")):
        stl_path = center_dir / f"{stem}-installed.stl"
        proof_path = center_dir / f"{stem}-raw-mesh.json"
        stl_hash = hashlib.sha256(stl_path.read_bytes()).hexdigest()
        proof_hash = hashlib.sha256(proof_path.read_bytes()).hexdigest()
        proof = json.loads(proof_path.read_text())
        if stl_hash != center_names[stl_path.name]["sha256"]:
            raise ValueError(f"{key} installed STL hash mismatch")
        if proof_hash != center_names[proof_path.name]["sha256"] or not proof.get("topology_pass"):
            raise ValueError(f"{key} raw topology proof mismatch or failed gate")
        input_rows.append({
            "part": f"center-{key}-installed",
            "artifact_id": 17946933296,
            "source_commit": center_meta["source_commit"],
            "scope": center_meta["scope"],
            "source_only": center_meta["source_only"],
            "lower_keys_per_side": center_meta["lower_keys_per_side"],
            "native_stl": {"path": str(stl_path.relative_to(HERE)), "sha256": stl_hash},
            "raw_mesh_proof": {
                "path": str(proof_path.relative_to(HERE)),
                "sha256": proof_hash,
                "topology_pass": proof["topology_pass"],
                "triangles": proof["triangles"],
            },
        })
        meshes[key] = load_stl(stl_path)
    return meshes, input_rows


def test_box(
    meshes: dict[str, np.ndarray],
    label: str,
    lo: tuple[float, float, float],
    hi: tuple[float, float, float],
    parts: tuple[str, ...] | None = None,
) -> dict:
    if parts is None:
        parts = tuple(meshes)
    box_lo, box_hi = np.array(lo, dtype=float), np.array(hi, dtype=float)
    hits = {name: box_hit(meshes[name], box_lo, box_hi) for name in parts}
    collisions = [name for name, result in hits.items() if result["collision"]]
    return {"fixture": label, "bounds_mm": {"min": list(lo), "max": list(hi)}, "collision": bool(collisions), "colliding_native_parts": collisions, "part_checks": hits}


def main() -> None:
    meshes, inputs = make_meshes()
    report = {
        "schema": "coord-e97-native-harness-screen-v1",
        "source": "GitHub Actions Native Porta John CAD proof run 52038115222, exact e97e3485e274074e3a7dd338a504ae193193461f; full scope artifacts",
        "verified_source_artifacts": inputs,
        "method": "exact binary native STL facet coordinates for case shells and installed center power holder/grip; vectorized triangle/AABB separating-axis surface test plus closed-mesh odd/even center-ray containment; connector/tool drawing-envelope fixtures only",
        "connector_envelope_source": {
            "manufacturer": "J.S.T. Mfg. Co., Ltd., GH series",
            "official_drawing": "https://www.jst-mfg.com/product/pdf/eng/eGH.pdf",
            "official_product_page": "https://www.jst-mfg.com/product/index.php?lang=2&series=105",
            "candidate_left": {"housing": "GHR-12V-S", "header": "SM12B-GHS-TB", "housing_width_mm": 16.25, "header_width_mm": 18.25},
            "candidate_right": {"housing": "GHR-14V-S", "header": "SM14B-GHS-TB", "housing_width_mm": 18.75, "header_width_mm": 20.75},
            "shared_envelope_mm": {"depth": 7.15, "width": 20.75, "height": 5.7},
            "drawing_pitch_mm": 1.25,
            "wire_insulation_diameter_range_mm": [0.76, 1.0],
            "fixture_scope": "maximum rectangular assembly envelope from vendor housing/header drawings; not imported vendor STEP and no contact geometry claim",
        },
        "bounds": {},
        "fixtures": [],
        "limitations": [
            "Connector fixtures use manufacturer overall dimension envelopes; no contact or solder-tail shape is modeled.",
            "No physical switch/socket/diode ownership or board-specific positive terminals are inferred.",
            "Mesh collision screen does not establish physical fit, strain relief force, electrical continuity, or printable support quality.",
            "The M4 tool is a bounded hex-shank envelope; exact purchased driver and insert assembly geometry are unknown.",
        ],
    }
    for hand, mesh in meshes.items():
        v = mesh.reshape(-1, 3)
        report["bounds"][hand] = {
            "triangles": len(mesh),
            "min_mm": v.min(axis=0).tolist(),
            "max_mm": v.max(axis=0).tolist(),
        }

    # Provisional two-carrier anchors from bf9752d: center x ±30, y −34.
    # Cable release directions point outboard.  Envelopes use selected 12/14
    # header widths, 7.15 mm side-entry depth, and 5.7 mm housing height.
    depth = 7.15
    height = 5.70
    centers = {"left": -30.0, "right": 30.0}
    width_by_hand = {"left": 18.25, "right": 20.75}
    y_center = -34.0
    board_w, board_d, board_t = 26.75, 12.0, 1.6
    # Screen the anchored first bay at low z, then continue the bare envelope
    # vertically to z=15.2 to check whether simply lifting it escapes stock.
    # The passive carrier/keeper are only proposed at the five lower poses.
    for z_board in (0.8, 1.6, 2.4, 3.2, 4.0, 4.8, 5.6, 6.4, 7.2, 8.0, 8.8, 9.6, 10.4, 11.2, 12.0, 12.8, 13.6, 14.4, 15.2):
        for hand, x in centers.items():
            width = width_by_hand[hand]
            body_lo = (x - depth / 2, y_center - width / 2, z_board + board_t)
            body_hi = (x + depth / 2, y_center + width / 2, z_board + board_t + height)
            circuit = 12 if hand == "left" else 14
            center_obstacles = ("center", "power-holder", "power-grip")
            report["fixtures"].append(test_box(meshes, f"{hand}-{circuit}way-vendor-envelope-z{z_board:g}", body_lo, body_hi, center_obstacles))
            if z_board <= 4.0:
                direction = -1 if hand == "left" else 1
                board_lo = (x - board_d / 2, y_center - board_w / 2, z_board)
                board_hi = (x + board_d / 2, y_center + board_w / 2, z_board + board_t)
                report["fixtures"].append(test_box(meshes, f"{hand}-passive-carrier-26.75x12x1.6-z{z_board:g}", board_lo, board_hi, center_obstacles))
                # A 3 mm deep removable keeper / clamp envelope, sized to the
                # signal bundle plus 2 mm margin.
                wire_count = 13 if hand == "right" else 10
                bundle_w = (wire_count - 1) * 1.25 + 1.0 + 2.0
                clamp_x0 = x + direction * 5.0
                clamp_x1 = x + direction * 8.0
                clamp_lo = (min(clamp_x0, clamp_x1), y_center - bundle_w / 2, z_board + board_t + 0.5)
                clamp_hi = (max(clamp_x0, clamp_x1), y_center + bundle_w / 2, z_board + board_t + 4.5)
                report["fixtures"].append(test_box(meshes, f"{hand}-keeper-strain-relief-z{z_board:g}", clamp_lo, clamp_hi, center_obstacles))

    # A source-preserving M4 driver approach fixture at the front joint datum
    # from the prospective coordinate plan.  A 3 mm M4 hex key is bounded by
    # its 3.46 mm corner diameter; the 6 mm guide is a separate conservative
    # hand-tool barrel screen, not a claimed tool model.
    for hand, x in (("left", -57.277), ("right", 57.277)):
        y, z = -42.5, 12.5
        for diameter, label in ((3.46, "m4-3mm-hex-blade"), (6.0, "m4-6mm-tool-barrel")):
            half = diameter / 2
            report["fixtures"].append(test_box(meshes, f"{hand}-{label}-approach", (x - half, y - half, z), (x + half, y + half, 23.0), (hand, "center", "power-holder", "power-grip")))

    # Outboard lead-run corridor, 10/13 discrete 1.0 mm jacket guards at 1.25
    # mm pitch, from the connector-side mouth to the nominal seam.  The mesh
    # test will show whether any of these candidate straight paths cross stock.
    for hand, x in centers.items():
        direction = -1 if hand == "left" else 1
        count = 13 if hand == "right" else 10
        parts = (hand, "center", "power-holder", "power-grip")
        for z_board in (1.6,):
            z_wire = z_board + board_t + height / 2
            pin_offsets = [(i - (count - 1) / 2) * 1.25 for i in range(count)]
            wire_results = []
            for index, dy in enumerate(pin_offsets, start=1):
                xa, xb = x + direction * (depth / 2 + 0.5), x + direction * 25.0
                lo = (min(xa, xb) - 0.5, y_center + dy - 0.5, z_wire - 0.5)
                hi = (max(xa, xb) + 0.5, y_center + dy + 0.5, z_wire + 0.5)
                wire_results.append(test_box(meshes, f"{hand}-signal-{index:02d}-jacket-guard-z{z_board:g}", lo, hi, parts))
            report["fixtures"].append({
                "fixture": f"{hand}-{count}-wire-straight-outboard-bundle-z{z_board:g}",
                "wire_count": count,
                "wire_pitch_mm": 1.25,
                "wire_guard_od_mm": 1.0,
                "individual_wire_checks": wire_results,
                "collision": any(r["collision"] for r in wire_results),
                "colliding_wire_ids": [r["fixture"].split("-")[2] for r in wire_results if r["collision"]],
            })

    # Five-millimetre assumed release stroke from mated pose, followed by a
    # longer manual withdrawal screen to the nominal seam station.  This tests
    # the moving full housing envelope against the three native case meshes;
    # it does not claim JST latch stroke or cable flexibility.
    for hand, x in centers.items():
        direction = -1 if hand == "left" else 1
        width = width_by_hand[hand]
        parts = (hand, "center", "power-holder", "power-grip")
        for z_board in (1.6,):
            start_center_z = z_board + board_t + height / 2
            sample_rows = []
            for travel in (0, 1, 2, 3, 4, 5, 10, 15, 20, 25):
                cx = x + direction * travel
                lo = (cx - depth / 2, y_center - width / 2, start_center_z - height / 2)
                hi = (cx + depth / 2, y_center + width / 2, start_center_z + height / 2)
                row = test_box(meshes, f"{hand}-plug-extraction-{travel}mm-z{z_board:g}", lo, hi, parts)
                row["travel_mm"] = travel
                row["assumption"] = "side-entry housing translates along outboard X; 5 mm is a screen stroke, 25 mm reaches the seam datum approximately"
                sample_rows.append(row)
            report["fixtures"].append({
                "fixture": f"{hand}-plug-extraction-sweep-z{z_board:g}",
                "release_screen_stroke_mm": 5,
                "seam_withdrawal_screen_mm": 25,
                "collision": any(r["collision"] for r in sample_rows),
                "first_collision_travel_mm": next((r["travel_mm"] for r in sample_rows if r["collision"]), None),
                "poses": sample_rows,
            })

    OUT.write_text(json.dumps(report, indent=2) + "\n")
    (HERE / "native-input-manifest.json").write_text(json.dumps({
        "run_id": 52038115222,
        "run_url": "https://github.com/WaylonWalker/zmk-config-42block/actions/runs/52038115222",
        "source_commit": "e97e3485e274074e3a7dd338a504ae193193461f",
        "inputs": inputs,
        "verification": "Each native case STEP/STL, installed center power holder/grip STL, and referenced raw topology report SHA-256 was rechecked against its artifact build metadata before collision queries.",
    }, indent=2) + "\n")
    print(json.dumps({
        "report": str(OUT),
        "source_bounds": report["bounds"],
        "fixture_count": len(report["fixtures"]),
        "colliding_fixtures": [f["fixture"] for f in report["fixtures"] if f.get("collision")],
    }, indent=2))


if __name__ == "__main__":
    main()
