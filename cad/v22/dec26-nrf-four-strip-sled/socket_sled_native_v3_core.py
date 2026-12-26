"""Native four-strip detachable controller sled; fixed PCB/USB datum.
Female strips slide into C channels with positive upper/lower lips, then a
rear keeper clamped by the same M4x8 mount pair blocks longitudinal exit.
No tiny individual printed pin holes; actual cheap strip envelopes."""
from dataclasses import dataclass,asdict
from round_header_native_v2 import *
from pathlib import Path
import sys
R=Path(__file__).resolve().parent;S=R.parent
sys.path.insert(0,str(S/'right-controller/positive-holder'));import positive_v4_fit as old
sys.path.insert(0,str(S/'macro15'));from plate_m4_recess import PlateRecess,plate_m4_recess
@dataclass(frozen=True)
class Sled:
 rail_w:float=4.8
 shell_xy_clearance:float=.12
 shell_z_clearance:float=.10
 lip_thickness:float=.60
 lip_slot:float=1.80
 front_stop:float=.40
 rear_gap:float=.15
 arm_w:float=4.8
 arm_z:float=4.4
 mount_bottom:float=1.
 mount_seat:float=5.35
 mount_top:float=7.2
 keeper_top:float=8.
 mount_r:float=5.2
 mount_x_offset:float=11.
 mount_y:float=-48.9
 top_bar_y:float=-87.2
def box(x0,x1,y0,y1,z0,z1):
 assert x0<x1 and y0<y1 and z0<z1
 return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0))
def rr(w,l,r,z0,z1,x,y):
 return cq.Workplane('XY').box(w,l,z1-z0).edges('|Z').fillet(r).val().translate((x,y,(z0+z1)/2))
def link(x,y,X,Y,w,z0,z1):
 d=math.hypot(X-x,Y-y);cx=(x+X)/2;cy=(y+Y)/2
 s=rr(d+w,w,w/2-.05,z0,z1,cx,cy)
 return s.rotate((cx,cy,0),(cx,cy,1),math.degrees(math.atan2(Y-y,X-x)))
def stock_nrf():
 # Actual same editable source outer only, not imported existing shape.
 h=old.Holder()
 q=valid(old.rounded_outer(h).cut(old.wedge(h)).clean(),'source fitting controller outer')
 return old.placed(q).translate((-180,60,0)).rotate((0,0,0),(0,0,1),-90).translate((-36,-91,0))
def core_and_keeper(h=Header(mating_face_gap=.75),p=Sled(),with_mounts=True):
 # These clearances distribute expected .20-ish FDM dimensional variation.
 # Separate physical strip fit test is still required; .75 gap protects male
 # housing from the positive native bottom lip and reduces nominal pin depth.
 lo=h.female_base-p.shell_z_clearance-p.lip_thickness
 hi=h.female_top+p.shell_z_clearance+p.lip_thickness
 assert lo>=h.male_face+.049
 front=h.ys[0]-h.pitch/2-p.shell_xy_clearance-p.front_stop
 end=h.ys[-1]+h.pitch/2+.4
 span=end-front
 rrw=p.rail_w
 rails=[rr(rrw,span,.16,lo,hi,x,(front+end)/2)for x in h.xs]
 # Upper bridge across inner rail wall only, male/female pin axes untouched.
 bar=box(h.xs[0]+rrw/2-.18,h.xs[1]-rrw/2+.18,p.top_bar_y-.7,p.top_bar_y+.7,hi-.65,hi)
 main=valid(rails[0].fuse(rails[1],bar).clean(),'two rails native connected frame')
 if with_mounts:
  stock=stock_nrf()
  ears=[];arms=[]
  for sx,x in zip([-1,1],h.xs):
   mx=h.center_x+sx*p.mount_x_offset
   ear=valid(cq.Solid.makeCylinder(p.mount_r,p.mount_top-p.mount_bottom,V(mx,p.mount_y,p.mount_bottom)).intersect(stock).clean(),'source-clipped native ear')
   ears.append(ear)
   arms.append(link(x,end-.7,mx,p.mount_y,p.arm_w,p.arm_z,p.mount_top))
  main=valid(main.fuse(*ears,*arms).clean(),'native rails + source-mount ears')
  # The coupled female strips can slide from the rear while unmounted.
 pocket=[];slot=[];service=[];px=h.width/2+p.shell_xy_clearance
 for x in h.xs:
  # Longitudinal pocket fully open rearwards; a real front stop remains.
  pocket.append(box(x-px,x+px,front+p.front_stop,max(-39,end+40),h.female_base-p.shell_z_clearance,h.female_top+p.shell_z_clearance))
  slot.append(box(x-p.lip_slot/2,x+p.lip_slot/2,front+p.front_stop,max(-39,end+40),h.male_face+.02,hi+.1))
  service.append(box(x-h.width/2-.2,x+h.width/2+.2,front-.3,end+.1,-.2,h.male_face+.03))
 main=valid(main.cut(*pocket,*slot,*service).clean(),'positive C channel and native lower carrier service clearance')
 # Two rear stop blocks (female housing end) and low crossbar, held captive
 # by M4 mount screw stack above the main ear. Keeper installed after strips.
 stop_y=h.ys[-1]+h.pitch/2+p.rear_gap
 stops=[box(x-rrw/2,x+rrw/2,stop_y,stop_y+.8,h.female_base-.1,p.keeper_top)for x in h.xs]
 bridge=box(h.xs[0]-rrw/2,h.xs[1]+rrw/2,stop_y+.55,stop_y+1.35,p.mount_top,p.keeper_top)
 keeper=valid(stops[0].fuse(stops[1],bridge).clean(),'native rear keeper stop bar')
 if with_mounts:
  caps=[];arms=[]
  for sx,x in zip([-1,1],h.xs):
   mx=h.center_x+sx*p.mount_x_offset
   caps.append(valid(cq.Solid.makeCylinder(p.mount_r,p.keeper_top-p.mount_top,V(mx,p.mount_y,p.mount_top)).intersect(stock).clean(),'source-clipped keeper mounting cap'))
   arms.append(link(x,stop_y+.95,mx,p.mount_y,p.arm_w,p.mount_top,p.keeper_top))
  keeper=valid(keeper.fuse(*caps,*arms).clean(),'keeper same common M4 pair clamp')
  tools=[plate_m4_recess(PlateRecess(p.mount_bottom,p.mount_seat,p.mount_top),(h.center_x+sx*p.mount_x_offset,p.mount_y))for sx in [-1,1]]
  main=valid(main.cut(*tools).clean(),'common native M4 recessed head/shaft')
  holes=[cq.Solid.makeCylinder(2.25,p.keeper_top-p.mount_top+.2,V(h.center_x+sx*p.mount_x_offset,p.mount_y,p.mount_top-.1))for sx in [-1,1]]
  keeper=valid(keeper.cut(*holes).clean(),'same M4 shaft keeper clearance')
 # Keeper rear stop must not intersect the main frame; deliberate .12mm
 # clearance at every overlapping face created by exact native Boolean
 # of the main envelope (no geometry copying). This is a proposed fitted
 # separate part and must remain connected after subtraction.
 # Direct positive overlapping in arm regions separated by Z plane, except
 # narrow rear rail. Cut only actual overlap; then check zero.
 keeper=valid(keeper.intersect(box(h.center_x-20,h.center_x+20,stop_y-.02,p.mount_y+10,lo-2,hi+2)).clean(),'rear-only stop keeper clear of all connector bodies')
 keeper=valid(keeper.cut(main).clean(),'positive separate rear keeper')
 return main,keeper,dict(rail_bottom=lo,rail_top=hi,rail_span=span,core_width=h.row_spacing+rrw,front=front,end=end,stop_y=stop_y,mounts=with_mounts)
