"""Native generic M4 draw-in calibration coupon, independent of full PortaJohn source.
No original case geometry or imported operative CAD. All dimensions in mm.
"""
import cadquery as cq, math, json
from dataclasses import dataclass,asdict,replace
from pathlib import Path
V=cq.Vector
@dataclass(frozen=True)
class P:
 angle:float=45.;sx:float=-9.40685424949;sz:float=5.8
 grip:float=4.;insert_len:float=4.;insert_od:float=6.3;tip_relief:float=1.2
 head_r:float=3.5;head_h:float=4.;access_r:float=4.25;shaft_r:float=2.8;pilot_r:float=2.8
 wall:float=1.35;clearance:float=.25;reach:float=9.95
 h:float=23.;half_x:float=22.5;right_x:float=12.;half_y:float=9.
 seam_gap:float=.10;datum_y:float=5.45
 @property
 def n(self):return V(math.sin(math.radians(self.angle)),0,math.cos(math.radians(self.angle)))
 @property
 def u(self):return V(math.cos(math.radians(self.angle)),0,-math.sin(math.radians(self.angle)))
 @property
 def s(self):return V(self.sx,0,self.sz)
def box(x0,x1,y0,y1,z0,z1):return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0))
def ex_xz(pts,y0,y1):
 w=cq.Wire.makePolygon([V(x,y0,z) for x,z in pts]+[V(pts[0][0],y0,pts[0][1])]);return cq.Solid.extrudeLinear(cq.Face.makeFromWires(w),V(0,y1-y0,0))
def ex_xy(pts,z0,z1):
 w=cq.Wire.makePolygon([V(x,y,z0) for x,y in pts]+[V(pts[0][0],pts[0][1],z0)]);return cq.Solid.extrudeLinear(cq.Face.makeFromWires(w),V(0,0,z1-z0))
def valid(q):assert q.isValid() and len(q.Solids())==1;(q)
def ov(a,b):return a.intersect(b).Volume()
def cyl(p,t0,t1,r,off=V(0,0,0)):return cq.Solid.makeCylinder(r,t1-t0,p.s+p.n*t0+off,p.n)
def cone(p,t0,t1,r0,r1):return cq.Solid.makeCone(r0,r1,t1-t0,p.s+p.n*t0,p.n)
def hardware(p,off=V(0,0,0)):
 access=cyl(p,-22,0,p.access_r);shaft=cyl(p,-.04,p.grip+.05,p.shaft_r)
 t=p.grip+p.insert_len+p.tip_relief;end=p.s+p.n*t
 # Native ruled cap to a world-Z high flat tip. Every generatrix
 # from tilted rim climbs at least its XY projection distance.
 base=cq.Wire.makeCircle(p.pilot_r,end,p.n)
 top=cq.Wire.makeCircle(.05,end+V(0,0,4.25),V(0,0,1))
 roof=cq.Solid.makeLoft([base,top],ruled=True)
 pilot=cyl(p,p.grip-.04,t,p.pilot_r).fuse(roof).clean()
 insert_guard=cyl(p,p.grip,p.grip+p.insert_len,p.insert_od/2+p.wall)
 bearing=cyl(p,0,.6,4.35)
 screw=cyl(p,-p.head_h,0,p.head_r,off).fuse(cyl(p,0,8,2,off)).clean()
 driver=cyl(p,-25,-p.head_h+.08,1.5,off)
 heater=cyl(p,p.grip-12,p.grip,p.insert_od/2,off)
 return access,shaft,pilot,insert_guard,bearing,screw,driver,heater

def tongue(p,clear=False):
 c=p.clearance if clear else 0.;r=p.reach+c;g=p.seam_gap/2
 # Bottom and top return 45 degrees; no broad horizontal overlap shelf.
 # XZ nominal apex plateau, tip remains monotonic in X at every Y,Z.
 pts=[(g-c,0),(g-c,2),(-r,12),(-r,15),(-r+8,23.2),(1.2,23.2),(1.2,0)]
 core=ex_xz(pts,-8-c,8+c)
 # Plan taper narrows inward; side root blends into main body.
 plan=ex_xy([(-r,-5.15-c),(1.2,-7.55-c),(1.2,7.55+c),(-r,5.15+c)],-.1,23.3)
 q=core.intersect(plan).clean();valid(q);return q
def parts(p):
 g=p.seam_gap/2;stock=box(-p.half_x,p.right_x,-p.half_y,p.half_y,0,p.h)
 side=box(g,p.right_x,-p.half_y,p.half_y,0,p.h).fuse(tongue(p)).intersect(stock).clean()
 center=box(-p.half_x,-g,-p.half_y,p.half_y,0,p.h).cut(tongue(p,True)).clean()
 # One X stop at lower outboard band; no broad coincident exterior face.
 xdatum=box(-g,g,-8.7,-7.9,2.2,5.2)
 center=center.fuse(xdatum).clean()
 # One lower 45 degree ramp datum, centered in an outboard Y band.
 # Preserve exact small nominal contact patch by restoring only center material
 # adjacent to the native side positive ramp, not by an unsupported horizontal ledge.
 rail=box(-8,0,p.datum_y-.42,p.datum_y+.42,6.0,8.0)
 diff=tongue(p,True).cut(tongue(p)).clean().intersect(rail).clean()
 diff=diff.intersect(box(-p.half_x,-g,-p.half_y,p.half_y,0,p.h)).clean()
 if diff.Solids():center=center.fuse(*diff.Solids()).clean()
 valid(center);valid(side)
 return center,side
def build(p):
 a,b=parts(p);h,sh,pi,g,bg,s,drv,heat=hardware(p)
 return a,b,dict(insert_missing=g.cut(b).Volume(),bearing_missing=bg.cut(a).Volume(),mate=ov(a,b))
if __name__=='__main__':
 for ang in [20,25,30]:
  for x in [-7.0,-7.25,-7.5,-7.75,-8.0]:
   for z in [6.4,6.6,6.8,7.0,7.2]:
    p=P(angle=ang,sx=x,sz=z)
    try:a,b,r=build(p)
    except Exception as e:print('BAD',ang,x,z,e);continue
    if max(r.values())<1e-5: print('PASS',ang,x,z,r,flush=True)
    elif max(r.values())<2.:print('NEAR',ang,x,z,r,flush=True)
