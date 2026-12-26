"""Optimize wing pad widths against actual local cleaned body crop. Changed
geometry is contained within crop by at least .19mm; unchanged existing H and
straps retain earlier full-fit proof. No relaxed tolerances."""
from native_sacrificial_supports_v2 import *
from pathlib import Path
import json
D=Path('narrow-merged/sacrificial-supports-v3');C=check(cq.importers.importStep('narrow-merged/clean-ledge-successor/new-crop.step').val())
def vol(s):return sum(x.Volume()for x in s.Solids())
r=[]
for w,d in [(9.5,9.5),(9.,10.),(9.,9.),(8.5,10.),(8.5,9.)]:
 p=WingSupport(wing_width=w,wing_depth=d);pads=[rr(w,d,p.wing_roof-p.roof_gap,.7,x,p.wing_y)for x in [p.wing_x_lo,p.wing_x_hi]]
 ds=[q.distance(C)for q in pads];ovs=[vol(q.intersect(C))for q in pads];m={'width':w,'depth':d,'pad_distance_mm':ds,'pad_overlap_mm3':ovs};r.append(m);print(m,flush=True)
 if min(ds)>=.19 and max(ovs)<1e-6:
  (D/'selected-size.json').write_text(json.dumps(m,indent=2));break
(D/'size-search.json').write_text(json.dumps(r,indent=2))
