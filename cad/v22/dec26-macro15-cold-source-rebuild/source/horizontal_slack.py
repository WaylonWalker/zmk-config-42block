"""Corrected user-requested broad横 horizontal slack channel just palm-side of keys.
Actual local V9a rail/marker geometry is kept unchanged. All original dimensions
remain source native; no imported reference. Native checkpoint geometry is used
only for this preflight audit of collisions/placement.
"""
from hardware_layout import *
import math
@dataclass(frozen=True)
class Slack:
    x0:float=-52
    x1:float=52
    y:float=-30.4
    width:float=8
    roof_height:float=4
    bend_end_radius:float=5
    battery_shift_y:float=-3.5
    reset_shift_y:float=-1.5
def build(p=Slack()):
    # Straight true native 45° peaked roof (closed top), vertical ends. Two
    # native widened rounded end bulbs, cone roof, centered in channel.
    s=roof_prism(p.x0,p.x1,p.y,0,p.width,p.roof_height)
    for x in (p.x0,p.x1):
     # 5mm radius turned wire slack end; cone axis closure and flat
     # floor at underside. 45° roof makes no unsupported broad flat roof.
     # Bulbs extend y only at lateral ends outside key rail array.
     b=cq.Solid.makeCylinder(p.bend_end_radius,.15,V(x,p.y,-.1))
     t=cq.Solid.makeCone(p.bend_end_radius,.05,p.bend_end_radius-.05,V(x,p.y,.05))
     q=valid(fuse(b,t),'bend bulb')
     s=valid(fuse(s,q).clean(),'native channel with widened end')
    return s
def preflight(p=Slack(),out=Path('horizontal-slack')):
 out.mkdir(exist_ok=True)
 # Native source-generated checkpoint, not a reference import.
 d=Path('hardware-layout');L=Layout()
 tools={k:cq.importers.importStep(str(d/(k+'.step'))).val() for k in ['battery','battery_M4','nRF','power','reset']}
 for k in ['battery','battery_M4']:tools[k]=tools[k].translate((0,p.battery_shift_y,-1))
 tools['nRF']=tools['nRF'].translate((L.nrf_x+40,0,0))
 tools['reset']=tools['reset'].translate((0,p.reset_shift_y,0))
 tools['battery_latch']=place(cq.importers.importStep('../center-roof-orientation/transverse-latch.step').val(),L.battery_x,L.battery_y+p.battery_shift_y,-90,0)
 s=build(p)
 # Entire 5x3 native V9a tool instances at real 19mm ortholinear pose.
 n=cq.importers.importStep('../negative-refinement/v9-final-checkpoint/negative-0.05.step').val()
 keys=[(x,y) for y in [-8,11,30] for x in [-38,-19,0,19,38]]
 cuts=[n.translate((x,y,0)) for x,y in keys]
 k=[overlap(s,t) for t in cuts]
 # Marker cylinders are separately audited as explicit protected volume.
 markers=[cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,2.2)) for x,y in keys]
 mo=[overlap(s,m) for m in markers]
 th={n:overlap(s,t) for n,t in tools.items()}
 hw={a+'/'+b:overlap(tools[a],tools[b]) for i,a in enumerate(tools) for b in list(tools)[i+1:]}
 g=[cylinder(6,12,x,y,0) for x in (-60,60) for y in (-83,43)]
 guards=[overlap(s,t) for t in g]
 # Optional deliberate link from horizontal channel to nRF main lower cavity
 # at left; route should remain outside battery door space.
 link=roof_prism(-69,p.y,49,0,4,2.4).rotate((0,0,0),(0,0,1),90)
 links={n:overlap(link,t) for n,t in tools.items()}
 r={'status':'source generated native geometric candidate; proof not full case integration or physical fit','params':asdict(p),'channel_volume_mm3':s.Volume(),'channel_bbox_mm':bbox(s),'key_overlap_mm3':k,'marker_overlap_mm3':mo,'channel_hardware_overlap_mm3':th,'hardware_pair_overlap_mm3':hw,'guard_overlap_mm3':guards,'left_link_overlap_mm3':links,'left_link_channel_overlap_mm3':overlap(link,s),'capacity_assumption':'1mm individual insulated wire, 4mm desired bend radius, two long loose turns ~400mm total individual wire-length; usable capacity depends on retainers and actual cable. End bulges provide 10mm diameter turns; no claim multiwire harness fit.'}
 print(json.dumps(r,indent=2),flush=True)
 (out/'slack-preflight.json').write_text(json.dumps(r,indent=2));cq.exporters.export(s,str(out/'horizontal-slack-native.step'))
 for n,t in tools.items():cq.exporters.export(t,str(out/(n+'.step')))
if __name__=='__main__':preflight()
