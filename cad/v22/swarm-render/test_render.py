import json
import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest

import numpy as np
from PIL import Image

from render import HERE, VIEWS, section_segments, sha256


def write_tetrahedron(path, x=0):
    a, b, c, d = (x, 0, 0), (x + 5, 0, 0), (x, 4, 0), (x, 0, 3)
    faces = ((a, c, b), (a, b, d), (a, d, c), (b, c, d))
    with path.open("wb") as stream:
        stream.write(struct.pack("<80sI", b"synthetic test tetrahedron", len(faces)))
        for face in faces:
            stream.write(struct.pack("<12fH", 0, 0, 0, *face[0], *face[1], *face[2], 0))


class SectionTests(unittest.TestCase):
    def test_plane_through_edge_and_through_vertex(self):
        triangles = np.array([
            [[0, 0, 0], [2, 0, 1], [1, 1, 0]],  # Edge lies in the plane.
            [[0, 0, 1], [0, -1, 0], [2, 1, 0]],  # On-plane vertex plus a crossing.
            [[0, 0, 0], [2, 0, 1], [2, 0, 0]],  # Coplanar face.
            [[0, 0, 0], [1, 1, 0], [2, 1, 1]],  # Tangency at one point.
        ])
        np.testing.assert_allclose(section_segments(triangles, 0),
                                   [[[0, 0], [2, 1]], [[0, 1], [1, 0]]])


class CliTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.inputs = self.root / "inputs"
        self.inputs.mkdir()
        self.output = self.root / "views"
        self.first = self.inputs / "first.stl"
        write_tetrahedron(self.first)

    def cli(self, *extra):
        environment = os.environ.copy()
        environment.pop("DISPLAY", None)
        environment.pop("WAYLAND_DISPLAY", None)
        return subprocess.run([sys.executable, str(HERE / "render.py"),
                               "--input", str(self.inputs), "--output", str(self.output),
                               *map(str, extra)], env=environment,
                              capture_output=True, text=True, timeout=45)

    def scene(self, **overrides):
        scene = {"source_revision": "a" * 40, "stls": {self.first.name: sha256(self.first)}}
        scene.update(overrides)
        path = self.root / "scene.json"
        path.write_text(json.dumps(scene), encoding="utf-8")
        return path

    def test_single_stl_has_standard_views_without_explosion(self):
        self.output.mkdir()
        result = self.cli()
        self.assertEqual(result.returncode, 0, result.stderr)
        manifest = json.loads((self.output / "render-manifest.json").read_text())
        self.assertIsNone(manifest["exploded"])
        self.assertFalse(manifest["input_hashes_verified"])
        self.assertEqual(manifest["section"]["facet_segments"], 3)
        self.assertEqual(set(manifest["images"]), {f"{view}.png" for view in (*VIEWS, "section")})
        for name, expected in manifest["images"].items():
            self.assertEqual(sha256(self.output / name), expected)
            with Image.open(self.output / name) as image:
                image.verify()
        self.assertNotEqual(manifest["images"]["front.png"], manifest["images"]["rear.png"])
        self.assertIn("new or empty", self.cli().stderr)

    def test_verified_scene_selects_distinct_parts_for_explosion(self):
        second = self.inputs / "second.STL"
        write_tetrahedron(second, 5)
        (self.inputs / "unused-print.stl").write_bytes(b"unused")
        scene = self.scene(stls={self.first.name: sha256(self.first), second.name: sha256(second)},
                           exploded={"matching_evidence": "synthetic matched components",
                                     "offsets": {self.first.name: [0, 0, 0],
                                                 second.name: [0, 0, 9]}})
        result = self.cli("--scene", scene)
        self.assertEqual(result.returncode, 0, result.stderr)
        manifest = json.loads((self.output / "render-manifest.json").read_text())
        self.assertEqual(manifest["source_revision"], "a" * 40)
        self.assertTrue(manifest["input_hashes_verified"])
        self.assertEqual([part["file"] for part in manifest["input_parts"]],
                         [self.first.name, second.name])
        self.assertNotEqual(manifest["images"]["iso.png"], manifest["images"]["exploded.png"])

    def test_hash_mismatch_and_malformed_stl_leave_no_output(self):
        result = self.cli("--scene", self.scene(stls={self.first.name: "0" * 64}))
        self.assertIn("SHA-256 mismatch", result.stderr)
        self.assertFalse(self.output.exists())
        self.first.write_bytes(b"truncated")
        result = self.cli()
        self.assertIn("nonempty binary STL", result.stderr)
        self.assertFalse(self.output.exists())

    def test_duplicate_component_cannot_make_exploded_view(self):
        second = self.inputs / "copy.stl"
        second.write_bytes(self.first.read_bytes())
        scene = self.scene(stls={self.first.name: sha256(self.first), second.name: sha256(second)},
                           exploded={"matching_evidence": "synthetic parts",
                                     "offsets": {self.first.name: [0, 0, 0],
                                                 second.name: [0, 0, 9]}})
        result = self.cli("--scene", scene)
        self.assertIn("distinct input STLs", result.stderr)
        self.assertFalse(self.output.exists())


if __name__ == "__main__":
    unittest.main()
