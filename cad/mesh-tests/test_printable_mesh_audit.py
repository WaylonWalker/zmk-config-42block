"""Synthetic regressions for mesh topology, independent of Sculta."""
import importlib.util
from pathlib import Path
import unittest

import numpy as np
import trimesh

spec = importlib.util.spec_from_file_location(
    "mesh_audit", Path(__file__).resolve().parents[1] / "scripts/audit-printable-meshes.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class MeshAudit(unittest.TestCase):
    def test_connected_box(self):
        result = module.audit(trimesh.creation.box())
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["components"], 1)
        self.assertAlmostEqual(result["horizontal_or_vertical_area_fraction"], 1)

    def test_disconnected_watertight_solids(self):
        a = trimesh.creation.box()
        b = a.copy()
        b.apply_translation([3, 0, 0])
        result = module.audit(trimesh.util.concatenate([a, b]))
        self.assertTrue(result["watertight"])
        self.assertEqual(result["components"], 2)
        self.assertEqual(result["status"], "FAIL")

    def test_open_mesh(self):
        mesh = trimesh.creation.box()
        mesh.update_faces(np.arange(len(mesh.faces) - 1))
        result = module.audit(mesh)
        self.assertGreater(result["boundary_edges"], 0)
        self.assertEqual(result["status"], "FAIL")

    def test_duplicate_face(self):
        box = trimesh.creation.box()
        mesh = trimesh.Trimesh(vertices=box.vertices,
                               faces=np.vstack([box.faces, box.faces[0]]), process=False)
        result = module.audit(mesh)
        self.assertEqual(result["duplicate_faces"], 1)
        self.assertEqual(result["status"], "FAIL")

    def test_inverted_mesh(self):
        mesh = trimesh.creation.box()
        mesh.invert()
        self.assertEqual(module.audit(mesh)["status"], "FAIL")


if __name__ == "__main__":
    unittest.main()
