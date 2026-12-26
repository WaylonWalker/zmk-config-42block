#!/usr/bin/env python3
"""Audit closed manifold topology in an untouched binary STL."""

import argparse
from array import array
from dataclasses import dataclass
import hashlib
import json
import math
import os
from pathlib import Path
import struct


HEADER = struct.Struct("<80xI")
FACET = struct.Struct("<12x9f2x")
MAX_FACES = 1_000_000
FACETS_PER_READ = 8_192
MAX_LINK_EXAMPLES = 8

Point = tuple[float, float, float]


class Components:
    """Union-find with negative sizes at roots."""

    def __init__(self, size: int):
        self.parents = array("i", [-1]) * size

    def root(self, index: int) -> int:
        parents = self.parents
        while parents[index] >= 0:
            parent = parents[index]
            if parents[parent] >= 0:
                parents[index] = parents[parent]
            index = parent
        return index

    def merge(self, left: int, right: int) -> None:
        left = self.root(left)
        right = self.root(right)
        if left == right:
            return
        parents = self.parents
        if parents[left] > parents[right]:
            left, right = right, left
        parents[left] += parents[right]
        parents[right] = left


@dataclass(slots=True)
class Edge:
    first_corner: int
    faces: int
    direction_sum: int


def read_header(stream) -> tuple[int, bytes]:
    header = stream.read(HEADER.size)
    if len(header) != HEADER.size:
        raise ValueError("incomplete binary STL header")
    (face_count,) = HEADER.unpack(header)
    if face_count == 0:
        raise ValueError("binary STL has no facets")
    if face_count > MAX_FACES:
        raise ValueError(f"binary STL exceeds the {MAX_FACES:,}-facet limit")
    if os.fstat(stream.fileno()).st_size != HEADER.size + face_count * FACET.size:
        raise ValueError("binary STL size does not match the declared facet count")
    return face_count, header


def audit(path: Path, expected_components: int | None = None) -> dict:
    if not path.is_file():
        raise ValueError("input must be a regular binary STL file")

    vertices: dict[Point, int] = {}
    edges: dict[tuple[int, int], Edge] = {}
    seen_faces: set[tuple[int, ...]] = set()
    corner_vertices = array("I")
    repeated_vertex_faces = duplicate_faces = 0

    with path.open("rb") as stream:
        face_count, header = read_header(stream)
        digest = hashlib.sha256(header)
        face_components = Components(face_count)
        link_components = Components(3 * face_count)

        for offset in range(0, face_count, FACETS_PER_READ):
            batch_size = min(face_count - offset, FACETS_PER_READ) * FACET.size
            batch = stream.read(batch_size)
            if len(batch) != batch_size:
                raise ValueError("binary STL truncated during audit")
            digest.update(batch)

            for facet_index, coordinates in enumerate(FACET.iter_unpack(batch), offset + 1):
                if not all(map(math.isfinite, coordinates)):
                    raise ValueError(f"non-finite vertex coordinate in facet {facet_index}")

                a, b, c = coordinates[:3], coordinates[3:6], coordinates[6:]
                if a == b or b == c or c == a:
                    repeated_vertex_faces += 1
                    continue

                face = tuple(vertices.setdefault(point, len(vertices)) for point in (a, b, c))
                face_key = tuple(sorted(face))
                if face_key in seen_faces:
                    duplicate_faces += 1
                else:
                    seen_faces.add(face_key)

                base_corner = len(corner_vertices)
                face_index = base_corner // 3
                corner_vertices.extend(face)
                for start, end in ((0, 1), (1, 2), (2, 0)):
                    u, v = face[start], face[end]
                    if u < v:
                        key, direction = (u, v), 1
                    else:
                        key, direction = (v, u), -1
                    edge = edges.get(key)
                    if edge is None:
                        edges[key] = Edge(base_corner + start, 1, direction)
                        continue

                    edge.faces += 1
                    edge.direction_sum += direction
                    first_face, first_offset = divmod(edge.first_corner, 3)
                    face_components.merge(first_face, face_index)

                    # Corners at a vertex represent the edges in its link.
                    # Two such edges meet when the faces share a mesh edge
                    # incident to this vertex. Join corners at matching ends.
                    first_start = edge.first_corner
                    first_end = 3 * first_face + (first_offset + 1) % 3
                    if corner_vertices[first_start] != u:
                        first_start, first_end = first_end, first_start
                    link_components.merge(first_start, base_corner + start)
                    link_components.merge(first_end, base_corner + end)

        if stream.read(1):
            raise ValueError("binary STL gained trailing bytes during audit")

    audited_faces = face_count - repeated_vertex_faces
    edge_face_components = sum(
        face_components.parents[index] < 0 for index in range(audited_faces)
    )
    fans_per_vertex = array("I", [0]) * len(vertices)
    for vertex_id, parent in zip(corner_vertices, link_components.parents):
        if parent < 0:
            fans_per_vertex[vertex_id] += 1

    # Each mesh edge incident to v contributes one node to v's link.
    # Its face incidence is exactly the degree of that link node.
    bad_link_degree = bytearray(len(vertices))
    boundary_edges = nonmanifold_edges = inconsistent_winding_edges = 0
    for (u, v), edge in edges.items():
        if edge.faces != 2:
            bad_link_degree[u] = bad_link_degree[v] = 1
            if edge.faces == 1:
                boundary_edges += 1
            else:
                nonmanifold_edges += 1
        elif edge.direction_sum != 0:
            inconsistent_winding_edges += 1

    disconnected_vertex_links = nonmanifold_vertices = 0
    vertex_link_examples = []
    for point, vertex_id in vertices.items():
        fans = fans_per_vertex[vertex_id]
        bad_degree = bool(bad_link_degree[vertex_id])
        disconnected_vertex_links += fans > 1
        if fans == 1 and not bad_degree:
            continue
        nonmanifold_vertices += 1
        if len(vertex_link_examples) < MAX_LINK_EXAMPLES:
            vertex_link_examples.append({
                "coordinates": point,
                "link_components": fans,
                "has_non_two_face_edge": bad_degree,
            })

    component_count_matches = (
        expected_components is None or edge_face_components == expected_components
    )
    defects = {
        "repeated_vertex_faces": repeated_vertex_faces,
        "duplicate_faces": duplicate_faces,
        "boundary_edges": boundary_edges,
        "nonmanifold_edges": nonmanifold_edges,
        "inconsistent_winding_edges": inconsistent_winding_edges,
        "nonmanifold_vertices": nonmanifold_vertices,
        "disconnected_vertex_links": disconnected_vertex_links,
    }
    return {
        "input": str(path),
        "sha256": digest.hexdigest(),
        "passed": not any(defects.values()) and component_count_matches,
        "faces": face_count,
        "audited_faces": audited_faces,
        "vertices": len(vertices),
        "edges": len(edges),
        "edge_face_components": edge_face_components,
        "expected_components": expected_components,
        "component_count_matches": component_count_matches,
        **defects,
        "vertex_link_examples": vertex_link_examples,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stl", type=Path)
    parser.add_argument("--expected-components", type=int, metavar="N")
    args = parser.parse_args()
    if args.expected_components is not None and args.expected_components < 1:
        parser.error("--expected-components must be positive")

    try:
        result = audit(args.stl, args.expected_components)
    except (OSError, ValueError, MemoryError) as error:
        message = "insufficient memory for audit" if isinstance(error, MemoryError) else str(error)
        print(json.dumps({"input": str(args.stl), "passed": False, "error": message}, indent=2))
        return 2

    print(json.dumps(result, indent=2))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
