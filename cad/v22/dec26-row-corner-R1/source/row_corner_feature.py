"""Reusable native source-axis R1-style relief, with exact circular tangent
arc cross sections and deliberate roof-preserving taper. No donor geometry."""
from dataclasses import dataclass
import math
import cadquery as cq
V=cq.Vector
@dataclass(frozen=True)
class RowCorner:
 x:float=116.2
 y:float=56.
 tube_radius:float=1.
 tube_center_z:float=.9
 wall_radius:float=1.
 overlap:float=.18
 # Z from original source underside; radius multiplier and inward shift.
 # R1 tangent arc through normal row wall, then close inside existing void.
 stations:tuple=((-0.04,1.,0.),(0.,1.,0.),(.3,1.,0.),(.6,1.,0.),(.9,1.,0.),(1.2,1.,0.),(1.4,.78,.04),(1.6,.52,.10),(1.75,.25,.18),(1.83,.07,.22))
 ruled:bool=True

def relief(p=RowCorner()):
 assert p.wall_radius>0 and p.overlap>0
 wires=[]
 for z,mul,shift in p.stations:
  w=math.sqrt(p.tube_radius**2-(z-p.tube_center_z)**2)
  r=p.wall_radius*mul;x=p.x+w-shift;y=p.y+w-shift;o=p.overlap
  a=V(x-o,y-o,z);b=V(x+r,y-o,z);c=V(x+r,y,z);d=V(x,y+r,z);e=V(x-o,y+r,z)
  mid=V(x+r-r/math.sqrt(2),y+r-r/math.sqrt(2),z)
  wires.append(cq.Wire.assembleEdges([cq.Edge.makeLine(a,b),cq.Edge.makeLine(b,c),cq.Edge.makeThreePointArc(c,mid,d),cq.Edge.makeLine(d,e),cq.Edge.makeLine(e,a)]))
 # Final station already lies inside native old void, no singular radius.
 s=cq.Solid.makeLoft(wires,ruled=p.ruled);assert s.isValid() and len(s.Solids())==1
 return s
