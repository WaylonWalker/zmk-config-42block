"""Two-station tolerance-proof direct scarf, positive registration keys.
Original Z-up support-friendly slopes, no loose bridge part. Two M4×8.
Primary narrow locator fixes Y, secondary elongated locator floats in Y.
XZ opposed 40° faces register Z; relieved non-datum seam and elephant-foot trim.
"""
from direct_scarf import *
from dataclasses import dataclass,asdict,replace
import numpy as np
@dataclass(frozen=True)
class Register:
    key_depth:float=1.8
    key_base_half:float=3.7
    key_land_half:float=1.2
    shaft_float:float=.4
    head_float:float=.5
    key_clear:float=.25 # per side in Y, test .15/.25/.35
    float_extra:float=.8 # additional ±Y at rear receiver, not Z
    broad_relief:float=.4 # horizontal X relief off locator faces
    elephant_relief:float=.30 # both parts at first layer
    elephant_height:float=.8
    primary_loc_y:float=-19.5
    float_loc_y:float=19.5
    screw_y:tuple=(-10,10)
    body_w:float=26
    material_z:float=21
    xhalf:float=19
    slope:float=.84
    z_cross:float=9
def base_x(z,r):
    # z=0,1 original straight base, lower shoulder reverses slope to z5.
    # primary scarf through z9; upper reverse shoulder returns to x0 at z21.
    return 0 if z<=1 else -(z-1)*r.slope if z<5 else (z-r.z_cross)*r.slope if z<=15 else (21-z)*r.slope
def rib(y,center,extension,r):
    h=r.key_base_half+extension;l=r.key_land_half+extension
    return r.key_depth*max(0,min(1,(h-abs(y-center))/(h-l)))
def offsets(y,r,female=False):
    ext1=r.key_clear if female else 0;ext2=r.key_clear+r.float_extra if female else 0
    d=max(rib(y,r.primary_loc_y,ext1,r),rib(y,r.float_loc_y,ext2,r))
    if female:return d+r.broad_relief*(1-d/r.key_depth)
    return d
def ys(r,female=False):
    points={-r.body_w,r.body_w}
    for y,extra in [(r.primary_loc_y,r.key_clear if female else 0),(r.float_loc_y,r.key_clear+r.float_extra if female else 0)]:
        for d in (-r.key_base_half-extra,-r.key_land_half-extra,r.key_land_half+extra,r.key_base_half+extra):points.add(y+d)
    return sorted(points)
def profile(z,r,female):
    yseq=ys(r,female)
    ef=r.elephant_relief*max(0,1-z/r.elephant_height)
    xseq=[base_x(z,r)+offsets(y,r,female)+(ef if female else -ef) for y in yseq]
    if female:pp=[V(r.xhalf,yseq[0],z),V(r.xhalf,yseq[-1],z)]+[V(x,y,z) for x,y in reversed(list(zip(xseq,yseq)))]
    else:pp=[V(-r.xhalf,yseq[-1],z),V(-r.xhalf,yseq[0],z)]+[V(x,y,z) for x,y in zip(xseq,yseq)]
    return cq.Wire.makePolygon(pp,close=True)
def host(r,female):
    levels=[0,r.elephant_height,1,5,15,r.material_z]
    # Native ruled loft of analytically dimensioned planar profiles, no sampled stock.
    s=cq.Solid.makeLoft([profile(z,r,female) for z in levels],ruled=True).clean()
    valid(s,'female' if female else 'male')
    return s
def slot_tear(p,a,length,r,elong):
    # Native stadium lower arc pair + sloped roof meeting one raised apex.
    theta=math.asin(math.sin(p.th)/p.up.z);q=r*math.cos(theta);v=r*math.sin(theta);k=math.tan(theta)
    pt=lambda y,z:a+V(0,y,0)+p.up*z
    A=pt(elong+q,v);RB=pt(elong,-r);LB=pt(-elong,-r);B=pt(-elong-q,v);C=pt(0,v+(elong+q)/k)
    mid_r=pt(elong+r*math.cos((theta-math.pi/2)/2),r*math.sin((theta-math.pi/2)/2))
    mid_l=pt(-elong+r*math.cos((-math.pi/2+(-math.pi-theta))/2),r*math.sin((-math.pi/2+(-math.pi-theta))/2))
    w=cq.Wire.assembleEdges([cq.Edge.makeThreePointArc(A,mid_r,RB),cq.Edge.makeLine(RB,LB),cq.Edge.makeThreePointArc(LB,mid_l,B),cq.Edge.makeLine(B,C),cq.Edge.makeLine(C,A)])
    return cq.Solid.extrudeLinear(w,[],p.n*length)
def slot_access(p,elong):
    x0=p.seat.x-p.access_r*p.up.x-.3;xp=p.seat.x+p.peak_x_shift
    z0=p.seat.z+(x0-p.seat.x)/p.slope;zp=p.seat.z+(xp-p.seat.x)/p.slope
    x1=xp+(zp+.2)*p.slope
    return extrude_xz([(x0,-.2),(x1,-.2),(xp,zp),(x0,z0)],-p.access_r-elong,p.access_r+elong)

def build(r,female_pitch=0,check_nominal=True):
    a0=host(r,False);b0=host(replace(r,float_loc_y=r.float_loc_y+female_pitch),True)
    p=Joint(z_cross=r.z_cross,seam_gap=0,body_z=r.material_z,body_y=r.body_w,body_x=r.xhalf,
      shaft_r=2.5,access_r=4.1,peak_x_shift=3.2,pilot_length=6.0)
    acc,sha,pil=cutters(p)
    aa=a0;bb=b0
    guards=[];screws=[];drivers=[];heaters=[]
    for y in r.screw_y:
        sh=lambda s:s.translate((0,y,0))
        g=sh(cyl(p,p.insert_face,p.insert_od/2+p.wall,p.insert_len));gm=g.cut(a0).Volume()
        guards.append(gm);assert gm<1e-5,gm
        aa=aa.cut(sh(pil)).clean()
        sy=y+(female_pitch if y>0 else 0)
        if y>0:bb=bb.cut(slot_access(p,r.head_float).translate((0,sy,0)),slot_tear(p,p.seat-.05*p.n,p.grip+.15,p.shaft_r,r.shaft_float).translate((0,sy,0))).clean()
        else:bb=bb.cut(sh(acc),sh(sha)).clean()
        screws.append(sh(cyl(p,p.head_face,p.head_r,p.head_h).fuse(cyl(p,p.seat,p.shank_r,p.screw_length)).clean()))
        drivers.append(sh(cyl(p,p.head_face-p.n*20,1.5,20)))
        heaters.append(sh(cyl(p,p.insert_face-p.n*15,p.insert_od/2,15)))
    valid(aa,'center');valid(bb,'side')
    fit=dict(mated=aa.intersect(bb).Volume(),screw=[s.intersect(aa).Volume()+s.intersect(bb).Volume() for s in screws],driver=[s.intersect(aa).Volume()+s.intersect(bb).Volume() for s in drivers],heater=[s.intersect(aa).Volume() for s in heaters])
    if check_nominal:assert max([fit['mated']]+fit['screw']+fit['driver']+fit['heater'])<1e-5,fit
    return aa,bb,p,screws,dict(params=asdict(r),screw=asdict(p),guard_missing=guards,nominal_fit=fit,
      shaft_radial_clearance=p.shaft_r-p.shank_r,head_radial_clearance=p.access_r-p.head_r,
      head_bottom_nominal=screws[0].BoundingBox().zmin,float_shaft_y_clearance=.5+r.shaft_float,float_head_y_clearance=.6+r.head_float,min_float_head_bearing_ligament=p.head_r-p.shaft_r-r.shaft_float,first_layer_relief_per_part=r.elephant_relief)

def tolerance_analytic(r):
    # Exact planar profile inequalities sampled densely for small fit perturbation.
    # Male assembly fixed; side translated by dx,dy,dz. Required outward x
    # offset to avoid material penetration is max(male boundary - translated female).
    # Numerical grids approximate contact; report step sizes.
    y=np.arange(-25,25.0001,.05);z=np.arange(.8,20.2001,.05)
    maleY=np.array([offsets(float(v),r,False) for v in y]);baseZ=np.array([base_x(float(v),r) for v in z])
    def seat(dy,dz,delta_pitch=0,dim_x=0):
        # Side receiver pitch can have differential shrink along Y; primary referenced.
        fy=[]
        for v in y:
            v=float(v)-dy
            if v>0:v-=delta_pitch
            fy.append(offsets(v,r,True))
        yy=maleY-np.array(fy)
        zz=baseZ-np.array([base_x(float(v-dz),r) for v in z])
        # max over grid separable, report exact approximation to .05 increments.
        dx=float(yy.max()+zz.max()+dim_x)
        # With clamp seated at dx, theoretical shaft axis difference in radial plane normal to n.
        p=Joint(z_cross=r.z_cross)
        dxz=dx*p.up.x+dz*p.up.z
        mismatch=[math.hypot(dy,dxz), math.hypot(max(0,abs(dy+delta_pitch)-r.shaft_float),dxz)]
        hm=[math.hypot(dy,dxz),math.hypot(max(0,abs(dy+delta_pitch)-r.head_float),dxz)]
        return dict(dy=dy,dz=dz,receiver_pitch_error=delta_pitch,dim_x=dim_x,required_seat_dx=dx,
           axis_mismatch_mm=mismatch,shaft_clearance_pass=bool(max(mismatch)<=.5),head_clearance_pass=bool(max(hm)<=.6))
    nominal=seat(0,0)
    sweep=[seat(dy,dz,dp,dxerr) for dp in [-.4,0,.4] for dy in [-.3,-.15,0,.15,.3] for dz in [-.2,0,.2] for dxerr in [-.1,0,.1]]
    # At nominal pitch, no Z error, lateral freedom is measured before needing additional x opening.
    window=[]
    for dy in np.arange(-1,1.001,.025):
        if seat(float(dy),0)['required_seat_dx']<=nominal['required_seat_dx']+.005:window.append(float(dy))
    zseat=[]
    for dz in np.arange(-.5,.501,.025):
        if seat(0,float(dz))['required_seat_dx']<=nominal['required_seat_dx']+.005:zseat.append(float(dz))
    # Fit under differential pitch error: choose dy with minimum required x and constrained motion window.
    pitch=[]
    for dp in [-.8,-.6,-.4,0,.4,.6,.8]:
        a=[seat(float(dy),0,dp) for dy in np.arange(-.6,.601,.025)]
        mi=min(r0['required_seat_dx'] for r0 in a);best=min((r0 for r0 in a if r0['required_seat_dx']<=mi+.005),key=lambda q:max(q['axis_mismatch_mm']))
        pitch.append(best)
    return dict(grid_mm=.05,translation_window_grid=.025,nominal=nominal,free_y_range_mm=[min(window,default=0),max(window,default=0)],
      free_z_range_mm=[min(zseat,default=0),max(zseat,default=0)],pitch_seated_variants=pitch,perturbations=sweep,
      total=len(sweep),shaft_pass=sum(x['shaft_clearance_pass'] for x in sweep),head_pass=sum(x['head_clearance_pass'] for x in sweep))
def main():
    for label,c in [('A-tight',.15),('B-nominal',.25),('C-loose',.35)]:
        r=Register(key_clear=c);aa,bb,p,screws,rep=build(r)
        tt=tolerance_analytic(r);rep['analytic_tolerance_screen']=tt
        exact=[]
        if label=='B-nominal':
            for dp,dy,dz,dx in [(0,.15,0,0),(0,.25,0,0),(0,.40,0,.15),(0,0,.2,.17),(.4,-.2,0,0),(.6,-.25,0,0),(.8,-.25,0,0),(-.8,.25,0,0)]:
                pa,pb,pp,ps,pr=build(r,female_pitch=dp,check_nominal=False)
                moved=pb.translate((dx,dy,dz));iv=pa.intersect(moved).Volume();sv=[s0.intersect(moved).Volume() for s0 in ps]
                exact.append(dict(pitch_error=dp,dy=dy,dz=dz,dx=dx,mating_overlap=iv,screw_to_side_overlap=sv,pass_digital=bool(iv<1e-5 and max(sv)<1e-5)))
            rep['exact_brep_perturbations']=exact
        out=Path('registered-coupons-v2')/label;out.mkdir(parents=True,exist_ok=True)
        for n,s in [('center',aa),('side',bb)]:
            cq.exporters.export(s,str(out/(n+'.step')))
            reload=cq.importers.importStep(str(out/(n+'.step'))).val();valid(reload,'roundtrip '+n)
            rep[n+'_mesh']=mesh(out/(n+'-flat-print.stl'),s)
        (out/'proof.json').write_text(json.dumps(rep,indent=2));print(label,json.dumps({k:v for k,v in rep.items() if k!='analytic_tolerance_screen'}),'tolerance',json.dumps({k:v for k,v in tt.items() if k!='perturbations'}),flush=True)
if __name__=='__main__':main()
