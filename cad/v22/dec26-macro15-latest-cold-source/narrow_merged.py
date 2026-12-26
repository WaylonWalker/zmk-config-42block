"""User-corrected narrow asymmetric Macro15 body with merged full-depth wire
trunks. Lateral edge stock not oversized for corner hardware: M4 stations
relocated to rear band/front central/right. Actual hardware no donor CAD."""
from merged_trunk_routing import *
from pilot_roof_native import roof_tip_tool as new_rear_tool
@dataclass(frozen=True)
class Narrow(Merged):
    stock_left:float=-59
    stock_right:float=57
    stock_width:float=116
    back_y:float=57
    front_y:float=-91
    x0:float=-51.5
    x1:float=50
    row_side_x:float=-52.75
    rear_screw_y:float=49.5
    front_screw_y:float=-83.5
    rear_screw_x:float=38
    center_screw_x:float=10
    front_right_screw_x:float=49
def mounts(p=Narrow()):
 return [(-p.rear_screw_x,p.rear_screw_y),(p.rear_screw_x,p.rear_screw_y),(p.center_screw_x,p.front_screw_y),(p.front_right_screw_x,p.front_screw_y)]
def narrow_row(y,p=Narrow()):
 q=replace(p,row_y_offset=12.) if y==30 else p
 return row(y,q)
def narrow_branch(x,y,p=Narrow()):
 q=replace(p,row_y_offset=12.) if y==30 else p
 return branch(x,y,q)
def narrow_row_main(p=Narrow()):
 return roof_prism(p.y,42.5,0,0,p.row_side_width,p.row_side_depth).rotate((0,0,0),(0,0,1),90).translate((p.row_side_x,0,0))
def narrow_shared(p=Narrow()):
 a=trunk(p);b=narrow_row_main(p);c=spur(p)
 return valid(fuse(a,b,c).clean(),'narrow native shared cavity'),{'row_column_overlap_mm3':overlap(a,b),'spur_column_overlap_mm3':overlap(a,c)}
def blank(p=Narrow(),height=None,bottom=0,chamfer=True):
 h=p.body if height is None else height
 s=rounded(p.stock_width,p.back_y-p.front_y,6,bottom,h,(p.stock_left+p.stock_right)/2,(p.front_y+p.back_y)/2)
 if chamfer:
  top=bottom+h;es=[e for e in s.Edges() if abs(e.BoundingBox().zmin-top)<1e-7 and abs(e.BoundingBox().zmax-top)<1e-7]
  s=valid(s.chamfer(1.2,None,es),'native narrow outer stock')
 return s
def service(p=Narrow()):
 # New front-center M4 station leaves power/reset jumper just above its guard;
 # actual source route near battery must be tested, not guessed.
 def rt(a,b,width=3.2,depth=2.2):
  x0,y0=a;x1,y1=b;return roof_prism(0,math.hypot(x1-x0,y1-y0),0,0,width,depth).rotate((0,0,0),(0,0,1),math.degrees(math.atan2(y1-y0,x1-x0))).translate((x0,y0,0))
 return [rt((-36,-75.5),(30,-75.5)),rt((30,-75.5),(30,-77),4,4.6)]
def source_hardware(p=Narrow()):
 # Source-only replay of the accepted native checkpoint chronology.
 # Latest native nRF datum is Layout().nrf_x, and reset is shifted once
 # in the accepted actual warm checkpoints. Preserve exactly for parity;
 # a future deliberate reset relocation needs independent fit proof.
 S=Slack();L=Layout(width=p.stock_width,back=p.back_y);bp=Battery()
 from roof_native import cavity_transverse
 from latch_transverse import build as native_latch
 from battery import rim
 from nrf_holder import build as source_nrf
 from power_cutter import power as source_power
 from center_tools import reset_tool
 ns,_=source_nrf();ps,_=source_power()
 by=L.battery_y+S.battery_shift_y
 return {
  'battery_M4':place(new_rear_tool(bp,Hardware()),L.battery_x,by,-90,0),
  'nRF':place(ns,L.nrf_x,L.front,-90,0),
  'power':place(ps,L.power_x,L.front,0,L.power_z),
  'reset':place(reset_tool(positioned=False),L.reset_x,L.reset_y+S.reset_shift_y,90,0),
  'battery_cavity':place(cavity_transverse(bp),L.battery_x,by,-90,0),
  'battery_rim':place(rim(bp),L.battery_x,by,-90,0),
  'battery_latch':place(native_latch(width=bp.width-2,length=bp.length),L.battery_x,by,-90,0)}
def native_hardware(p=Narrow(),use_checkpoint=False):
 if use_checkpoint:raise ValueError('portable cold replay forbids prior generated inputs')
 return source_hardware(p)
