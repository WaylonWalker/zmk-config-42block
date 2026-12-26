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
    def rail_halfwidth(self,z):
        return self.horizontal_r*sqrt(max(0,1-((z-self.z)/self.vertical_r)**2))
def lower_wire(p,q):
    # Two paired native circular corner arcs flank straight side segments.
    z=p.z-p.vertical_r-p.lower_chamfer*(1-q)
    reach=(p.lower_chamfer+p.additional_chamfer)*q**1.5
    x=p.x
    a=p.socket_y0; b=p.socket_y1
    left=x-p.socket_corner*.9
    right=x+.2+(p.lower_width-.2)*q**.75
    ymin=a-reach; ymax=b+reach
    # Arc bulge controlled by the reinforcement height; not a measured point cloud.
    midy=(a+p.socket_corner+ymin)/2
    return (cq.Workplane('XY',origin=(0,0,z)).moveTo(left,a+p.socket_corner)
        .threePointArc((left+.10*(1+q),midy),(x,ymin))
        .threePointArc((x+(right-x)*.25,ymin+max(.005,reach*.16)),(x+(right-x)*.51,ymin+max(.02,reach*.65)))
        .lineTo(right,a+.03)
        .lineTo(right,b-.03)
        .lineTo(x+(right-x)*.51,ymax-max(.02,reach*.65))
        .threePointArc((x+(right-x)*.25,ymax-max(.005,reach*.16)),(x,ymax))
        .threePointArc((left+.10*(1+q),a+b-midy),(left,b-p.socket_corner))
        .close().wire().val())
def upper_wire(p,z):
    a=p.socket_y0;b=p.socket_y1;x=p.x
    span=p.lower_chamfer+p.additional_chamfer
    lo=p.z-p.vertical_r
    f=(z-lo)/(p.upper_limit-lo)
    # Drafted web approaches the ellipse at the top while tapering in y.
    right=x+p.rail_halfwidth(p.upper_limit)+p.upper_taper*(p.upper_limit-z)
    if z<2.55:
        right+=(p.lower_width-(p.rail_halfwidth(p.upper_limit)+p.upper_taper*(p.upper_limit-lo)))*(2.55-z)/(2.55-lo)
    nose=x+max(p.minimum_nose_overlap,p.rail_halfwidth(z)-.09)
    f_y=max(0,(z-(lo+.25))/(p.upper_limit-(lo+.25)))
    y0=a-span*f_y; y1=b+span*f_y
    return (cq.Workplane('XY',origin=(0,0,z)).polyline([(x-.15,a-span),(nose,a-span),(right,y0),(right,y1),(nose,b+span),(x-.15,b+span)]).close().wire().val())
def build(p=Rail()):
    rail=cq.Workplane('XZ',origin=(0,p.start_y,0)).center(p.x,p.z).ellipse(p.horizontal_r,p.vertical_r).extrude(p.length).val()
    # Lower native rounded loft. Top small overlap with gusset avoids tangent-only joins.
    lower=cq.Solid.makeLoft([lower_wire(p,q) for q in [0,.25,.5,.75,1]],False)
    upper=cq.Solid.makeLoft([upper_wire(p,z) for z in [p.z-p.vertical_r-.05,2.55,p.upper_limit]],True)
    for shape in [rail,lower,upper]:assert shape.isValid()
    return rail,lower,upper
