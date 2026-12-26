"""Bounded third source row replay. Verify exact durable native checkpoint before cut."""
import cadquery as cq
from pathlib import Path
import json,math,hashlib
from serial_ops import cut,intersect
from raw_mesh_audit_vector import audit
V=cq.Vector; I=Path('input');O=Path('out');O.mkdir(exist_ok=True)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def native(s,n):
 assert s.isValid() and len(s.Solids())==1,(n,s.isValid(),len(s.Solids()))
 return s
def store():
 (O/'upper-row3-native-audit.json').write_text(json.dumps(r,indent=2)+'\n')
def marker(s,x,y):return intersect(s,cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,2.2))).Volume()
m=json.loads((I/'manifest.json').read_text());prior=json.loads((I/'upper-row2-native-audit.json').read_text())
r={'scope':'third exact native row only; 9 of 9 source cavities, local Z0..18; no mounting, assembly, electrical or print release','source_ref':prior['source_ref'],'print_release':False,'source_hashes':{},'prior_checkpoint':{},'native_cutter':{},'reload':{},'row3':{},'raw':{}}
for p in Path('source').glob('*.py'):
 k='swarm/negative-refinement/v9-final-checkpoint/'+p.name
 if k in m['source_sha256']:
  assert digest(p)==m['source_sha256'][k]==prior['source_hashes'][p.name];r['source_hashes'][p.name]=digest(p)
assert len(r['source_hashes'])==9
f=I/'upper-row2-local.step';s=I/'upper-row2-local-RAW-REVIEW.stl';n=I/'fresh-negative.step'
assert digest(f)==prior['partial_body']['sha256'];assert digest(s)==prior['raw']['sha256'];assert digest(n)==m['artifacts_sha256'][n.name]==prior['native_cutter']['sha256']
raw_prior=audit(s);assert raw_prior['topology_pass'] and raw_prior['triangles']==prior['raw']['triangles']
r['prior_checkpoint']={'step_sha256':digest(f),'stl_sha256':digest(s),'direct_raw':raw_prior}
store();print('original checkpoint verified',r['prior_checkpoint'],flush=True)
q=native(cq.importers.importStep(str(f)).val(),'exact prior STEP reload');neg=native(cq.importers.importStep(str(n)).val(),'generic native source cutter')
r['native_cutter']={'sha256':digest(n),'volume_mm3':neg.Volume(),'source_nominal_mm3':9998.614783565328,'volume_tolerance_mm3':1e-5}
assert abs(neg.Volume()-9998.614783565328)<1e-5
old=[tuple(x)for x in prior['row2']['all_six_key_xy']];new=[(x,19)for x in (-10,9,28)]
e=math.pi*.025**2*.5
oldm=[marker(q,*k)for k in old];r['reload']={'one_valid_solid':True,'volume_mm3':q.Volume(),'prior_native_volume_mm3':prior['partial_body']['volume_mm3'],'absolute_delta_mm3':abs(q.Volume()-prior['partial_body']['volume_mm3']),'marker_expected_mm3':e,'retained_markers_mm3':oldm}
store();print('STEP reload',r['reload'],flush=True)
assert r['reload']['absolute_delta_mm3']<1e-5
assert max(abs(v-e)for v in oldm)<1e-10
r['reload']['prior_source_cutter_residual_mm3']=[intersect(q,neg.translate((*k,0))).Volume()for k in old]
store()
assert max(r['reload']['prior_source_cutter_residual_mm3'])<1e-5
# Preserve actual reload diagnostic mesh even if raw topology does not survive STEP.
f=O/'row2-reloaded-RAW-REVIEW.stl';q.exportStl(str(f),.025,.1,relative=False);r['reload']['raw']=audit(f);r['reload']['raw']['sha256']=digest(f);store();print('reloaded raw',r['reload']['raw'],flush=True)
assert r['reload']['raw']['topology_pass']
# Identical original simultaneous 3-cut row granularity, no clean/tolerance/repair.
nn=[neg.translate((*k,0))for k in new]
pre=[intersect(q,t).Volume()for t in nn];assert min(pre)>0
q=native(cut(q,*nn),'actual native third row')
r['row3']={'new_key_xy':new,'all_nine_key_xy':old+new,'pre_cut_intersections_mm3':pre,'all_nine_source_cutter_residual_mm3':[intersect(q,neg.translate((*k,0))).Volume()for k in old+new],'retained_markers_mm3':[marker(q,*k)for k in old+new],'marker_expected_mm3':e}
store();print('row3 actual guards',r['row3'],flush=True)
assert max(r['row3']['all_nine_source_cutter_residual_mm3'])<1e-5
assert max(abs(v-e)for v in r['row3']['retained_markers_mm3'])<1e-10
f=O/'upper-row3-local.step';cq.exporters.export(q,str(f));r['partial_body']={'sha256':digest(f),'volume_mm3':q.Volume(),'valid':q.isValid(),'solid_count':len(q.Solids())};store()
f=O/'upper-row3-local-RAW-REVIEW.stl';q.exportStl(str(f),.025,.1,relative=False);r['raw']=audit(f);r['raw']['sha256']=digest(f);store();print('ROW3 RAW',r['raw'],flush=True);assert r['raw']['topology_pass']
