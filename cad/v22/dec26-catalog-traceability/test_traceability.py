"""Regression tests: deliberately invalid synthetic bytes never count as proof."""
import copy,json,os,tempfile,unittest
from pathlib import Path as P
from unittest.mock import Mock,patch
import traceability_report as t
REPO=P(os.environ['TMK_REPO']).resolve()
CAT=REPO/'cad/v22/dec26-part-catalog-v1/catalog.json'
HEAD=t.git(REPO,'rev-parse','HEAD')
DOC=t.read(CAT)
ROW=next(r for r in DOC['parts'] if r['active'] and not r.get('fit_memberships'))
RUN=t.load_module('actual_runner',REPO/'cad/v22/dec26-catalog-render-runner/render_catalog.py')
SIGNED=t.load_module('actual_signed',REPO/'cad/v22/dec26-catalog-render-runner/signed_fit_gate.py')
def header():
    d=dict(build_id='regression-invalid-only',source_checkout=HEAD,source_catalog_sha256=t.sha(CAT),parts={},fit_profiles={})
    for k,p in [('renderer_source_sha256','cad/v22/native-gallery-ci/raster.cpp'),('driver_sha256','cad/v22/dec26-catalog-render-runner/render_catalog.cpp'),('raw_audit_source_sha256','cad/v22/native-proof-ci/raw_audit.py')]:d[k]=t.sha(REPO/p)
    return d
class Tests(unittest.TestCase):
    def test_signed_catalog_stale(self):
        d=header();t.manifest_header(d,REPO,HEAD,t.sha(CAT));d['source_catalog_sha256']='0'*64
        with self.assertRaisesRegex(ValueError,'stale signed catalog'):t.manifest_header(d,REPO,HEAD,t.sha(CAT))
    def test_wrong_revision_and_boolean(self):
        d=dict(build_id='X',part_number=ROW['part_number'],revision='R99')
        with self.assertRaisesRegex(ValueError,'wrong build or part revision'):t.verify_part(REPO,HEAD,ROW,d,None,'X',RUN,SIGNED,Mock())
        d.update(revision=ROW['revision'],source=ROW['source'],producer_commit=HEAD,label_source=ROW['source'],build_source=ROW['source'],label_text=ROW['label']['text'],fit_text=None,rendered_this_build='true',label_native_verified=True,raw_topology_pass=True)
        with self.assertRaisesRegex(ValueError,'missing claimed native'):t.verify_part(REPO,HEAD,ROW,d,None,'X',RUN,SIGNED,Mock())
    def test_lying_booleans_with_bytes(self):
        with tempfile.TemporaryDirectory() as td:
            root=P(td)
            def fake(name,content):
                p=root/name;p.write_bytes(content);return RUN.pin(p,root)
            step=fake('invalid.step',b'not a STEP');stl=fake('invalid.stl',b'not an STL');audit=fake('invalid.json',b'{"status":"fabricated"}');raw=fake('raw.json',b'{"topology_pass":true}');png=fake('invalid.png',b'not a PNG')
            d=dict(build_id='X',part_number=ROW['part_number'],revision=ROW['revision'],source=ROW['source'],producer_commit=HEAD,label_source=ROW['source'],build_source=ROW['source'],label_text=ROW['label']['text'],fit_text=None,rendered_this_build=True,label_native_verified=True,raw_topology_pass=True,step=step,stl=stl,audit=audit,independent_raw=raw,render=png,renders=dict(iso=png,label=png,underside=png),render_input_sha256=stl['sha256'])
            with self.assertRaisesRegex(ValueError,'not exact native verified'):t.verify_part(REPO,HEAD,ROW,d,root,'X',RUN,SIGNED,Mock())
            d.pop('independent_raw')
            with self.assertRaisesRegex(ValueError,'missing artifact descriptor'):t.verify_part(REPO,HEAD,ROW,d,root,'X',RUN,SIGNED,Mock())
    def test_fit_delta_mismatch(self):
        _,r,e=t.fit_contract(DOC);self.assertEqual((r,e),({},[]))
        d=copy.deepcopy(DOC);d['fit_groups'][0]['profiles'][0]['signed_delta']=.999
        _,r,e=t.fit_contract(d);self.assertTrue(e or r)
    def test_fit_members_and_value_rejected(self):
        p=DOC['fit_groups'][0]['profiles'][0]
        d=dict(build_id='X',fit_key='Y',rendered_this_build=True,nominal_clearance_value=9,members={})
        with self.assertRaisesRegex(ValueError,'wrong absolute fit'):t.verify_fit('Y',p,d,{'A'}, {},{},None,'X',RUN)
        d['nominal_clearance_value']=p['nominal_clearance_value']
        with self.assertRaisesRegex(ValueError,'membership missing'):t.verify_fit('Y',p,d,{'A'}, {},{},None,'X',RUN)
    def test_missing_current_manifest_actual_report(self):
        d=t.report(REPO,CAT,expected_checkout=HEAD)
        self.assertEqual(d['summary']['missing_current_parts'],149)
        self.assertEqual(d['summary']['released_parts'],0)
        self.assertEqual(d['summary']['verified_current_fit_profiles'],0)
        self.assertFalse(d['complete_current_engineering_evidence'])
    def test_duplicate_json_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            p=P(td)/'x.json';p.write_text('{"release":true,"release":false}')
            with self.assertRaisesRegex(ValueError,'duplicate JSON'):t.read(p)
if __name__=='__main__':unittest.main(verbosity=2)
