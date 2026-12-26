"""Regression tests using generated STEP, binary STL and ZIP fixtures."""

import hashlib
import json
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
import warnings
from zipfile import ZipFile

from OCP.BRep import BRep_Builder
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox
from OCP.gp import gp_Pnt
from OCP.Message import Message, Message_PrinterOStream
from OCP.TopAbs import TopAbs_FACE
from OCP.TopExp import TopExp_Explorer
from OCP.TopoDS import TopoDS_Compound

from step_check import match_solids, write_step


CLI = Path(__file__).resolve().with_name("validate.py")
TETRAHEDRON = ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))
FACES = ((1, 2, 3), (0, 3, 2), (0, 1, 3), (0, 2, 1))


def setUpModule():
    Message.DefaultMessenger_s().RemovePrinters(Message_PrinterOStream.get_type_descriptor_s())


class ValidationTest(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)

    def invoke(self, status, *args):
        result = subprocess.run([sys.executable, "-B", str(CLI), *map(str, args)],
                                capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, status, result.stdout + result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["passed"], status == 0)
        return report

    def boxes(self, loose_face=False):
        compound = TopoDS_Compound()
        builder = BRep_Builder()
        builder.MakeCompound(compound)
        for offset in (0, 10):
            box = BRepPrimAPI_MakeBox(gp_Pnt(offset, 0, 0), 2, 3, 4).Shape()
            builder.Add(compound, box)
        if loose_face:
            other = BRepPrimAPI_MakeBox(gp_Pnt(30, 0, 0), 1, 1, 1).Shape()
            face = TopExp_Explorer(other, TopAbs_FACE).Current()
            builder.Add(compound, face)
        path = self.root / "boxes.step"
        write_step(compound, path)
        return path

    def stl(self, points, faces=FACES):
        path = self.root / "raw.stl"
        with path.open("wb") as stream:
            stream.write(bytes(80) + struct.pack("<I", len(faces)))
            for a, b, c in faces:
                stream.write(struct.pack("<12fH", 0, 0, 0, *points[a], *points[b], *points[c], 0))
        return path

    def manifest(self, files):
        path = self.root / "SHA256SUMS"
        path.write_text("".join(f"{hashlib.sha256(data).hexdigest()}  {name}\n"
                                for name, data in files.items()))
        return path

    def test_step_measures_translated_multi_solid_roundtrip(self):
        report = self.invoke(0, "step", self.boxes(), "--expected-solids", 2)
        self.assertEqual(report["original"]["bounds_mm"], [0, 0, 0, 12, 3, 4])
        self.assertAlmostEqual(report["original"]["volume_mm3"], 48)
        self.assertEqual(len(report["comparison"]["solid_matches"]), 2)

    def test_step_rejects_extra_nonsolid_geometry(self):
        report = self.invoke(1, "step", self.boxes(loose_face=True))
        self.assertTrue(report["original"]["other_leaf_types"])
        self.assertIsNone(report["roundtrip"])

    def test_step_rejects_wrong_solid_count(self):
        report = self.invoke(1, "step", self.boxes(), "--expected-solids", 1)
        self.assertEqual(report["original"]["solid_count"], 2)
        self.assertIsNone(report["roundtrip"])

    def test_step_rejects_unreadable_input_and_wrong_hash(self):
        path = self.root / "bad.step"
        path.write_bytes(b"invalid")
        self.assertIn("error", self.invoke(2, "step", path))
        self.assertFalse(self.invoke(1, "step", path, "--sha256", "0" * 64)["sha256_matches"])

    def test_roundtrip_matching_reassigns_an_ambiguous_candidate(self):
        def measured(x):
            return {"bounds_mm": [x, 0, 0, x + 1, 1, 1], "volume_mm3": 1}

        tolerances = {"bounds_mm": 0.11, "volume_abs_mm3": 0, "volume_rel": 0}
        result = match_solids([measured(0.1), measured(0)], [measured(0), measured(0.2)], tolerances)
        self.assertEqual([pair["roundtrip"] for pair in result], [2, 1])

    def test_raw_stl_reports_positive_volume(self):
        report = self.invoke(0, "stl", self.stl(TETRAHEDRON), "--expected-components", 1)
        self.assertAlmostEqual(report["signed_volume_mm3"], 1 / 6)

    def test_raw_stl_rejects_reversed_volume(self):
        report = self.invoke(1, "stl", self.stl(TETRAHEDRON, [face[::-1] for face in FACES]))
        self.assertEqual(report["inconsistent_winding_edges"], 0)
        self.assertAlmostEqual(report["signed_volume_mm3"], -1 / 6)

    def test_raw_stl_rejects_distinct_but_collinear_vertices(self):
        points = TETRAHEDRON[:2] + ((2, 0, 0), TETRAHEDRON[-1])
        report = self.invoke(1, "stl", self.stl(points))
        self.assertEqual(report["repeated_vertex_faces"], 0)
        self.assertEqual(report["zero_area_faces"], 1)

    def test_closure_detects_missing_changed_and_extra_members(self):
        path = self.root / "bundle.zip"
        manifest = self.manifest({"nested/shape.step": b"geometry", "proof.json": b"proof"})
        with ZipFile(path, "w") as archive:
            archive.writestr("nested/", b"")
            archive.writestr("nested/shape.step", b"geometry")
            archive.writestr("proof.json", b"proof")
        self.assertEqual(self.invoke(0, "closure", path, manifest)["hashed_files"], 2)
        self.assertFalse(self.invoke(1, "closure", path, manifest, "--sha256", "0" * 64)["sha256_matches"])
        with ZipFile(path, "w") as archive:
            archive.writestr("nested/shape.step", b"changed")
            archive.writestr("extra", b"extra")
        report = self.invoke(1, "closure", path, manifest)
        self.assertEqual(report["missing"], ["proof.json"])
        self.assertEqual(report["unexpected"], ["extra"])
        self.assertEqual(list(report["mismatched"]), ["nested/shape.step"])

    def test_closure_rejects_traversal_and_duplicate_manifest_paths(self):
        path = self.root / "bundle.zip"
        with ZipFile(path, "w") as archive:
            archive.writestr("../escape", b"")
        report = self.invoke(2, "closure", path, self.manifest({"file": b""}))
        self.assertIn("nonportable", report["error"])
        report = self.invoke(2, "closure", path, self.manifest({"file": b"", "./file": b""}))
        self.assertIn("duplicate", report["error"])

    def test_closure_rejects_duplicate_zip_members(self):
        path = self.root / "bundle.zip"
        with ZipFile(path, "w") as archive:
            archive.writestr("file", b"a")
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", UserWarning)
                archive.writestr("file", b"b")
        report = self.invoke(2, "closure", path, self.manifest({"file": b"a"}))
        self.assertIn("duplicate ZIP entry", report["error"])

    def test_directory_closure_excludes_only_the_inventory_itself(self):
        path = self.root / "shape"
        path.write_bytes(b"content")
        manifest = self.manifest({path.name: b"content"})
        self.assertEqual(self.invoke(0, "closure", self.root, manifest)["actual_files"], 1)
        (self.root / "unlisted.json").write_text("{}")
        self.assertEqual(self.invoke(1, "closure", self.root, manifest)["unexpected"], ["unlisted.json"])


if __name__ == "__main__":
    unittest.main()
