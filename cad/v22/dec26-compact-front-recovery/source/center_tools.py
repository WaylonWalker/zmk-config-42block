"""Native center reset and plate-insert cutters from explicit diameter/height features.
No original STEP or mesh input. Original source dimensions are attributed in README.
"""
import math
from dataclasses import dataclass,asdict,replace
from pathlib import Path
import cadquery as cq
V=cq.Vector
def valid(s,name):
    assert s.isValid() and len(s.Solids())==1,(name,len(s.Solids()))
    return s
def revolve(points):
    return valid(cq.Workplane('XZ').polyline(points).close().revolve(360,(0,0),(0,1)).val(),'revolve')
@dataclass(frozen=True)
class Reset:
    flange_radius:float=6.125
    waist_radius:float=5.125
    flange_height:float=1.2
    flange_chamfer:float=.5
    transition_fillet:float=.5
    waist_top:float=8
    plunger_radius:float=4.125
    plunger_lead:float=.2
    plunger_cone_start:float=11
    plunger_tip:float=2.125
    plunger_top:float=13
    peg_radius:float=2.5
    peg_depth:float=4
    aux_y:float=7.5
    aux_radius:float=4.125
    aux_top:float=2.7
    aux_chamfer:float=1.5
    aux_shaft_radius:float=1.75
    aux_shaft_top:float=6.5
    aux_shaft_chamfer:float=.4
    blend_radius:float=6
    # source main-body datum for reset tool
    center_y:float=-24
def reset_main(p=Reset()):
    # Exact 45-degree shoulder from Sketch1/2, two R0.5 arc blends.
    r=p.transition_fillet; r0=p.flange_radius;r1=p.waist_radius
    d=r0-r1; assert d>2*r*(1-1/math.sqrt(2))
    z_corner=p.flange_height-p.flange_chamfer
    z0=z_corner-r*math.tan(math.pi/8)
    z1=z_corner+d+r*math.tan(math.pi/8)
    c0=(r0-r,z0);c1=(r1+r,z1)
    arc=lambda c,a:(c[0]+r*math.cos(a),c[1]+r*math.sin(a))
    w=(cq.Workplane('XZ').moveTo(0,-p.peg_depth).lineTo(p.peg_radius,-p.peg_depth).lineTo(p.peg_radius,0)
       .lineTo(r0,0).lineTo(r0,z0)
       .threePointArc(arc(c0,math.pi/8),arc(c0,math.pi/4))
       .lineTo(*arc(c1,5*math.pi/4))
       .threePointArc(arc(c1,9*math.pi/8),(r1,z1))
       .lineTo(r1,p.waist_top).lineTo(p.plunger_radius+p.plunger_lead,p.waist_top)
       .lineTo(p.plunger_radius,p.waist_top+p.plunger_lead).lineTo(p.plunger_radius,p.plunger_cone_start)
       .lineTo(p.plunger_tip,p.plunger_top).lineTo(0,p.plunger_top).close())
    return valid(w.revolve(360,(0,0),(0,1)).val(),'main reset profile')
def reset_aux(p=Reset()):
    h=p.aux_top-p.aux_chamfer
    r=p.aux_radius
    q=p.aux_shaft_radius;c=p.aux_shaft_chamfer
    points=[(0,0),(r,0),(r,h),(r-p.aux_chamfer,p.aux_top),(q+c,p.aux_top),(q,p.aux_top+c),(q,p.aux_shaft_top-c),(q-c,p.aux_shaft_top),(0,p.aux_shaft_top)]
    return revolve(points).translate((0,p.aux_y,0))
def reset_tool(p=Reset(),positioned=True,blend=False):
    main=reset_main(p);aux=reset_aux(p)
    s=valid(main.fuse(aux).clean(),'two axis reset union')
    if blend:
        # Original Fillet11 is R6 between the primary and auxiliary lobes.
        # Apply to actual native intersection edges (both left and right).
        # OpenCascade can differ from Parasolid in tangent propagation across
        # the pre-existing torus/cone junctions. Reject failed blends.
        candidates=[]
        for e in s.Edges():
            b=e.BoundingBox();c=e.Center()
            if b.zmax-b.zmin>.1 and 2.0<c.y<7.5 and abs(c.x)>1 and b.zmax<3.0:
                candidates.append(e)
        print('reset blend candidate count',len(candidates),[(e.geomType(),tuple(round(x,3) for x in e.Center().toTuple())) for e in candidates],flush=True)
        try:
            f=valid(s.fillet(p.blend_radius,candidates),'native R6 reset join')
            print('R6 native blend pass',flush=True)
            s=f
        except Exception as e:
            print('R6 native blend unavailable:',str(e),flush=True)
            raise
    return s.translate((0,p.center_y,0)) if positioned else s
@dataclass(frozen=True)
class Insert:
    lower_radius:float=6.5
    rim_radius:float=6.25
    counterbore_radius:float=5.75
    counterbore_end:float=3.7
    counterbore_lead:float=.5
    seat_top:float=5.5
    seat_outer_radius:float=3.7
    seat_bevel:float=.25
    pilot_radius:float=2.875
    pilot_lead:float=.1
    pilot_start:float=6
    pilot_end:float=12
    # Analytic original conical face endpoints, measured, not sampled shape.
    transition_r:float=2.516421356237
    transition_z:float=12.358578643763
    through_radius:float=2.25
    through_start:float=12.468933982822
    through_end:float=13.5
    top:float=15
    top_radius:float=.45
    top_bevel:float=.3
    extension:float=10
    center_y:float=-4
def insert_tool(p=Insert(),positioned=True):
    q=p.seat_bevel/math.sqrt(2)
    # Parameter relationships preserve explicit bevel widths on edited radii.
    ri=p.counterbore_radius-(p.seat_top-q-p.counterbore_end)
    tr=p.transition_r+(p.pilot_radius-2.875)
    qt=p.top_bevel/math.sqrt(2)
    top_inter_r=p.through_radius-(p.top-qt-p.through_end)
    points=[(0,-p.extension),(p.lower_radius,-p.extension),(p.lower_radius,0),(p.rim_radius,0),
       (p.counterbore_radius,p.counterbore_lead),(p.counterbore_radius,p.counterbore_end),
       (ri,p.seat_top-q),(p.seat_outer_radius,p.seat_top),(p.pilot_radius+p.pilot_lead,p.seat_top),
       (p.pilot_radius,p.pilot_start),(p.pilot_radius,p.pilot_end),(tr,p.transition_z),
       (p.through_radius,p.through_start),(p.through_radius,p.through_end),(top_inter_r,p.top-qt),(p.top_radius,p.top),(0,p.top)]
    q=revolve(points)
    return q.translate((0,p.center_y,0)) if positioned else q

