"""Independent exact support fit against actual latest power-harness successor,
not prior native body. Two removable native positive support shapes unchanged."""
from native_sacrificial_supports_v2 import *
from pathlib import Path
import json
from raw_mesh_audit_vector import audit
D=Path('../nrf-socket-sled/full-mount-successor');P=Path('narrow-merged/sacrificial-supports-v3');body=check(cq.importers.importStep(str(D/'case.step')).val());B,N=make_v2(WingSupport(wing_width=9.5,wing_depth=9.5))
def vol(s):return sum(x.Volume()for x in s.Solids())
def common(a,b):return vol(a.intersect(b))
r={'scope':'actual latest native sled mount case BRep. Exact local body crop contains entire support XY and its extraction envelopes with >1mm margin. No source changes. Actual fit, not physical print.'}
for name,q in [('battery',B),('nrf',N)]:
 b=q.BoundingBox();g=3.0
 clip=cq.Solid.makeBox(b.xlen+2*g,b.ylen+2*g,22,V(b.xmin-g,b.ymin-g,-1))
 # Crop can be multiple solids; use complete actual intersection, not a subset.
 c=body.intersect(clip)
 assert c.isValid() and c.Solids()
 base=[f for f in q.Faces() if abs(f.BoundingBox().zmin)<1e-7 and abs(f.BoundingBox().zmax)<1e-7];assert base
 sw=[cq.Solid.extrudeLinear(f.outerWire(),[w for w in f.Wires() if not w.isSame(f.outerWire())],V(0,0,-16))for f in base]
 d={'actual_sled_mount_case_overlap_mm3':common(c,q),'exact_minimum_distance_mm':q.distance(c),'full_downward_extraction_sweep_overlap_mm3':common(c,q)+sum(common(c,s)for s in sw),'contact_plus_0p3_mm3':common(c,q.translate((0,0,.3))),'crop_xy_margin_mm':g}
 r[name]=d;print(name,d,flush=True)
 assert d['actual_sled_mount_case_overlap_mm3']<1e-6 and d['exact_minimum_distance_mm']>=.1999 and d['full_downward_extraction_sweep_overlap_mm3']<1e-6 and d['contact_plus_0p3_mm3']>0
r['actual_native_combined_support_overlap_mm3']=common(B,N);assert r['actual_native_combined_support_overlap_mm3']<1e-6
(D/'independent-v3-support-fit.json').write_text(json.dumps(r,indent=2));print('actual power successor support proof PASS',flush=True)
