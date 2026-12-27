"""Cheap actual runtime/checkout tests, no CAD."""
from pathlib import Path
import tempfile,unittest,subprocess,json,sys,os,zipfile,copy
from runtime_guard import *
HERE=P(__file__).resolve().parent
REPO=P(sys.argv.pop(1));NAMED=P(sys.argv.pop(1));REF='662f07b268cddf7e11bd4f5f2e73e7d470870c97'
class RuntimeTests(unittest.TestCase):
 def test_actual_isolated_runtime(self):
  # This process is launched with -I -B in the caller; import path is explicit.
  r=runtime_gate(json.loads((HERE/'runtime-reviewed-candidate.json').read_text()))
  self.assertEqual(r['required_flags']['optimize'],0)
  self.assertNotIn('cadquery',sys.modules)
 def test_dirty_untracked_ignored_reject(self):
  with tempfile.TemporaryDirectory()as t:
   p=P(t);subprocess.run(['git','init','-q',str(p)],check=True)
   (p/'f.py').write_text('x=1\n');(p/'.gitignore').write_text('*.pyc\n')
   subprocess.run(['git','-C',t,'add','f.py','.gitignore'],check=True)
   subprocess.run(['git','-C',t,'-c','user.name=Fixture','-c','user.email=fixture@example.invalid','commit','-qm','fixture'],check=True)
   ref=subprocess.check_output(['git','-C',t,'rev-parse','HEAD'],text=True).strip()
   self.assertTrue(checkout_guard(p,ref))
   (p/'shadow.py').write_text('x=2')
   with self.assertRaisesRegex(ValueError,'not pristine'):checkout_guard(p,ref)
   (p/'shadow.py').unlink();(p/'shadow.pyc').write_bytes(b'test')
   with self.assertRaisesRegex(ValueError,'not pristine'):checkout_guard(p,ref)
   (p/'shadow.pyc').unlink();(p/'f.py').write_text('x=3')
   with self.assertRaisesRegex(ValueError,'not pristine'):checkout_guard(p,ref)
 def test_output_disjoint(self):
  with tempfile.TemporaryDirectory()as t:
   p=P(t);repo=p/'repo';repo.mkdir();ledger=p/'ledger.jsonl';ledger.write_text('fixture')
   self.assertEqual(disjoint_output(p/'run',repo,ledger),p/'run')
   for o in (repo/'new',repo,p,ledger):
    with self.assertRaises(ValueError):disjoint_output(o,repo,ledger)
 def test_child_clean_isolated(self):
  with tempfile.TemporaryDirectory()as t:
   p=P(t);env=clean_env(p);f=p/'fixture.py';f.write_text("import sys,os,json\nprint(json.dumps({'flags':[sys.flags.isolated,sys.flags.dont_write_bytecode,sys.flags.optimize],'path':os.environ.get('PYTHONPATH'),'home':os.environ.get('HOME')}))")
   r=json.loads(subprocess.check_output(iso_python(f),env=env,cwd=p,text=True))
   self.assertEqual(r['flags'],[1,1,0]);self.assertIsNone(r['path']);self.assertEqual(r['home'],str(p/'runtime-home'))
 def test_final_input_integrity(self):
  with tempfile.TemporaryDirectory()as t:
   p=P(t);repo=p/'repo';repo.mkdir()
   subprocess.run(['git','init','-q',str(repo)],check=True)
   f=repo/'source.py';f.write_text('x=1\n');subprocess.run(['git','-C',str(repo),'add','source.py'],check=True)
   subprocess.run(['git','-C',str(repo),'-c','user.name=Fixture','-c','user.email=fixture@example.invalid','commit','-qm','fixture'],check=True)
   ref=subprocess.check_output(['git','-C',str(repo),'rev-parse','HEAD'],text=True).strip()
   class MetadataFixture:
    def read(self,n):return (repo/n).read_bytes(),{'sha256':sha(repo/n)}
   ledger=p/'ledger';font=p/'font';ledger.write_bytes(b'ledger fixture');font.write_bytes(b'font fixture')
   src=MetadataFixture();before=input_snapshot(repo,src,ledger,font,ref,['source.py'])
   self.assertEqual(final_integrity(before,repo,src,ledger,font,ref),before)
   ledger.write_bytes(b'changed ledger')
   with self.assertRaisesRegex(ValueError,'changed during build'):final_integrity(before,repo,src,ledger,font,ref)
 def test_actual_current_baseline_and_optional_original(self):
  original=json.loads((HERE/'r01-source-recovery.json').read_text())
  params=json.loads((HERE/'coupon-9010-r02-parameters.json').read_text())
  with tempfile.TemporaryDirectory()as t:
   source=P(t)
   with zipfile.ZipFile(NAMED)as z:
    for name,d in original['nine_matching_source_modules'].items():
     p=source/d['current_source_path'];p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(z.read(name))
   rec=engineering_baseline_gate(REPO,source,REF,original,params,True)
   self.assertTrue(rec['nine_frozen_modules_verified']);self.assertEqual(rec['historical_comparison'],'optional_unverified');self.assertFalse(rec['physical_release'])
   with self.assertRaisesRegex(ValueError,'explicit acceptance'):engineering_baseline_gate(REPO,source,REF,original,params,False)
   bad=copy.deepcopy(params);bad['baseline_policy']['historical_comparison']='passed'
   with self.assertRaisesRegex(ValueError,'baseline policy'):engineering_baseline_gate(REPO,source,REF,original,bad,True)
   bad=copy.deepcopy(params);bad['baseline_policy']['historical_r01_step_sha256']='0'*64
   with self.assertRaisesRegex(ValueError,'original optional reference SHA'):engineering_baseline_gate(REPO,source,REF,original,bad,True)
   d=next(iter(original['nine_matching_source_modules'].values()));p=source/d['current_source_path'];p.write_bytes(p.read_bytes()+b'\n# changed')
   with self.assertRaisesRegex(ValueError,'frozen current native source changed'):engineering_baseline_gate(REPO,source,REF,original,params,True)
if __name__=='__main__':unittest.main(verbosity=2)
