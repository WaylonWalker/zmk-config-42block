"""Common native M4x8 socket-head cap screw positive for assembly visualization.
Local bearing plane at z=0, shank axis +Z, head extends to -4. 3mm AF socket
opens at head outer face. Smooth shank is maximum major-diameter fit envelope;
optional native helical groove is illustrative, not a tolerance-certified thread.
"""
from dataclasses import dataclass,asdict
import math,json,cadquery as cq
from pathlib import Path
V=cq.Vector
@dataclass(frozen=True)
class M4:
    length:float=8.0
    major_d:float=4.0
    head_d:float=7.0
    head_h:float=4.0
    socket_af:float=3.0
    socket_depth:float=2.0
    head_outer_chamfer:float=.25
    head_seat_chamfer:float=.12
    tip_chamfer:float=.28
    pitch:float=.7
    thread_root_d:float=3.25

def revolved(points):
    return cq.Workplane('XZ').polyline(points).close().revolve(360,(0,0),(0,1)).val()

def positive(p=M4(),detailed=False):
    hr=p.head_d/2;sr=p.major_d/2;c=p.head_outer_chamfer;b=p.head_seat_chamfer;t=p.tip_chamfer
    # Native axial profile: upper cap rim chamfer, lower perimeter chamfer,
    # full bearing face and shank, lead-in tip chamfer. No decorative mesh.
    s=revolved([(0,-p.head_h),(hr-c,-p.head_h),(hr,-p.head_h+c),(hr,-b),(hr-b,0),(sr,0),(sr,p.length-t),(sr-t,p.length),(0,p.length)])
    r=p.socket_af/math.sqrt(3)
    pts=[V(r*math.cos(math.pi/6+i*math.pi/3),r*math.sin(math.pi/6+i*math.pi/3),-p.head_h-.02) for i in range(6)]
    hexw=cq.Wire.makePolygon(pts,close=True);socket=cq.Solid.extrudeLinear(hexw,[],V(0,0,p.socket_depth+.02))
    s=s.cut(socket).clean()
    assert s.isValid() and len(s.Solids())==1
    if detailed:
        # Real native helical triangular groove; approximate visual M4 pitch .7.
        # Thread roots not a substitute for hardware specification or fit envelope.
        start=.35;end=p.length-.45;rad=sr;deep=sr-p.thread_root_d/2;w=.24
        helix=cq.Wire.makeHelix(p.pitch,end-start,rad,center=V(0,0,start))
        pr=cq.Wire.makePolygon([V(sr-deep,0,start),V(sr+.08,0,start-w),V(sr+.08,0,start+w)],close=True)
        cut=cq.Solid.sweep(pr,[],helix,makeSolid=True,isFrenet=True)
        q=s.cut(cut).clean();assert q.isValid() and len(q.Solids())==1
        s=q
    return s

def pose(s,seat,axis):
    """Bearing plane origin (seat), shank points along axis."""
    seat=V(*seat) if not isinstance(seat,V) else seat;axis=V(*axis) if not isinstance(axis,V) else axis;axis=axis.normalized();up=V(0,0,1);a=up.getAngle(axis)
    if abs(a)>1e-10:
        k=up.cross(axis)
        if k.Length<1e-9:k=V(1,0,0)
        s=s.rotate((0,0,0),k,math.degrees(a))
    return s.translate(seat)
