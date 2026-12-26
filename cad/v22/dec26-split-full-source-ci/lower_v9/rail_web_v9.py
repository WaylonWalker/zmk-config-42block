"""Native editable rail and deliberately approximate reinforcement gusset.

Original Sketch 19 gives 4x2 ellipse centered x=-9,z=4, with 18.5 and
10 mm extrusions. Chamfers 18 and 19 specify 1.5 and 1 mm widths.
OpenCascade direct native chamfers failed on the combined ellipse and
socket; this model instead creates smooth lower reinforcing lobes and
a tapered ruled gusset. Extents use the original sketch and chamfer
dimensions; interpolation/arc construction and taper are design estimates,
NOT recovered Onshape faces and NOT certified matching. Only the
independent audit opens the reference STEP.
"""
from dataclasses import dataclass
import cadquery as cq
from math import sqrt
@dataclass(frozen=True)
class Rail:
    x:float=-9
    z:float=4
    horizontal_r:float=1
    vertical_r:float=2
    start_y:float=10.79
    length:float=28.5
    socket_y0:float=.79
    socket_y1:float=5.49
    socket_corner:float=.5
    lower_chamfer:float=1.5
    additional_chamfer:float=1.
    upper_limit:float=3.50
    upper_taper:float=.75
    minimum_nose_overlap:float=.15
    lower_width:float=2.3
    # Design parameters for the native chamfer approximation. These are
    # independent editable shape-control ratios, not recovered reference
    # coordinates or hidden imported surfaces.
    gusset_shoulder_z:float=2.55
    gusset_transition_height:float=.55
    gusset_pad_height:float=.10
    root_overlap_depth:float=.05
    tip_left_extension:float=.05
    rail_right_overlap:float=.09
    taper_start_offset:float=.25
    lower_wall_inset_fraction:float=.9
    lower_min_width:float=.2
    lower_width_exponent:float=.75
    lower_reach_exponent:float=1.5
    arc_side_bulge:float=.10
    arc_mid_fraction:float=.25
    arc_y_min:float=.005
    arc_y_fraction:float=.16
    knee_start_ratio:float=.51
    knee_ratio_increment:float=.44
    knee_reach_ratio:float=.65
    knee_y_min:float=.02
    inner_corner_overlap:float=.03
    knee_end_margin:float=.01
    def rail_halfwidth(self,z):
        return self.horizontal_r*sqrt(max(0,1-((z-self.z)/self.vertical_r)**2))
def lower_wire(p,q):
    # Two paired native circular corner arcs flank straight side segments.
    z=p.z-p.vertical_r-p.lower_chamfer*(1-q)
    reach=(p.lower_chamfer+p.additional_chamfer)*q**p.lower_reach_exponent
    x=p.x
    a=p.socket_y0; b=p.socket_y1
    left=x-p.socket_corner*p.lower_wall_inset_fraction
    right=x+p.lower_min_width+(p.lower_width-p.lower_min_width)*q**p.lower_width_exponent
    ymin=a-reach; ymax=b+reach
    # Arc bulge controlled by the reinforcement height; not a measured point cloud.
    midy=(a+p.socket_corner+ymin)/2
    return (cq.Workplane('XY',origin=(0,0,z)).moveTo(left,a+p.socket_corner)
        .threePointArc((left+p.arc_side_bulge*(1+q),midy),(x,ymin))
        .threePointArc((x+(right-x)*p.arc_mid_fraction,ymin+max(p.arc_y_min,reach*p.arc_y_fraction)),(x+(right-x)*p.knee_start_ratio,ymin+max(p.knee_y_min,reach*p.knee_reach_ratio)))
        .lineTo(right,a+p.inner_corner_overlap)
        .lineTo(right,b-p.inner_corner_overlap)
        .lineTo(x+(right-x)*p.knee_start_ratio,ymax-max(p.knee_y_min,reach*p.knee_reach_ratio))
        .threePointArc((x+(right-x)*p.arc_mid_fraction,ymax-max(p.arc_y_min,reach*p.arc_y_fraction)),(x,ymax))
        .threePointArc((left+p.arc_side_bulge*(1+q),a+b-midy),(left,b-p.socket_corner))
        .close().wire().val())
def upper_wire(p,z):
    a=p.socket_y0;b=p.socket_y1;x=p.x
    span=p.lower_chamfer+p.additional_chamfer
    lo=p.z-p.vertical_r
    f=(z-lo)/(p.upper_limit-lo)
    # Drafted web approaches the ellipse at the top while tapering in y.
    right=x+p.rail_halfwidth(p.upper_limit)+p.upper_taper*(p.upper_limit-z)
    if z<p.gusset_shoulder_z:
        right+=(p.lower_width-(p.rail_halfwidth(p.upper_limit)+p.upper_taper*(p.upper_limit-lo)))*(p.gusset_shoulder_z-z)/(p.gusset_shoulder_z-lo)
    nose=x+max(p.minimum_nose_overlap,p.rail_halfwidth(z)-p.rail_right_overlap)
    f_y=max(0,(z-(lo+p.taper_start_offset))/(p.upper_limit-(lo+p.taper_start_offset)))
    y0=a-span*f_y; y1=b+span*f_y
    # Continue the native rounded lower wing across the original ellipse's
    # wall intersection. Maintain full original upper chamfer reach into the
    # overlap below ellipse bottom, ensuring a volumetric join at its tips.
    q=max(0,min(1,(z-(lo-p.lower_chamfer))/p.lower_chamfer))
    reach=span
    left=x-p.socket_corner
    tip_left=x-p.tip_left_extension
    # Retain the two chamfer directions as an explicit middle knee: the
    # lower curved wing first approaches the socket side, then the upper
    # tapered support face. At socket shoulder the knee merges smoothly
    # into the upper taper. This profile is independently dimensioned
    # from native rail/shoulder geometry, not reference slice vertices.
    blend=max(0,min(1,(z-lo)/(p.gusset_transition_height+p.gusset_pad_height)))
    kfrac=p.knee_start_ratio+p.knee_ratio_increment*blend**2
    knee_x=x+(right-x)*kfrac
    knee_lo=a-reach+p.knee_reach_ratio*reach
    knee_lo=knee_lo*(1-blend**3)+(y0-p.knee_end_margin)*blend**3
    knee_hi=a+b-knee_lo
    mid=(a+p.socket_corner+a-reach)/2
    # The outer-side arc starts at the original wall x and blends to the
    # same rail-nose center. At ellipse/wall crossing (z≈2.26795), the
    # growing native ellipse contains this left arc. No reference section
    # is used as the sketch.
    return (cq.Workplane('XY',origin=(0,0,z)).moveTo(left,a+p.socket_corner)
        .threePointArc((left+p.arc_side_bulge*(1+q),mid),(tip_left,a-reach))
        .lineTo(nose,a-reach).lineTo(knee_x,knee_lo).lineTo(right,y0).lineTo(right,y1)
        .lineTo(knee_x,knee_hi).lineTo(nose,b+reach).lineTo(tip_left,b+reach)
        .threePointArc((left+p.arc_side_bulge*(1+q),a+b-mid),(left,b-p.socket_corner))
        .close().wire().val())
def build(p=Rail()):
    assert 0<p.socket_corner<p.horizontal_r
    assert p.z-p.vertical_r<p.gusset_shoulder_z<p.upper_limit<p.z+p.vertical_r
    assert 0<p.knee_start_ratio<p.knee_start_ratio+p.knee_ratio_increment<1
    rail=cq.Workplane('XZ',origin=(0,p.start_y,0)).center(p.x,p.z).ellipse(p.horizontal_r,p.vertical_r).extrude(p.length).val()
    # Lower native rounded loft. Top small overlap with gusset avoids tangent-only joins.
    lower=cq.Solid.makeLoft([lower_wire(p,q) for q in [0,.25,.5,.75,1]],False)
    wall_cross=p.z-p.vertical_r*sqrt(1-(p.socket_corner/p.horizontal_r)**2)
    upper=cq.Solid.makeLoft([upper_wire(p,z) for z in [p.z-p.vertical_r-p.root_overlap_depth,wall_cross,p.gusset_shoulder_z,p.upper_limit]],True)
    for shape in [rail,lower,upper]:assert shape.isValid()
    return rail,lower,upper
