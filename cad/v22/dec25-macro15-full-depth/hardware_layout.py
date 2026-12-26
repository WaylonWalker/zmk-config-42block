"""Native full MX macro15 hardware layout, source-geometry reuse, no measured device fit."""
import sys,json
from pathlib import Path
from dataclasses import dataclass,asdict,replace
import cadquery as cq
sys.path.insert(0,str(Path(__file__).parent/'hardware'))
from battery import Battery,battery_cutter,cavity
from latch_transverse import build as latch_transverse
from roof_native import cavity_transverse
from battery import rim
from door_m4 import door,new_rear_tool,Hardware
from center_tools import reset_tool
from power_cutter import power
from nrf_holder import build as nrf
from power_holder import holder as positive_power,grip
from macro15 import Pad,rounded,valid,roof_prism,cylinder
from serial_ops import cut,intersect,fuse
V=cq.Vector
@dataclass(frozen=True)
class Layout:
    width:float=134
    front:float=-91
    back:float=50
    stock_height:float=18
    cover_thickness:float=2
    battery_x:float=12
    battery_y:float=-50
    nrf_x:float=-36
    reset_x:float=-5
    reset_y:float=-79
    power_x:float=30
    power_z:float=6
    wire_x:float=10
    wire_y:float=-77
    wire_width:float=16
    wire_depth:float=10
    wire_floor_depth:float=4
    wire_roof_height:float=4.6
    guard_radius:float=4
def place(s,x,y,angle=0,z=0):return s.rotate((0,0,0),(0,0,1),angle).translate((x,y,z))
def bbox(s):
 b=s.BoundingBox();return [b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]
def overlap(a,b):
 aa=a.BoundingBox();bb=b.BoundingBox()
 if aa.xmax<bb.xmin or aa.xmin>bb.xmax or aa.ymax<bb.ymin or aa.ymin>bb.ymax or aa.zmax<bb.zmin or aa.zmin>bb.zmax:return 0.
 return intersect(a,b).Volume()
def wire_pocket(p):
 def w(a,b,r,z):return cq.Sketch().rect(a,b).vertices().fillet(r)._faces.Faces()[0].outerWire().translate((p.wire_x,p.wire_y,z))
 a=cq.Solid.extrudeLinear(w(p.wire_width,p.wire_depth,2,-.1),[],V(0,0,p.wire_floor_depth+.1))
 b=cq.Solid.makeLoft([w(p.wire_width,p.wire_depth,2,p.wire_floor_depth),w(p.wire_width-2*p.wire_roof_height,p.wire_depth-2*p.wire_roof_height,.25,p.wire_floor_depth+p.wire_roof_height)],ruled=True)
 return valid(fuse(a,b).clean(),'new wire pocket')
def build_tools(p):
 # Source exact cavity and door. Rotated transverse roof version preferred;
 # actual positive door with M4 pilot native from established version.
 bp=Battery();hw=Hardware()
 b0=valid(cavity_transverse(bp).fuse(rim(bp),latch_transverse(width=bp.width-2,length=bp.length)).clean(),'native battery and latch')
 b=place(b0,p.battery_x,p.battery_y,-90,0)
 bt=place(new_rear_tool(bp,hw),p.battery_x,p.battery_y,-90,0)
 d=place(door(bp,hw),p.battery_x,p.battery_y,-90,0)
 ps,pr=power();ns,nr=nrf()
 # native nRF side axis +X faces out; -90° rotates outward to front -Y.
 tools={
 'battery':b,'battery_M4':bt,
 'nRF':place(ns,p.nrf_x,p.front,-90),
 'power':place(ps,p.power_x,p.front,0,p.power_z),
 'reset':place(reset_tool(positioned=False),p.reset_x,p.reset_y,90),
 'wire_service':wire_pocket(p)}
 return tools,d,pr,nr
def check(p=Layout(),out=Path('hardware-layout')):
 out.mkdir(exist_ok=True,parents=True)
 tools,doorpart,pr,nr=build_tools(p)
 report={'layout':asdict(p),'status':'NATIVE HOLDER LAYOUT GEOMETRIC CANDIDATE; ONLY source-compatible hardware envelopes, not purchased part fit','tool_bounds_mm':{k:bbox(v) for k,v in tools.items()},'tool_volume_mm3':{k:v.Volume() for k,v in tools.items()},'pair_overlap_mm3':{}}
 keys=list(tools)
 for i,k in enumerate(keys):
   for l in keys[i+1:]:
    report['pair_overlap_mm3'][k+' / '+l]=overlap(tools[k],tools[l])
 print(json.dumps(report,indent=2),flush=True)
 (out/'layout.json').write_text(json.dumps(report,indent=2))
 for k,v in tools.items():cq.exporters.export(v,str(out/(k+'.step')))
 cq.exporters.export(doorpart,str(out/'battery-door.step'))
if __name__=='__main__':check()
