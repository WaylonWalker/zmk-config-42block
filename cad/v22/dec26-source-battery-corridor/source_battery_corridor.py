"""Native authored original battery connector and wiring conduit.
Source owner's FeatureScript main Sketch31/Derived7/Boolean15 (derived local
source connector Sketch1/2 Extrude1/2, Fillet1=.2, Chamfer1=.2); Sketch34/36
source exact two-point cubic spline handles, Plane12 offset2, Sketch37 Ø6
center at connector cap, Sweep10 + cap Extrude5 4mm, Boolean16; independent
Sketch32 straight + Sketch33 Ø6 center offset5mm, Sweep9/Boolean17.
Source dimensions only. No original surfaces or mesh as operative geometry.
"""
from pathlib import Path
from dataclasses import dataclass,asdict,replace
import cadquery as cq,json,math
V=cq.Vector;O=Path('out');O.mkdir(exist_ok=True)
@dataclass(frozen=True)
class Source:
 conn_x:float=18.536232310884873
 conn_y:float=9.
 conn_z:float=4.5
 big_w:float=7.;big_h:float=5.5
 big_front:float=-5.;big_back:float=6.5
 small_w:float=6.;small_h:float=4.5;small_back:float=13.5
 edge_r:float=.2;shoulder_c:float=.2
 # Sketch36 cubic start/end handles from authored FS initialGuess, meters→mm;
 # actual first derivative (-17.25793,-77.25549), end (0,-30.41274), handles exactly derivative/3.
 path_start_y:float=-4.5;path_end_y:float=-35.66672231022382
 start_handle_x:float=12.783588875526287;start_handle_y:float=-30.251829094940272
 end_handle_y:float=-25.529141749176632
 path_plane_z:float=2.;sweep_radius:float=3.;cap_extend:float=4.
 # Sketch32 line point/unit direction and source parameter extents.
 branch_x:float=35.221755701586144;branch_y:float=-19.36539287068437
 branch_ux:float=.757155626988282;branch_uy:float=-.6532345340840315
 branch_min:float=-25.24042201372091;branch_max:float=22.32012300817163
 branch_profile_offset:float=5.
def valid(s,label):assert s.isValid() and len(s.Solids())==1,(label,s.isValid(),len(s.Solids()));return s
def rr_y(w,h,r,y0,y1):
 f=cq.Sketch().rect(w,h).vertices().fillet(r)._faces.Faces()[0];wire=f.outerWire().rotate((0,0,0),(1,0,0),90).translate((0,y1,0));return valid(cq.Solid.extrudeLinear(wire,[],V(0,y0-y1,0)),'source rounded profile extrude')
def connector_local(p=Source()):
 a=rr_y(p.big_w,p.big_h,p.edge_r,p.big_front,p.big_back)
 b=rr_y(p.small_w,p.small_h,p.edge_r,p.big_back,p.small_back)
 s=valid(a.fuse(b).clean(),'source connector two native extrusions')
 # Exact source inner shoulder edge around small rectangle at y6.5; concave chamfer adds transition.
 es=[]
 for e in s.Edges():
  q=e.BoundingBox()
  if abs(q.ymin-p.big_back)<1e-6 and abs(q.ymax-p.big_back)<1e-6 and q.xmin>=-p.small_w/2-1e-6 and q.xmax<=p.small_w/2+1e-6 and q.zmin>=-p.small_h/2-1e-6 and q.zmax<=p.small_h/2+1e-6:es.append(e)
 assert len(es)==8,len(es)
 return valid(s.chamfer(p.shoulder_c,None,es),'source .2 shoulder chamfer')
def connector(p=Source()):return connector_local(p).rotate((0,0,0),(0,0,1),180).translate((p.conn_x,p.conn_y,p.conn_z))
def path(p=Source()):
 points=[V(p.conn_x,p.path_start_y,p.conn_z),V(p.start_handle_x,p.start_handle_y,p.conn_z),V(0,p.end_handle_y,p.conn_z),V(0,p.path_end_y,p.conn_z)]
 return cq.Edge.makeBezier(points)
def curved(p=Source()):
 e=path(p);start=e.startPoint();t=e.tangentAt(0);w=cq.Wire.assembleEdges([e]);face=cq.Wire.makeCircle(p.sweep_radius,start,t);s=valid(cq.Solid.sweep(face,[],w,True,False),'source Ø6 Sweep10');back=cq.Solid.makeCylinder(p.sweep_radius,p.cap_extend,start,-t);u=valid(s.fuse(back).clean(),'source Sweep10 + 4mm cap extension');return u,s,back,e
def branch(p=Source()):
 a=V(p.branch_x+p.branch_ux*p.branch_min,p.branch_y+p.branch_uy*p.branch_min,p.path_plane_z+p.branch_profile_offset);b=V(p.branch_x+p.branch_ux*p.branch_max,p.branch_y+p.branch_uy*p.branch_max,p.path_plane_z+p.branch_profile_offset);d=b-a
 return valid(cq.Solid.makeCylinder(p.sweep_radius,d.Length,a,d.normalized()),'source straight Ø6 Sweep9'),a,b
def box(s):q=s.BoundingBox();return [q.xmin,q.ymin,q.zmin,q.xmax,q.ymax,q.zmax]
def main():
 p=Source();l=connector_local(p);c=connector(p);u,e,back,path=curved(p);j,a,b=branch(p)
 for n,s in [('connector-local',l),('connector-world',c),('battery-curved-sweep-10',u),('sweep10-native-curve-only',e),('sweep10-start-cap-extension',back),('battery-diagonal-sweep-9',j)]:
  cq.exporters.export(s,str(O/(n+'.step')));print(n,s.Volume(),box(s),flush=True)
 rep={'status':'source-native exact authored connector+sweep parameter source, no original CAD operative. Actual owner source read-only comparison pending','params':asdict(p),'connector_local_volume_mm3':l.Volume(),'connector_local_bbox':box(l),'connector_world_bbox':box(c),'curved_volume_mm3':u.Volume(),'curved_bounding_box':box(u),'curved_centerline_length_mm':path.Length(),'curve_z_profile_center':p.conn_z,'branch_start':list(a.toTuple()),'branch_end':list(b.toTuple()),'branch_volume_mm3':j.Volume(),'branch_centerline_length_mm':(b-a).Length,'connector_curve_common_mm3':c.intersect(u).Volume(),'curve_branch_common_mm3':u.intersect(j).Volume()};print(rep,flush=True);(O/'source-corridor-tools.json').write_text(json.dumps(rep,indent=2))
if __name__=='__main__':main()
