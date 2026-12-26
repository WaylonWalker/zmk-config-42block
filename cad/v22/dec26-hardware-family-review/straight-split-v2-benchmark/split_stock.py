"""Source-derived standalone halves; NOT joined stock with middle removed.
New closed inside wall dimensioned from complete negative envelope + margin.
Native outside/wrist/palm feature recipe stays original. No imported geometry.
"""
from dataclasses import dataclass,replace,asdict
import math
import cadquery as cq
from case_outer import Outer,check,wrist_tool,outer_perimeter,uniq
from layout_exact import Layout,rotate
@dataclass(frozen=True)
class Split:
    inside_wall_margin:float=8. # 4mm nominal wall plus source 4mm chamfer allowance
    rail_start_y:float=10.79
    rail_length:float=28.5
    wire_sweep_center_y:float=8.28
    wire_bend_radius:float=2.
    wire_radius:float=1.5
def envelope(p=Layout(),sp=Split()):
    # Conservative local bounding rectangle covering entire native V9a
    # negative (upper cap clearance + rail and wire exit) in plan.
    half=p.cap_clearance/2
    return (-half,min(-half,sp.rail_start_y-sp.rail_length),half,max(half,sp.wire_sweep_center_y+sp.wire_bend_radius+sp.wire_radius))
def inner_wall(keys,p=Layout(),sp=Split()):
    lo_x,lo_y,hi_x,hi_y=envelope(p,sp)
    mins=[k['x']+rotate(x,y,k['rotation'])[0] for k in keys for x in (lo_x,hi_x) for y in (lo_y,hi_y)]
    near=min(mins);x=near-sp.inside_wall_margin
    assert x>0, 'independent half interior wall must remain on its own side of center'
    return x,near
def outline(p:Outer,x):
    w=p.half_width;tip=w-p.palm_tip_width;root=w-p.palm_root_width;y=p.front_y;d=y-p.wrist_depth
    assert x<root
    return [(x,p.back_y),(w,p.back_y),(w,d),(tip,d),(root,y),(x,y)]
def build_right(keys,o=Outer(),p=Layout(),sp=Split()):
    x,near=inner_wall(keys,p,sp)
    stages=[]
    s=check(cq.Workplane('XY').polyline(outline(o,x)).close().extrude(o.height).val(),'new six-segment closed standalone outline',stages)
    tw=wrist_tool(o);s=check(s.cut(tw).clean(),'source right palm revolved wrist subtract',stages)
    es=[e for e in s.Edges() if e.geomType()=='BSPLINE' and abs(e.BoundingBox().zmin-o.height)<1e-6 and abs(e.BoundingBox().zmax-o.height)<1e-6]
    assert len(es)==1,('expected actual one right wrist transition edge',len(es))
    s=check(s.fillet(o.blend_radius,es),'source R20 palm transition',stages)
    s=check(cq.Workplane(obj=s).edges('|Z').fillet(o.outside_corner_radius).val(),'source R15 outside and NEW inside closed corners',stages)
    es=outer_perimeter(s);assert es
    s=check(s.chamfer(o.chamfer,None,es),'source 4mm all closed perimeter chamfer',stages)
    lower=outer_perimeter(s);tops=[f for f in s.Faces() if f.normalAt().z>.87]
    upper=[e for e in uniq([e for f in tops for e in f.Edges()]) if sum(any(e.isSame(fe) for fe in f.Edges()) for f in tops)==1]
    assert len(lower)==len(upper)>0,(len(lower),len(upper))
    s=check(s.fillet(o.chamfer_fillet,lower+upper),'source R2 perimeter soften including closed inside edge',stages)
    return s,dict(inside_x_mm=x,conservative_negative_inner_extent_mm=near,nominal_inside_wall_margin_mm=sp.inside_wall_margin,parameter=asdict(sp),outline=outline(o,x),stages=stages)
