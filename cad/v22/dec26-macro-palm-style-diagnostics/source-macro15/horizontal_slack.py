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
