"""Native same-M4×8 controller mounting station and isolated reset options.
Do not overwrite production case or existing components. Original functional
MX, source device pockets, wire routes preserved by exact local guards."""
from pathlib import Path
from dataclasses import dataclass
import sys,math,cadquery as cq
V=cq.Vector;R=Path(__file__).resolve().parent;S=R.parent
sys.path.insert(0,str(S/'right-controller/positive-holder'))
import positive_v4_fit as N
from plate_m4_recess import PlateRecess,plate_m4_recess
sys.path.insert(0,str(S/'reset-hardware'))
import reset_positive as RP
@dataclass(frozen=True)
class InternalM4:
 nrf_seat:float=5.35
 nrf_under:float=1.
 nrf_top:float=8.
 nrf_insert_depth:float=5.
 insert_radius:float=3.15
 insert_length:float=4.
 pilot_radius:float=2.8
 pilot_tip_radius:float=.1
 guard_wall:float=1.
 reset_ear_x:float=-12.2
 reset_ear_y:float=-80.5
 reset_ear_r:float=5.
 reset_ear_h:float=5.6
 reset_ear_clearance:float=.2
 reset_ear_roof:float=5.8
 reset_seat:float=4.45
 reset_pilot_depth:float=4.5
 reset_cover_button_r:float=2.5
 reset_cover_entry_chamfer:float=.4
def valid(s,why):
 assert s.isValid() and len(s.Solids())==1,why
 return s
def native_controller_mount_positive(p=InternalM4()):
 # Exact source V4 outer, pocket, rails and USB/relief stages; only source
 # original mounting through holes and recessed counter pair are replaced.
 h=N.Holder();s=valid(N.rounded_outer(h).cut(N.wedge(h)).clean(),'source outer/wedge')
 def cut(*t):
  nonlocal s;s=valid(s.cut(*t).clean(),'source unmodified positive feature')
 cut(N.box(h.board_cut_w,h.board_cut_length,h.depth+.1-h.board_cut_z,0,0,h.board_cut_z))
 cut(*[N.box(h.rail_slot_w,h.rail_slot_y,3,sg*h.rail_centers,0,0)for sg in [-1,1]])
 cut(N.usb(h))
 cut(*[cq.Solid.makeCylinder(.2,3,V(x,y,0))for x in [-8.8,-6.2,6.2,8.8]for y in [-17.5,17.5]])
 cut(*[cq.Solid.makeCylinder(.3,h.depth-3+.1,V(x,y,3))for x in [-9,9]for y in [-17,17]])
 tt=[]
 for x in [-h.rail_centers,h.rail_centers]:
  for sg in [-1,1]:
   pts=[V(x-h.rail_slot_w/2,sg*17.5,2.8),V(x-h.rail_slot_w/2,sg*17.7,3),V(x-h.rail_slot_w/2,sg*17.5,3)]
   tt.append(cq.Solid.extrudeLinear(cq.Wire.makePolygon(pts,close=True),[],V(h.rail_slot_w,0,0)))
 cut(*tt)
 # Actual source placement, then actual Macro15 relative datum transform.
 s=N.placed(s).translate((-180,60,0)).rotate((0,0,0),(0,0,1),-90).translate((-36,-91,0))
 tools=[plate_m4_recess(PlateRecess(p.nrf_under,p.nrf_seat,p.nrf_top),(x,-48.9))for x in [-47,-25]]
 return valid(s.cut(*tools).clean(),'same M4 stepped counterbore controller positive'),tools
def pilot(p,x,y,z,depth):
 r=p.pilot_radius;t=p.pilot_tip_radius
 a=cq.Solid.makeCylinder(r,depth,V(x,y,z))
 b=cq.Solid.makeCone(r,t,r-t,V(x,y,z+depth))
 return valid(a.fuse(b).clean(),'native short-insert pilot with support-aware truncated tip')
def reset_world(q):return q.rotate((0,0,0),(0,0,1),270).translate((-5,-80.5,0))
def reset_original_screwless_locator():
 # Original positive source ear exterior exactly unchanged; fill only source
 # ear screw bore. Main source switch pocket, access and retention preserved.
 r=RP.ResetPositive();h=RP.holder(r)
 ear=RP.rev([(0,0),(r.aux_r,0),(r.aux_r,r.aux_top-r.aux_bevel),(r.aux_r-r.aux_bevel,r.aux_top),(0,r.aux_top)]).translate((0,-r.aux_offset,0))
 return reset_world(valid(h.fuse(ear).clean(),'same exact source reset indexing ear, no separate screw'))
def reset_capture_cover(cover,p=InternalM4()):
 # Original cover source opening radius6.4; add only in that hole with .1
 # native overlap into surrounding source cover. Button/tool opening R2.5,
 # .4 mm entry chamfer at exterior. Main flange rests on flat upper face Z0.
 c=V(-5,-80.5,-2)
 disk=cq.Solid.makeCylinder(6.5,2,c)
 b=cq.Solid.makeCylinder(p.reset_cover_button_r,2.2,V(-5,-80.5,-2.1))
 a=cq.Solid.makeCone(p.reset_cover_button_r+p.reset_cover_entry_chamfer,p.reset_cover_button_r,p.reset_cover_entry_chamfer,V(-5,-80.5,-2))
 return valid(cover.fuse(disk.cut(a,b)).clean(),'source cover screwless positive capture lip')
def reset_m4_holder(p=InternalM4()):
 # Isolated M4 alternative: enlarge only source index ear and preserve
 # original main pocket/catches exactly (new ear never fills original pocket).
 r=RP.ResetPositive();s=RP.holder(r);local_y=-(p.reset_ear_x+5)*-1 # actual world x = local y -5 for 270deg
 local_y=p.reset_ear_x+5
 a=RP.rev([(0,0),(p.reset_ear_r,0),(p.reset_ear_r,p.reset_ear_h-.3),(p.reset_ear_r-.3,p.reset_ear_h),(0,p.reset_ear_h)]).translate((0,local_y,0))
 pocket=cq.Workplane('XY').box(r.pocket,r.pocket,r.collar_top+1-r.pocket_floor,centered=(True,True,False)).edges('|Z').fillet(r.pocket_corner).val().translate((0,0,r.pocket_floor))
 a=a.cut(pocket)
 s=reset_world(valid(s.fuse(a).clean(),'native enlarged reset ear'))
 t=plate_m4_recess(PlateRecess(0,p.reset_seat,p.reset_ear_h),(p.reset_ear_x,p.reset_ear_y))
 return valid(s.cut(t).clean(),'native reset M4 head seat'),t
def reset_m4_case_tool(p=InternalM4()):
 r=p.reset_ear_r+p.reset_ear_clearance;z=p.reset_ear_roof;plane=z+r-p.pilot_radius
 pts=[(0,-.2),(r,-.2),(r,z),(p.pilot_radius,plane),(p.pilot_radius,plane+p.reset_pilot_depth),(p.pilot_tip_radius,plane+p.reset_pilot_depth+p.pilot_radius-p.pilot_tip_radius),(0,plane+p.reset_pilot_depth+p.pilot_radius-p.pilot_tip_radius)]
 q=cq.Workplane('XZ').polyline(pts).close().revolve(360,(0,0),(0,1)).val().translate((p.reset_ear_x,p.reset_ear_y,0))
 return valid(q,'native reset enlarged ear cavity/short-insert pilot'),plane
