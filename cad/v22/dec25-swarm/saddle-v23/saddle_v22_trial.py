"""Native saddle cap reconstruction from original feature dimensions.
No reference geometry loaded. True shell, sphere dish, toroidal source sweep.
"""
import cadquery as cq,math,sys,time
from dataclasses import dataclass
V=cq.Vector
@dataclass(frozen=True)
class Saddle:
    bottom_z:float=-2.
    tip_z:float=5.65
    bottom_half:float=9.
    bottom_radius:float=4.
    tip_half:float=7.25
    tip_radius:float=6.
    loft_end_slope:float=1.5
    loft_sections:int=9
    dish_depth_z:float=4.8
    dish_radius:float=30.
    shell_thickness:float=2.
    sweep_radius:float=100.
    sweep_angle_deg:float=17.824
    outer_rim_radius:float=6.
    boss_radius:float=2.7
    boss_bottom:float=-1.5
    boss_entry:float=.2
    boss_root:float=1.
    stem_width:float=1.17
    stem_length:float=4.1
    stem_corner:float=.3
    stem_entry:float=.2
def check(s,name):
    assert s.isValid() and len(s.Solids())==1,name
    print(name,'valid',s.Volume(),flush=True);return s
def rounded(z,h,r):
    return cq.Sketch().rect(2*h,2*h).vertices().fillet(r)._faces.Faces()[0].outerWire().translate((0,0,z))
def rounded_periodic(z,h,r):
    # Optional native periodic B-spline approximation of an analytic rounded
    # square. No reference points. Exact round-wire variant preferred.
    pts=[]
    for cx,cy,start in [(h-r,-h+r,-90),(h-r,h-r,0),(-h+r,h-r,90),(-h+r,-h+r,180)]:
        for j in range(13):
            a=math.radians(start+90*j/12)
            pts.append(V(cx+r*math.cos(a),cy+r*math.sin(a),z))
    return cq.Wire.assembleEdges([cq.Edge.makeSpline(pts,periodic=True)])
def outer_loft(p=Saddle(),periodic=False):
    # Cubic Hermite profile interpolation enforces original NORMAL_TO_PROFILE
    # start (zero radial slope). End derivative estimated as 1.5x secant,
    # not a recovered proprietary loft. All profiles derive from source endpoints.
    rows=[]
    for i in range(p.loft_sections):
        t=i/(p.loft_sections-1)
        frac=(3-p.loft_end_slope)*t*t+(p.loft_end_slope-2)*t*t*t
        z=p.bottom_z+(p.tip_z-p.bottom_z)*t
        h=p.bottom_half+(p.tip_half-p.bottom_half)*frac
        r=p.bottom_radius+(p.tip_radius-p.bottom_radius)*frac
        rows.append((z,h,r))
    wire=rounded_periodic if periodic else rounded
    return cq.Solid.makeLoft([wire(*r) for r in rows],False)
def sphere(p,r=None):
    return cq.Solid.makeSphere(p.dish_radius if r is None else r,(0,0,p.dish_depth_z+p.dish_radius),dir=(0,1,0),angleDegrees1=-90,angleDegrees2=90)
def sweep_tool(p):
    # Sketch10 path tangent at y=0, z=dish_depth_z. Its circle center is
    # 30mm above the path, so rotating profile about path-circle center
    # gives exact toroidal major radius R100+R30 and minor radius30.
    z=p.dish_depth_z-p.sweep_radius
    circle=cq.Wire.makeCircle(p.dish_radius,V(0,0,p.dish_depth_z+p.dish_radius),V(0,1,0))
    return cq.Solid.revolve(circle,[],p.sweep_angle_deg,V(0,0,z),V(-1,0,z))
def shell_stage(p,periodic=False):
    base=check(outer_loft(p,periodic),'source endpoint loft')
    a=check(base.cut(sphere(p)).clean(),'spherical dish')
    bottom=[f for f in a.Faces() if f.BoundingBox().zmax<p.bottom_z+1e-5]
    assert len(bottom)==1
    a=check(a.shell(bottom,-p.shell_thickness,kind='arc'),'true 2mm shell')
    a=check(a.cut(sweep_tool(p)).clean(),'native toroidal half dish')
    return a
def inspect_edges(a):
    for i,e in enumerate(a.Edges()):
        b=e.BoundingBox()
        if b.zmin>3.8:
            fs=[f.geomType() for f in a.Faces() if any(e.isSame(ee) for ee in f.Edges())]
            print('edge',i,e.geomType(),tuple(round(x,4) for x in (b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax)),fs,flush=True)
def build(p=Saddle(),periodic=False):
    a=shell_stage(p,periodic)
    inspect_edges(a)
    return a
if __name__=='__main__':
    a=build(Saddle(),len(sys.argv)>2 and sys.argv[2]=='periodic')
    cq.exporters.export(a,sys.argv[1])
