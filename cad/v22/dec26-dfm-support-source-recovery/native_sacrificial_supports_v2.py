"""Two accessory blocks, now including exact nRF lower post-wing roofs.
Native lower removable pads tied to nRF main H by low diagonal rails. No
change to production body, source post, MX, or other hardware.
"""
from native_sacrificial_supports import *
import math
@dataclass(frozen=True)
class WingSupport(Support):
    wing_roof:float=8.
    wing_x_lo:float=-47.
    wing_x_hi:float=-25.
    wing_y:float=-49.
    wing_width:float=6.4
    wing_depth:float=7.5
    tie_width:float=3.2
    tie_height:float=2.
def strap(a,b,w,h):
    x,y=a;X,Y=b;mid=((x+X)/2,(y+Y)/2)
    s=rr(math.hypot(X-x,Y-y)+2,w,h,.5,*mid)
    return s.rotate((mid[0],mid[1],0),(mid[0],mid[1],1),math.degrees(math.atan2(Y-y,X-x)))
def make_v2(p=WingSupport()):
    B,N=make(p)
    wings=[rr(p.wing_width,p.wing_depth,p.wing_roof-p.roof_gap,.7,x,p.wing_y)for x in [p.wing_x_lo,p.wing_x_hi]]
    ties=[strap((p.nrf_x_lo,p.nrf_center_y+p.nrf_span/2-1),(p.wing_x_lo,p.wing_y-1.5),p.tie_width,p.tie_height),strap((p.nrf_x_hi,p.nrf_center_y+p.nrf_span/2-1),(p.wing_x_hi,p.wing_y-1.5),p.tie_width,p.tie_height)]
    return B,check(N.fuse(*wings,*ties).clean())
