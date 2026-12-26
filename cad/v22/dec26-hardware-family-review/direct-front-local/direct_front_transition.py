"""Local front direct scarf station in actual source-native all-cut case operands.
New localized XZ scarf + upper integral registration rib, preserving original
external seam at top and bottom; station end transition along Y still pending.
No original reference shapes in operations; original STL QC separate.
"""
from screen_direct import seam_point,trans
from direct_scarf import *
from seam_native import tool as seam_tool,Seam
from bridge_seam import overlaps,box
from layout_exact import build as exact_keys
from registered_scarf_v2 import rib,Register
import pathlib
def dbase(z):
    return 0 if z<=4.5 else -.84*(z-4.5) if z<8.5 else .84*(z-12.5) if z<=16.5 else .84*(20.5-z) if z<=20.5 else 0
def wt(z):
    return 0 if z<=16.5 or z>=22.8 else (z-16.5)/2 if z<18.5 else 1 if z<=20.5 else (22.8-z)/2.3
def patch_w(v):
    # Explicit longitudinal lead in/out from original plane, BRep ruled faces.
    return max(0,min(1,(v+8)/3,(15-v)/3))
def local_profile(z,female,clear=.25,fx=20,ymin=-8,ymax=15):
    r=Register(key_depth=1.5,key_base_half=3.3,key_land_half=1.0)
    cy=7.0;ex=clear if female else 0
    vs=sorted(set([ymin,-5,12,ymax,cy-r.key_base_half-ex,cy-r.key_land_half-ex,cy+r.key_land_half+ex,cy+r.key_base_half+ex]))
    ef=.3*max(0,1-z/.8);gap=.4/math.sqrt(1/(1+.84*.84))
    xs=[]
    for v in vs:
        wv=patch_w(v)
        d=rib(v,cy,ex,r);w=wt(z)
        dr=w*d
        # Return exactly to source .1 mm normal gap at Y patch ends.
        gx=.1+wv*(gap-.1)
        dx=(gx/2 if female else -gx/2)*(1-w*d/r.key_depth)
        xs.append(wv*dbase(z)+dr+dx+(ef*wv if female else -ef*wv))
    if female:ps=[V(fx,vs[0],z),V(fx,vs[-1],z)]+[V(x,v,z) for x,v in reversed(list(zip(xs,vs)))]
    else:ps=[V(-fx,vs[-1],z),V(-fx,vs[0],z)]+[V(x,v,z) for x,v in zip(xs,vs)]
    return cq.Wire.makePolygon(ps,close=True)
def local_mask(female):
    return cq.Solid.makeLoft([local_profile(z,female) for z in [0,.8,4.5,8.5,16.5,18.5,20.5,22.8,23]],ruled=True).clean()
def main():
    y=-42.5;x,y,ang=seam_point(y);p=Joint(z_cross=12.5,body_z=23,shaft_r=2.5,access_r=4.1,peak_x_shift=3.2)
    # native team generated current components, not original shapes; their source is in other checkpoint.
    root=Path('../../porta-geometry')
    nc=Path('../../center-roof-orientation/out/center-transverse.step')
    center_native=cq.importers.importStep(str(nc)).val()
    side_native=cq.importers.importStep(str(root/'lower-v9a-proof/right-lower-21.step')).val()
    stock=cq.importers.importStep(str(root/'deliver/native-outer-stock.step')).val()
    # true original slit source .1 mm. Old split gap may be restored locally
    # from stock solely to transfer/repartition already native case material.
    old=seam_tool(Seam(gap=.1))
    rr=trans(box(-20,20,-8,15,-.1,23.1),x,y,ang)
    a0=center_native.intersect(rr).clean();b0=side_native.intersect(rr).clean()
    fill=stock.intersect(rr).intersect(old).clean()
    filled=a0.fuse(b0,fill).clean()
    # Check local old-gap material restore doesn't intersect placed V9a cuts.
    neg=cq.importers.importStep('../../negative-refinement/v9-final-checkpoint/negative-0.05.step').val()
    ks=[(i+1,neg.rotate((0,0,0),(0,0,1),k['rotation']).translate((k['x'],k['y'],0))) for i,k in enumerate(exact_keys())]
    fillhits=[(i,v) for i,k in ks if (v:=overlaps(fill,k))>1e-5]
    if fillhits:print('BLOCKED old slit intersects current switch tool',fillhits,flush=True);return
    ma=trans(local_mask(False),x,y,ang);mb=trans(local_mask(True),x,y,ang)
    a=filled.intersect(ma).clean();b=filled.intersect(mb).clean()
    report={'station':[x,y,ang],'Y_transition_local_mm':[-8,-5,12,15],'source_perpendicular_gap_outside_patch':.1,'center_checkpoint':str(nc),'side_checkpoint':str(root/'lower-v9a-proof/right-lower-21.step'),
        'old_slit_fill_v9a_overlap':fillhits,'native_local_solids_before':[len(a.Solids()),len(b.Solids())]}
    print('local stock',json.dumps(report),flush=True)
    valid(a,'actual local center');valid(b,'actual local side')
    acc,sh,pi=[trans(j,x,y,ang) for j in cutters(p)]
    g=trans(cyl(p,p.insert_face,p.insert_od/2+p.wall,p.insert_len),x,y,ang)
    # Full ring of intended bearing face thickness, verified prior to the access cut.
    bg=trans(cyl(p,p.seat,p.head_r+.6,.8),x,y,ang)
    gm=g.cut(a).Volume();bm=bg.cut(b).Volume()
    allcut=acc.fuse(sh,pi).clean()
    hit=[(i,v) for i,k in ks if (v:=overlaps(allcut,k))>1e-5]
    report.update(guard_missing=gm,bearing_guard_missing=bm,cut_v9a_overlap=hit)
    print('GUARDS',json.dumps(report),flush=True)
    out=Path('direct-front-transition-proof');out.mkdir(exist_ok=True)
    (out/'proof.json').write_text(json.dumps(report,indent=2))
    if gm>1e-5 or bm>1e-5 or hit:return
    a=a.cut(pi).clean();b=b.cut(acc,sh).clean();valid(a,'center cut');valid(b,'side cut')
    screw=trans(cyl(p,p.head_face,p.head_r,p.head_h).fuse(cyl(p,p.seat,p.shank_r,p.screw_length)),x,y,ang)
    driver=trans(cyl(p,p.head_face-p.n*20,1.5,20),x,y,ang)
    heater=trans(cyl(p,p.insert_face-p.n*15,p.insert_od/2,15),x,y,ang)
    overlaps0={'screw':[overlaps(screw,j) for j in (a,b)],'driver':[overlaps(driver,j) for j in (a,b)],'heater':overlaps(heater,a),'mating':overlaps(a,b)}
    print('ASSEMBLY',overlaps0,flush=True);report.update(assembly=overlaps0)
    for n,s in [('center',a),('side',b)]:
        cq.exporters.export(s,str(out/(n+'.step')))
        try:report[n+'_mesh']=mesh(out/(n+'-review.stl'),s,enforce_support=False)
        except Exception as e:report[n+'_mesh']={'status':'blocked raw diagnostic','error':repr(e)}
    report['status']='bounded actual native station with explicit ruled Y transitions back to original tangent and 0.1mm source gap; no complete assembly or cover/wire integration'
    (out/'proof.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
if __name__=='__main__':main()
