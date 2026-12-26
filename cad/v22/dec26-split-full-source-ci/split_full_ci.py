"""Standalone slim family native full-switch engineering proof.
Accepted rigid inverse cluster yaw and source slim contour untouched. Fresh stock,
well and lower tool generated from source; one side at a time, exact marker,
closed inner wall, rim guard and raw mesh. No prior binary geometry operands.
"""
from pathlib import Path
import argparse,hashlib,json,sys,subprocess,os,math
from family import *
from family_proof import cut,common,valid,placed,bounds
from family_rim import build_rim
from split_stock import build_right,guard_tool
ROOT=Path(__file__).resolve().parent

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def source_digest():
 h=hashlib.sha256()
 for p in sorted(ROOT.rglob('*.py')):
  if '__pycache__' not in p.parts:h.update(str(p.relative_to(ROOT)).encode()+b'\0'+p.read_bytes()+b'\0')
 return h.hexdigest()
def write(path,o):Path(path).write_text(json.dumps(o,indent=2))
def read(path):return json.loads(Path(path).read_text())
def save_shape(s,p):assert valid(s),p;cq.exporters.export(s,str(p));return p
def load(p):s=cq.importers.importStep(str(p)).solids().val();assert valid(s),p;return s
def overlap(a,b):
 A,B=a.BoundingBox(),b.BoundingBox()
 if A.xmax<B.xmin or A.xmin>B.xmax or A.ymax<B.ymin or A.ymin>B.ymax or A.zmax<B.zmin or A.zmin>B.zmax:return 0.
 return common(a,b).Volume()
def marker(k,h):return placed(cq.Solid.makeCylinder(.025,.25,V(-.635,3.81,2.35)),k,h)
def prepare(out,name):
 p=out/'prepare';p.mkdir(parents=True,exist_ok=False);f=resolve(name);keys=build_split_layout(f);o=split_stock_parameters(f);r,meta=build_right(keys,o);assert valid(r);parts={'right':r,'left':r.mirror('YZ')};well,wmeta=build_split_rounded_well(f);rim,rmeta=build_rim(f);rim=split_native_transform(rim,f);assert valid(well) and valid(rim);save_shape(well,p/'well-tool.step');save_shape(rim,p/'rim-tool.step')
 report=dict(source_only=True,source_digest=source_digest(),source_commit=os.environ.get('GITHUB_SHA'),preset=name,key_count=2*len(keys),standalone_stock=meta,well=wmeta,rim=rmeta,layout=family_spec(f,electronics=Electronics(mode='split')),stages=[])
 for h,s in parts.items():
  assert valid(s);save_shape(s,p/f'{h}-stock.step');t=well if h=='right' else well.mirror('YZ');u=cut(s,t);assert valid(u);save_shape(u,p/f'{h}-well.step');report['stages'].append(dict(hand=h,stock_volume_mm3=s.Volume(),rounded_well_volume_mm3=u.Volume(),valid=True,solids=1));print(report['stages'][-1],flush=True)
 subprocess.run([sys.executable,str(ROOT/'lower_v9/assemble_negative_v9.py'),str(p/'lower-native-full.step')],cwd=str(p),check=True);s=load(p/'lower-native-full.step');t=common(s,cq.Solid.makeBox(60,60,30.1,V(-30,-30,-20)));assert valid(t);save_shape(t,p/'lower-native-clipped.step');report.update(status='prepared',generated_inputs=[dict(path=f.name,sha256=sha(f),bytes=f.stat().st_size) for f in sorted(p.glob('*.step'))]);write(p/'manifest.json',report);print('PREPARED',name,flush=True)
def verify(out,name):
 p=out/'prepare';m=read(p/'manifest.json');assert m['source_only'] and m['source_digest']==source_digest() and m['source_commit']==os.environ.get('GITHUB_SHA') and m['preset']==name and m['status']=='prepared'
 for r in m['generated_inputs']:
  f=p/r['path'];assert f.stat().st_size==r['bytes'] and sha(f)==r['sha256'],f
 return p,m

def component(out,name,h):
 p,m=verify(out,name);d=out/h;d.mkdir(exist_ok=False);f=resolve(name);keys=build_split_layout(f);o=split_stock_parameters(f);s=load(p/f'{h}-well.step');t=common(load(p/'lower-native-full.step'),cq.Solid.makeBox(60,60,30.1,V(-30,-30,-20)));assert valid(t);rows=[];report=dict(source_only=True,source_digest=m['source_digest'],source_commit=m['source_commit'],preset=name,part=h,key_count=len(keys),status='running',rows=rows);q=d/'proof.json'
 def log(r):rows.append(r);write(q,report);print(r,flush=True)
 for i,k in enumerate(keys):
  a=placed(t,k,h);w=marker(k,h);b=overlap(s,w);bv=s.Volume();z=cut(s,a);assert valid(z);e=overlap(z,w);assert abs(b-e)<1e-7 and abs(e-w.Volume())<1e-7 and bv-z.Volume()>1e-6
  log(dict(stage='actual native lower cut',index=i+1,removed_mm3=bv-z.Volume(),marker_before_mm3=b,marker_after_mm3=e,marker_expected_mm3=w.Volume(),valid=True,solids=1));s=z
  if (i+1)%3==0 or i+1==len(keys):save_shape(s,d/f'checkpoint-{i+1:02}.step')
 s=load(d/f'checkpoint-{len(keys):02}.step');r,_=build_rim(f);r=split_native_transform(r,f);r=r if h=='right' else r.mirror('YZ');assert r.BoundingBox().zmin>2.6;bv=s.Volume();a=cut(s,r);assert valid(a);log(dict(stage='actual native rim',removed_mm3=bv-a.Volume(),marker_change_mm3=0.,proof='strictly disjoint source rim and retained marker Z ranges',valid=True,solids=1));s=a
 # Actual source stock/complete-case inside protected strip (not just a representative).
 w=guard_tool(keys,o);w=w if h=='right' else w.mirror('YZ');stock=load(p/f'{h}-stock.step');before=common(stock,w);after=common(s,w);added=cut(after,before).Volume();removed=cut(before,after).Volume();assert max(added,removed)<1e-5;log(dict(stage='complete standalone preserved 4mm inside wall',stock_guard_volume_mm3=before.Volume(),added_mm3=added,removed_mm3=removed,valid=True))
 save_shape(s,d/f'{h}.step');s.exportStl(str(d/f'{h}.stl'),.035,.12,relative=False);r=subprocess.run([sys.executable,str(ROOT/'audit_raw_stl.py'),str(d/f'{h}.stl')],capture_output=True,text=True);(d/'raw-audit-run.log').write_text(r.stdout+r.stderr);print(r.stdout,flush=True);assert r.returncode==0,'raw failed, no mesh repair';report.update(status='native engineering proof exact raw topology pass',final_volume_mm3=s.Volume(),mesh_sha256=sha(d/f'{h}.stl'),step_sha256=sha(d/f'{h}.step'),source_prepare_manifest_sha256=sha(p/'manifest.json'));write(q,report);print('COMPLETE',name,h,flush=True)
def main():
 a=argparse.ArgumentParser();a.add_argument('command',choices=['prepare','left','right']);a.add_argument('preset',choices=list(SPLIT_PRESETS));a.add_argument('--output',type=Path,required=True);x=a.parse_args();out=x.output.resolve();out.mkdir(parents=True,exist_ok=True)
 if x.command=='prepare':prepare(out,x.preset)
 else:component(out,x.preset,x.command)
if __name__=='__main__':main()
