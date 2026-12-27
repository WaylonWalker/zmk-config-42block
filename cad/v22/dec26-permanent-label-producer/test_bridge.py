"""Source metadata tests only. Artificial exchange payloads here are NOT CAD."""
import copy,json,sys,tempfile,unittest,subprocess
from pathlib import Path
from producer_bridge import *
REPO=P(sys.argv.pop(1));FIX=P(sys.argv.pop(1));LEDGER=P(sys.argv.pop(1))
class Bridge(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.R=load_registry(FIX);s=cls.R.Source(REPO,FIX)
  cls.rows,cls.state=cls.R.check_chain_file(LEDGER,s,'e68b3c83d00d8bbc07dcdaa93b8f3ebfa07ff2d2052039d087a92107948c396d')
  cls.params=params_file()
 def test_actual_plan_no_reservation(self):
  p=propose(self.state,self.params)
  self.assertEqual((p['part_number'],p['revision']),('TMK-9010','R02'))
  self.assertIsNone(p['fit']['fit_profile'])
  self.assertNotIn(IDENTITY,self.state['revisions'])
  self.assertEqual(self.params['source_marker_diameter_mm'],.05)
  self.assertEqual(self.params['original_stock_mm']['origin'],[-13,-21,0])
 def test_execute_without_reservation(self):
  with self.assertRaisesRegex(ValueError,'reserve reviewed exact'):checked_reservation(self.R,self.state,self.params,None)
 def test_changed_highwater_rejects(self):
  s=copy.deepcopy(self.state);s['next_revision']['TMK-9010']='R03'
  with self.assertRaisesRegex(ValueError,'no longer next'):propose(s,self.params)
 def test_catalog_snapshot_exact_one_row(self):
  src=read(FIX/CAT);d={'part_number':'TMK-9010','revision':'R02','geometry_key':'calibration-9010:coupon','source':{'commit':'a'*40,'path':COUPON,'object_sha':'b'*40,'sha256':'c'*64}}
  result,row=stage_catalog(src,d);old={x['part_number']:x for x in src['parts']};new={x['part_number']:x for x in result['parts']}
  self.assertEqual(set(old),set(new));self.assertEqual([k for k in old if old[k]!=new[k]],['TMK-9010'])
  self.assertEqual(row['revision_history'][-1],old['TMK-9010'])
  self.assertEqual(row['label']['text'],IDENTITY);self.assertFalse(row['release'])
  self.assertEqual(src['fit_groups'],result['fit_groups'])
 def fixture(self,t):
  raw=P(t)/'raw';raw.mkdir()
  # Intentionally fake bytes, only reversible basename normalization test.
  for n,b in [('labeled-part.step',b'metadata test STEP bytes'),('labeled-part.stl',b'metadata test STL bytes')]: (raw/n).write_bytes(b)
  f={n:sha(raw/n)for n in ('labeled-part.step','labeled-part.stl')}
  a={'status':'native_verified','files_sha256':f,'print_stl':'labeled-part.stl','placement':{'print_transform':self.params['label']['print_transform']},'raw':{'input':'labeled-part.stl','sha256':f['labeled-part.stl']},'print_raw':{'input':'labeled-part.stl','sha256':f['labeled-part.stl']},'actual_scalar':.1234567}
  write(raw/'label-audit.json',a);return raw,a
 def test_canonicalization_exact_bytes_and_scalar(self):
  with tempfile.TemporaryDirectory()as t:
   raw,a=self.fixture(t);step,stl,ap,n=canonicalize(raw,P(t)/'output','TMK-9010-R02')
   self.assertEqual(step.read_bytes(),(raw/'labeled-part.step').read_bytes());self.assertEqual(stl.read_bytes(),(raw/'labeled-part.stl').read_bytes())
   b=read(ap);self.assertEqual(b['actual_scalar'],a['actual_scalar']);self.assertEqual(b['raw']['input'],'TMK-9010-R02.stl');self.assertEqual(n['original_audit_sha256'],sha(raw/'label-audit.json'))
 def test_canonicalization_reject_tamper_and_mispose(self):
  with tempfile.TemporaryDirectory()as t:
   raw,a=self.fixture(t);(raw/'labeled-part.stl').write_bytes(b'changed')
   with self.assertRaisesRegex(ValueError,'hash mismatch'):canonicalize(raw,P(t)/'output','TMK-9010-R02')
  with tempfile.TemporaryDirectory()as t:
   raw,a=self.fixture(t);a['print_stl']='labeled-part-PRINT.stl';write(raw/'label-audit.json',a)
   with self.assertRaisesRegex(ValueError,'identity print'):canonicalize(raw,P(t)/'output','TMK-9010-R02')
 def test_render_receipt_exact_source_and_mesh(self):
  row={'part_number':'TMK-9010','revision':'R02','source':{'fixture':True}}
  m=dict(row,build_id='abc',label_native_verified=True,raw_topology_pass=True,rendered_this_build=True,render_input_sha256='123',stl={'sha256':'123'})
  doc={'parts':{IDENTITY:m},'build_id':'abc','source_checkout':'source','source_catalog_sha256':'catalog'};self.assertEqual(render_record(doc,row,'abc','123','source','catalog'),m)
  for field,val in [('revision','R01'),('build_id','other'),('render_input_sha256','other'),('rendered_this_build',False)]:
   bad=copy.deepcopy(doc);bad['parts'][IDENTITY][field]=val
   with self.assertRaises(ValueError):render_record(bad,row,'abc','123','source','catalog')
 def test_actual_validator_nonzero_or_partial_reject(self):
  with tempfile.TemporaryDirectory()as t:
   for cmd in ("print('{\"passed\": false}')","print('{\"passed\": true}');raise SystemExit(1)"):
    with self.assertRaises(ValueError):run_json([sys.executable,'-c',cmd],P(t)/'out.json')
 def test_render_path_and_manifest_provenance(self):
  with tempfile.TemporaryDirectory()as t:
   root=P(t)/'root';root.mkdir();img=root/'actual.png';img.write_bytes(b'metadata test')
   with self.assertRaisesRegex(ValueError,'unsafe render path'):copy_receipt(root,'../actual.png',P(t)/'dest',sha(img))
   (root/'alias.png').symlink_to(img)
   with self.assertRaisesRegex(ValueError,'symlink render path'):copy_receipt(root,'alias.png',P(t)/'dest',sha(img))
   copy_receipt(root,'actual.png',P(t)/'dest',sha(img))
  with self.assertRaisesRegex(ValueError,'stale complete render manifest'):render_record({}, {},'abc','123','source','catalog')
 def test_no_cad_import(self):self.assertNotIn('cadquery',sys.modules)
if __name__=='__main__':unittest.main(verbosity=2)
