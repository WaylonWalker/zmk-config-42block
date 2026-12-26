"""Rear underside shallow direct M4 scarf with local floating registration.
Actual source-native stock/V9a tool path and complete regular row source guards.
New seam patch returns to original source slit at station limits; local only.
"""
from rear_underside_exact import tear40,tunnel_cut
from direct_scarf import *
from seam_native import tool as seam_tool,Seam
from screen_direct import seam_point,trans
from layout_exact import build as keys
from bridge_seam import overlaps,box
from registered_scarf_v2 import rib,Register
import sys,math
sys.path.insert(0,str(Path('../../porta-geometry/wiring-native').resolve()))
from row_route_native import row_tools
@dataclass(frozen=True)
class RearPatch:
    y:float=72.5
    z:float=16
    alpha:float=25
    yaw:float=0
    loc_depth:float=1.4
    loc_y:float=0
    rib_half:float=2.3
    rib_land:float=.85
    loc_clear:float=.25
    loc_float:float=.8
    @property
    def slope(self):return math.tan(math.radians(self.alpha))
    @property
    def cross_x(self):return seam_point(self.y)[0]
def dbase(z,r):
    s=r.slope
    return 0 if z<=8 else -s*(z-8) if z<12 else s*(z-16) if z<=20 else 4*s*(22.3-z)/2.3 if z<=22.3 else 0
def wt(z):return 0 if z<=4 or z>=8 else (z-4)/2 if z<6 else (8-z)/2
def wy(v):return max(0,min(1,(v+5.5)/1.3,(4.5-v)/.3))
def baseline(v,r):
    # Exact source seam curve evaluated at analytic profile breakpoints;
    # within active screw band originally constant X; near lower transition source arc.
    return seam_point(r.y+v)[0]-r.cross_x
def profile(z,female,r):
    reg=Register(key_depth=r.loc_depth,key_base_half=r.rib_half,key_land_half=r.rib_land)
    ex=r.loc_clear+r.loc_float if female else 0
    vs=sorted(set([-5.5,-4.2,-3.87809173,-2.3-ex,-.85-ex,.85+ex,2.3+ex,4.2,4.5,5.5]))
    # Source rear line extends beyond wall; y above 77 in crop is outside stock.
    xs=[]
    gap=.4/math.cos(math.radians(r.alpha))
    for v in vs:
        w=wy(v);d=rib(v,r.loc_y,ex,reg);zW=wt(z)
        base=baseline(v,r)+w*dbase(z,r)
        g=.1+w*(gap-.1)
        dx=(g/2 if female else -g/2)*(1-zW*d/r.loc_depth)
        xs.append(base+zW*d+dx)
    fx=58
    if female:ps=[V(fx,vs[0],z),V(fx,vs[-1],z)]+[V(x,v,z) for x,v in reversed(list(zip(xs,vs)))]
    else:ps=[V(-fx,vs[-1],z),V(-fx,vs[0],z)]+[V(x,v,z) for x,v in zip(xs,vs)]
    return cq.Wire.makePolygon(ps,close=True)
def mask(female,r):return cq.Solid.makeLoft([profile(z,female,r) for z in [0,4,6,8,12,20,22.3,23]],ruled=True).clean()
def slot_tear40(p,a,l,r,e):
    th=math.asin(math.sin(math.atan(.84))/p.up.z);q=r*math.cos(th);v=r*math.sin(th);k=math.tan(th)
    pt=lambda y,z:a+V(0,y,0)+p.up*z
    A,RB,LB,B,C=pt(e+q,v),pt(e,-r),pt(-e,-r),pt(-e-q,v),pt(0,v+(e+q)/k)
    mr=pt(e+r*math.cos((th-math.pi/2)/2),r*math.sin((th-math.pi/2)/2))
    ml=pt(-e+r*math.cos((-math.pi/2+(-math.pi-th))/2),r*math.sin((-math.pi/2+(-math.pi-th))/2))
    w=cq.Wire.assembleEdges([cq.Edge.makeThreePointArc(A,mr,RB),cq.Edge.makeLine(RB,LB),cq.Edge.makeThreePointArc(LB,ml,B),cq.Edge.makeLine(B,C),cq.Edge.makeLine(C,A)])
    return cq.Solid.extrudeLinear(w,[],p.n*l)
def local_cutters(p,slot=False):
    h,sh,pi=tunnel_cut(p)
    if slot:
        # Keep long driver tunnel same (preserve rear wall), widen only seated head chamber
        # and through-shaft parallel to Y, to allow the complementary floating locator.
        nearhead=slot_tear40(p,p.seat-p.n*4.1,4.1,3.75,.5)
        h=h.fuse(nearhead).clean()
        sh=slot_tear40(p,p.seat-.05*p.n,p.grip+.15,p.shaft_r,.4)
    return h,sh,pi
def main():
    r=RearPatch()
    p=Joint(slope=r.slope,z_cross=r.z,body_z=23,shaft_r=2.5,access_r=4.05,pilot_length=5.7)
    stock=cq.importers.importStep('../../porta-geometry/deliver/native-outer-stock.step').val()
    neg=cq.importers.importStep('../../negative-refinement/v9-final-checkpoint/negative-0.05.step').val()
    kt=[(i+1,neg.rotate((0,0,0),(0,0,1),k['rotation']).translate((k['x'],k['y'],0))) for i,k in enumerate(keys())]
    routes=[];wg=[]
    for row in [2,1,0]:
        t,b=row_tools(row);g,gb=row_tools(row,radius=1.8)
        routes.append(t);routes.extend(s for _,_,s in b);wg.append((row,'trunk',g));wg.extend((row,i,s) for i,_,s in gb)
    x=r.cross_x;y=r.y;ang=r.yaw
    h,sh,pi=[trans(q,x,y,ang) for q in local_cutters(p,slot=True)]
    g=trans(cyl(p,p.insert_face,p.insert_od/2+p.wall,p.insert_len),x,y,ang)
    bg=trans(cyl(p,p.seat,p.head_r+.6,.8),x,y,ang)
    t=h.fuse(sh,pi).clean().intersect(box(-200,200,-110,85,0,30))
    hits=[(i,v) for i,k in kt if (v:=overlaps(t,k))>1e-5];wh=[(i,j,v) for i,j,s in wg if (v:=overlaps(t,s))>1e-5]
    guard_key=[(i,v) for i,k in kt if (v:=overlaps(g,k)+overlaps(bg,k))>1e-5]
    guard_wire=[(i,j,v) for i,j,s in wg if (v:=overlaps(g,s)+overlaps(bg,s))>1e-5]
    outmissing=t.cut(stock).Volume();gm=g.cut(stock).Volume()+bg.cut(stock).Volume()
    rr=dict(station=[x,y,r.z],angle=r.alpha,roof_angle=math.degrees(math.atan(.84)),slot_secondary=True,cut_key=hits,cut_wire=wh,guard_key=guard_key,guard_wire=guard_wire,cut_stock_outside=outmissing,guard_stock_outside=gm)
    print('GUARD SCREEN',json.dumps(rr),flush=True)
    if hits or wh or guard_key or guard_wire or max(outmissing,gm)>1e-5:return
    roi=trans(box(-16,58,-5.5,5.5,-.1,23.1),x,y,ang);local=stock.intersect(roi).clean()
    for _,k in kt:
        if overlaps(local,k)>1e-5:local=local.cut(k).clean()
    for k in routes:
        if overlaps(local,k)>1e-5:local=local.cut(k).clean()
    # Local crop may include disconnected slender wire slot offcuts; retain/report all,
    # no arbitrary removal.
    valid(local,'source-equivalent local stock')
    a=local.intersect(trans(mask(False,r),x,y,ang)).clean();b=local.intersect(trans(mask(True,r),x,y,ang)).clean()
    valid(a,'center with rear scarf');valid(b,'side with rear scarf')
    rr.update(insert_material_guard_missing=g.cut(a).Volume(),bearing_material_guard_missing=bg.cut(b).Volume())
    print('PART GUARDS',json.dumps(rr),flush=True)
    if max(rr['insert_material_guard_missing'],rr['bearing_material_guard_missing'])>1e-5:return
    a=a.cut(pi).clean();b=b.cut(h,sh).clean();valid(a,'center cut');valid(b,'side cut')
    screw=trans(cyl(p,p.head_face,p.head_r,p.head_h).fuse(cyl(p,p.seat,p.shank_r,p.screw_length)),x,y,ang)
    L=(p.seat.z+5)/p.n.z
    driver=trans(cyl(p,p.head_face-p.n*L,1.5,L),x,y,ang)
    heater=trans(cyl(p,p.insert_face-p.n*15,p.insert_od/2,15),x,y,ang)
    rr.update(screw=[overlaps(screw,s) for s in (a,b)],driver=[overlaps(driver,s) for s in (a,b)],heater=overlaps(heater,a),mating=overlaps(a,b),head_zmin=screw.BoundingBox().zmin)
    print('ASSEMBLY',json.dumps(rr),flush=True)
    if max(rr['screw']+rr['driver']+[rr['heater'],rr['mating']])>1e-5:return
    plate=cq.importers.importStep('../../hidden-plates/out/base-plate-0.step').val()
    plate2=cq.importers.importStep('../../hidden-plates/out/base-plate-1.step').val()
    # project mouth just below z=0 for actual plate coverage, both plates union.
    mouth=h.intersect(box(-200,200,-110,85,-.05,0));mv=mouth.Volume()
    cover=mouth.intersect(plate).Volume()+mouth.intersect(plate2).Volume()
    rr.update(plate_coverage_pct=100*cover/mv,plate_screw_overlap=overlaps(screw,plate)+overlaps(screw,plate2))
    print('PLATE',rr['plate_coverage_pct'],rr['plate_screw_overlap'],flush=True)
    out=Path('rear-underside-local-proof');out.mkdir(exist_ok=True)
    for name,s in [('center',a),('side',b)]:
        cq.exporters.export(s,str(out/(name+'.step')))
        try:rr[name+'_mesh']=mesh(out/(name+'-review.stl'),s,enforce_support=False)
        except Exception as e:rr[name+'_mesh']={'block':repr(e)}
    rr['status']='local source-native stock + V9a and regular rows, direct hidden underside rear and floating datum; no full case release'
    (out/'proof.json').write_text(json.dumps(rr,indent=2));print('PASS',json.dumps(rr),flush=True)
if __name__=='__main__':main()
