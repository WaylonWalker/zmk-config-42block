"""Isolated native generic determinate M4 draw-in coupon V3.
Long 45° ramps are relieved; localized orthogonal 3-2-1 datum contacts.
Same M4x8, polar45° and azimuth20° to bias Y. No full case imports.
"""
import cadquery as cq,math,json
from dataclasses import dataclass,asdict,replace
from pathlib import Path
V=cq.Vector
@dataclass(frozen=True)
class P:
 angle:float=45.;yaw:float=20.;sx:float=-7.50;sy:float=-.95;sz:float=5.8
 grip:float=4.;insert_len:float=4.;insert_od:float=6.3;tip_extra:float=1.4
 head_r:float=3.61;head_h:float=4.;access_r:float=4.45;shaft_r:float=2.85;pilot_r:float=2.8
 insert_wall:float=1.35;driver_r:float=1.7321
 clearance:float=.25;reach:float=9.95;h:float=23.;half_x:float=22.5;right_x:float=12.;half_y:float=9.
 seam_gap:float=.10;zpad_width:float=.80;xstop_z:float=9.4;y_relief:float=.35;x_tune:float=0.;z_tune:float=0.
 @property
 def n(self):
  a,b=map(math.radians,(self.angle,self.yaw));return V(math.sin(a)*math.cos(b),math.sin(a)*math.sin(b),math.cos(a))
 @property
 def u(self):
  a,b=map(math.radians,(self.angle,self.yaw));return V(math.cos(a)*math.cos(b),math.cos(a)*math.sin(b),-math.sin(a))
 @property
 def v(self):return self.n.cross(self.u)
 @property
 def s(self):return V(self.sx,self.sy,self.sz)
def box(x0,x1,y0,y1,z0,z1):return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0))
def ex_xz(pts,y0,y1):
 w=cq.Wire.makePolygon([V(x,y0,z) for x,z in pts]+[V(pts[0][0],y0,pts[0][1])]);return cq.Solid.extrudeLinear(cq.Face.makeFromWires(w),V(0,y1-y0,0))
def ex_xy(pts,z0,z1):
 w=cq.Wire.makePolygon([V(x,y,z0) for x,y in pts]+[V(pts[0][0],pts[0][1],z0)]);return cq.Solid.extrudeLinear(cq.Face.makeFromWires(w),V(0,0,z1-z0))
def valid(q):assert q.isValid() and len(q.Solids())==1
def ov(a,b):return a.intersect(b).Volume()
def cyl(p,t0,t1,r,off=V(0,0,0),axis=None):
 n=p.n if axis is None else axis
 return cq.Solid.makeCylinder(r,t1-t0,p.s+n*t0+off,n)
def hardware(p,off=V(0,0,0)):
 access=cyl(p,-24,0,p.access_r);shaft=cyl(p,-.04,p.grip+.05,p.shaft_r)
 t=p.grip+p.insert_len+p.tip_extra;end=p.s+p.n*t
 roof=cq.Solid.makeLoft([cq.Wire.makeCircle(p.pilot_r,end,p.n),cq.Wire.makeCircle(.05,end+V(0,0,4.35),V(0,0,1))],ruled=True)
 # Shaft entry on the SIDE is locally open toward the relieved mating region.
 # It ends at actual insert start; full 1.4mm straight pilot behind insert.
 pilot=cyl(p,p.grip-.05,t,p.pilot_r).fuse(roof,cyl(p,-14,p.grip,3.25)).clean()
 g=cyl(p,p.grip,p.grip+p.insert_len,p.insert_od/2+p.insert_wall)
 bg=cyl(p,0,.6,p.access_r+.10)
 s=cyl(p,-p.head_h,0,p.head_r,off).fuse(cyl(p,0,8,2,off)).clean()
 drv=cyl(p,-30,-p.head_h+.08,p.driver_r,off)
 heater=cyl(p,p.grip-14,p.grip,p.insert_od/2+0.05,off)
 return access,shaft,pilot,g,bg,s,drv,heater
def tongue(p,clear=False):
 c=p.clearance if clear else 0.;r=p.reach+c;g=p.seam_gap/2
 pts=[(g-c,0),(g-c,2),(-r,12),(-r,15),(-r+8,23.2),(1.2,23.2),(1.2,0)]
 core=ex_xz(pts,-8-c,8+c)
 plan=ex_xy([(-r,-5.15-c),(1.2,-7.55-c),(1.2,7.55+c),(-r,5.15+c)],-.1,23.3)
 q=core.intersect(plan).clean();valid(q);return q
def guide(p,clear=False):
 # One hard negative-Y locating plane; opposite side relief and tapered entry.
 c=p.clearance if clear else 0.;r=p.y_relief if clear else 0.
 x0=-3.2-c;x1=-2.5-c;x2=.6
 xz=[(.05-c,1.5-c),(x0,5.0-c),(x0,8.5+c),(.05-c,12+c),(x2,12+c),(x2,1.5-c)]
 # Hard negative face is exactly y=-7.45 along land; opposite +Y flank
 # generously relieved on the center receiver. Nose chamfer acts lead-in.
 yc=p.clearance if clear else 0.
 xy=[(x0,-7.10-yc),(x1,-7.45-yc),(x2,-7.45-yc),(x2,-6.35+r),(x1,-6.35+r),(x0,-6.70+r)]
 q=ex_xz(xz,-7.8,-5.8).intersect(ex_xy(xy,1,13)).clean();valid(q);return q
def datum_defs(p):
 # Distinct x/y locations: three noncollinear normal-Z stops.
 # (z, y-low, y-high)
 zvals=[(4.6,-6.15,-4.35),(4.6,4.35,6.15),(9.5,-5.35,-4.35)]
 zs=[]
 for z,y0,y1 in zvals:
  xD=p.seam_gap/2+2-z;xs=(xD-p.zpad_width,xD)
  zs.append((z,y0,y1,*xs))
 # Two normal-X stops outside the tapered main tongue.
 xp=[(-8.85,-7.95),(7.95,8.85)]
 return zs,xp
def parts(p):
 gap=p.seam_gap/2;stock=box(-p.half_x,p.right_x,-p.half_y,p.half_y,0,p.h)
 side0=box(gap,p.right_x,-p.half_y,p.half_y,0,p.h).fuse(tongue(p),guide(p)).intersect(stock).clean()
 recv=tongue(p,True).fuse(guide(p,True)).clean()
 center0=box(-p.half_x,-gap,-p.half_y,p.half_y,0,p.h).cut(recv).clean()
 a,b=center0,side0;zs,xp=datum_defs(p)
 # Add only discrete horizontal lands. Side unsupported span in X is
 # datum width .8, supported from outer root; center counterpart restores
 # stock up to z datum with no lower unsupported ledge.
 for z,y0,y1,x0,x1 in zs:
  sidepad=box(x0,x1+.35,y0,y1,z,z+p.zpad_width+.95)
  b=b.fuse(sidepad).clean()
  pocket=box(x0-p.clearance,x1+.35+p.clearance,y0-p.clearance,y1+p.clearance,z,z+p.zpad_width+1.3+p.clearance)
  a=a.cut(pocket).clean().fuse(box(x0,x1-.10,y0,y1,z-1.15,z+p.z_tune)).clean()
 # One isolated normal-Y datum land, not a duplicated broad locator wall.
 # Center negative-Y receiving flank is otherwise relieved.
 a=a.fuse(box(-2.0,-.65,-7.45-p.clearance-.10,-7.45,5.8,7.6)).clean()
 for y0,y1 in xp:a=a.fuse(box(-gap,gap+p.x_tune,y0,y1,p.xstop_z-1.55,p.xstop_z+1.55)).clean()
 valid(a);valid(b)
 return a,b
def build(p):
 a,b=parts(p);h,sh,pi,g,bg,s,drv,heater=hardware(p)
 return a,b,dict(insert_missing=g.cut(b).Volume(),bearing_missing=bg.cut(a).Volume(),mate=ov(a,b))
if __name__=='__main__':
 for x in [-8.1,-7.9,-7.7,-7.5,-7.3]:
  p=P(sx=x);a,b,r=build(p);h,sh,pi,g,bg,s,drv,heat=hardware(p);aa=a.cut(h,sh).clean();bb=b.cut(pi).clean()
  print(x,r,'fit',ov(aa,bb),ov(s,aa),ov(s,bb),ov(drv,aa),ov(heat,bb),len(aa.Solids()),len(bb.Solids()),flush=True)
