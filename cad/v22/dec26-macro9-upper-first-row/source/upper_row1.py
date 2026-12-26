"""Exact compact upper stock/well, first source row only. Not assembled."""
import cadquery as cq
from pathlib import Path
import json,math,hashlib
from serial_ops import cut,intersect
from raw_mesh_audit_vector import audit
V=cq.Vector
P=Path('out');P.mkdir(exist_ok=True)
def valid(s,n):
 assert s.isValid() and len(s.Solids())==1,(n,s.isValid(),len(s.Solids()))
 return s
def rounded(w,d,r,z,h,x=0,y=0):
 wire=cq.Sketch().rect(w,d).vertices().fillet(r)._faces.Faces()[0].outerWire().translate((x,y,z))
 return cq.Solid.extrudeLinear(wire,[],V(0,0,h))
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
m=json.loads(Path('manifest.json').read_text())
r={'scope':'first native compact upper row ONLY local assembly datum z0..18, no other six keys, no upper body mounts or closure','source_ref':'88043f6b2a4048cebbdfbab2e7b7a0cf70fe7db2','print_release':False,'source_hashes':{},'raw':{}}
for p in sorted(Path('source').glob('*.py')):
 k='swarm/negative-refinement/v9-final-checkpoint/'+p.name
 if k in m['source_sha256']:
  assert digest(p)==m['source_sha256'][k];r['source_hashes'][p.name]=digest(p)
assert len(r['source_hashes'])==9
np=Path('fresh-negative.step');assert digest(np)==m['artifacts_sha256'][np.name]
neg=valid(cq.importers.importStep(str(np)).val(),'proven source cutter')
r['native_cutter']={'sha256':digest(np),'volume_mm3':neg.Volume(),'expected_nominal_volume':9998.614783565328}
assert abs(neg.Volume()-9998.614783565328)<1e-5
print('native cutter volume',neg.Volume(),flush=True)
top=valid(cut(rounded(92,84,5,0,18),rounded(60,60,3,10.1,8.9,9,0)),'original native stock and well')
f=P/'stock-well.step';cq.exporters.export(top,str(f));r['stock']={'sha256':digest(f),'volume_mm3':top.Volume()}
(P/'checkpoint-stock-well.json').write_text(json.dumps(r,indent=2));print('stock ready',r['stock'],flush=True)
ks=[(-10,-19),(9,-19),(28,-19)];nn=[neg.translate((x,y,0))for x,y in ks]
# Preserve exact source row granularity: same simultaneous serial_ops.cut arguments, no clean.
pre=[intersect(top,n).Volume()for n in nn]
assert all(v>0 for v in pre)
top=valid(cut(top,*nn),'actual row one of nine key cuts')
r['source_row']={'key_xy':ks,'pre_cut_intersections_mm3':pre,'post_cut_intersections_mm3':[intersect(top,n).Volume()for n in nn]}
assert max(r['source_row']['post_cut_intersections_mm3'])<1e-5
marker_expected=math.pi*.025**2*.5
marks=[intersect(top,cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,2.2))).Volume()for x,y in ks]
r['source_row']['marker_expected_mm3']=marker_expected;r['source_row']['marker_retained_mm3']=marks
assert max(abs(v-marker_expected)for v in marks)<1e-10
f=P/'upper-row1-local.step';cq.exporters.export(top,str(f));r['partial_body']={'sha256':digest(f),'volume_mm3':top.Volume(),'valid':top.isValid(),'solid_count':len(top.Solids())}
(P/'upper-row1-native-audit.json').write_text(json.dumps(r,indent=2));print('actual first 3',r['source_row'],flush=True)
f=P/'upper-row1-local-RAW-REVIEW.stl';top.exportStl(str(f),.025,.1,relative=False)
r['raw']=audit(f);r['raw']['sha256']=digest(f);(P/'upper-row1-native-audit.json').write_text(json.dumps(r,indent=2));print('raw',r['raw'],flush=True)
assert r['raw']['topology_pass']
