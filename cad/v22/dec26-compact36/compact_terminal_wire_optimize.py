from family import *
from family_proof import cut,common,valid
from pathlib import Path
import sys,json,math
sys.path.insert(0,str(Path('../porta-geometry/wiring-native').resolve()));import row_route_native as RR,left_row_route_native as LL
from dataclasses import replace
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse
V=cq.Vector;rows=[]
for hand,trim in [('right',1.),('left',4.)]:
 sg=1 if hand=='right' else -1;mod=RR if hand=='right' else LL;tr=replace(RR.Trace() if hand=='right' else LL.LeftTrace(),transition_mode='right' if hand=='right' else 'round');lay=Layout();pts=mod.pts(tr,lay,2);x,y,z=pts[-1];pts[-1]=(x-sg*(lay.pitch+trim),y,z);t=RR.sweep(pts,1.,tr.transition_mode);bx=sg*(lay.shoulder_gap/2+4*lay.pitch)+tr.branch_x;by=2*lay.pitch+lay.pinky_stagger+tr.branch_y;b=cq.Solid.makeCylinder(1.,tr.branch_length,V(bx,by,tr.branch_z),V(0,1,0));u=t._bool_op((t,),(b,),BRepAlgoAPI_Fuse(),parallel=False).clean();assert valid(u);r=[];found=False
 for off in [.05,.1,.15,.2,.25,.3]:
  for rr in [1.0,.85,1.1,1.2,.7]:
   z0=.8;yy=2*lay.pitch+tr.behind+lay.pinky_stagger-off;a=V(bx,yy-rr,z0);e=V(bx-sg*rr,yy,z0);c=V(bx-sg*rr,yy-rr,z0);m=c+V(sg*rr/math.sqrt(2),rr/math.sqrt(2),0);p0=V(bx,yy-rr-1.2,z0);p1=V(bx-sg*(rr+2),yy,z0);w=cq.Wire.assembleEdges([cq.Edge.makeLine(p0,a),cq.Edge.makeThreePointArc(a,m,e),cq.Edge.makeLine(e,p1)]);wire=cq.Solid.sweep(cq.Wire.makeCircle(.5,p0,V(0,1,0)),[],w,makeSolid=True,isFrenet=False);assert valid(wire);outside=cut(wire,u).Volume();q=dict(terminal_trim_mm=trim,wire_od_mm=1.,wire_z_mm=z0,row_channel_y_offset_mm=-off,bend_radius_mm=rr,missing_channel_mm3=outside);r.append(q);print(hand,q,flush=True)
   if outside<1e-7:found=True;break
  if found:break
 rows.append(dict(hand=hand,exact_wire_witness_pass=found,branch_join_mm3=common(t,b).Volume(),tests=r))
Path('compact-terminal-wire-optimized.json').write_text(json.dumps(rows,indent=2))
