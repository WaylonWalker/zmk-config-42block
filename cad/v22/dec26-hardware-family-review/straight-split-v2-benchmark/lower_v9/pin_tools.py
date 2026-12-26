"""Native switch locating pegs, contact pin reliefs and center retainer.
Original FeatureScript sketch 4: 0.2 in peg spacing, Ø0.075 in locating
peg, center Ø0.157 in, 3 mm contact relief. Chamfers 0.4/0.6 mm.
These are independent feature cutters; final socket union/retainer cut is separate.
"""
from serial_ops import fuse,cut,intersect
from dataclasses import dataclass
import cadquery as cq
from pathlib import Path
@dataclass(frozen=True)
class Pins:
    peg_x:float=5.08
    peg_radius:float=.9525
    peg_bottom:float=-3.15
    peg_shoulder:float=2.95
    peg_chamfer:float=.4
    pin_radius:float=1.5
    pin_bottom:float=2.55
    switch_bottom:float=3.35
    center_radius:float=1.9939
    center_hole:float=1.5
    center_shoulder:float=2.75
    center_chamfer:float=.6
def build(p=Pins()):
    V=cq.Vector
    parts={}
    for name,x in [('peg_left',-p.peg_x),('peg_right',p.peg_x)]:
        a=cq.Solid.makeCylinder(p.peg_radius,p.peg_shoulder-p.peg_bottom,V(x,0,p.peg_bottom))
        b=cq.Solid.makeCone(p.peg_radius,p.peg_radius+p.peg_chamfer,p.switch_bottom-p.peg_shoulder,V(x,0,p.peg_shoulder))
        parts[name]=fuse(a,b).clean()
    for name,x,y in [('contact_a',-3.81,2.54),('contact_b',2.54,5.08)]:
        parts[name]=cq.Solid.makeCylinder(p.pin_radius,p.switch_bottom-p.pin_bottom,V(x,y,p.pin_bottom))
    outer=cq.Solid.makeCylinder(p.center_radius,p.center_shoulder-p.peg_bottom,V(0,0,p.peg_bottom))
    outer=fuse(outer,cq.Solid.makeCone(p.center_radius,p.center_radius+p.center_chamfer,p.switch_bottom-p.center_shoulder,V(0,0,p.center_shoulder))).clean()
    core=cq.Solid.makeCylinder(p.center_hole,p.peg_shoulder-p.peg_bottom,V(0,0,p.peg_bottom))
    core=fuse(core,cq.Solid.makeCone(p.center_hole,p.center_hole-p.peg_chamfer,p.switch_bottom-p.peg_shoulder,V(0,0,p.peg_shoulder))).clean()
    parts['center_annulus']=cut(outer,core).clean()
    assert all(s.isValid() and len(s.Solids())==1 for s in parts.values())
    return parts
if __name__=='__main__':
    import json,sys
    out=Path(sys.argv[1]);out.mkdir(exist_ok=True)
    parts=build()
    for n,s in parts.items():cq.exporters.export(s,str(out/(n+'.step')))
    cq.exporters.export(cq.Compound.makeCompound(list(parts.values())),str(out/'pin-tools-compound.step'))
    print(json.dumps({n:{'valid':s.isValid(),'volume_mm3':s.Volume()} for n,s in parts.items()},indent=2))
