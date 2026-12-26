"""Two removable native co-print supports for actual long Macro15 battery/nRF roofs.
Separate positive support bodies; never fused to production geometry. Nominal .20
vertical roof gap, printable thick rectangular rails, underside extraction.
"""
from dataclasses import dataclass,asdict
import cadquery as cq
V=cq.Vector
@dataclass(frozen=True)
class Support:
    roof_gap:float=.20
    battery_roof:float=10.
    nrf_roof:float=14.
    rail_width:float=4.8
    battery_span:float=41.
    battery_center_x:float=12.
    battery_y_lo:float=-60.5
    battery_y_hi:float=-46.5
    nrf_span:float=26.
    nrf_center_y:float=-70.5
    nrf_x_lo:float=-43.
    nrf_x_hi:float=-29.
    corner:float=.65
def check(s):
    assert s.isValid()and len(s.Solids())==1
    return s
def rr(w,h,z,r,x,y):
    return cq.Workplane('XY').box(w,h,z).edges('|Z').fillet(r).val().translate((x,y,z/2))
def make(p=Support()):
    assert 0.1<=p.roof_gap<=.4
    W=p.rail_width;R=p.corner
    zb=p.battery_roof-p.roof_gap;zn=p.nrf_roof-p.roof_gap
    b=[rr(p.battery_span,W,zb,R,p.battery_center_x,y) for y in [p.battery_y_lo,p.battery_y_hi]]
    b.append(rr(W,p.battery_y_hi-p.battery_y_lo+W,zb,R,p.battery_center_x,(p.battery_y_lo+p.battery_y_hi)/2))
    n=[rr(W,p.nrf_span,zn,R,x,p.nrf_center_y) for x in [p.nrf_x_lo,p.nrf_x_hi]]
    n.append(rr(p.nrf_x_hi-p.nrf_x_lo+W,W,zn,R,(p.nrf_x_lo+p.nrf_x_hi)/2,p.nrf_center_y))
    return check(b[0].fuse(*b[1:]).clean()),check(n[0].fuse(*n[1:]).clean())

def gap_coupon(g):
    # 28 mm actual open rectangular roof bridge with native 2 mm walls and
    # same 4.8mm support rail. One shelf per gap; base open for extraction.
    # Body and support are separate (not fused) with known .15/.20/.25 Z gaps.
    roof_z=10.;width=32.;depth=15.
    b=cq.Solid.makeBox(width,depth,12,V(-width/2,-depth/2,0))
    slot=cq.Solid.makeBox(28,depth+.2,roof_z+.1,V(-14,-depth/2-.1,-.1))
    b=check(b.cut(slot).clean());s=rr(4.8,depth-2,roof_z-g,.65,0,0)
    return b,s
