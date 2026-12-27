"""Cheap metadata/compact policy tests; no native/import or registry writes."""
import ast,copy,json,pathlib as P,sys,tempfile,unittest,hashlib,types
import producer_r03 as b
repo=P.Path(sys.argv.pop(1));ledger=P.Path(sys.argv.pop(1));p=b.settings()
R=b.load(repo/b.REG,'r03_test_reg');cfg=b.read(repo/b.HERE/'parameters.json')
rows,state=R.check_chain_file(ledger,R.Source(repo,repo),p['prior_head'])
class Test(unittest.TestCase):
 def test_plan_actual_reserved_r02(self):
  s=b.plan(R,state,cfg);self.assertEqual(s['allocation']['revision'],'R03');self.assertEqual(s['printed_text'],'9010-R03');self.assertFalse(s['registry_native_event'])
 def test_not_next_and_no_execute_reservation(self):
  s=copy.deepcopy(state);s['next_revision']['TMK-9010']='R04'
  with self.assertRaises(ValueError):b.plan(R,s,cfg)
  with self.assertRaises(ValueError):b.confirm_reserved(R,state,cfg,repo,p['reviewed_base'])
 def test_committed_base_pins(self):
  self.assertEqual(len(b.checked_source(repo,p['reviewed_base'],p)),len(set(p['exact_source_pins'])|set(cfg['source_pins'])|{b.HERE+'coupon_r03.py'}))
 def test_compact_literal_only(self):
  design='a'*64;d={'part_number':'TMK-9010','revision':'R03'}
  a={'canonical_text':'TMK-9010 R03','actual_printed_text':'9010-R03','printed_lines':['9010-R03'],'policy':'part_specific_monoline_no_fit_v1','glyph_method':'native_monoline_authored_polygons','font':None,'design_sha256':design,'diagnostic':{'design_sha256':design},'status':'compact_native_engineering_verified','raw_verified':True,'step_exact_material_verified':True,'support_physical_verified':False,'release':False}
  self.assertTrue(b.compact_asset_gate(a,d,b.STEM,design))
  for key,value in [('printed_lines',['TMK-9010','R03']),('actual_printed_text','9010-R02'),('font',{'family':'fake'}),('release',True),('raw_verified',False)]:
   q=dict(a);q[key]=value
   with self.assertRaises(ValueError):b.compact_asset_gate(q,d,b.STEM,design)
  with self.assertRaises(ValueError):b.compact_asset_gate(a,d,b.STEM,'b'*64)
 def test_malformed_journal_rejected(self):
  with tempfile.TemporaryDirectory()as t:
   q=P.Path(t)/'fake.jsonl';q.write_text('{"seq":0,"kind":"start"}\n{"seq":1,"kind":"finish"}\n')
   with self.assertRaises(ValueError):b.read_trace(q,{})
 def test_actual_coupon_import_paths_and_preloads(self):
  pins=b.checked_source(repo,p['reviewed_base'],p)
  saved={k:sys.modules.get(k)for k in b.LOCAL_IMPORTS};path=list(sys.path)
  try:
   self.assertTrue(all(v is None for v in saved.values()))
   sys.modules['glyph_plan']=types.ModuleType('glyph_plan')
   with self.assertRaises(ValueError):b.load_coupon(repo,pins)
   del sys.modules['glyph_plan']
   b.load_coupon(repo,pins);b.verify_coupon_imports(repo,pins)
   q=dict(pins);q[b.HERE+'nd_ops.py']='0'*64
   with self.assertRaises(ValueError):b.verify_coupon_imports(repo,q)
   module=sys.modules['compact_policy'];original=module.__file__;module.__file__='/not-the-reviewed-module.py'
   with self.assertRaises(ValueError):b.verify_coupon_imports(repo,pins)
   module.__file__=original
   self.assertNotIn('cadquery',sys.modules);self.assertNotIn('OCP',sys.modules)
  finally:
   sys.path[:]=path
   for k,v in saved.items():
    if v is None:sys.modules.pop(k,None)
    else:sys.modules[k]=v
 def test_signed_roundtrip_before_mesh(self):
  tree=ast.parse(P.Path(b.__file__).read_text())
  fn=next(n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name=='execute')
  calls=[n for n in ast.walk(fn)if isinstance(n,ast.Call)and isinstance(n.func,ast.Attribute)]
  step=next(x.lineno for x in calls if x.func.attr=='export')
  cuts=[x.lineno for x in calls if x.func.attr=='cut']
  mesh=next(x.lineno for x in calls if x.func.attr=='exportStl')
  self.assertTrue(cuts and step<min(cuts)<=max(cuts)<mesh)
 def test_no_native_or_allocation(self):
  self.assertNotIn('cadquery',sys.modules);self.assertNotIn('OCP',sys.modules)
  self.assertEqual(b.sha(ledger),p['prior_ledger_sha256'])
if __name__=='__main__':unittest.main()
