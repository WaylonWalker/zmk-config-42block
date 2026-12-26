"""Analytic native original-shaped broad plate boss benchmark, no imported surfaces.
Original plate dimension audit provided cone/cylinder radii, axes, heights and angles.
Editable straight revolved profiles and true R.2 tangent arcs; original screw pocket,
NOT new M4 mechanical release. Separate M4 bore adaptation retains boss body.
"""
from dataclasses import dataclass,replace,asdict
from math import atan2,tan,pi,sin,cos,hypot,radians
import numpy as np,cadquery as cq
from case_outer import Outer,outline
V=cq.Vector
@dataclass(frozen=True)
class Boss:
 outside_r:float=5.5
 height:float=5.5
 top_r:float=3.8
 base_bevel:float=.25
 fillet:float=.2
 lower_bore_r:float=3.75
 bore_shoulder_z:float=1.6
 bore_taper_a:float=.6
 bore_taper_b:float=1.875
 bore_taper_b_reference_z:float=2.
 bore_top_r:float=2.25
 bore_top_angle_deg:float=6.
 base_thickness:float=3.
 bottom_chamfer:float=.5
@dataclass(frozen=True)
class Plate:
 thickness:float=3.
 outer_half_width:float=144.5
 outer_edge_chamfer:float=.5
 split_x:float=-35.005
 split_gap:float=.01
 boss_front_x:float=129.5
 boss_front_y:float=-93.
 boss_rear_x:float=136.5
 boss_rear_y:float=63.
 center_x:float=0.
 center_y:float=-4.
def valid(s):assert s.isValid() and len(s.Solids())==1;return s
def norm(v):return float(np.linalg.norm(v))
def unit(v):return v/norm(v)
def vec(v):return V(float(v[0]),0,float(v[1]))
def revolve(points,radii):
 pts=[np.array(q,dtype=float) for q in points];a=[];b=[];arcs=[]
 for i,q in enumerate(pts):
  r=radii.get(i,0.)
  if not r:a.append(q);b.append(q);arcs.append(None);continue
  u=unit(q-pts[i-1]);v=unit(pts[(i+1)%len(pts)]-q);theta=atan2(u[0]*v[1]-u[1]*v[0],u@v);t=r*tan(abs(theta)/2);h=q-u*t;e=q+v*t;sign=1 if theta>0 else -1
  c=h+np.array([-u[1],u[0]])*r*sign;m=c+np.array([cos(theta/2)*(h-c)[0]-sin(theta/2)*(h-c)[1],sin(theta/2)*(h-c)[0]+cos(theta/2)*(h-c)[1]])
  assert abs(norm(e-c)-r)<1e-8
  a.append(h);b.append(e);arcs.append(cq.Edge.makeThreePointArc(vec(h),vec(m),vec(e)))
 es=[]
 for i in range(len(pts)):
  if norm(a[i]-b[i-1])>1e-8:
   assert (a[i]-b[i-1])@unit(pts[i]-pts[i-1])>-1e-8
   es.append(cq.Edge.makeLine(vec(b[i-1]),vec(a[i])))
  if arcs[i]:es.append(arcs[i])
 w=cq.Wire.assembleEdges(es);assert w.isValid() and w.IsClosed()
 return valid(cq.Solid.revolve(w,[],360,V(0,0,0),V(0,0,1)))
def positive(p=Boss()):
 r=p.outside_r;h=p.height;rr=p.top_r;z=h-r+rr
 # Local disk is fully contained in global plate after union; root R.2 joins actual top.
 pts=[(0,-.3),(r+1.5,-.3),(r+1.5,0),(r+p.base_bevel,0),(r,p.base_bevel),(r,z),(rr,h),(0,h)]
 return revolve(pts,{i:p.fillet for i in [3,4,5,6]})
def original_hole(p=Boss()):
 r=p.lower_bore_r;a=p.bore_taper_a;b=p.bore_taper_b;z0=p.bore_shoulder_z;z1=p.bore_taper_b_reference_z;h=p.height;t=tan(radians(p.bore_top_angle_deg));r0=p.bore_top_r
 # Intersection of source counterbore cone generators, not sampled mesh fitting.
 zA=(b*z1-a*z0)/(b-a);rA=r-a*(zA-z0)
 zB=(r+b*z1-r0-t*h)/(b-t);rB=r0+t*(h-zB)
 base=-p.base_thickness;zC=base+p.bottom_chamfer
 pts=[(0,base-.2),(r+p.bottom_chamfer+.2,base-.2),(r,zC),(r,z0),(rA,zA),(rB,zB),(r0,h),(r0+1.,h),(r0+1.,h+.4),(0,h+.4)]
 return revolve(pts,{5:p.fillet,6:p.fillet})
def plate_stock(p=Plate()):
 s=cq.Workplane('XY').polyline(outline(Outer(half_width=p.outer_half_width,wrist_center_x=p.outer_half_width-45.))).close().extrude(-p.thickness).edges('|Z').fillet(Outer().outside_corner_radius).val();assert s.isValid()
 # Chamfer continuous outer perimeter before native seam split; split faces sharp.
 es=[e for e in s.Edges() if e.BoundingBox().zlen<1e-8 and (abs(e.Center().z)<1e-8 or abs(e.Center().z+p.thickness)<1e-8)]
 return valid(s.chamfer(p.outer_edge_chamfer,None,es))
def split(s,p):
 x=p.split_x;g=p.split_gap/2;t=p.thickness
 a=cq.Solid.makeBox(500,500,t+20,V(x-g-500,-250,-t-10));b=cq.Solid.makeBox(500,500,t+20,V(x+g,-250,-t-10));return valid(s.intersect(a).clean()),valid(s.intersect(b).clean())
def centers(p=Plate()):return [(s*x,y) for s in (-1,1) for x,y in [(p.boss_front_x,p.boss_front_y),(p.boss_rear_x,p.boss_rear_y)]]+[(p.center_x,p.center_y)]
def build(p=Plate(),bp=Boss()):
 s=plate_stock(p);pos=positive(bp);hole=original_hole(bp)
 for x,y in centers(p):s=valid(s.fuse(pos.translate((x,y,0))).clean());s=valid(s.cut(hole.translate((x,y,0))).clean())
 return split(s,p)
if __name__=='__main__':
 from pathlib import Path
 import json
 out=Path('out');out.mkdir(exist_ok=True)
 for n,s in [('boss-positive',positive()),('boss-negative',original_hole())]+[(f'plate-{i}',s) for i,s in enumerate(build())]:
  print(n,s.Volume(),len(s.Faces()),flush=True);cq.exporters.export(s,str(out/(n+'.step')));cq.exporters.export(s,str(out/(n+'.stl')),tolerance=.025,angularTolerance=.1)
