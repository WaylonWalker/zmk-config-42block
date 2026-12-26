from native_sacrificial_supports import *
from pathlib import Path
import json
from raw_mesh_audit_vector import audit
D=Path('narrow-merged/sacrificial-supports');D.mkdir(exist_ok=True)
P=Path('narrow-merged/row-mouth-full-successor/case.step')
body=check(cq.importers.importStep(str(P)).val());p=Support();B,N=make(p)
def vol(s):return sum(x.Volume()for x in s.Solids())
def fit(a,b):return vol(a.intersect(b))
def save(q,n):
 cq.exporters.export(q,str(D/(n+'.step')));q.exportStl(str(D/(n+'.stl')),.025,.1,relative=False);return audit(D/(n+'.stl'))
r=dict(scope='actual unmodified native production body; optional separate co-print accessories, remove before installing hardware, support-off physical fit pending',params=asdict(p),blocks={})
for name,q in [('battery',B),('nrf',N)]:
 d={'volume_mm3':q.Volume(),'case_overlap_mm3':fit(q,body),'minimum_case_distance_mm':q.distance(body),'roof_sweep_at_gap_plus_0p1_overlap_mm3':fit(q.translate((0,0,p.roof_gap+.1)),body)}
 # Exact extrusion of footprint downwards: one native shape occupying
 # the entire withdrawal swept volume (plus below build plane), not samples.
 box=q.BoundingBox();basefaces=[f for f in q.Faces() if abs(f.BoundingBox().zmin)<1e-6 and abs(f.BoundingBox().zmax)<1e-6]
 assert len(basefaces)==1
 sw=cq.Solid.extrudeLinear(basefaces[0].outerWire(),[],V(0,0,-box.zmax-2))
 d['downward_extraction_sweep_case_overlap_mm3']=fit(sw.fuse(q),body)
 print(name,d,flush=True)
 assert d['case_overlap_mm3']<1e-6 and d['minimum_case_distance_mm']>p.roof_gap-.01 and d['roof_sweep_at_gap_plus_0p1_overlap_mm3']>0 and d['downward_extraction_sweep_case_overlap_mm3']<1e-6
 d['raw']=save(q,'support-'+name);r['blocks'][name]=d
r['between_supports_overlap']=fit(B,N)
comb=cq.Compound.makeCompound([B,N]);cq.exporters.export(comb,str(D/'both-removable-supports.step'));comb.exportStl(str(D/'both-removable-supports.stl'),.025,.1,relative=False)
# Actual native calibration 3 plates at same coordinates body/insert separate.
r['coupons']=[]
for g in [.15,.20,.25]:
 b,s=gap_coupon(g);tag=str(g).replace('.','p')
 d={'gap_mm':g,'distance_mm':s.distance(b),'overlap_mm3':fit(s,b),'body_raw':save(b,'gap-'+tag+'-body'),'support_raw':save(s,'gap-'+tag+'-support')}
 comp=cq.Compound.makeCompound([b,s]);comp.exportStl(str(D/('gap-'+tag+'-coprint.stl')),.025,.1,relative=False)
 r['coupons'].append(d)
assert r['between_supports_overlap']<1e-6
(D/'support-fit.json').write_text(json.dumps(r,indent=2));print('all support and calibration CAD pass',flush=True)
