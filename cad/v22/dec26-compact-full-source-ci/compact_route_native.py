"""Actual compact shared bottom route, extracted without geometry changes from
compact_shared_route.py and source center_return_native / row_route_native.
Editable native cylinder/line/sweep dimensions; no prior generated inputs.
"""
from dataclasses import dataclass,asdict
from family import Layout,rotate,V,cq
from family_proof import common,cut,valid
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse
@dataclass(frozen=True)
class Route:
 inward_per_hand:float=16.5
 shared_x:float=44.
 crossbar_y:float=48.5
 shared_z:float=.25
 shared_radius:float=1.75
 branch_z:float=.9
 branch_radius:float=1.
 wall_guard:float=.4
 wire_od:float=1.
 wire_lane:float=1.1
 wire_z:float=.5
# Original regular source row Sketch43/46 axis dimensions, same source center
# return port continuation overlap .1 as prior reviewed compact route.
@dataclass(frozen=True)
class SourceRow:
 right_start:float=-10.8
 left_start:float=8.
 behind:float=14.
 source_port_overlap:float=.1
 diagonal_dx:float=6.
 diagonal_dy:float=4.

def mouth_points(row,lay=Layout(),t=SourceRow()):
 y=row*lay.pitch+t.behind;x=lay.shoulder_gap/2+t.right_start+t.source_port_overlap
 rx,ry=rotate(x,y,lay.cluster_yaw);lx,ly=rotate(lay.shoulder_gap/2-t.left_start+t.source_port_overlap,y,lay.cluster_yaw)
 return [(1,(rx,ry,.9)),(-1,(-lx,ly,.9))]
def tube(a,b,r):
 a,b=V(*a),V(*b);d=b-a;assert d.Length>1e-6;return cq.Solid.makeCylinder(r,d.Length,a,d.normalized())
def network(p=Route(),guard=False):
 d=p.inward_per_hand;sg=p.wall_guard if guard else 0;ends={1:[],-1:[]};parts=[];ports=[]
 for row in [0,1,2]:
  for sign,pt in mouth_points(row):
   x,y,_=pt;pt=(x-sign*d,y,p.branch_z);ends[sign].append(pt);to=(sign*p.shared_x,y,p.branch_z);parts.append(tube(pt,to,p.branch_radius+sg));ports.append((sign,row,pt,to))
 for sign,ps in ends.items():
  ymin=min(k[1] for k in ps)-.5;ymax=max(k[1] for k in ps)+.5;parts.append(tube((sign*p.shared_x,ymin,p.shared_z),(sign*p.shared_x,ymax,p.shared_z),p.shared_radius+sg))
 parts.append(tube((-p.shared_x-.1,p.crossbar_y,p.shared_z),(p.shared_x+.1,p.crossbar_y,p.shared_z),p.shared_radius+sg));s=parts[0]._bool_op((parts[0],),tuple(parts[1:]),BRepAlgoAPI_Fuse(),parallel=False).clean();assert valid(s);return s,ports

def source_trunk(sign,row,p=Route(),lay=Layout(),t=SourceRow()):
 x=lay.shoulder_gap/2+t.right_start if sign==1 else -lay.shoulder_gap/2+t.left_start;d=lay.pitch;y=row*d+t.behind;z=p.branch_z
 if sign==1:pts=[(x,y,z),(x+2*d,y,z),(x+2*d,y+lay.middle_stagger,z),(x+3*d,y+lay.middle_stagger,z),(x+3*d,y+lay.ring_stagger,z),(x+4*d,y+lay.ring_stagger,z),(x+4*d,y+lay.pinky_stagger,z),(x+6*d,y+lay.pinky_stagger,z)]
 else:pts=[(x,y,z),(x-2*d,y,z),(x-2*d,y+lay.middle_stagger,z),(x-3*d,y+lay.middle_stagger,z),(x-3*d,y+lay.ring_stagger,z),(x-4*d+t.diagonal_dx,y+lay.ring_stagger,z),(x-4*d,y+lay.ring_stagger-t.diagonal_dy,z),(x-4*d,y+lay.pinky_stagger,z),(x-6*d,y+lay.pinky_stagger,z)]
 w=cq.Wire.assembleEdges([cq.Edge.makeLine(V(*a),V(*b)) for a,b in zip(pts,pts[1:])]);u=(V(*pts[1])-V(*pts[0])).normalized();s=cq.Solid.sweep(cq.Wire.makeCircle(p.branch_radius,V(*pts[0]),u),[],w,makeSolid=True,isFrenet=False,transitionMode='round');assert valid(s);return s.rotate((0,0,0),(0,0,1),sign*lay.cluster_yaw).translate((-sign*p.inward_per_hand,0,0))
def wire_witness(p=Route()):
 for i,k in enumerate([-p.wire_lane,0,p.wire_lane]):
  yield f'crossbar-lane{i}',tube((-p.shared_x+.2,p.crossbar_y+k,p.wire_z),(p.shared_x-.2,p.crossbar_y+k,p.wire_z),p.wire_od/2)
  for sign in [-1,1]:yield f'leg{sign}-lane{i}',tube((sign*p.shared_x+k,21,p.wire_z),(sign*p.shared_x+k,57,p.wire_z),p.wire_od/2)
