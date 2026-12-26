"""Review index regressions using explicitly synthetic QA fixtures, not releases.

The fixture uses small actual generated STEP boxes and closed raw tetrahedra; it
exists only to exercise source/count/closure/index contracts. It is not the
real calibration product, nor a claim of STEP/STL material equivalence.
"""
from dataclasses import asdict
from datetime import datetime, timezone, timedelta
from pathlib import Path
import json
import shutil
import struct
import sys
from tempfile import TemporaryDirectory
import unittest

from OCP.BRep import BRep_Builder
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox
from OCP.gp import gp_Pnt
from OCP.Message import Message, Message_PrinterOStream
from OCP.TopoDS import TopoDS_Compound

from review_contract import expected_geometry, FACET_LIMIT, VERIFIED_STATUS, PARTIAL_STATUS, review_code_identity
from validation_policy import audit_model, digest, summary, CAP_ERROR
from review_index import process, write, load
from step_check import write_step

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "native-proof-ci"))
from raw_audit import audit as vector_raw

REV = "a" * 40
RUN = "123"
REPO = "fixture/qa-only"
PRODUCT = "calibration"
NAME = f"{PRODUCT}-native-review-{REV[:12]}"
POINTS = ((0,0,0),(1,0,0),(0,1,0),(0,0,1))
FACES = ((1,2,3),(0,3,2),(0,1,3),(0,2,1))


def api(name, id=1):
    return {"name":name,"id":id,"expired":False,
            "expires_at":(datetime.now(timezone.utc)+timedelta(days=1)).isoformat(),
            "workflow_run":{"id":int(RUN),"head_sha":REV}}


def package_manifest(folder, state="verified"):
    files={p.relative_to(folder).as_posix():digest(p) for p in sorted(folder.rglob("*"))
           if p.is_file() and p.name not in ("SHA256SUMS","manifest.json")}
    indep=load(folder/"validation/independent-summary.json")
    manifest={"schema":1,"product":PRODUCT,"source_revision":REV,"run_id":RUN,
              "scope":"synthetic QA fixture only","physical_validation":"pending",
              "source_tracked_dirty":False,"review_code_sha256":review_code_identity(),
              "blockers":"not a product","status":VERIFIED_STATUS if state=="verified" else PARTIAL_STATUS,
              "validation_state":state,"independent_validation":indep,
              "geometry_inventory":{k:asdict(v) for k,v in expected_geometry(PRODUCT).items()},
              "sha256":files}
    write(folder/"manifest.json",manifest)
    files["manifest.json"]=digest(folder/"manifest.json")
    (folder/"SHA256SUMS").write_text("".join(f"{d}  {n}\n"for n,d in sorted(files.items())))


def make_fixture(folder):
    folder.mkdir(parents=True)
    val=folder/"validation";val.mkdir()
    expected=expected_geometry(PRODUCT);rows={};legacy={}
    for rel,model in expected.items():
        p=folder/rel;p.parent.mkdir(parents=True,exist_ok=True)
        raw=None
        if model.kind=="step":
            c=TopoDS_Compound();b=BRep_Builder();b.MakeCompound(c)
            for i in range(model.count):
                b.Add(c,BRepPrimAPI_MakeBox(gp_Pnt(i*10,0,0),2,3,4).Shape())
            write_step(c,p)
        else:
            with p.open("wb")as f:
                f.write(bytes(80)+struct.pack("<I",4*model.count))
                for i in range(model.count):
                    pts=[(x+i*10,y,z)for x,y,z in POINTS]
                    for a,b,c in FACES:f.write(struct.pack("<12fH",0,0,0,*pts[a],*pts[b],*pts[c],0))
            raw=vector_raw(p);raw["input_sha256"]=digest(p)
            legacy[rel]={"raw":raw}
        row=audit_model(folder,rel,model,raw)
        assert row["state"]=="verified",row
        rows[rel]=row
    write(val/"independent-checks.json",rows)
    write(val/"independent-summary.json",summary(rows,len(expected)))
    write(val/"raw-mesh-audit.json",legacy)
    write(folder/"parameters.json",{"scope":"synthetic QA fixture only"})
    package_manifest(folder)


class IndexTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        Message.DefaultMessenger_s().RemovePrinters(Message_PrinterOStream.get_type_descriptor_s())
        cls.temp=TemporaryDirectory();cls.addClassCleanup(cls.temp.cleanup)
        cls.fixture=Path(cls.temp.name)/NAME
        make_fixture(cls.fixture)

    def setUp(self):
        d=TemporaryDirectory();self.addCleanup(d.cleanup);self.root=Path(d.name)
        self.incoming=self.root/"incoming";self.incoming.mkdir()
        self.docs=self.root/"docs";self.docs.mkdir()
        self.folder=shutil.copytree(self.fixture,self.incoming/NAME)

    def call(self, expected, records, product_result="success", validation_result="success"):
        return process(self.incoming,self.root/"review",self.root/"gallery",records,self.docs,
                       expected,REV,RUN,REPO,product_result,validation_result)

    def test_success_and_exact_expected_count(self):
        a=self.call([PRODUCT],[api(NAME)])
        self.assertTrue(a["complete"]);self.assertEqual(a["expected_count"],1)
        self.assertEqual(a["verified_count"],1)
        self.assertTrue(a["products"][PRODUCT]["package_closure_passed"])
        self.assertEqual(a["gallery_count"],0) # calibration has no renders

    def test_missing_expected_product_cannot_be_pass(self):
        a=self.call([PRODUCT,"joined42"],[api(NAME)],"failure")
        self.assertFalse(a["complete"]);self.assertEqual(a["expected_count"],2)
        self.assertEqual(a["verified_count"],1);self.assertEqual(a["missing_count"],1)
        self.assertEqual(a["products"]["joined42"]["state"],"missing")
        self.assertNotIn("artifact_url",a["products"]["joined42"])

    def test_diagnostic_is_a_failed_not_verified_target(self):
        a=self.call([PRODUCT,"joined42"],[api(NAME),api(f"joined42-native-diagnostic-{REV[:12]}",2)],"failure")
        self.assertFalse(a["complete"]);self.assertEqual(a["failed_count"],1)
        self.assertEqual(a["products"]["joined42"]["state"],"failed")
        self.assertNotIn("artifact_url",a["products"]["joined42"])
        self.assertIn("diagnostic_url",a["products"]["joined42"])

    def test_tampered_geometry_invalidates_actual_closure(self):
        p=self.folder/"print/calibration/gap-0p15-coprint.stl"
        with p.open("ab")as f:f.write(b"x")
        a=self.call([PRODUCT],[api(NAME)])
        self.assertFalse(a["complete"]);self.assertEqual(a["invalid_count"],1)
        self.assertNotIn("artifact_url",a["products"][PRODUCT])

    def test_partial_facet_fixture_never_counts_as_verified(self):
        # Synthetic policy fixture: an oversized, deliberately non-printable
        # sparse STL + mock supplemental screen. This tests index status flow
        # only; it is NOT a real native geometry/print pass.
        rel="print/calibration/gap-0p15-coprint.stl";p=self.folder/rel;n=FACET_LIMIT+1
        with p.open("wb")as f:
            f.write(bytes(80)+struct.pack("<I",n));f.truncate(84+n*50)
        rows=load(self.folder/"validation/independent-checks.json")
        row=rows[rel];row.update(input_sha256=digest(p),facets=n,facet_limit=FACET_LIMIT,
                                  state="unverified-facet-limit",validator_exit=2,
                                  report={"passed":False,"error":CAP_ERROR,"input":rel})
        legacy=load(self.folder/"validation/raw-mesh-audit.json");legacy[rel]["raw"]["input_sha256"]=digest(p)
        write(self.folder/"validation/raw-mesh-audit.json",legacy)
        write(self.folder/"validation/independent-checks.json",rows)
        write(self.folder/"validation/independent-summary.json",summary(rows,len(rows)))
        package_manifest(self.folder,"partial") # reclosed test fixture inventory
        a=self.call([PRODUCT],[api(NAME)])
        self.assertFalse(a["complete"]);self.assertEqual(a["partial_count"],1)
        self.assertEqual(a["verified_count"],0);self.assertEqual(a["gallery_count"],0)
        self.assertEqual(a["products"][PRODUCT]["state"],"partial")
        self.assertFalse(a["products"][PRODUCT]["independent_validation"]["passed"])

    def test_unexpected_artifact_and_failed_dependency_never_complete(self):
        a=self.call([PRODUCT],[api(NAME),api(f"joined42-native-review-{REV[:12]}",2)],validation_result="failure")
        self.assertFalse(a["complete"]);self.assertTrue(a["unexpected_artifacts"])

    def test_duplicate_remote_identity_is_invalid(self):
        a=self.call([PRODUCT],[api(NAME),api(NAME,2)])
        self.assertFalse(a["complete"]);self.assertEqual(a["invalid_count"],1)

    def rebind_manifest_fixture(self, changes):
        # Make a self-consistent closed synthetic package with a deliberately
        # wrong provenance claim. Closure alone cannot prove source identity.
        m=load(self.folder/"manifest.json");m.update(changes)
        write(self.folder/"manifest.json",m)
        files=m["sha256"] | {"manifest.json":digest(self.folder/"manifest.json")}
        (self.folder/"SHA256SUMS").write_text("".join(f"{d}  {n}\n"for n,d in sorted(files.items())))

    def test_closed_package_wrong_review_code_identity_is_invalid(self):
        self.rebind_manifest_fixture({"review_code_sha256":{"wrong.py":"0"*64}})
        a=self.call([PRODUCT],[api(NAME)])
        self.assertFalse(a["complete"]);self.assertEqual(a["invalid_count"],1)
        self.assertIn("review code identity",a["products"][PRODUCT]["reason"])

    def test_closed_dirty_ci_provenance_is_invalid(self):
        self.rebind_manifest_fixture({"source_tracked_dirty":True})
        a=self.call([PRODUCT],[api(NAME)])
        self.assertFalse(a["complete"]);self.assertEqual(a["invalid_count"],1)
        self.assertIn("Dirty tracked source",a["products"][PRODUCT]["reason"])

    def test_smoke_only_expected_empty(self):
        shutil.rmtree(self.folder)
        a=self.call([],[],"skipped")
        self.assertTrue(a["complete"]);self.assertEqual(a["expected_count"],0)


if __name__=="__main__":
    unittest.main()
