"""Native compact centered-width TPS65 optional rear-shifted surface reservation.
No hardware cut, board connector/module exact shape unknown. Existing hardware
void tested with 6mm depth on actual native source-generated center.
"""
from family import *
from family_rim import build_rim
from compact_screen import candidate,overlap,load
from pathlib import Path
f=candidate(16.5);stock=cq.importers.importStep('proof-16.5/narrow36/center-stock.step').solids().val();rim,_=build_rim(f);old=load('porta-geometry/seam-proof/center-stock.step');cutbody=load('center-roof-orientation/out/center-transverse.step')
rows=[]
for cy in [0,10,15,20,25,30,35]:
 w,h=65,49;box=cq.Solid.makeBox(w,h,.1,V(-w/2,cy-h/2,22.9));a=overlap(box,stock)/.1;b=(overlap(box,rim)+overlap(box,rim.mirror('YZ')))/.1
 # Only check actual existing native void when top candidate fits.
 approx_pass=a>=w*h-1e-3 and b<1e-5
 p=dict(center_xy=[0,cy],coverage_mm2=a,cap_rim_overlap_mm2=b,top_surface_pass=approx_pass)
 if approx_pass:
  box=cq.Solid.makeBox(w,h,6,V(-w/2,cy-h/2,17));p['6mm_existing_hardware_void_overlap_mm3']=max(0.,overlap(box,old)-overlap(box,cutbody))
 rows.append(p);print(p,flush=True)
Path('compact-pointer-alternates.json').write_text(json.dumps(rows,indent=2))
