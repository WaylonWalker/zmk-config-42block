"""Bounded three-key left edge proof, actual native deep row side and partial
deep horizontal column trunk, source-generated nRF access, 3 row trace branches.
No original geometry used; full macro/cover assembly separate.
"""
from full_depth_routing import *
from raw_mesh_audit import mesh_audit
p=Route();L=Layout();out=Path('full-depth-routing');out.mkdir(exist_ok=True)
negative_path=Path('negative-0.05.step')
if not negative_path.exists():negative_path=Path('../negative-refinement/v9-final-checkpoint/negative-0.05.step')
if negative_path.exists():n=cq.importers.importStep(str(negative_path)).val()
else:
 from assemble_negative_v9 import build as native_negative
 n=native_negative(marker_diameter=.05)
body=cq.Solid.makeBox(49,115,18,V(-67,-65,0))
body=valid(cut(body,rounded(22,60,3,10.1,8.9,-38,11)),'bounded native keywell')
keys=[(-38,y) for y in (-8,11,30)]
kt=[n.translate((x,y,0)) for x,y in keys]
stages=[]
def remove(name,t):
 global body
 v=body.Volume();body=valid(cut(body,t),name);stages.append({'stage':name,'removed_mm3':v-body.Volume(),'valid':True});print(stages[-1],flush=True)
for i,k in enumerate(kt):remove('native exact MX '+str(i+1),k)
side=side_trunk(p);t=trunk(p)
assert overlap(side,t)<1e-6
assert max(overlap(side,k) for k in kt)<1e-6
assert max(overlap(t,k) for k in kt)<1e-6
remove('deep dedicated side row trunk',side);remove('deep horizontal column trunk (partial crop)',t)
nrf_path=Path('horizontal-slack/nRF.step')
if nrf_path.exists():nrf=cq.importers.importStep(str(nrf_path)).val()
else:
 from nrf_holder import build as native_nrf
 nr,_=native_nrf();nrf=place(nr,Layout().nrf_x,Layout().front,-90,0)
remove('actual source-native nRF access, partial crop',nrf)
c=col(-38,p);remove('leftmost column guide',c)
for i,y in enumerate((-8,11,30)):
 r=row(y,p);b=branch(-38,y,p);x=cross(-38,y,p)
 assert overlap(x,kt[i])<1e-6 and (i==2 or overlap(x,kt[i+1])<1e-6)
 remove('row trace R'+str(i+1),r);remove('row branch '+str(i+1),b)
 if i<2:remove('native crossover '+str(i+1),x)
mk=[cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,2.2)) for x,y in keys]
mr=[intersect(body,q).Volume() for q in mk];ex=math.pi*.025**2*.5
assert all(abs(v-ex)<1e-10 for v in mr),mr
rep={'status':'bounded actual three-key native side trunk, column trunk and nRF access prototype; not whole keyboard/physical fit','params':asdict(p),'cuts':stages,'markers_mm3':mr,'expected_marker_mm3':ex,'side_vs_col_overlap':overlap(side,t),'row_side_links_mm3':[overlap(side,row(y,p)) for y in [-8,11,30]],'side_vs_nrf_overlap_mm3':overlap(side,nrf),'col_vs_nrf_overlap_mm3':overlap(t,nrf),'solid_count':len(body.Solids()),'topology_valid':body.isValid()}
print(json.dumps(rep,indent=2),flush=True)
cq.exporters.export(body,str(out/'deep-row-three-key-side-proof.step'))
f=out/'deep-row-three-key-side-proof-RAW-REVIEW.stl';body.exportStl(str(f),.025,.1);rep['raw_mesh']=mesh_audit(f);print(rep['raw_mesh'],flush=True)
(out/'deep-row-three-key-audit.json').write_text(json.dumps(rep,indent=2))
