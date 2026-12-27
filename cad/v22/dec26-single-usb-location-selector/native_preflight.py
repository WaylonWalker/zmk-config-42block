"""Opt-in exact bounded mechanical preflight for joined42 ONLY; no case cuts.
Not executed in the source checkpoint. Consumes caller's source-generated STEP
artifacts, hash-pinned evidence and original source pose/layout implementation.
"""
from pathlib import Path
import argparse,hashlib,json,runpy,re,math
import selector as S
P=Path
ROLES=('holder_local','selected_stock_world','full_v9a_negative_local','battery_cutter_world','reset_cutter_world','power_cutter_world')
SOURCE_MODULES={'mount':'cad/v22/dec26-hardware-family-review/usb-envelope-study/usb_mounts.py','layout':'cad/v22/dec25-swarm/case-full-42/layout_exact.py'}
def check(x,m):
 if not x:raise ValueError(m)
def sha(b):return hashlib.sha256(b).hexdigest()
def plan(c):
 r=S.resolve(c);q=r['selected_location']
 check(c['variant']=='joined42' and q and q['native_preflight_available'],'native preflight only covers exact joined42 historical pose; no other variant reuse')
 return dict(scope='exact selected holder/witness source stock/full V9a/center cutter screen only; no service, new full case or electrical proof',selected=q['id'],pose=q['pose'],edge=q['edge'],hand=q['hand'],source_ref=S.BASE_REF,required_native_roles=list(ROLES),native_result=None,case_cut=False,controller_electronics_untouched=True)
def safe_file(root,d,ext):
 check(isinstance(d,dict)and set(d)=={'path','sha256'},'expected explicit path/hash descriptor')
 rel=P(d['path']);check(not rel.is_absolute() and '..' not in rel.parts,'unsafe artifact path')
 p=(root/rel).resolve();check(p.is_relative_to(root.resolve()) and p.is_file() and p.suffix.lower()==ext,'missing/wrong native artifact')
 check(re.fullmatch('[0-9a-f]{64}',d['sha256'])and sha(p.read_bytes())==d['sha256'],'source artifact hash mismatch')
 return p
def inputs(c,root,manifest):
 p=plan(c);root=P(root).resolve();m=S.read(P(manifest))
 check(set(m)=={'schema_version','source_ref','variant','selected_location','stock_hand','source_evidence','inputs'} and type(m['schema_version'])is int and m['schema_version']==1,'invalid native input manifest')
 check(m['source_ref']==S.BASE_REF and m['variant']=='joined42' and m['selected_location']==p['selected'] and m['stock_hand']==p['hand'],'wrong source or location/owner stock')
 check(set(m['inputs'])==set(ROLES),'missing/substituted native input roles')
 report=safe_file(root,m['source_evidence'],'.json')
 # Source-generated provenance document is required and hash-bound. It is
 # caller-supplied evidence, not automatically a verified generation chain.
 ev=S.read(report);check(ev.get('source_ref')==S.BASE_REF and ev.get('variant')=='joined42' and ev.get('artifact_sha256s')=={k:v['sha256']for k,v in m['inputs'].items()},'native source evidence does not bind exact roles')
 files={k:safe_file(root,v,'.step')for k,v in m['inputs'].items()}
 check(len(set(files.values()))==len(ROLES),'duplicate native input files')
 return p,m,files
def verified_module(repo,name):
 rel=SOURCE_MODULES[name];d=S.read(S.BASE/'SOURCE-PINS.json');pins={v['path']:v['git_blob_sha']for v in d['files']}
 p=repo/rel;check(S.blob(p.read_bytes())==pins[rel],'changed original source module '+rel)
 return runpy.run_path(str(p))
def run(c,root,manifest,repo):
 p,m,files=inputs(c,root,manifest);repo=P(repo).resolve()
 # Only invoked by explicit --execute. CadQuery/OCC import and native Boolean
 # operations are deliberately not executed during source-only contract tests.
 import cadquery as cq
 import OCP.BRepAlgoAPI as api
 mount=verified_module(repo,'mount');layout=verified_module(repo,'layout')['build']()
 check(len(layout)==21,'original source layout count changed')
 def load(f):
  s=cq.importers.importStep(str(f)).val();check(s.isValid() and len(s.Solids())==1,'invalid/non-single native input '+f.name);return s
 def common(a,b):
  x=a.BoundingBox();y=b.BoundingBox()
  if any((x.xmax<y.xmin,y.xmax<x.xmin,x.ymax<y.ymin,y.ymax<x.ymin,x.zmax<y.zmin,y.zmax<x.zmin)):return 0.0
  op=api.BRepAlgoAPI_Common(a.wrapped,b.wrapped);op.SetRunParallel(False);op.Build()
  check(op.IsDone() and not op.Shape().IsNull(),'native common failed or null; reject')
  s=cq.Shape.cast(op.Shape());check(s.isValid(),'invalid native common; reject')
  v=sum(x.Volume(1e-8)for x in s.Solids());check(math.isfinite(v)and v>=0,'invalid common volume');return v
 s={k:load(v)for k,v in files.items()}
 q=mount['mount'](s['holder_local'],p['edge'],p['hand'],p['pose']['translation_mm'])
 clip=cq.Solid.makeBox(400,300,23,cq.Vector(-200,-150,0))
 req=mount['intersect'](q,clip);check(req.isValid()and len(req.Solids())==1,'invalid clipped holder')
 stock=common(req,s['selected_stock_world']);vol=req.Volume(1e-8);hits=[]
 for hand in ('left','right'):
  for i,k in enumerate(layout,1):
   # Original V9a cutter itself is NOT mirrored; exact existing source
   # layout mirrors left X and yaw sign only.
   x=k['x']if hand=='right'else -k['x'];a=k['rotation']if hand=='right'else -k['rotation']
   t=s['full_v9a_negative_local'].rotate((0,0,0),(0,0,1),a).translate((x,k['y'],0))
   v=common(req,t)
   if v>1e-6:hits.append(dict(hand=hand,key=i,volume_mm3=v))
 ctr={k:common(req,s[k])for k in ROLES if k.endswith('_cutter_world')}
 passed=abs(vol-stock)<1e-6 and not hits and all(v<1e-6 for v in ctr.values())
 return {**p,'native_result':dict(status='bounded_screen_clear'if passed else'rejected',selected_required_stock_volume_mm3=vol,selected_native_stock_common_mm3=stock,outside_stock_mm3=vol-stock,exact_v9a_key_overlaps=hits,center_cutter_overlaps_mm3=ctr,input_manifest_sha256=sha(P(manifest).read_bytes()),input_sha256s={k:v['sha256']for k,v in m['inputs'].items()}),'full_case_hardware_integrated':False,'physical_release':False}
def main():
 a=argparse.ArgumentParser(description=__doc__);a.add_argument('--config',required=True,type=P);a.add_argument('--repo',type=P);a.add_argument('--artifact-root',type=P);a.add_argument('--input-manifest',type=P);a.add_argument('--execute',action='store_true');u=a.parse_args();c=S.read(u.config)
 if not u.execute:print(json.dumps(plan(c),indent=2));return
 check(u.repo and u.artifact_root and u.input_manifest,'explicit native inputs and source checkout required')
 d=run(c,u.artifact_root,u.input_manifest,u.repo);print(json.dumps(d,indent=2));return 0 if d['native_result']['status']=='bounded_screen_clear'else 1
if __name__=='__main__':raise SystemExit(main())
