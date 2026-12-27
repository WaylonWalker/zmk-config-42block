"""Actual pinned source migration; mutation/receipt unit fixtures are metadata only."""
import sys,tempfile,unittest,copy,json
from pathlib import Path
from registry import *
REPO=P(sys.argv.pop(1));SOURCE=P(sys.argv.pop(1))
class RegistryTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.source=Source(REPO,SOURCE);cls.seed=bootstrap(cls.source);cls.state=verify(cls.seed,cls.seed,source=cls.source,expected_head=cls.seed[-1]['event_sha256'])
 def test_actual_history(self):
  self.assertEqual(len(self.seed),168);self.assertEqual(len(self.state['revisions']),162)
  self.assertEqual(self.seed[-1]['event_sha256'],'e68b3c83d00d8bbc07dcdaa93b8f3ebfa07ff2d2052039d087a92107948c396d')
  self.assertEqual(self.state['next_revision']['TMK-9006'],'R06');self.assertEqual(self.state['next_revision']['TMK-9005'],'R03')
  self.assertNotIn('TMK-9006 R02',self.state['revisions'])
  marks={e['data']['identity']:e['data']['mark']['printed_lines']for e in self.seed if e['kind']=='historical_build'}
  self.assertEqual(marks['TMK-9005 R02'],['9005','R02','N25']);self.assertEqual(marks['TMK-9006 R04'],['9006','R04']);self.assertEqual(marks['TMK-9006 R05'],['9006','R05'])
  self.assertEqual(set(self.state['reserved_ids']),{'TMK-9061','TMK-9062','TMK-9090'})
 def spec(self):
  d=self.state['revisions']['TMK-9006 R04']
  return dict(part_number='TMK-9006',revision='R06',geometry_key=d['geometry_key'],variant=d['variant'],category=d['category'],source_path=KNOWN['TMK-9006 R05'][0],parameters={'test_fixture_only':True,'revision_intent':'demonstrate allocation; no CAD'},fit=d['fit'])
 def new_ledger(self,t):
  p=P(t)/'ledger.jsonl';p.write_bytes(b''.join(canonical(x)+b'\n'for x in self.seed));return p
 def test_append_cas(self):
  with tempfile.TemporaryDirectory()as t:
   p=self.new_ledger(t);stale=self.seed[-1]['event_sha256'];e=allocate(p,self.seed,stale,self.spec(),self.source)
   self.assertEqual(e['data']['revision'],'R06')
   rows,st=check_chain_file(p,self.source,e['event_sha256']);self.assertEqual(st['next_revision']['TMK-9006'],'R07')
   self.assertEqual(rows[:len(self.seed)],self.seed)
   with self.assertRaisesRegex(ValueError,'stale ledger'):allocate(p,self.seed,stale,self.spec(),self.source)
 def test_reuse_gap_and_fit_rejected(self):
  mutations=[{'revision':'R04'},{'revision':'R02'},{'revision':'R07'},{'part_number':'TMK-9061','revision':'R01'},{'geometry_key':'different'}]
  for x in mutations:
   with self.subTest(x=x),tempfile.TemporaryDirectory()as t:
    p=self.new_ledger(t);sp=self.spec()|x
    with self.assertRaises(ValueError):allocate(p,self.seed,self.seed[-1]['event_sha256'],sp,self.source)
  with tempfile.TemporaryDirectory()as t:
   p=self.new_ledger(t);sp=self.spec();sp['fit']=dict(sp['fit'],fit_profile=None)
   with self.assertRaises(ValueError):allocate(p,self.seed,self.seed[-1]['event_sha256'],sp,self.source)
 def test_tamper_and_historical_forgery(self):
  rows=copy.deepcopy(self.seed);rows[1]['data']['category']='fake'
  with self.assertRaises(ValueError):verify(rows,self.seed,source=self.source,expected_head=rows[-1]['event_sha256'])
  rows=list(self.seed);d=copy.deepcopy(self.state['revisions']['TMK-9006 R05']);d['revision']='R99';append(rows,'reserve_revision',d)
  with self.assertRaisesRegex(ValueError,'fabricate'):verify(rows,self.seed,source=self.source,expected_head=rows[-1]['event_sha256'])
  with self.assertRaisesRegex(ValueError,'genesis pin'):verify(rows,rows,source=self.source,expected_head=rows[-1]['event_sha256'])
  rows=list(self.seed);append(rows,'build',{'identity':'TMK-9005 R02','release':False})
  with self.assertRaisesRegex(ValueError,'admission disabled'):verify(rows,self.seed,source=self.source,expected_head=rows[-1]['event_sha256'])
 def test_fit_mark(self):
  d=self.state['revisions']['TMK-9005 R02'];m=mark_and_filename(d)
  self.assertEqual(m['engrave_lines_compact_candidate'],['9005','R02','N25']);self.assertEqual(m['file_stem'],'TMK-9005-R02-N25')
  n=copy.deepcopy(self.state['revisions']['TMK-9031 R01']['fit'])
  self.assertEqual(fit_code(n),('-10','A15'))
  n['nominal_clearance_value']=.16
  with self.assertRaises(ValueError):fit_code(n)
 def test_unmarked_release_and_stale_manifest(self):
  # No false positive native proof: structural interface rejects release and historical
  with self.assertRaisesRegex(ValueError,'historical'):artifact_contract(self.state,'TMK-9005 R02',{},'.')
  with tempfile.TemporaryDirectory()as t:
   p=self.new_ledger(t);e=allocate(p,self.seed,self.seed[-1]['event_sha256'],self.spec(),self.source);_,st=check_chain_file(p,self.source,e['event_sha256']);d=st['revisions']['TMK-9006 R06']
   m={'identity':'TMK-9006 R06','design_sha256':digest(d),'build_id':'a'*64,'disposition':'engineering_marked_only','release':True,'artifacts':{},'label_audit':{},'source':d['source'],'parameters_sha256':d['parameters_sha256'],'render_receipt':{}}
   with self.assertRaisesRegex(ValueError,'unmarked/experimental'):artifact_contract(st,m['identity'],m,t)
   m['release']=False;m['design_sha256']='b'*64
   with self.assertRaisesRegex(ValueError,'stale revision'):artifact_contract(st,m['identity'],m,t)
 def test_artifact_filename_render_and_mark_preflight(self):
  # Deliberately artificial bytes, only metadata rejection logic; NOT CAD proof.
  with tempfile.TemporaryDirectory()as t:
   p=self.new_ledger(t);e=allocate(p,self.seed,self.seed[-1]['event_sha256'],self.spec(),self.source);_,st=check_chain_file(p,self.source,e['event_sha256']);d=st['revisions']['TMK-9006 R06']
   stem=mark_and_filename(d)['file_stem'];arts={}
   for role,ext in [('step','.step'),('stl','.stl'),('render','.png')]:
    f=P(t)/(stem+ext);fixture={'step':b'ISO-10303-21;\nEND-ISO-10303-21;','stl':b'0'*80+struct.pack('<I',1)+b'0'*50,'render':b'\x89PNG\r\n\x1a\n'+b'0000IHDR'+struct.pack('>II',1,1)}[role];f.write_bytes(fixture);arts[role]={'path':f.name,'sha256':sha(f.read_bytes())}
   audit=P(t)/'audit.json';audit.write_bytes(canonical({'part_number':'TMK-9006','revision':'R06','canonical_text':'TMK-9006 R06','status':'native_verified'}))
   m={'identity':'TMK-9006 R06','design_sha256':digest(d),'build_id':'a'*64,'disposition':'engineering_marked_only','release':False,'artifacts':arts,'label_audit':{'path':audit.name,'sha256':sha(audit.read_bytes())},'source':d['source'],'parameters_sha256':d['parameters_sha256'],'render_receipt':{'identity':'TMK-9006 R06','build_id':'a'*64,'rendered_this_build':True,'render_input_sha256':arts['stl']['sha256'],'render_sha256':arts['render']['sha256']}}
   self.assertFalse(artifact_contract(st,m['identity'],m,t)['native_admission'])
   bad=copy.deepcopy(m);bad['artifacts']['stl']['path']='TMK-9006-R04-COMMON.stl'
   with self.assertRaisesRegex(ValueError,'filename'):artifact_contract(st,m['identity'],bad,t)
   bad=copy.deepcopy(m);bad['render_receipt']['build_id']='b'*64
   with self.assertRaisesRegex(ValueError,'stale or substituted render'):artifact_contract(st,m['identity'],bad,t)
   audit.write_bytes(canonical({'part_number':'TMK-9006','revision':'R04','canonical_text':'TMK-9006 R04','status':'native_verified'}))
   m['label_audit']['sha256']=sha(audit.read_bytes())
   with self.assertRaisesRegex(ValueError,'ID/revision mismatch'):artifact_contract(st,m['identity'],m,t)
 def test_review_blockers(self):
  for mod in ({'part_number':'TMK-9998','revision':'R01','fit':{},'source_path':CAT},
              {'part_number':'TMK-9998','revision':'R01'},
              {'source_path':CAT},{'source_path':TOOLS}):
   with self.subTest(mod=mod),tempfile.TemporaryDirectory()as t:
    p=self.new_ledger(t)
    with self.assertRaises(ValueError):allocate(p,self.seed,self.seed[-1]['event_sha256'],self.spec()|mod,self.source)
  n=copy.deepcopy(self.state['revisions']['TMK-9005 R02']['fit']);n['fit_profile']='typo'
  with self.assertRaisesRegex(ValueError,'unknown fit profile'):fit_code(n)
  with self.assertRaisesRegex(ValueError,'exact typed catalog'):fit_code({})
  with tempfile.TemporaryDirectory()as t:
   p=self.new_ledger(t);e=allocate(p,self.seed,self.seed[-1]['event_sha256'],self.spec(),self.source)
   rows,_=check_chain_file(p,self.source,e['event_sha256'])
   with self.assertRaisesRegex(ValueError,'head mismatch'):verify(rows,self.seed,source=self.source,expected_head=self.seed[-1]['event_sha256'])
   for badpin in ({'sha256':'not-a-sha'},dict(e['data']['source'],sha256='0'*64),dict(e['data']['source'],object_sha='0'*40)):
    forged=copy.deepcopy(e['data']);forged['source']=badpin;fake=rows[:-1];append(fake,'reserve_revision',forged)
    with self.assertRaises((ValueError,subprocess.CalledProcessError)):verify(fake,self.seed,source=self.source,expected_head=fake[-1]['event_sha256'])
 def test_feature_root_and_receipt_alias(self):
  with self.assertRaisesRegex(ValueError,'allowlisted'):feature_source(P('cad/v22/metadata/catalog.py'),b'import cadquery as cq\ncq.Workplane()')
  with self.assertRaisesRegex(ValueError,'private/reference'):feature_source(P('cad/v22/dec26-private-native/feature.py'),b'import cadquery as cq\ncq.Workplane()')
  with tempfile.TemporaryDirectory()as t:
   p=self.new_ledger(t);e=allocate(p,self.seed,self.seed[-1]['event_sha256'],self.spec(),self.source);_,st=check_chain_file(p,self.source,e['event_sha256']);d=st['revisions']['TMK-9006 R06'];stem=mark_and_filename(d)['file_stem']
   step=P(t)/(stem+'.step');step.write_bytes(b'ISO-10303-21;\nEND-ISO-10303-21;')
   stl=P(t)/(stem+'.stl');stl.symlink_to(step)
   arts={'step':{'path':step.name,'sha256':sha(step.read_bytes())},'stl':{'path':stl.name,'sha256':sha(step.read_bytes())},'render':{'path':stem+'.png','sha256':'0'*64}}
   m={'identity':'TMK-9006 R06','design_sha256':digest(d),'build_id':'a'*64,'disposition':'engineering_marked_only','release':False,'artifacts':arts,'label_audit':{},'source':d['source'],'parameters_sha256':d['parameters_sha256'],'render_receipt':{}}
   with self.assertRaisesRegex(ValueError,'symlink'):artifact_contract(st,m['identity'],m,t)
   stl.unlink();os.link(step,stl)
   with self.assertRaisesRegex(ValueError,'hardlink'):artifact_contract(st,m['identity'],m,t)
   stl.unlink();stl.write_bytes(b'fake STL');arts['stl']['sha256']=sha(stl.read_bytes())
   with self.assertRaisesRegex(ValueError,'raw STL header'):artifact_contract(st,m['identity'],m,t)
 def test_no_kernel(self):self.assertNotIn('cadquery',sys.modules)
if __name__=='__main__':unittest.main(verbosity=2)
