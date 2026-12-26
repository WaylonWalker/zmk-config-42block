"""Direct integral vertical M4×8 stepped lap after broad front groove recovery.
Generic native geometry; bottom-up print direction. 45° side-root rails and
upper return preserve flat original exterior. Bounded transverse bridge between
rails is deliberate (no separate connector). Physical bridge/fit proof pending.
"""
from dataclasses import dataclass,asdict
import math,json,cadquery as cq
from pathlib import Path
from direct_scarf import extrude_xz,valid,mesh
from bridge_seam import box,overlaps
V=cq.Vector
@dataclass(frozen=True)
class Lap:
    x:float=-5.0
    seat:float=5.5
    grip:float=4.0
    insert_od:float=6.3
    insert_len:float=4.0
    wall:float=1.0
    side_reach:float=9.2
    body_height:float=23.0
    center_gap:float=.4
    inner_rail:float=4.35
    outer_rail:float=6.4
    clearance:float=.25
    stock_half_x:float=15.0
    stock_half_y:float=10.0
    head_r:float=3.5
    head_h:float=4.0
    shaft_r:float=2.5
    pilot_r:float=2.8
    @property
    def interface(self):return self.seat+self.grip
    @property
    def upper(self):return self.interface+self.insert_len

def lap_mask(p,clear=False):
    c=p.clearance if clear else 0.;reach=p.side_reach+c;lo=p.center_gap/2-c;z0=p.interface-c;zt=p.upper+c;yi=p.inner_rail-c;yo=p.outer_rail+c
    # The side main body extends throughout original X-positive side.
    q=box(lo,p.stock_half_x+.2,-p.stock_half_y-.2,p.stock_half_y+.2,-.2,p.body_height+.2)
    # The two integral rail supports rise inward at <=45° from vertical.
    # Central shelf opening between them is a single deliberately bounded Y bridge.
    railpts=[(lo,-.2),(lo,zt),(-reach,zt),(-reach,z0),(lo,0)]
    for ya,yb in [(-yo,-yi),(yi,yo)]:q=q.fuse(extrude_xz(railpts,ya,yb))
    q=q.fuse(box(-reach,lo+.1,-yo,yo,z0,zt))
    # Upper return preserves original top seam; complementary center underside
    # is a 45° slope rather than a long horizontal roof.
    q=q.fuse(extrude_xz([(-reach,zt),(lo+.1,zt),(lo+.1,p.body_height+.2),(lo,p.body_height+.2)],-yo,yo)).clean()
    valid(q,'side/lap mask');return q

def c(p,z0,z1,r):return cq.Solid.makeCylinder(r,z1-z0,V(p.x,0,z0))
def hardware(p):
    h=c(p,-.2,p.seat,3.75)
    h=h.fuse(cq.Solid.makeCone(4.15,3.75,.4,V(p.x,0,0))).clean()
    shaft=c(p,p.seat-.05,p.interface+.05,p.shaft_r)
    pilot=c(p,p.interface-.05,p.interface+4.4,p.pilot_r).fuse(cq.Solid.makeCone(p.pilot_r,.05,2.75,V(p.x,0,p.interface+4.4))).clean()
    g=c(p,p.interface,p.interface+p.insert_len,p.insert_od/2+p.wall);bg=c(p,p.seat,p.seat+.8,p.head_r+.6)
    screw=c(p,p.seat-p.head_h,p.seat,p.head_r).fuse(c(p,p.seat,p.seat+8,2)).clean();driver=c(p,-2,p.seat-p.head_h+.1,1.5);heater=c(p,p.interface-10,p.interface,p.insert_od/2)
    return h,shaft,pilot,g,bg,screw,driver,heater

def build(p=Lap()):
    stock=box(-p.stock_half_x,p.stock_half_x,-p.stock_half_y,p.stock_half_y,0,p.body_height)
    side=stock.intersect(lap_mask(p)).clean();center=stock.cut(lap_mask(p,True)).clean()
    # Two small positive Z datum seats on center lower face; lateral rails locate.
    # M4 clamps against these deliberately coincident flat surfaces, not the shaft.
    for ya,yb in [(-3.8,-2.75),(2.75,3.8)]:
        pad=box(p.x-2.5,p.x+1.8,ya,yb,p.interface-p.clearance-.08,p.interface)
        center=center.fuse(pad).clean()
    valid(center,'center stock');valid(side,'side stock')
    h,sha,pi,g,bg,scr,drv,heater=hardware(p)
    gm=g.cut(side).Volume();bm=bg.cut(center).Volume();assert max(gm,bm)<1e-5,(gm,bm)
    center=center.cut(h,sha).clean();side=side.cut(pi).clean();valid(center,'center drilled');valid(side,'side drilled')
    fit=dict(screw=[overlaps(scr,q) for q in [center,side]],driver=overlaps(drv,center),heater=overlaps(heater,side),mating=overlaps(center,side));assert max(fit['screw']+[fit['driver'],fit['heater'],fit['mating']])<1e-5,fit
    # Assembly side slides outward/inward along X; no trapping or dovetail insertion.
    separation=[(dx,overlaps(center,side.translate((dx,0,0)))) for dx in [.1,.5,2,5,10,20]]
    plate=box(-p.stock_half_x,p.stock_half_x,-p.stock_half_y,p.stock_half_y,-3,0);mouth=h.intersect(box(-30,30,-30,30,-.05,0));cover=100*overlaps(mouth,plate)/mouth.Volume()
    report=dict(params=asdict(p),interface=p.interface,upper_return_start=p.upper,rail_slope_deg=math.degrees(math.atan((p.side_reach+p.center_gap/2)/p.interface)),upper_return_deg=math.degrees(math.atan((p.side_reach+p.center_gap/2)/(p.body_height-p.upper))),designed_central_bridge_span_mm=2*p.inner_rail,bearing_radial_bridge_mm=3.75-p.shaft_r,engagement_mm=min(8-p.grip,p.insert_len),guard_missing=[gm,bm],fit=fit,separation=separation,cover_pct=cover)
    return center,side,plate,report
if __name__=='__main__':
    p=Lap();out=Path('front-vertical-lap-coupon');out.mkdir(exist_ok=True);a,b,plate,report=build(p)
    for name,q in [('center',a),('side',b),('sample-cover',plate)]:
        cq.exporters.export(q,str(out/(name+'.step')));s=q.translate((0,0,3)) if name=='sample-cover' else q
        report[name+'_mesh']=mesh(out/(name+'-print.stl'),s,enforce_support=False)
    report['status']='Generic CAD hardware/assembly/mesh proof; purposeful 8.7mm transverse bridge needs slicing/physical print, actual source station/stock not certified.'
    (out/'report.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
