"""Original compact upper world transform and native source bay ONLY.
No structural/service pilot or closure cuts. Preserve actual gates, no repair."""
import cadquery as cq
from pathlib import Path
import json,math,hashlib
from serial_ops import cut,intersect
from raw_mesh_audit_vector import audit
V=cq.Vector;I=Path('input');O=Path('out');O.mkdir(exist_ok=True)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def native(s,n):
 assert s.isValid() and len(s.Solids())==1,(n,s.isValid(),len(s.Solids()));return s
def marker(s,x,y,z):return intersect(s,cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,z))).Volume()
def bb(q):
 b=q.BoundingBox();return [b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]
def put():(O/'world-bay-audit.json').write_text(json.dumps(r,indent=2)+'\n')
p=json.loads((I/'row3-final-audit.json').read_text());m=json.loads((I/'manifest.json').read_text())
assert p['status']=='nine-key native geometry PASS; assembly and print release NOT qualified'
assert cq.__version__=='2.7.0'
r={'scope':'exact original controller bay and world +11mm only, no hardware pilot/service cuts or closure','source_ref':'a81859721aafe54ada5b6a251cc27f06bfeef9bd','prior_source_ref':p['source_ref'],'cadquery_version':cq.__version__,'print_release':False,'status':'preflight','source_hashes':{},'preflight':{},'world':{},'bay':{}}
for f in Path('source').glob('*.py'):
 k='swarm/negative-refinement/v9-final-checkpoint/'+f.name
 if k in m['source_sha256']:
  assert digest(f)==m['source_sha256'][k]==p['source_hashes'][f.name];r['source_hashes'][f.name]=digest(f)
assert len(r['source_hashes'])==9
f=I/'upper-row3-local.step';s=I/'upper-row3-local-RAW-REVIEW.stl';n=I/'fresh-negative.step'
assert digest(f)==p['partial_body']['sha256'];assert digest(s)==p['raw']['sha256'];assert digest(n)==m['artifacts_sha256'][n.name]==p['preflight']['input_cutter_sha256']
a=audit(s);assert a['topology_pass'] and a['triangles']==p['raw']['triangles']
assert max(p['row3']['all_nine_source_cutter_residual_mm3'])<1e-5
r['preflight']={'input_step_sha256':digest(f),'input_raw_sha256':digest(s),'input_cutter_sha256':digest(n),'strict_original_direct_raw':a,'source_prior_all_nine_residual_mm3':p['row3']['all_nine_source_cutter_residual_mm3'],'original_modular_source_sha256':digest(Path('source/compact_wireless_modular-reference.py'))}
put();print('prior hashes and raw PASS',flush=True)
q=native(cq.importers.importStep(str(f)).val(),'prior exact nine STEP reload');neg=native(cq.importers.importStep(str(n)).val(),'same native generic cutter')
ks=[tuple(k)for k in p['row3']['all_nine_key_xy']];e=math.pi*.025**2*.5
r['preflight'].update(reload_volume_mm3=q.Volume(),reload_volume_delta_mm3=abs(q.Volume()-p['partial_body']['volume_mm3']),native_cutter_nominal_delta_mm3=abs(neg.Volume()-9998.614783565328),marker_expected_mm3=e,existing_markers_mm3=[])
assert r['preflight']['reload_volume_delta_mm3']<1e-5 and r['preflight']['native_cutter_nominal_delta_mm3']<1e-5
for k in ks:
 v=marker(q,*k,2.2);r['preflight']['existing_markers_mm3'].append(v);put();assert abs(v-e)<1e-10
f=O/'prior-nine-reloaded-RAW-REVIEW.stl';q.exportStl(str(f),.025,.1,relative=False);r['preflight']['reload_raw']=audit(f);r['preflight']['reload_raw']['sha256']=digest(f);put();print('reload raw',r['preflight']['reload_raw'],flush=True);assert r['preflight']['reload_raw']['topology_pass']
# Original source modular geometry: transform finished 9-cut slab, NOT the unbounded negative.
world=native(q.translate((0,0,11)),'source world transform')
r['world']={'translation_mm':[0,0,11],'bounds_mm':bb(world),'volume_mm3':world.Volume(),'volume_delta_mm3':abs(world.Volume()-q.Volume())}
assert r['world']['volume_delta_mm3']<1e-5
f=O/'upper-world-before-bay.step';cq.exporters.export(world,str(f));r['world']['sha256']=digest(f);put();print('WORLD NATIVE CHECKPOINT',r['world'],flush=True)
# From compact_wireless_modular.py: bay=box(-44,-42,-.1,22,39,14.1)
bay=cq.Solid.makeBox(22,39,14.1,V(-44,-42,-.1))
pre=intersect(world,bay).Volume();assert pre>0
r['bay']={'source_box_bounds_mm':bb(bay),'positive_native_stock_before_cut_mm3':pre,'post_markers_mm3':[],'all_nine_source_cutter_residual_mm3':[]};put();print('native bay stock overlap',pre,flush=True)
q=native(cut(world,bay),'original native controller bay')
r['bay'].update(actual_removed_mm3=world.Volume()-q.Volume(),positive_bay_residual_mm3=intersect(q,bay).Volume(),native_bounds_mm=bb(q))
assert abs(r['bay']['actual_removed_mm3']-pre)<1e-5 and r['bay']['positive_bay_residual_mm3']<1e-5
f=O/'upper-world-bay.step';cq.exporters.export(q,str(f));r['bay']['step_sha256']=digest(f);r['bay']['native_volume_mm3']=q.Volume();r['status']='native world bay cut saved, final checks pending';put();print('WORLD BAY CHECKPOINT',r['bay'],flush=True)
# Actual direct raw print orientation (translation only).
f=O/'upper-world-bay-PRINT-RAW-REVIEW.stl';q.translate((0,0,-11)).exportStl(str(f),.025,.1,relative=False);r['raw']=audit(f);r['raw']['sha256']=digest(f);put();print('DIRECT BAY RAW',r['raw'],flush=True);assert r['raw']['topology_pass']
for k in ks:
 v=marker(q,*k,13.2);r['bay']['post_markers_mm3'].append(v);put();print('marker',k,v,flush=True);assert abs(v-e)<1e-10
for k in ks:
 v=intersect(q,neg.translate((*k,11))).Volume();r['bay']['all_nine_source_cutter_residual_mm3'].append(v);put();print('cutter residual',k,v,flush=True);assert v<1e-5
r['status']='native world + original bay digital geometry PASS; pilot/closure/mating and print release pending';put();print('WORLD BAY GATES PASS',flush=True)
