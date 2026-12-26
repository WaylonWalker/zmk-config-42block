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
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('out');p.add_argument('--radius',type=float,default=1.5);p.add_argument('--bend-radius',type=float,default=2.0);a=p.parse_args();s=build(WireExit(radius=a.radius,bend_radius=a.bend_radius));cq.exporters.export(s,a.out);print('valid',s.isValid(),'faces',[f.geomType() for f in s.Faces()],'volume',s.Volume())
