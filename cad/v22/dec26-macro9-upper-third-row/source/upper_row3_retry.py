"""One final-row retry. Reuse exact same BYTE-HASH-bound prior reload proof.
Persist actual new BRep before final guard auditing; no release until all pass."""
import cadquery as cq
from pathlib import Path
import json,math,hashlib
from serial_ops import cut,intersect
from raw_mesh_audit_vector import audit
V=cq.Vector;I=Path('input');O=Path('out');O.mkdir(exist_ok=True)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def native(s,n):
 assert s.isValid() and len(s.Solids())==1,(n,s.isValid(),len(s.Solids()));return s
def marker(s,x,y):return intersect(s,cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,2.2))).Volume()
def put():
 (O/'row3-final-audit.json').write_text(json.dumps(r,indent=2)+'\n')
p=json.loads((I/'upper-row2-native-audit.json').read_text());m=json.loads((I/'manifest.json').read_text());pr=json.loads((I/'prior-reload-audit.json').read_text())
r={'scope':'only third row local Z0..18; zero assembly or print release; unchanged native source geometry','source_ref':p['source_ref'],'cadquery_version':cq.__version__,'print_release':False,'status':'preflight','source_hashes':{},'preflight':{},'row3':{}}
assert cq.__version__=='2.7.0'
for f in Path('source').glob('*.py'):
 k='swarm/negative-refinement/v9-final-checkpoint/'+f.name
 if k in m['source_sha256']:
  assert digest(f)==m['source_sha256'][k]==p['source_hashes'][f.name]==pr['source_hashes'][f.name];r['source_hashes'][f.name]=digest(f)
assert len(r['source_hashes'])==9
f=I/'upper-row2-local.step';s=I/'upper-row2-local-RAW-REVIEW.stl';n=I/'fresh-negative.step';l=I/'row2-reloaded-RAW-REVIEW.stl'
assert digest(f)==p['partial_body']['sha256']==pr['prior_checkpoint']['step_sha256']
assert digest(s)==p['raw']['sha256']==pr['prior_checkpoint']['stl_sha256']
assert digest(n)==m['artifacts_sha256'][n.name]==p['native_cutter']['sha256']==pr['native_cutter']['sha256']
assert digest(l)==pr['reload']['raw']['sha256']
a,b=audit(s),audit(l);assert a['topology_pass'] and b['topology_pass'] and a['triangles']==p['raw']['triangles'] and b['triangles']==pr['reload']['raw']['triangles']
assert pr['reload']['absolute_delta_mm3']<1e-5 and max(pr['reload']['prior_source_cutter_residual_mm3'])<1e-5
r['preflight']={'input_step_sha256':digest(f),'input_raw_sha256':digest(s),'input_cutter_sha256':digest(n),'cached_reload_raw_sha256':digest(l),'cached_reload_audit_sha256':digest(I/'prior-reload-audit.json'),'strict_direct_raw':a,'strict_exact_same_reload_raw':b,'cached_same_checkpoint_residual_mm3':pr['reload']['prior_source_cutter_residual_mm3'],'reuse':'prior actual STEP reload raw and six residual proof hash-bound to exact same native STEP and generic cutter; rerun actual reload volume and six markers now'}
put();print('prior hashes and both raw strict PASS',flush=True)
q=native(cq.importers.importStep(str(f)).val(),'same checkpoint reload');neg=native(cq.importers.importStep(str(n)).val(),'same native generic cutter')
old=[tuple(k)for k in p['row2']['all_six_key_xy']];new=[(x,19)for x in [-10,9,28]];e=math.pi*.025**2*.5
r['preflight'].update(reload_volume_mm3=q.Volume(),reload_volume_delta_mm3=abs(q.Volume()-p['partial_body']['volume_mm3']),native_cutter_nominal_delta_mm3=abs(neg.Volume()-9998.614783565328),marker_expected_mm3=e,existing_markers_mm3=[])
assert r['preflight']['reload_volume_delta_mm3']<1e-5 and r['preflight']['native_cutter_nominal_delta_mm3']<1e-5
for k in old:
 v=marker(q,*k);r['preflight']['existing_markers_mm3'].append(v);put();assert abs(v-e)<1e-10
print('actual current STEP reload and six marker PASS',flush=True)
nn=[neg.translate((*k,0))for k in new]
r['row3']={'new_key_xy':new,'all_nine_key_xy':old+new,'pre_cut_intersections_mm3':[],'retained_markers_mm3':[],'all_nine_source_cutter_residual_mm3':[],'marker_expected_mm3':e}
for k,t in zip(new,nn):
 v=intersect(q,t).Volume();r['row3']['pre_cut_intersections_mm3'].append(v);put();print('pre-cut overlap',k,v,flush=True);assert v>0
q=native(cut(q,*nn),'actual last native row, exact source chronology')
f=O/'upper-row3-local.step';cq.exporters.export(q,str(f));r['partial_body']={'sha256':digest(f),'volume_mm3':q.Volume(),'valid':q.isValid(),'solid_count':len(q.Solids())}
r['status']='native cut exported; final guard/raw verification pending';put();print('NATIVE NINE CUT CHECKPOINT',r['partial_body'],flush=True)
# Actual resulting direct raw, then final per-key exact native guards.
f=O/'upper-row3-local-RAW-REVIEW.stl';q.exportStl(str(f),.025,.1,relative=False);r['raw']=audit(f);r['raw']['sha256']=digest(f);put();print('DIRECT RAW',r['raw'],flush=True);assert r['raw']['topology_pass']
for k in old+new:
 v=marker(q,*k);r['row3']['retained_markers_mm3'].append(v);put();print('marker',k,v,flush=True);assert abs(v-e)<1e-10
for k in old+new:
 v=intersect(q,neg.translate((*k,0))).Volume();r['row3']['all_nine_source_cutter_residual_mm3'].append(v);put();print('cutter residual',k,v,flush=True);assert v<1e-5
r['status']='nine-key native geometry PASS; assembly and print release NOT qualified';put();print('NINE SOURCE KEY GATES PASS',flush=True)
