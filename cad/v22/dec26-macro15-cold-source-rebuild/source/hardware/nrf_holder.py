"""Native nRF right-palm access negative reconstruction from original authored
sketch dimensions and analytic face constraints. No original CAD imported.
Lower body, upper body, USB capsule, tail and two retaining posts generated
as native features. Complex seam/roof blends remain audited approximation.
"""
from dataclasses import dataclass,replace,asdict
import math
import cadquery as cq
from center_tools import valid
V=cq.Vector
@dataclass(frozen=True)
class Holder:
    # Sketch10 34.2 wide; 48.8 long (source Y -18.3..30.5 after transform)
    lower_back:float=-49.6
    lower_front:float=-.8
    lower_width:float=34.2
    lower_radius:float=4
    lower_z:float=-3
    lower_front_chamfer:float=2
    lower_front_chamfer_bottom:float=-.5
    lower_top:float=8
    back_top_chamfer:float=2
    side_top_chamfer:float=1
    # Sketch11 30 wide, y -18.3..18 transformed to final x -37.1..-.8
    upper_back:float=-37.1
    upper_width:float=30
    upper_radius:float=4
    upper_bottom:float=8
    upper_bottom_chamfer:float=.5
    upper_top:float=14
    upper_side_chamfer:float=2
    upper_back_chamfer:float=2
    upper_front_chamfer:float=3
    transition_round:float=.5
    # Sketch13 10mm center distance, 5mm capsule diameter; final axial range.
    tail_back:float=-62.1
    tail_width:float=15
    tail_height:float=5
    tail_z:float=11.5
    # Sketch12 USB slot 5.5mm centers and 3.5mm diameter; .8 axis extension.
    usb_width:float=9
    usb_height:float=3.5
    usb_z:float=3.25
    # Sketch15/16 centers transformed, diameters 5.75 and 4.5
    post_x:float=-42.1
    post_y:float=11
    post_radius:float=2.875
    post_shaft_radius:float=2.25
    post_shaft_top:float=12.5
    post_tip_radius:float=1.25
    post_tip_top:float=13.5
    # Actual cavity placement, independently measured; old local proof confirmed.
    world_x:float=180
    world_y:float=-60
def rr(x0,x1,width,rback,rfront,z):
    # True sketch corner fillets with different front/back radii.
    w=x1-x0;xc=(x0+x1)/2
    face=cq.Sketch().rect(w,width)._faces.Faces()[0]
    for x,r in [(-w/2,rback),(w/2,rfront)]:
      for y in [-width/2,width/2]:
        if r<=0:continue
        p=V(x,y,0);v=min(face.Vertices(),key=lambda q:(q.Center()-p).Length)
        assert (v.Center()-p).Length<1e-6
        face=face.fillet2D(r,[v]);assert face.isValid()
    return face.outerWire().translate((xc,0,z))
def loft_parts(wires,zz):
    parts=[]
    for i,(a,b) in enumerate(zip(wires,wires[1:])):
      # Native ruled loft exactly represents equal-radius translated corner
      # cylinders and 45-degree radius reduction sections.
      parts.append(valid(cq.Solid.makeLoft([a,b],ruled=True),f'stock section {i+1}'))
    s=parts[0]
    for i,t in enumerate(parts[1:]):s=valid(s.fuse(t).clean(),f'section junction {i+1}')
    return s
def rounds_at(s,zs,r):
    done=[];fail=[]
    for z in zs:
      es=[e for e in s.Edges() if abs(e.BoundingBox().zmin-z)<1e-6 and abs(e.BoundingBox().zmax-z)<1e-6]
      if not es:fail.append((z,'no planar station edges'));continue
      try:s=valid(s.fillet(r,es),f'R{r} station {z}');done.append(z)
      except Exception as e:fail.append((z,str(e)))
    return s,dict(rounds=done,failed_rounds=fail)
def lower(p=Holder(),rounds=True):
    # Native front moving rounded profile remains. For source back roof,
    # first perform the uniform side bevel and THEN independent rear plane
    # chamfer, rather than shifting the rear circle center. This gives the
    # correct intersection curves at the back R4 corners.
    zs=[p.lower_z,p.lower_front_chamfer_bottom,p.lower_front_chamfer_bottom+p.lower_front_chamfer,
        p.lower_top-p.side_top_chamfer,p.lower_top]
    wires=[]
    for z in zs:
       f=p.lower_front-max(0,min(p.lower_front_chamfer,p.lower_front_chamfer_bottom+p.lower_front_chamfer-z))
       so=max(0,z-(p.lower_top-p.side_top_chamfer))
       wires.append(rr(p.lower_back+so,f,p.lower_width-2*so,p.lower_radius-so,p.lower_radius-so,z))
    s=loft_parts(wires,zs)
    # Plane x >= lower_back + max(0,z - (top-back_chamfer)) is true 45°.
    y0=-p.lower_width
    z0=p.lower_top-p.back_top_chamfer
    pts=[V(p.lower_back-2,y0,p.lower_z-.1),V(2,y0,p.lower_z-.1),V(2,y0,p.lower_top+.1),
         V(p.lower_back+p.back_top_chamfer+.1,y0,p.lower_top+.1),V(p.lower_back,y0,z0),
         V(p.lower_back-2,y0,z0)]
    mask=valid(cq.Solid.extrudeLinear(cq.Wire.makePolygon(pts,close=True),[],V(0,2*p.lower_width,0)),'source rear plane mask')
    s=valid(s.intersect(mask).clean(),'rear 45deg chamfer cut')
    if not rounds:return s,dict(rounds=[],failed_rounds=[])
    # True R.5 groups individually; rear transition curves can be nonplanar.
    s,rrs=rounds_at(s,[z0,p.lower_top-p.side_top_chamfer,p.lower_top],p.transition_round)
    return s,rrs
def upper(p=Holder(),rounds=True):
    zs=[p.upper_bottom,p.upper_bottom+p.upper_bottom_chamfer,p.upper_top-p.upper_front_chamfer,p.upper_top-p.upper_side_chamfer,p.upper_top]
    wires=[]
    for z in zs:
       e=max(0,p.upper_bottom+p.upper_bottom_chamfer-z)
       so=max(0,z-(p.upper_top-p.upper_side_chamfer))
       bo=max(0,z-(p.upper_top-p.upper_back_chamfer))
       fo=max(0,z-(p.upper_top-p.upper_front_chamfer))
       wires.append(rr(p.upper_back-e+bo,p.lower_front-fo,p.upper_width+2*e-2*so,p.upper_radius+e-so,0,z))
    s=loft_parts(wires,zs)
    # Front corners are clipped by the source lower rounded profile's actual
    # x=-.8 / Y=±17.1 guard, extended into the upper level. No guessed box.
    w=rr(p.lower_back,p.lower_front,p.lower_width,p.lower_radius,p.lower_radius,p.upper_bottom)
    guard=valid(cq.Solid.extrudeLinear(w,[],V(0,0,p.upper_top-p.upper_bottom+.1)),'front rounded guard')
    s=valid(s.intersect(guard).clean(),'native guard trim')
    return rounds_at(s,zs[1:],p.transition_round) if rounds else (s,dict(rounds=[],failed_rounds=[]))
def capsule_x(width,height,zc,x0,x1):
    # Slot cross section in YZ, capsule axial extrusion along X.
    r=height/2;a=width/2-r
    P=lambda y,z:V(x0,y,z)
    edges=[cq.Edge.makeLine(P(-a,zc-r),P(a,zc-r)),
           cq.Edge.makeThreePointArc(P(a,zc-r),P(a+r,zc),P(a,zc+r)),
           cq.Edge.makeLine(P(a,zc+r),P(-a,zc+r)),
           cq.Edge.makeThreePointArc(P(-a,zc+r),P(-a-r,zc),P(-a,zc-r))]
    w=cq.Wire.assembleEdges(edges)
    return valid(cq.Solid.extrudeLinear(w,[],V(x1-x0,0,0)),'native capsule')
def capsule_wire(width,height,zc,x):
    r=height/2;a=width/2-r;P=lambda y,z:V(x,y,z)
    return cq.Wire.assembleEdges([cq.Edge.makeLine(P(-a,zc-r),P(a,zc-r)),
       cq.Edge.makeThreePointArc(P(a,zc-r),P(a+r,zc),P(a,zc+r)),
       cq.Edge.makeLine(P(a,zc+r),P(-a,zc+r)),
       cq.Edge.makeThreePointArc(P(-a,zc+r),P(-a-r,zc),P(-a,zc-r))])
def tail(p=Holder()):
    t=capsule_x(p.tail_width,p.tail_height,p.tail_z,p.tail_back,p.upper_back+3)
    # Original lower tail blend plane starts x=-38.1,z9 then rises into
    # upper chamber by x=-37.1,z8. A 45deg offset of the source capsule
    # creates genuine cones and plane transition, not a polygon sample.
    a=capsule_wire(p.tail_width,p.tail_height,p.tail_z,p.upper_back-1)
    b=capsule_wire(p.tail_width+2,p.tail_height+2,p.tail_z,p.upper_back)
    q=valid(cq.Solid.makeLoft([a,b],ruled=True),'tail 45 transition')
    # Original chamfer is on the LOWER tail junction only. Limit the native
    # extra capsule offset to the upper back chamfer start, retaining the
    # original unchanged capsule roof above it.
    q=q.intersect(cq.Solid.makeBox(30,40,p.upper_top-p.upper_back_chamfer,V(p.upper_back-5,-20,0))).clean()
    return valid(t.fuse(q).clean(),'tail transition union')
def usb(p=Holder()):
    return capsule_x(p.usb_width,p.usb_height,p.usb_z,p.lower_front,0)
def posts(p=Holder()):
    parts=[]
    for y in [-p.post_y,p.post_y]:
       q=V(p.post_x,y,p.lower_top)
       a=cq.Solid.makeCylinder(p.post_radius,11-p.lower_top,q)
       b=cq.Solid.makeCone(p.post_radius,p.post_shaft_radius,p.post_radius-p.post_shaft_radius,V(p.post_x,y,11))
       c=cq.Solid.makeCylinder(p.post_shaft_radius,p.post_shaft_top-11-(p.post_radius-p.post_shaft_radius),V(p.post_x,y,11+p.post_radius-p.post_shaft_radius))
       d=cq.Solid.makeCone(p.post_shaft_radius,p.post_tip_radius,p.post_tip_top-p.post_shaft_top,V(p.post_x,y,p.post_shaft_top))
       parts.append(valid(a.fuse(b,c,d).clean(),'post cone and cylinder'))
    return parts
def build(p=Holder(),rounds=True):
    a,ar=lower(p,rounds);b,br=upper(p,rounds)
    parts=[b,tail(p),usb(p),*posts(p)]
    s=a
    for i,t in enumerate(parts):s=valid(s.fuse(t).clean(),f'holder feature union {i+1}')
    return s,dict(lower=ar,upper=br,limitation='mixed lower/upper roof transitions and tail junction provisional, no imported originals')
def positioned(s,p=Holder()):return s.translate((p.world_x,p.world_y,0))
if __name__=='__main__':
 for rounds in [False,True]:
  try:
    s,r=build(rounds=rounds);print('holder',rounds,s.Volume(),len(s.Faces()),r,flush=True);cq.exporters.export(s,f'holder-v3-{rounds}.step')
  except Exception as e:print('holder failed',rounds,repr(e),flush=True)
