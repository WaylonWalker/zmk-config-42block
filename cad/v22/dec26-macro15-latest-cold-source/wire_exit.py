"""Native local round wire exit, not a routed wiring plan."""
from dataclasses import dataclass
import cadquery as cq
import math,argparse
@dataclass(frozen=True)
class WireExit:
    radius:float=1.5
    bend_radius:float=2.0
    bend_center_y:float=8.28
    bend_center_z:float=-.75
    wire_end_y:float=4.78
    bottom_z:float=-6.75
def build(p=WireExit()):
    y,z,r=p.bend_center_y,p.bend_center_z,p.bend_radius
    V=cq.Vector
    start=V(0,y+r,p.bottom_z);a=V(0,y+r,z);b=V(0,y+r/math.sqrt(2),z+r/math.sqrt(2));c=V(0,y,z+r);end=V(0,p.wire_end_y,z+r)
    path=cq.Wire.assembleEdges([cq.Edge.makeLine(start,a),cq.Edge.makeThreePointArc(a,b,c),cq.Edge.makeLine(c,end)])
    profile=cq.Wire.makeCircle(p.radius,start,V(0,0,1));body=cq.Solid.sweep(profile,[],path,makeSolid=True,isFrenet=False).clean()
    assert body.isValid() and len(body.Solids())==1
    return body
