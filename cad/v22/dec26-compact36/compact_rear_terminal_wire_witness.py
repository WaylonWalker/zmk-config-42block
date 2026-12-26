"""Actual native compact source row2 terminal trim preserves last branch OD1
wire passage; precise local source geometry, no guessed mesh fit.
"""
from family import *
from family_proof import cut,common,valid
from pathlib import Path
import sys,json,math
sys.path.insert(0,str(Path('../porta-geometry/wiring-native').resolve()));import row_route_native as RR,left_row_route_native as LL
from dataclasses import replace
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse
V=cq.Vector
rows=[]
for hand in ['right','left']:
 sg=1 if hand=='right' else -1;mod=RR if hand=='right' else LL;tr=replace(RR.Trace() if hand=='right' else LL.LeftTrace(),transition_mode='right' if hand=='right' else 'round');lay=Layout();pts=mod.pts(tr,lay,2);x,y,z=pts[-1];pts[-1]=(x-sg*(lay.pitch+1.),y,z);t=RR.sweep(pts,1.,tr.transition_mode)
 # Last column4 branch local x from exact source 19mm column datum and source branch offsets.
 bx=sg*(lay.shoulder_gap/2+4*lay.pitch)+tr.branch_x;by=2*lay.pitch+lay.pinky_stagger+tr.branch_y
 b=cq.Solid.makeCylinder(1.,tr.branch_length,V(bx,by,tr.branch_z),V(0,1,0));u=t._bool_op((t,),(b,),BRepAlgoAPI_Fuse(),parallel=False).clean();assert valid(u);join=common(t,b).Volume();r=[]
 # Turn into inward-running trunk using true local arc at source centerline.
 # Wire center z=.65 source physical guard convention; no mesh repair.
 yy=2*lay.pitch+tr.behind+lay.pinky_stagger
 for z0 in [.65,.8,.9]:
  for rr in [.55,.7,1.0]:
   a=V(bx,yy-rr,z0);e=V(bx-sg*rr,yy,z0);c=V(bx-sg*rr,yy-rr,z0);m=c+V(sg*rr/math.sqrt(2),rr/math.sqrt(2),0);p0=V(bx,yy-rr-1.5,z0);p1=V(bx-sg*(rr+2),yy,z0)
   w=cq.Wire.assembleEdges([cq.Edge.makeLine(p0,a),cq.Edge.makeThreePointArc(a,m,e),cq.Edge.makeLine(e,p1)]);wire=cq.Solid.sweep(cq.Wire.makeCircle(.5,p0,V(0,1,0)),[],w,makeSolid=True,isFrenet=False);assert valid(wire);outside=cut(wire,u).Volume();r.append(dict(wire_od_mm=1.,wire_center_z_mm=z0,bend_radius_mm=rr,missing_channel_volume_mm3=outside));print(hand,z0,rr,outside,flush=True)
 rows.append(dict(hand=hand,trim_mm=1.,last_branch_join_mm3=join,witnesses=r))
Path('compact-rear-terminal-wire-witness.json').write_text(json.dumps(rows,indent=2))
