import hashlib
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest

from audit_stl import MAX_FACES, audit


ORIGIN = (0.0, 0.0, 0.0)
X = (1.0, 0.0, 0.0)
Y = (0.0, 1.0, 0.0)
Z = (0.0, 0.0, 1.0)
NEG_X = (-1.0, 0.0, 0.0)
NEG_Y = (0.0, -1.0, 0.0)
NEG_Z = (0.0, 0.0, -1.0)
SCRIPT = Path(__file__).with_name("audit_stl.py")


def tetrahedron(a, b, c, d):
    return [(a, c, b), (a, b, d), (a, d, c), (b, c, d)]


def binary_stl(faces):
    # Binary headers may start with "solid", just like ASCII STL.
    header = struct.pack("<80sI", b"solid test fixture", len(faces))
    return header + b"".join(
        struct.pack("<12fH", 0, 0, 0, *a, *b, *c, 0) for a, b, c in faces
    )


class AuditTest(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.path = Path(self.directory.name) / "fixture.stl"

    def audit_faces(self, faces, expected_components=None):
        self.path.write_bytes(binary_stl(faces))
        return audit(self.path, expected_components)

    def run_cli(self, expected_components=1):
        process = subprocess.run(
            [sys.executable, "-B", str(SCRIPT), str(self.path),
             "--expected-components", str(expected_components)],
            check=False, capture_output=True, text=True, timeout=10,
        )
        return process.returncode, json.loads(process.stdout)

    def test_closed_tetrahedron_and_input_digest(self):
        self.path.write_bytes(binary_stl(tetrahedron(ORIGIN, X, Y, Z)))
        exit_code, result = self.run_cli()
        self.assertEqual(exit_code, 0)
        self.assertTrue(result["passed"])
        self.assertEqual(result["sha256"], hashlib.sha256(self.path.read_bytes()).hexdigest())
        self.assertEqual((result["vertices"], result["edges"], result["faces"]), (4, 6, 4))
        self.assertEqual(result["edge_face_components"], 1)

    def test_tetrahedra_touching_at_exactly_one_vertex(self):
        self.path.write_bytes(binary_stl(
            tetrahedron(ORIGIN, X, Y, Z)
            + tetrahedron((-0.0, -0.0, -0.0), NEG_X, NEG_Z, NEG_Y)
        ))
        exit_code, result = self.run_cli(expected_components=2)
        self.assertEqual(exit_code, 1)
        self.assertFalse(result["passed"])
        self.assertTrue(result["component_count_matches"])
        self.assertEqual(result["edge_face_components"], 2)
        self.assertEqual(result["boundary_edges"], 0)
        self.assertEqual(result["nonmanifold_edges"], 0)
        self.assertEqual(result["inconsistent_winding_edges"], 0)
        self.assertEqual(result["nonmanifold_vertices"], 1)
        self.assertEqual(result["disconnected_vertex_links"], 1)
        self.assertEqual(result["vertex_link_examples"], [{
            "coordinates": [0.0, 0.0, 0.0],
            "link_components": 2,
            "has_non_two_face_edge": False,
        }])

    def test_pinched_link_in_a_single_edge_connected_component(self):
        # A capped triangular tube with both apex coordinates identified.
        lower = [(1, 0, 1), (0, 1, 1), (-1, -1, 1)]
        upper = [(x, y, 2) for x, y, _ in lower]
        faces = []
        for i in range(3):
            j = (i + 1) % 3
            faces.extend([
                (ORIGIN, lower[j], lower[i]),
                (lower[i], lower[j], upper[j]),
                (lower[i], upper[j], upper[i]),
                (ORIGIN, upper[i], upper[j]),
            ])
        result = self.audit_faces(faces, expected_components=1)
        self.assertFalse(result["passed"])
        self.assertTrue(result["component_count_matches"])
        self.assertEqual(result["boundary_edges"], 0)
        self.assertEqual(result["nonmanifold_edges"], 0)
        self.assertEqual(result["inconsistent_winding_edges"], 0)
        self.assertEqual(result["nonmanifold_vertices"], 1)
        self.assertEqual(result["disconnected_vertex_links"], 1)

    def test_distinct_float32_coordinates_stay_distinct(self):
        almost_origin = (-2.0**-149, 0.0, 0.0)
        faces = tetrahedron(ORIGIN, X, Y, Z) + tetrahedron(almost_origin, NEG_X, NEG_Z, NEG_Y)
        result = self.audit_faces(faces, expected_components=2)
        self.assertTrue(result["passed"])
        self.assertEqual(result["vertices"], 8)
        self.assertEqual(result["edge_face_components"], 2)
        self.assertTrue(audit(self.path)["passed"])
        self.assertFalse(audit(self.path, expected_components=1)["passed"])

    def test_boundary_edges_leave_connected_but_open_links(self):
        faces = tetrahedron(ORIGIN, X, Y, Z)
        result = self.audit_faces(faces[:-1])
        self.assertFalse(result["passed"])
        self.assertEqual(result["edge_face_components"], 1)
        self.assertEqual(result["boundary_edges"], 3)
        self.assertEqual(result["nonmanifold_edges"], 0)
        self.assertEqual(result["nonmanifold_vertices"], 3)
        self.assertEqual(result["disconnected_vertex_links"], 0)

    def test_faces_sharing_overused_edge_are_in_one_component(self):
        result = self.audit_faces(
            tetrahedron(ORIGIN, X, Y, Z) + tetrahedron(ORIGIN, X, NEG_Y, NEG_Z)
        )
        self.assertFalse(result["passed"])
        self.assertEqual(result["edge_face_components"], 1)
        self.assertEqual(result["boundary_edges"], 0)
        self.assertEqual(result["nonmanifold_edges"], 1)
        self.assertEqual(result["nonmanifold_vertices"], 2)
        self.assertEqual(result["disconnected_vertex_links"], 0)

    def test_winding_conflict_with_closed_links(self):
        faces = tetrahedron(ORIGIN, X, Y, Z)
        faces[0] = tuple(reversed(faces[0]))
        result = self.audit_faces(faces)
        self.assertFalse(result["passed"])
        self.assertEqual(result["inconsistent_winding_edges"], 3)
        self.assertEqual(result["nonmanifold_vertices"], 0)

    def test_duplicate_face_with_opposite_winding(self):
        result = self.audit_faces([(X, Y, Z), (Z, Y, X)])
        self.assertFalse(result["passed"])
        self.assertEqual(result["duplicate_faces"], 1)
        self.assertEqual(result["boundary_edges"], 0)
        self.assertEqual(result["inconsistent_winding_edges"], 0)

    def test_repeated_vertex_face_is_counted_and_excluded(self):
        result = self.audit_faces([(ORIGIN, ORIGIN, X)])
        self.assertFalse(result["passed"])
        self.assertEqual(result["repeated_vertex_faces"], 1)
        self.assertEqual(result["audited_faces"], 0)
        self.assertEqual(result["edge_face_components"], 0)

    def test_invalid_stl_returns_error(self):
        valid = binary_stl([(ORIGIN, X, Y)])
        cases = {
            "incomplete binary STL header": b"solid ascii\nendsolid ascii\n",
            "no facets": binary_stl([]),
            "facet limit": struct.pack("<80xI", MAX_FACES + 1),
            "declared facet count": valid[:-1],
            "non-finite vertex coordinate": binary_stl([((float("nan"), 0, 0), X, Y)]),
        }
        for message, contents in cases.items():
            with self.subTest(message=message):
                self.path.write_bytes(contents)
                exit_code, result = self.run_cli()
                self.assertEqual(exit_code, 2)
                self.assertFalse(result["passed"])
                self.assertIn(message, result["error"])

    def test_trailing_bytes_fail_size_check(self):
        self.path.write_bytes(binary_stl([(ORIGIN, X, Y)]) + b"extra")
        with self.assertRaisesRegex(ValueError, "declared facet count"):
            audit(self.path)


if __name__ == "__main__":
    unittest.main()
