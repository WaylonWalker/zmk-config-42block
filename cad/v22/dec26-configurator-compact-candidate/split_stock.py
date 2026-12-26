"""Key-envelope driven slim independent stand-alone half, native closed profile.
True native stock features: source palm wrist, R20 wrist, 15mm palm corners,
smaller deliberate R8 finger-region corners, 4mm perimeter chamfer and R2.
No original geometry import, no fixed split shoulder pose.
"""
from dataclasses import dataclass,replace,asdict
import math
import cadquery as cq
from case_outer import Outer,check,wrist_tool,outer_perimeter,uniq
from layout_exact import Layout,rotate
V=cq.Vector
@dataclass(frozen=True)
class Split:
    inside_wall_margin:float=8.
    edge_margin_mm:float=8.
    finger_corner_radius:float=8.
    transition_run_mm:float=20.
    transition_buffer_mm:float=5.
    palm_corner_radius:float=15.
    rail_start_y:float=10.79
    rail_length:float=28.5
    wire_sweep_center_y:float=8.28
    wire_bend_radius:float=2.
    wire_radius:float=1.5

def envelope(p=Layout(),sp=Split()):
    half=p.cap_clearance/2
    return (-half,min(-half,sp.rail_start_y-sp.rail_length),half,max(half,sp.wire_sweep_center_y+sp.wire_bend_radius+sp.wire_radius))
def placed_envelope(keys,p=Layout(),sp=Split(),expand=0.):
    xl,yl,xh,yh=envelope(p,sp);xl-=expand;yl-=expand;xh+=expand;yh+=expand
    return [[(k['x']+rotate(x,y,k['rotation'])[0],k['y']+rotate(x,y,k['rotation'])[1]) for x,y in [(xl,yl),(xh,yl),(xh,yh),(xl,yh)]] for k in keys]
def extents(keys,p=Layout(),sp=Split()):
    q=[v for pts in placed_envelope(keys,p,sp) for v in pts]
    return min(x for x,y in q),min(y for x,y in q),max(x for x,y in q),max(y for x,y in q)
def inner_wall(keys,p=Layout(),sp=Split()):
    near=extents(keys,p,sp)[0];x=near-sp.inside_wall_margin;assert x>0
    return x,near
def stock_bounds(keys,base=Outer(),p=Layout(),sp=Split()):
    _,_,outer,back=extents(keys,p,sp);width=outer+sp.edge_margin_mm;rear=back+sp.edge_margin_mm
    # Preserve source palm width and wrist axis 45mm inward from outside edge.
    wrist_rel=base.half_width-base.wrist_center_x
    return replace(base,half_width=width,back_y=rear,wrist_center_x=width-wrist_rel)
def inner_path(keys,o,p=Layout(),sp=Split()):
    x,_=inner_wall(keys,p,sp);f=keys[:-3];t=keys[-3:];upper=extents(f,p,sp)[0]-sp.inside_wall_margin
    # Keep the thumb envelope plus margin and extra R8 lead-in before the
    # angled contour starts; then transition to constant finger wall margin.
    y0=extents(t,p,sp)[3]+sp.inside_wall_margin+sp.transition_buffer_mm
    y1=y0+sp.transition_run_mm
    rear_inner_y=max(y for pts in placed_envelope(f,p,sp,sp.edge_margin_mm) for xx,y in pts if abs(xx-upper)<1e-6)
    assert o.front_y<y0<y1<rear_inner_y<=o.back_y and x<upper<o.half_width
    return [(x,o.front_y),(x,y0),(upper,y1),(upper,rear_inner_y)]
def rear_path(keys,o,p=Layout(),sp=Split()):
    # Upper convex envelope of actual normalized finger rectangle clearances.
    # Preserve all full cutter dimensions, including source stagger; the rear
    # slopes follow the conservative +8mm hull instead of a global box edge.
    top={}
    for pts in placed_envelope(keys[:-3],p,sp,sp.edge_margin_mm):
      for x,y in pts:
       x=round(x,9);top[x]=max(top.get(x,-1e9),y)
    points=sorted((x,y) for x,y in top.items());q=[]
    def cross(a,b,c):return (b[0]-a[0])*(c[1]-b[1])-(b[1]-a[1])*(c[0]-b[0])
    for pt in points:
      while len(q)>1 and cross(q[-2],q[-1],pt)>=-1e-7:q.pop()
      q.append(pt)
    assert abs(q[0][0]-inner_path(keys,o,p,sp)[-1][0])<1e-6 and abs(q[-1][0]-o.half_width)<1e-6
    return q

def outline(o,x=None,keys=None,p=Layout(),sp=Split()):
    assert keys is not None,'slim outline requires actual normalized source keys'
    a=inner_path(keys,o,p,sp); w=o.half_width;tip=w-o.palm_tip_width;root=w-o.palm_root_width;y=o.front_y;d=y-o.wrist_depth
    assert a[0][0]<root
    rear=rear_path(keys,o,p,sp);return [*rear,(w,d),(tip,d),(root,y),*a[:-1]]
def build_right(keys,o=None,p=Layout(),sp=Split()):
    o=o or stock_bounds(keys,p=p,sp=sp);x,near=inner_wall(keys,p,sp);points=outline(o,x,keys,p,sp);stages=[]
    s=check(cq.Workplane('XY').polyline(points).close().extrude(o.height).val(),'key-envelope driven closed slim extrude',stages)
    s=check(s.cut(wrist_tool(o)).clean(),'source wrist subtract',stages)
    es=[e for e in s.Edges() if e.geomType()=='BSPLINE' and abs(e.BoundingBox().zmin-o.height)<1e-6 and abs(e.BoundingBox().zmax-o.height)<1e-6]
    assert len(es)==1,('right wrist transition',len(es))
    s=check(s.fillet(o.blend_radius,es),'source R20 palm transition',stages)
    z=[e for e in s.Edges() if e.geomType()=='LINE' and e.BoundingBox().zlen>1e-5 and e.BoundingBox().xlen<1e-6 and e.BoundingBox().ylen<1e-6]
    palm=[e for e in z if e.Center().y<=o.front_y+1e-6];assert palm
    s=check(s.fillet(sp.palm_corner_radius,palm),'source R15 preserves palm corners',stages)
    z=[e for e in s.Edges() if e.geomType()=='LINE' and e.BoundingBox().zlen>1e-5 and e.BoundingBox().xlen<1e-6 and e.BoundingBox().ylen<1e-6 and e.Center().y>o.front_y+1e-6];assert z
    s=check(s.fillet(sp.finger_corner_radius,z),'intentional R8 slim finger contour corners',stages)
    es=outer_perimeter(s);assert es;s=check(s.chamfer(o.chamfer,None,es),'source 4mm perimeter chamfer',stages)
    lower=outer_perimeter(s);tops=[f for f in s.Faces() if f.normalAt().z>.87]
    upper=[e for e in uniq([e for f in tops for e in f.Edges()]) if sum(any(e.isSame(fe) for fe in f.Edges()) for f in tops)==1]
    assert len(lower)==len(upper)>0,(len(lower),len(upper))
    s=check(s.fillet(o.chamfer_fillet,lower+upper),'source R2 bevel transitions',stages)
    return s,dict(inside_x_mm=x,conservative_negative_inner_extent_mm=near,nominal_inside_wall_margin_mm=sp.inside_wall_margin,parameter=asdict(sp),outline=points,inner_path=inner_path(keys,o,p,sp),rear_path=rear_path(keys,o,p,sp),stages=stages)
def guard_tool(keys,o,p=Layout(),sp=Split()):
    # Native polygon strip along all inner contour sections: true 4mm normal
    # distance of line segments, miter joins; include native fillet removals
    # only as stock intersection. Preserve entire front/back limits.
    pts=inner_path(keys,o,p,sp);pts=[(pts[0][0],pts[0][1]-30),*pts,(pts[-1][0],pts[-1][1]+30)]
    # horizontal extension of vertical end segments and exact offset line intersections
    def seg(a,b,d):
      dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy);return ((a[0]+d*dy/l,a[1]-d*dx/l),(b[0]+d*dy/l,b[1]-d*dx/l))
    # eliminate duplicate collinear start/end by using endpoints and two corners
    pts=[pts[0],pts[2],pts[3],pts[-1]]
    def off(d):
      lines=[seg(a,b,d) for a,b in zip(pts,pts[1:])];q=[lines[0][0]]
      for (a,b),(c,e) in zip(lines,lines[1:]):
       ux,uy=b[0]-a[0],b[1]-a[1];vx,vy=e[0]-c[0],e[1]-c[1];det=ux*vy-uy*vx;assert abs(det)>1e-9
       t=((c[0]-a[0])*vy-(c[1]-a[1])*vx)/det;q.append((a[0]+t*ux,a[1]+t*uy))
      return q+[lines[-1][-1]]
    poly=off(-10)+list(reversed(off(sp.inside_wall_margin/2)))
    return cq.Workplane('XY').polyline(poly).close().extrude(o.height+2).val().translate((0,0,-1))
