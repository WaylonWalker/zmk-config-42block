"""Explicit target inventory and independent policy regression fixtures."""
import json
from pathlib import Path
import struct
import sys
from tempfile import TemporaryDirectory
import unittest

from review_contract import TARGETS, GAP_TAGS, FACET_LIMIT, Model, expected_geometry, parse_targets, validate_geometry_inventory
from validation_policy import audit_model, CAP_ERROR, summary, stl_header, digest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "overnight-mesh-qa"))
from audit_stl import MAX_FACES

POINTS = ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))
FACES = ((1, 2, 3), (0, 3, 2), (0, 1, 3), (0, 2, 1))
SUPPLEMENTAL_FIXTURE = {"components": 1, "signed_volume_mm3": 1,
                        "duplicate": 0, "degenerate": 0, "boundary": 0,
                        "nonmanifold": 0, "winding_conflicts": 0}


class PolicyTest(unittest.TestCase):
    def setUp(self):
        d = TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.root = Path(d.name)

    def tetrahedron(self, reversed=False):
        p = self.root / "shape.stl"
        with p.open("wb") as f:
            f.write(bytes(80) + struct.pack("<I", len(FACES)))
            for tri in FACES:
                a,b,c = tri[::-1] if reversed else tri
                f.write(struct.pack("<12fH", 0,0,0,*POINTS[a],*POINTS[b],*POINTS[c],0))
        return p

    def cap_fixture(self, complete=True):
        # A sparse deliberately non-printable policy fixture. No geometry pass claim.
        p = self.root / "cap.stl"
        n = FACET_LIMIT + 1
        with p.open("wb") as f:
            f.write(bytes(80) + struct.pack("<I", n))
            if complete:
                f.truncate(84 + n * 50)
        return p

    def test_exact_intended_counts(self):
        self.assertEqual(MAX_FACES, FACET_LIMIT)
        self.assertEqual(len(expected_geometry("joined42")), 12)
        self.assertEqual(len(expected_geometry("joined36-compact")), 6)
        self.assertEqual(len(expected_geometry("joined36-narrow")), 6)
        self.assertEqual(len(expected_geometry("macro15")), 9)
        c = expected_geometry("calibration")
        self.assertEqual(len(c), 7)
        self.assertEqual(c["print/calibration/START-HERE-native-fit-plate.step"],Model("step",5))
        self.assertEqual(c["print/calibration/SECOND-front-lap-fit-plate.stl"],Model("stl",2))
        for tag in GAP_TAGS:
            self.assertEqual(c[f"print/calibration/gap-{tag}-coprint.stl"],Model("stl",2))
        with self.assertRaises(ValueError):
            validate_geometry_inventory("calibration", {k:v for k,v in c.items() if "0p25" not in k})
        with self.assertRaises(ValueError):
            validate_geometry_inventory("calibration", c | {"extra.stl":Model("stl",1)})
        self.assertEqual(parse_targets(list(TARGETS)),TARGETS)
        for bad in (["calibration","calibration"],["unknown"]):
            with self.assertRaises(ValueError):
                parse_targets(bad)

    def test_actual_independent_raw_pass_and_failure(self):
        p=self.tetrahedron()
        row=audit_model(self.root,p.name,Model("stl",1))
        self.assertEqual(row["state"],"verified")
        self.assertEqual(row["report"]["edge_face_components"],1)
        row=audit_model(self.root,p.name,Model("stl",2))
        self.assertEqual(row["state"],"failed")
        self.assertEqual(row["validator_exit"],1)
        p=self.tetrahedron(reversed=True)
        row=audit_model(self.root,p.name,Model("stl",1))
        self.assertEqual(row["state"],"failed")
        self.assertEqual(row["validator_exit"],1)

    def test_actual_cap_error_is_not_a_pass(self):
        p=self.cap_fixture()
        row=audit_model(self.root,p.name,Model("stl",1),{"components":0})
        self.assertEqual(row["state"],"failed")
        self.assertEqual(row["report"]["error"],CAP_ERROR)
        # Explicit policy-branch fixture: supplemental result supplied as a
        # synthetic passing report. The actual cap CLI still refuses this
        # non-printable fixture. It must remain UNVERIFIED, never passed.
        row=audit_model(self.root,p.name,Model("stl",1),SUPPLEMENTAL_FIXTURE | {"input_sha256":digest(p)})
        self.assertEqual(row["state"],"unverified-facet-limit")
        self.assertFalse(row["report"]["passed"])
        result=summary({p.name:row},1)
        self.assertEqual(result["state"],"partial")
        self.assertFalse(result["passed"])

    def test_malformed_oversized_header_not_exempt(self):
        p=self.cap_fixture(complete=False)
        row=audit_model(self.root,p.name,Model("stl",1),SUPPLEMENTAL_FIXTURE | {"input_sha256":digest(p)})
        self.assertEqual(row["state"],"failed")
        self.assertIn("facet count/size",row["error"])

    def test_wrong_or_incomplete_reports_never_pass(self):
        p=self.tetrahedron()
        def bad(*args):return 0,{"passed":True,"sha256":"0"*64}
        row=audit_model(self.root,p.name,Model("stl",1),invoke_cli=bad)
        self.assertEqual(row["state"],"failed")
        self.assertFalse(summary({},0)["passed"])
        self.assertEqual(summary({"some":{"state":"verified"}},2)["state"],"incomplete")


if __name__=="__main__":
    unittest.main()
