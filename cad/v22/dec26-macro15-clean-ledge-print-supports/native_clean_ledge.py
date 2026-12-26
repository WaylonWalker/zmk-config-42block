"""Native local nRF/matrix junction smoothing. Preserve exact existing cutter,
hardware retention, outer footprint and row access. No source reference imports.
"""
from dataclasses import dataclass
import cadquery as cq
from math import *
V=cq.Vector
@dataclass(frozen=True)
class Ledge:
    xlo:float=-54.;xhi:float=-24.
    ylo:float=-44.3;yhi:float=-26.8
    corner:float=2.
    ridge_lo:float=-38.;ridge_hi:float=-30.4
    top:float=14.4
    tail_center:float=-36.
    tail_half:float=6.5
    tail_ylo:float=-54.;tail_yhi:float=-42.3
    tail_z:float=11.5
def check(a):
    assert a.isValid() and len(a.Solids())==1
    return a
def xprism(xlo,xhi,yz):
    return check(cq.Solid.extrudeLinear(cq.Wire.makePolygon([V(xlo,y,z) for y,z in yz],close=True),[],V(xhi-xlo,0,0)))
def rounded(w,h,r,zlo,zhi,x,y):
    return cq.Workplane('XY').box(w,h,zhi-zlo).edges('|Z').fillet(r).val().translate((x,y,(zlo+zhi)/2))
def tools(p=Ledge()):
    # One plateau removes the cusp between the two previously overlapping
    # peaked rectangles; native 45 degree sides. Plateau deliberately bounded
    # across Y (7.6mm), measure actual bridge after cutting.
    ramp=xprism(p.xlo-.1,p.xhi+.1,[(p.ylo,-.1),(p.yhi,-.1),(p.yhi,p.top-(p.yhi-p.ridge_hi)),(p.ridge_hi,p.top),(p.ridge_lo,p.top),(p.ylo,p.top-(p.ridge_lo-p.ylo))])
    footprint=rounded(p.xhi-p.xlo,p.yhi-p.ylo,p.corner,-.1,p.top+.1,(p.xhi+p.xlo)/2,(p.yhi+p.ylo)/2)
    collector=check(ramp.intersect(footprint).clean())
    # Left entrance removes genuine thin transverse shelf using a native
    # upward 45° ramp. Outside edge 5mm, no post near this end.
    mouth=xprism(-54.,-50.5,[(-45.7,-.1),(-40.3,-.1),(-40.3,13.4),(-45.7,8.)])
    # Open the elevated source capsule tail to the lower cavity. Keep exact
    # 1.625mm nominal ligament to retaining post Ø5.75 where closest. A
    # rounded slot avoids razor inside corners; its upper face is *within*
    # the original capsule void, not a newly invented suspended roof.
    tail=rounded(2*p.tail_half,p.tail_yhi-p.tail_ylo,1.0,-.1,p.tail_z,p.tail_center,(p.tail_ylo+p.tail_yhi)/2)
    return collector,mouth,tail
if __name__=='__main__':
    for q in tools():print(q.Volume(),flush=True)
