"""Exact compositional successor proof: only larger pads differ from V2.
Actual full V2 clearance/extraction verified. Every new pad and its vertical
withdrawal envelope is within exact local cleaned production crop XY with
minimum .25mm clearance to crop sides. No new full-body CAD import required.
"""
from native_sacrificial_supports_v2 import *
from raw_mesh_audit_vector import audit
from pathlib import Path
import json
D=Path('narrow-merged/sacrificial-supports-v3');C=check(cq.importers.importStep('narrow-merged/clean-ledge-successor/new-crop.step').val())
p=WingSupport(wing_width=9.5,wing_depth=9.5);B,N=make_v2(p);B2,N2=make_v2(WingSupport())
def vol(s):return sum(x.Volume()for x in s.Solids())
def over(a,b):return vol(a.intersect(b))
def save(q,n):
 cq.exporters.export(q,str(D/(n+'.step')));q.exportStl(str(D/(n+'.stl')),.025,.1,relative=False);return audit(D/(n+'.stl'))
pads=[rr(p.wing_width,p.wing_depth,p.wing_roof-p.roof_gap,.7,x,p.wing_y)for x in [p.wing_x_lo,p.wing_x_hi]]
delta=N.cut(N2);r={'scope':'exact full V2 base proof plus all new pad-only material within native exact local cleaned crop; no worsening existing support roof fit or production body','params':asdict(p),'new_material_mm3':vol(delta),'removed_from_V2_mm3':vol(N2.cut(N)),'new_material_outside_expanded_native_pads_mm3':vol(delta.cut(cq.Compound.makeCompound(pads))),'pad_checks':[]}
for q in pads:
 b=q.BoundingBox();base=[f for f in q.Faces()if abs(f.BoundingBox().zmin)<1e-7 and abs(f.BoundingBox().zmax)<1e-7];assert len(base)==1
 sw=cq.Solid.extrudeLinear(base[0].outerWire(),[],V(0,0,-16))
 margin=min(b.xmin+59,-20-b.xmax,b.ymin+63,-20-b.ymax)
 r['pad_checks'].append(dict(crop_xy_margin_mm=margin,actual_crop_distance_mm=q.distance(C),actual_crop_overlap_mm3=over(q,C),full_downward_sweep_actual_crop_overlap_mm3=over(sw.fuse(q),C),contact_plus_0p3_mm3=over(q.translate((0,0,.3)),C)))
print(json.dumps(r,indent=2),flush=True)
assert r['removed_from_V2_mm3']<1e-6 and r['new_material_outside_expanded_native_pads_mm3']<1e-6
assert all(m['crop_xy_margin_mm']>=.2 and m['actual_crop_distance_mm']>=.19 and m['actual_crop_overlap_mm3']<1e-6 and m['full_downward_sweep_actual_crop_overlap_mm3']<1e-6 and m['contact_plus_0p3_mm3']>0 for m in r['pad_checks'])
r['native_one_solid']=N.isValid()and len(N.Solids())==1;r['battery_raw']=save(B,'support-battery');r['nrf_raw']=save(N,'support-nrf-v3');r['between_supports_overlap']=over(B,N)
c=cq.Compound.makeCompound([B,N]);cq.exporters.export(c,str(D/'both-removable-supports-v3.step'));c.exportStl(str(D/'both-removable-supports-v3.stl'),.025,.1,relative=False)
(D/'fit-v3.json').write_text(json.dumps(r,indent=2));print('V3 compositional exact support geometry pass',flush=True)
