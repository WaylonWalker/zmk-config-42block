"""Native drafted / rounded lower socket base, compared only in uncontaminated
scope until original socket interior and retention profile are reconstructed.
The side profile is analytical: tangent line and circular roll, extruded and
intersected with its orthogonal companion, then true R0.5 corner blends.
"""
from serial_ops import fuse,cut,intersect
import math,cadquery as cq
from dataclasses import dataclass
@dataclass(frozen=True)
class Base:
    top_z:float=-3.15
    bottom_z:float=-6.65
    side_anchor_x:float=7.75
    side_anchor_z:float=-1.4
    side_slope:float=.15
    roll_radius:float=5
    roll_center_x:float=3.5
    corner_radius:float=.5
def build(p=Base()):
    k=p.side_slope;d=p.side_anchor_x+k*p.side_anchor_z;r=p.roll_radius;cx=p.roll_center_x
    cz=(d-cx-r*math.hypot(1,k))/k
    tx=cx+r/math.hypot(1,k);tz=cz+r*k/math.hypot(1,k)
    h=d-k*p.top_z;bx=cx+math.sqrt(r*r-(p.bottom_z-cz)**2)
    theta=(math.asin((p.bottom_z-cz)/r)+math.atan(k))/2
    mid=(cx+r*math.cos(theta),cz+r*math.sin(theta))
    # Symmetric native sketch with tangent arcs, not sampled contour.
    w=cq.Workplane('XZ').moveTo(-h,p.top_z).lineTo(h,p.top_z).lineTo(tx,tz).threePointArc(mid,(bx,p.bottom_z)).lineTo(-bx,p.bottom_z).threePointArc((-mid[0],mid[1]),(-tx,tz)).lineTo(-h,p.top_z).close()
    s=w.extrude(20,both=True).val();a=intersect(s,s.rotate((0,0,0),(0,0,1),90)).clean();assert a.isValid() and len(a.Solids())==1
    corners=[]
    for e in a.Edges():
        b=e.BoundingBox()
        if b.zlen>.01 and min(abs(b.xmin),abs(b.xmax),abs(b.ymin),abs(b.ymax))>7:
            corners.append(e)
    print('corner edges',len(corners),flush=True)
    a=a.fillet(p.corner_radius,corners).clean()
    assert a.isValid() and len(a.Solids())==1
    return a
if __name__=='__main__':
    import sys
    a=build();cq.exporters.export(a,sys.argv[1]);print('valid',a.isValid(),'volume',a.Volume(),flush=True)
