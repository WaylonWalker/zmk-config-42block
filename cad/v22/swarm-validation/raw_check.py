"""Supplement the overnight binary STL topology gate on the same raw bytes."""

import hashlib
import math
from pathlib import Path
import struct
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "overnight-mesh-qa"))
from audit_stl import FACETS_PER_READ, audit as audit_topology, read_header


FACET = struct.Struct("<12f2x")


def raw_geometry(path):
    zero_area = invalid_normals = 0
    batch_volumes = []
    with path.open("rb") as stream:
        face_count, header = read_header(stream)
        digest = hashlib.sha256(header)
        origin = None
        for offset in range(0, face_count, FACETS_PER_READ):
            size = min(face_count - offset, FACETS_PER_READ) * FACET.size
            batch = stream.read(size)
            if len(batch) != size:
                raise ValueError("binary STL truncated during geometry audit")
            digest.update(batch)
            terms = []
            for nx, ny, nz, ax, ay, az, bx, by, bz, cx, cy, cz in FACET.iter_unpack(batch):
                if origin is None:
                    origin = ax, ay, az
                invalid_normals += not all(map(math.isfinite, (nx, ny, nz)))
                ux, uy, uz = bx - ax, by - ay, bz - az
                vx, vy, vz = cx - ax, cy - ay, cz - az
                x, y, z = uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx
                zero_area += x == y == z == 0
                terms.append((ax - origin[0]) * x + (ay - origin[1]) * y + (az - origin[2]) * z)
            batch_volumes.append(math.fsum(terms))
        if stream.read(1):
            raise ValueError("binary STL gained trailing bytes during geometry audit")
    return {
        "sha256": digest.hexdigest(),
        "zero_area_faces": zero_area,
        "nonfinite_normal_faces": invalid_normals,
        "signed_volume_mm3": math.fsum(batch_volumes) / 6,
    }


def audit(path, expected_components):
    result = audit_topology(path, expected_components)
    geometry = raw_geometry(path)
    if result["sha256"] != geometry["sha256"]:
        raise ValueError("input changed between the topology and geometry passes")
    result.update(geometry)
    result["passed"] = (result["passed"] and not geometry["zero_area_faces"]
                        and not geometry["nonfinite_normal_faces"]
                        and geometry["signed_volume_mm3"] > 0)
    return result
