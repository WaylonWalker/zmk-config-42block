"""Contract tests only: tiny fixtures are not gallery or keyboard builds."""
import ast,json,tempfile,unittest,zipfile,hashlib,copy,shutil,struct
from unittest.mock import patch
from pathlib import Path
from PIL import Image
from build_variant import verify_canonical_payload
from publish_gallery import collect,validate_artifact,valid_manifest,public_asset_url,present,audit_actual_raw,actions_artifact_link
from datetime import datetime,timezone
from variants import VARIANTS
A='a'*40;B='b'*40;REPO='owner/repo'
def meta(p):return dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
def fixture(root,k,sha=A,run='1'):
 v=VARIANTS[k];p=root/('gallery-'+k);p.mkdir(parents=True);meshes={}
 for h in v.parts:
  stem=h+'-full-lower' if v.scope=='full-lower' else h+'-representative' if h!='center' else 'center-unpopulated-stock'
  (p/f'{stem}.step').write_bytes(('TEST ONLY '+h).encode())
  # Real tiny tetrahedron, test-only; never render or publish it as keyboard.
  vtx=[(0.,0.,0.),(1.,0.,0.),(0.,1.,0.),(0.,0.,1.)];faces=[(0,2,1),(0,1,3),(0,3,2),(1,2,3)];blob=bytearray(80)+bytearray(struct.pack('<I',len(faces)))
  for f in faces:blob.extend(struct.pack('<12fH',0.,0.,0.,*(q for i in f for q in vtx[i]),0))
  (p/f'{stem}.stl').write_bytes(blob);raw=audit_actual_raw(p/f'{stem}.stl');assert raw['topology_pass']
  j=p/f'{h}-raw.json';j.write_text(json.dumps(raw))
  meshes[h]=dict(mesh=meta(p/f'{stem}.stl'),step=meta(p/f'{stem}.step'),audit=meta(j),triangles=4)
 extras=[]
 if k=='joined42':
  for n in ('power-holder-installed.stl','power-grip-installed.stl'):
   (p/n).write_bytes((p/meshes['left']['mesh']['name']).read_bytes());extras.append(meta(p/n))
 for n in ('top','bottom','iso'):Image.new('RGB',(800,400),'#123456' if v.scope=='full-lower' else '#aa0033').save(p/f'{n}.png')
 a=p/f'portajohn-{k}-{v.scope}-{sha[:12]}-engineering-proof.zip'
 with zipfile.ZipFile(a,'w') as z:
  for h,d in meshes.items():
   for x in ('mesh','step','audit'):z.write(p/d[x]['name'],d[x]['name'])
  for d in extras:z.write(p/d['name'],d['name'])
  z.writestr('READ-FIRST.txt','TEST FIXTURE ONLY')
 m=dict(schema=1,variant=k,title=v.title,size=v.size,source_sha=sha,run_id=run,artifact_name='gallery-'+k,scope=v.scope,key_count=v.keys,lower_cuts=v.lower_cuts,caption=v.caption,source_only=True,raw_topology_pass=True,engineering_preview_only=True,meshes=meshes,render_inputs=[meshes[h]['mesh'] for h in v.parts]+extras,images={n:meta(p/f'{n}.png') for n in ('top','bottom','iso')},archive=meta(a));(p/'manifest.json').write_text(json.dumps(m));return p,m
class GateTest(unittest.TestCase):
 def setUp(self):self.t=tempfile.TemporaryDirectory();self.r=Path(self.t.name);self.inp=self.r/'incoming';self.dest=self.r/'gallery'
 def tearDown(self):self.t.cleanup()
 def test_scope_source_file_and_archive_mismatch(self):
  p,m=fixture(self.inp,'joined36-compact');self.assertEqual(validate_artifact(p,A,'1')['lower_cuts'],6)
  with self.assertRaises(ValueError):validate_artifact(p,B,'1')
  with self.assertRaises(ValueError):validate_artifact(p,A,'2')
  bad=copy.deepcopy(m);bad['lower_cuts']=36;(p/'manifest.json').write_text(json.dumps(bad))
  with self.assertRaises(ValueError):validate_artifact(p,A,'1')
  (p/'manifest.json').write_text(json.dumps(m));(p/m['meshes']['left']['mesh']['name']).write_bytes(b'bad')
  with self.assertRaises(ValueError):validate_artifact(p,A,'1')
 def test_retain_only_actual_success_no_placeholder(self):
  p,m=fixture(self.inp,'split36');rows,bad=collect(self.inp,self.dest,A,'1');self.assertEqual(list(rows),['split36']);self.assertEqual(bad,{})
  with self.assertRaises(RuntimeError):present(self.dest,rows,A,REPO,None,bad)
  self.assertFalse((self.dest/'gallery.png').exists())
  self.assertFalse(list(self.dest.rglob('*.stl')));self.assertFalse(list(self.dest.rglob('*.zip')))
  shutil.rmtree(self.inp);p,m=fixture(self.inp,'split42',B,'2');pbad,mbad=fixture(self.inp,'split36',B,'2');(pbad/'iso.png').write_bytes(b'tampered');fixture(self.inp,'joined42',B,'2')
  rows,bad=collect(self.inp,self.dest,B,'2');self.assertEqual(rows['split36']['source_sha'],A);self.assertEqual(rows['split42']['source_sha'],B);self.assertIn('split36',bad)
  present(self.dest,rows,B,REPO,None,bad);doc=(self.dest/'README.md').read_text();self.assertIn('retained last successful proof',doc);self.assertIn('No verified image yet',doc);self.assertTrue((self.dest/'gallery.png').is_file());self.assertIn('## Fully populated native variants',doc);self.assertIn('## Full population pending',doc);self.assertIn('## Representative engineering proofs',doc)
  self.assertLess(doc.index('./joined42/iso.png'),doc.index('## Representative engineering proofs'));self.assertGreater(doc.index('./split36/iso.png'),doc.index('## Representative engineering proofs'))
  index=json.loads((self.dest/'index.json').read_text());self.assertEqual(index['full_available'],['joined42']);self.assertEqual(index['representative_available'],['split36','split42']);self.assertIn('split36',index['pending_full']);self.assertIn('macro15',index['pending_full']);self.assertIn('macro9',index['pending_full']);self.assertIn('Macro15 (3 × 5)',doc);self.assertIn('Macro9 (3 × 3)',doc)
  self.assertIs(index['print_eligible'],False);self.assertIs(index['native_label_verified'],False);self.assertEqual(set(index['manufacturing']),set(index['available']));self.assertTrue(all(q['print_eligible']is False and q['native_label_verified']is False for q in index['manufacturing'].values()));self.assertIn('not print-eligible',doc);self.assertNotIn('print_eligible',index['variants']['split36'])
  with Image.open(self.dest/'gallery.png') as img:self.assertNotIn((170,0,51),set(img.convert('RGB').getdata()));self.assertIn((18,52,86),set(img.convert('RGB').getdata()))
  with self.assertRaises(RuntimeError):collect(self.r/'missing',self.dest,'c'*40,'3')

 def test_preview_eligibility_strict_false_and_legacy(self):
  p,m=fixture(self.inp,'split36');valid_manifest(m) # historical missing fields are accepted only as previews
  q=dict(m,print_eligible=False,native_label_verified=False);valid_manifest(q)
  for field in ('print_eligible','native_label_verified'):
   for invalid in (True,0,1,None,'false',{}):
    z=dict(q);z[field]=invalid
    with self.assertRaises(ValueError):valid_manifest(z)
  # A separate engineering proof archive index must also be explicit and non-printable.
  import release_draft
  out=self.r/'release-draft';argv=['release_draft','--incoming',str(self.inp),'--sha',A,'--run-id','1','--output',str(out)]
  with patch('sys.argv',argv):release_draft.main()
  index=json.loads((out/'proof-index.json').read_text());self.assertIs(index['print_eligible'],False);self.assertIs(index['native_label_verified'],False)
  self.assertIn('print eligibility are not verified',(out/'RELEASE-NOTES.md').read_text())
 def test_fresh_builder_manifests_explicitly_false(self):
  for name in ('build_variant.py','build_full_native_gallery.py'):
   t=ast.parse(Path(__file__).with_name(name).read_text());found=[]
   for n in ast.walk(t):
    if isinstance(n,ast.Dict):
     vals={k.value:v for k,v in zip(n.keys,n.values) if isinstance(k,ast.Constant)and isinstance(k.value,str)}
     if 'engineering_preview_only'in vals and 'meshes'in vals:found.append(vals)
   self.assertEqual(len(found),1)
   for field in ('print_eligible','native_label_verified'):
    self.assertIsInstance(found[0][field],ast.Constant);self.assertIs(found[0][field].value,False)
 def test_release_only_actual_published_digest(self):
  p,m=fixture(self.inp,'split36');rel=self.r/'release';rel.mkdir();tag='cad-proof-'+A;fn=m['archive']['name'];url=f'https://github.com/{REPO}/releases/download/{tag}/{fn}'
  r=dict(tag_name=tag,draft=True,prerelease=True,assets=[dict(name=fn,browser_download_url=url,state='uploaded',size=m['archive']['bytes'],digest='sha256:'+m['archive']['sha256'])]);f=rel/(A+'.json');f.write_text(json.dumps(r));self.assertIsNone(public_asset_url(m,rel,REPO));r['draft']=False;f.write_text(json.dumps(r));self.assertEqual(public_asset_url(m,rel,REPO),url);r['assets'][0]['digest']='sha256:'+'0'*64;f.write_text(json.dumps(r));self.assertIsNone(public_asset_url(m,rel,REPO))
 def test_temporary_artifact_requires_exact_source_nonexpired_metadata(self):
  p,m=fixture(self.inp,'split36');a=self.r/'artifacts';a.mkdir();f=a/'1.json';repo=REPO
  r=dict(id=123, name=m['artifact_name'],expired=False,size_in_bytes=100,expires_at='2030-01-01T00:00:00Z',url=f'https://api.github.com/repos/{repo}/actions/artifacts/123',archive_download_url=f'https://api.github.com/repos/{repo}/actions/artifacts/123/zip',workflow_run=dict(id=1,head_sha=A,head_branch='feat/portajohn-v22-native',repository_id=42,head_repository_id=42));now=datetime(2029,1,1,tzinfo=timezone.utc)
  def write(rows):f.write_text(json.dumps(dict(total_count=len(rows),artifacts=rows)))
  write([r]);self.assertEqual(actions_artifact_link(m,a,repo,now)['url'],f'https://github.com/{repo}/actions/runs/1/artifacts/123')
  for key,value in [('expired',True),('expires_at','2028-12-31T00:00:00Z'),('name','wrong-artifact'),('url','https://example.com/invalid')]:
   bad=copy.deepcopy(r);bad[key]=value;write([bad]);self.assertIsNone(actions_artifact_link(m,a,repo,now))
  for key,value in [('head_sha',B),('id',2),('head_repository_id',99),('head_branch','main')]:
   bad=copy.deepcopy(r);bad['workflow_run'][key]=value;write([bad]);self.assertIsNone(actions_artifact_link(m,a,repo,now))
  write([r,r]);self.assertIsNone(actions_artifact_link(m,a,repo,now));write([]);self.assertIsNone(actions_artifact_link(m,a,repo,now))
 def test_full_native_scope_never_regresses(self):
  from publish_gallery import should_replace
  from variants import variant_for_manifest,artifact_name_for
  self.assertFalse(should_replace({'scope':'full-lower'},{'scope':'representative'}))
  self.assertTrue(should_replace({'scope':'representative'},{'scope':'full-lower'}))
  self.assertTrue(should_replace(None,{'scope':'representative'}))
  self.assertEqual(variant_for_manifest('joined36-compact','full-lower').lower_cuts,36)
  self.assertEqual(variant_for_manifest('joined36-compact','representative').lower_cuts,6)
  self.assertEqual(artifact_name_for('joined36-compact','full-lower'),'gallery-full-joined36-compact')
 def test_canonical_intake_checks_part_and_artifact_bytes(self):
  names = ("left.step", "left.stl", "left-cut-proof.json", "left-raw-mesh.json",
           "left-markers.json", "left-rim-proof.json", "left-regular-routing-proof.json",
           "left-thumb-routing-proof.json")
  for name in names:
   (self.r / name).write_text("test fixture only: " + name)
  proof = dict(part="left", source_commit=A, scope="full", lower_keys_per_side=21,
               source_only=True, artifacts=[meta(self.r / name) for name in names])
  manifest = self.r / "left-build-metadata.json"
  manifest.write_text(json.dumps(proof))
  self.assertEqual(verify_canonical_payload(self.r, "left", A), (manifest, sorted(names)))
  for part in ("right", "center"):
   manifest.write_text(json.dumps(dict(proof, part=part)))
   with self.assertRaisesRegex(RuntimeError, "scope/source mismatch"):
    verify_canonical_payload(self.r, "left", A)
  manifest.write_text(json.dumps(dict(proof, artifacts=proof["artifacts"][:-1])))
  with self.assertRaisesRegex(RuntimeError, "artifact list mismatch"):
   verify_canonical_payload(self.r, "left", A)
  manifest.write_text(json.dumps(proof))
  (self.r / "left.step").write_text("changed payload")
  with self.assertRaisesRegex(RuntimeError, "artifact integrity mismatch: left.step"):
   verify_canonical_payload(self.r, "left", A)

 def test_raw_mismatch_rejected_even_with_hashes(self):
  p,m=fixture(self.inp,'split36');j=p/m['meshes']['left']['audit']['name'];r=json.loads(j.read_text());r['degenerate']=1;j.write_text(json.dumps(r));m['meshes']['left']['audit']=meta(j);(p/'manifest.json').write_text(json.dumps(m));
  with self.assertRaises(ValueError):validate_artifact(p,A,'1')
if __name__=='__main__':
 import shutil
 unittest.main()
