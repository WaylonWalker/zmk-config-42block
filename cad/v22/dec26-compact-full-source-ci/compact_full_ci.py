"""Source-only compact289 full lower-population engineering proof.
Fresh native stock/tool/hardware generation; no original or prior native CAD as
operative source. Prepare once, then independently verify 3 native parts with
source/output hashes. Final files are engineering proof, not print release.
"""
from pathlib import Path
import argparse,hashlib,json,sys,subprocess,os,math
from itertools import product
from dataclasses import replace
from family import *
from family_proof import cut,common,valid,placed,bounds
from family_rim import build_rim
from compact_route_native import Route,network,source_trunk,wire_witness
ROOT=Path(__file__).resolve().parent
FAMILY=replace(PRESETS['narrow36'],outward_offset_mm=-16.5)
KEYS=build_layout(FAMILY)
assert len(KEYS)==18 and abs(stock_parameters(FAMILY).half_width-144.5)<1e-10

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def source_digest():
 h=hashlib.sha256()
 for p in sorted(ROOT.rglob('*.py')):
  if '__pycache__' not in p.parts:h.update(str(p.relative_to(ROOT)).encode()+b'\0'+p.read_bytes()+b'\0')
 return h.hexdigest()
def write(path,o):Path(path).write_text(json.dumps(o,indent=2))
def read(path):return json.loads(Path(path).read_text())
def save_shape(s,p):
 assert valid(s),p;cq.exporters.export(s,str(p));return p
def load(p):
 s=cq.importers.importStep(str(p)).solids().val();assert valid(s),p;return s
def rt(s,p):return load(save_shape(s,p))
def vol(s):return s.Volume() if s.Solids() else 0.
def overlap(a,b):
 A,B=a.BoundingBox(),b.BoundingBox()
 if A.xmax<B.xmin or A.xmin>B.xmax or A.ymax<B.ymin or A.ymin>B.ymax or A.zmax<B.zmin or A.zmin>B.zmax:return 0.
 return vol(common(a,b))
def marker(k,side):
 # Frozen source Sketch10 .05 topology marker, same witness through shoulder.
 m=cq.Solid.makeCylinder(.025,.25,V(-.635,3.81,2.35));return placed(m,k,side)
def run(args,cwd):print('RUN',args,flush=True);subprocess.run([sys.executable,*map(str,args)],cwd=str(cwd),check=True)
def log(r):print(json.dumps(r),flush=True)

def prepare(out):
 p=out/'prepare';p.mkdir(parents=True,exist_ok=False);hw=p/'hardware';hw.mkdir()
 report=dict(source_only=True,source_digest=source_digest(),source_commit=os.environ.get('GITHUB_SHA'),variant='joined36-compact289',layout=family_spec(FAMILY),stages=[])
 def save():write(p/'preparation-progress.json',report)
 stock,features=build_stock(FAMILY);assert valid(stock);report['native_stock_features']=features;save_shape(stock,p/'stock.step');seam=build_seam(FAMILY);q=cut(stock,seam,seam.mirror('YZ')).clean();assert valid(q,3);parts=dict(zip(['left','center','right'],sorted(q.Solids(),key=lambda s:s.Center().x)))
 for h,s in parts.items():save_shape(s,p/f'{h}-stock.step')
 report['stages'].append(dict(stage='native 3-piece compact stock',valid=True,parts={h:s.Volume() for h,s in parts.items()}));save();log(report['stages'][-1])
 well,wmeta=build_rounded_well(FAMILY);rim,rmeta=build_rim(FAMILY);assert valid(well) and valid(rim);save_shape(well,p/'well-tool.step');save_shape(rim,p/'rim-tool.step');report.update(native_well=wmeta,native_rim=rmeta)
 for h in ['left','right']:
  a=cut(parts[h],well if h=='right' else well.mirror('YZ'));assert valid(a);save_shape(a,p/f'{h}-well.step');report['stages'].append(dict(stage=h+' native rounded well',valid=True,volume_mm3=a.Volume()));save();log(report['stages'][-1])
 run([ROOT/'lower_v9/assemble_negative_v9.py',p/'lower-native-full.step'],p);mx=load(p/'lower-native-full.step');lower=common(mx,cq.Solid.makeBox(60,60,30.1,V(-30,-30,-20)));assert valid(lower);save_shape(lower,p/'lower-native-clipped.step');report['stages'].append(dict(stage='new source-generated exact V9a lower cutter',valid=True,volume_mm3=lower.Volume(),marker_diameter_mm=.05));save();log(report['stages'][-1])
 run([ROOT/'hardware/build_hardware.py','--output',hw],p)
 route,ports=network();guard,_=network(guard=True);assert valid(route) and valid(guard);route=rt(route,p/'shared-route.step');guard=rt(guard,p/'shared-route-guard.step');route_audit=dict(params=asdict(Route()),hardware=[],wire_witness=[],mouth_join=[])
 hardware={n:load(hw/f) for n,f in [('battery','battery-m4-roof-flat-world.step'),('reset','reset-unblended.step'),('power','power-tool-positioned.step'),('front_insert','original-front-insert-benchmark.step'),('measured_pack_noncompression','measured-pack-clearance-world.step')]}
 for name,s in hardware.items():
  r=dict(hardware=name,route_overlap_mm3=overlap(route,s),guard_overlap_mm3=overlap(guard,s));route_audit['hardware'].append(r);log(r);assert max(r['route_overlap_mm3'],r['guard_overlap_mm3'])<1e-5
 for name,s in wire_witness():
  r=dict(name=name,missing_mm3=vol(cut(s,route)));route_audit['wire_witness'].append(r);assert r['missing_mm3']<1e-5
 for sign,row,_,_ in ports:
  a=source_trunk(sign,row);v=overlap(route,a);route_audit['mouth_join'].append(dict(hand='right' if sign==1 else 'left',row=row,join_mm3=v));assert v>1e-4
 route_audit['above_floor_guard_missing_mm3']=vol(cut(common(guard,cq.Solid.makeBox(400,300,10,V(-200,-150,0))),stock));assert route_audit['above_floor_guard_missing_mm3']<1e-5
 route_audit['marker_z_bounds_mm']=[2.35,2.6];route_audit['route_z_bounds_mm']=[route.BoundingBox().zmin,route.BoundingBox().zmax];assert route.BoundingBox().zmax<2.35;write(p/'route-proof.json',route_audit);report['route']=route_audit;save()
 # Source chronology: actual approved flat battery, reset, power, original
 # front insert benchmark, and deliberate compact shared route. Source
 # full plate-retaining standard socket integration is deliberately separate.
 center=load(p/'center-stock.step')
 for name,t in [('battery',hardware['battery']),('reset',hardware['reset']),('power',hardware['power']),('front_insert',hardware['front_insert']),('shared_route',route)]:
  before=center.Volume();center=cut(center,t);assert valid(center);report['stages'].append(dict(stage='center native '+name,removed_mm3=before-center.Volume(),valid=True));save();log(report['stages'][-1])
 save_shape(center,p/'center-hardware-shared-route.step')
 report['status']='prepared';save();report['generated_inputs']=[dict(path=str(f.relative_to(p)),sha256=sha(f),bytes=f.stat().st_size) for f in sorted(p.rglob('*.step'))];write(p/'manifest.json',report);print('PREPARED',p,flush=True)

def verify_prep(out):
 p=out/'prepare';m=read(p/'manifest.json');assert m['source_only'] and m['source_digest']==source_digest() and m['status']=='prepared';assert m['source_commit']==os.environ.get('GITHUB_SHA');
 for r in m['generated_inputs']:
  f=p/r['path'];assert f.stat().st_size==r['bytes'] and sha(f)==r['sha256'],f
 return p,m

def component(out,h):
 p,m=verify_prep(out);d=out/h;d.mkdir(exist_ok=False);rows=[];report=dict(source_only=True,source_digest=m['source_digest'],source_commit=m['source_commit'],variant=m['variant'],part=h,rows=rows,status='running');q=d/'proof.json'
 def record(r):rows.append(r);write(q,report);log(r)
 # Fresh generated preparation STEP files, hash-bound to same run. Reuse exact
 # same underlying generated full lower and clip operation as reviewed prior.
 t=common(load(p/'lower-native-full.step'),cq.Solid.makeBox(60,60,30.1,V(-30,-30,-20)));assert valid(t)
 route=load(p/'shared-route.step');rim,_=build_rim(FAMILY);well,_=build_rounded_well(FAMILY)
 if h!='center':
  s=load(p/f'{h}-well.step')
  for i,k in enumerate(KEYS):
   a=placed(t,k,h);w=marker(k,h);before=overlap(s,w);bv=s.Volume();z=cut(s,a);assert valid(z);after=overlap(z,w);assert abs(before-after)<1e-7 and abs(after-w.Volume())<1e-7 and bv-z.Volume()>1e-6
   record(dict(stage='native key cut',hand=h,key=i+1,removed_mm3=bv-z.Volume(),marker_before_mm3=before,marker_after_mm3=after,marker_expected_mm3=w.Volume(),valid=True,solids=1));s=z
   if (i+1)%3==0:save_shape(s,d/f'checkpoint-{i+1:02}.step')
  # All actual retained marker evidence above; later source cuts exactly
  # disjoint in Z from every marker. Export/reload the freshly generated all18
  # stage to match prior reviewed full compact native checkpoint chronology.
  s=load(d/'checkpoint-18.step');ms=[marker(k,h).BoundingBox() for k in KEYS]
  for n,u in [('native rim',rim if h=='right' else rim.mirror('YZ')),('shared route',route)]:
   b=u.BoundingBox();assert all(b.zmax<m.zmin or b.zmin>m.zmax for m in ms);bv=s.Volume();s=cut(s,u);assert valid(s);record(dict(stage=n,removed_mm3=bv-s.Volume(),valid=True,solids=1,marker_change_mm3=0,tool_z_mm=[b.zmin,b.zmax],marker_z_mm=[2.35,2.6],proof='strictly disjoint actual native Z ranges'))
 else:
  s=load(p/'center-hardware-shared-route.step');bb=t.BoundingBox();segs=[e.BoundingBox() for e in seam_path(FAMILY)[1]]
  for hand in ['right','left']:
   sg=1 if hand=='right' else -1
   for i,k in enumerate(KEYS):
    px=sg*k['x'];py=k['y'];a=math.radians(sg*k['rotation']);cc,ss=math.cos(a),math.sin(a);ps=[(px+cc*x-ss*y,py+ss*x+cc*y) for x,y in product([bb.xmin,bb.xmax],[bb.ymin,bb.ymax])];xmin=min(x for x,y in ps);xmax=max(x for x,y in ps);ymin=min(y for x,y in ps);ymax=max(y for x,y in ps);bs=[b.xmax for b in segs if b.ymin<=ymax+.1 and b.ymax>=ymin-.1];cx=max(bs)+.1 if bs else 0
    if xmin>cx if hand=='right' else xmax<-cx:record(dict(stage='key center check',hand=hand,key=i+1,status='strict disjoint conservative native seam AABB',bound_mm=cx));continue
    n=placed(t,k,hand);v=overlap(s,n);w=marker(k,hand)
    if v<=1e-7:record(dict(stage='key center check',hand=hand,key=i+1,status='exact no overlap',volume_mm3=v));continue
    before=overlap(s,w);bv=s.Volume();a=cut(s,n);assert valid(a);after=overlap(a,w);assert abs(before-after)<1e-7;record(dict(stage='actual native center crossover',hand=hand,key=i+1,removed_mm3=bv-a.Volume(),marker_before_mm3=before,marker_after_mm3=after,valid=True,solids=1));s=a;save_shape(s,d/f'checkpoint-{hand}-{i+1:02}.step')
    # Review source previously resumed native generated STEP after first 3 right locations.
    if hand=='right' and i==2:s=load(d/f'checkpoint-{hand}-{i+1:02}.step')
  for hand in ['right','left']:
   for n,u in [('well',well),('rim',rim)]:
    u=u if hand=='right' else u.mirror('YZ');v=overlap(s,u)
    if v<=1e-7:record(dict(stage='center '+n,hand=hand,status='exact no overlap',volume_mm3=v));continue
    bv=s.Volume();s=cut(s,u);assert valid(s);record(dict(stage='center '+n,hand=hand,removed_mm3=bv-s.Volume(),valid=True,solids=1))
 save_shape(s,d/f'{h}.step');s.exportStl(str(d/f'{h}.stl'),.025 if h=='center' else .035,.1 if h=='center' else .12,relative=False)
 report.update(status='native generated raw pending independent audit',final_volume_mm3=s.Volume(),source_prepare_manifest_sha256=sha(p/'manifest.json'));write(q,report)
 result=subprocess.run([sys.executable,str(ROOT/'audit_raw_stl.py'),str(d/f'{h}.stl')],capture_output=True,text=True);(d/'raw-audit-run.log').write_text(result.stdout+result.stderr);print(result.stdout,flush=True);assert result.returncode==0,'raw mesh failed; preserve native diagnostic, do not repair'
 report.update(status='native engineering proof exact raw topology pass',mesh_sha256=sha(d/f'{h}.stl'),step_sha256=sha(d/f'{h}.step'));write(q,report);print('COMPLETE',h,flush=True)
def main():
 a=argparse.ArgumentParser();a.add_argument('command',choices=['prepare','left','right','center']);a.add_argument('--output',type=Path,required=True);x=a.parse_args();out=x.output.resolve();out.mkdir(parents=True,exist_ok=True)
 if x.command=='prepare':prepare(out)
 else:component(out,x.command)
if __name__=='__main__':main()
