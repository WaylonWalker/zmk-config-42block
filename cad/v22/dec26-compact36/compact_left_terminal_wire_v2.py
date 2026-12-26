"""Actual native left branch S-bend witness, source diagonal asymmetric trunk."""
from family import *
from family_proof import cut,common,valid
from pathlib import Path
import sys,json,math
sys.path.insert(0,str(Path('../porta-geometry/wiring-native').resolve()));import row_route_native as RR,left_row_route_native as LL
from dataclasses import replace
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse
V=cq.Vector;tr=replace(LL.LeftTrace(),transition_mode='round');lay=Layout();pts=LL.pts(tr,lay,2);x,y,z=pts[-1];pts[-1]=(x+lay.pitch+4.,y,z);t=RR.sweep(pts,1.,tr.transition_mode);bx=-(lay.shoulder_gap/2+4*lay.pitch)+tr.branch_x;by=2*lay.pitch+lay.pinky_stagger+tr.branch_y;b=cq.Solid.makeCylinder(1.,tr.branch_length,V(bx,by,tr.branch_z),V(0,1,0));u=t._bool_op((t,),(b,),BRepAlgoAPI_Fuse(),parallel=False).clean();assert valid(u);tx=pts[-2][0];rows=[];best=None
for rr in [1.,1.2,1.5,2.,2.5]:
 th=math.acos(1-abs(tx-bx)/(2*rr));dy=rr*math.sin(th);dx=(tx-bx)/2
 for y0 in [39.6,39.9,40.2,40.5,40.8]:
  z=.85;p0=V(bx,y0-.35,z);a=V(bx,y0,z);m=V(bx+rr*(1-math.cos(th/2)),y0+rr*math.sin(th/2),z);e=V(bx+dx,y0+dy,z);m2=V(tx-rr*(1-math.cos(th/2)),y0+2*dy-rr*math.sin(th/2),z);f=V(tx,y0+2*dy,z);p1=V(tx,y0+2*dy+1.,z)
  w=cq.Wire.assembleEdges([cq.Edge.makeLine(p0,a),cq.Edge.makeThreePointArc(a,m,e),cq.Edge.makeThreePointArc(e,m2,f),cq.Edge.makeLine(f,p1)]);wire=cq.Solid.sweep(cq.Wire.makeCircle(.5,p0,V(0,1,0)),[],w,makeSolid=True,isFrenet=False);assert valid(wire);outside=cut(wire,u).Volume();q=dict(wire_od_mm=1.,wire_z_mm=z,bend_radius_mm=rr,branch_start_y_mm=y0,missing_channel_mm3=outside,wire_length_mm=w.Length());rows.append(q);print(q,flush=True)
  if outside<1e-7:best=q;break
 if best:break
Path('compact-left-terminal-wire-v2.json').write_text(json.dumps(dict(best=best,tests=rows),indent=2))
