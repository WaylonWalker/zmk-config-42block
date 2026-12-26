"""Source-dimensional native broad plate clip recesses.
Upper half capsule conical chamfer and lower Ø2 hook sweep along R1 toroidal bend.
Original dimensions measured analytically, no imported geometry operands.
"""
from dataclasses import dataclass,asdict
import cadquery as cq,math,json
from plate_boss import Plate,Boss,build,valid,V
from pathlib import Path
@dataclass(frozen=True)
class Clip:
    upper_radius:float=1.7
    upper_taper:float=.8
    upper_end_x:float=4.
    lower_radius:float=1.
    lower_end_x:float=3.
    lower_axis_z:float=-1.7
    bend_radius:float=1.
    slots_y:tuple=(-44.,-22.,0.,22.,44.,66.)
def upper_wire(r,z,p):
    x=p.upper_end_x;left=-1
    a=V(left,-r,z);b=V(x,-r,z);c=V(x,r,z);d=V(left,r,z);m=V(x+r,0,z)
    return cq.Wire.assembleEdges([cq.Edge.makeLine(a,b),cq.Edge.makeThreePointArc(b,m,c),cq.Edge.makeLine(c,d),cq.Edge.makeLine(d,a)])
def cutters(p=Clip()):
    # Ruled loft produces exact straight bevels (45-degree) and a conical semicircle.
    z=-p.upper_taper;u0=upper_wire(p.upper_radius,z,p);u1=upper_wire(p.upper_radius+p.upper_taper,0,p)
    top=valid(cq.Solid.makeLoft([u0,u1],ruled=True))
    c=V(p.lower_end_x,0,p.lower_axis_z);r=p.lower_radius;b=p.bend_radius
    # Native straight circular bore, then 90-degree true torus sector (major/minor 1).
    cyl=cq.Solid.makeCylinder(r,p.lower_end_x+1,V(-1,0,p.lower_axis_z),V(1,0,0))
    w=cq.Wire.makeCircle(r,c,V(1,0,0));a=V(c.x,0,c.z+b)
    bend=cq.Solid.revolve(w,[],90,a,a+V(0,-1,0))
    trim=cq.Solid.makeBox(20,20,9.2,V(-5,-10,-10))
    # Actual source trim z <= -.8 removes horn-torus pole; no mesh operation.
    assert abs(trim.BoundingBox().zmax-z)<1e-8
    l0=valid(cyl.intersect(trim).clean());l1=valid(bend.intersect(trim).clean());lower=valid(l0.fuse(l1).clean())
    return top,lower

def add_clips(parts,p=Plate(),c=Clip()):
    top,low=cutters(c);res=[]
    for i,s in enumerate(parts):
        before=s.Volume()
        for y in c.slots_y:
            for t in [top,low]:
                if i==0:t=t.mirror('YZ')
                q=t.translate((p.split_x+p.split_gap/2,y,0));s=valid(s.cut(q).clean())
        print('clip removed',i,before-s.Volume(),flush=True);res.append(s)
    return res
if __name__=='__main__':
    out=Path('out-clips');out.mkdir(exist_ok=True)
    t,l=cutters();print('clip tool volumes',t.Volume(),l.Volume(),flush=True)
    parts=[cq.importers.importStep(f'out/plate-{i}.step').solids().val() for i in range(2)]
    for i,s in enumerate(add_clips(parts)):
     print('plate complete',i,s.Volume(),len(s.Faces()),flush=True);cq.exporters.export(s,str(out/f'plate-{i}.step'));cq.exporters.export(s,str(out/f'plate-{i}.stl'),tolerance=.025,angularTolerance=.1)
