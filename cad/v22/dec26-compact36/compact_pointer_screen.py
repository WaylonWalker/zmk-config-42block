from family import *
from family_proof import common
from family_rim import build_rim
from compact_screen import candidate,overlap
from pathlib import Path
f=candidate(16.5);root=Path('proof-16.5/narrow36');stock=cq.importers.importStep(str(root/'center-stock.step')).solids().val();rim,_=build_rim(f)
r=[]
for name,w,h in [('TPS43',43,40),('TPS65',65,49)]:
 q=cq.Solid.makeBox(w,h,.1,V(-w/2,-h/2,22.9));a=overlap(q,stock)/.1;b=(overlap(q,rim)+overlap(q,rim.mirror('YZ')))/.1;t=dict(device=name,minimum_footprint_mm2=w*h,actual_compact_center_top_coverage_mm2=a,cap_rim_overlap_mm2=b,top_surface_pass=a>=w*h-1e-3 and b<1e-5);r.append(t);print(t,flush=True)
Path('compact-pointer-screen.json').write_text(json.dumps(r,indent=2))
