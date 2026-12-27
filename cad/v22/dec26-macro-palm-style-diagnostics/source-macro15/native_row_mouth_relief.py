"""Separate proposed lower-only native row wire access relief. Existing shallow
round channel remains all upper geometry; only narrow underside lip relieved.
No negative cutter change. Source-local tests first, full integration optional.
"""
from narrow_merged import *
@dataclass(frozen=True)
class Mouth:
 width:float=1.6
 depth:float=1.25
 wire_d:float=.8

def row_relief(y,p=Narrow(),m=Mouth()):
 yy=y+(12 if y==30 else p.row_y_offset)
 return roof_prism(p.row_side_x-.5,45.5,yy,0,m.width,m.depth)
def branch_relief(x,y,p=Narrow(),m=Mouth()):
 p0=replace(p,row_y_offset=12.) if y==30 else p
 return roof_prism(y+6,y+p0.row_y_offset+.6,0,0,m.width,m.depth).rotate((0,0,0),(0,0,1),90).translate((x+p.row_branch_x,0,0))
def sample_insertion_x(x0,x1,y):
 # Actual nominal swept insertion envelope from underside up to z=.4,
 # clipped to material side. Box is swept center strip + upper semicircle.
 r=.4;a=tube((x0,y,.4),(x1,y,.4),r);b=cq.Solid.makeBox(x1-x0,2*r,.8,V(x0,y-r,-.4));return valid(fuse(a,b).clean(),'nominal .8 wire underside installation envelope')
