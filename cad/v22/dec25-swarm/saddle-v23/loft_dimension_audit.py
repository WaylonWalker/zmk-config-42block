"""Analytic section dimension comparison; never used by generator."""
import cadquery as cq,math,json
from OCP.BRepAlgoAPI import BRepAlgoAPI_Section
from OCP.gp import gp_Pln,gp_Pnt,gp_Dir
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeFace
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
from OCP.gp import gp_Lin
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeEdge
def section(s,z):
 p=gp_Pln(gp_Pnt(0,0,z),gp_Dir(0,0,1))
 op=BRepAlgoAPI_Section(s.wrapped,p);op.Build();return cq.Shape.cast(op.Shape())
def ray_value(sec,theta,z):
 # Intersect section with actual geometric radial straight line.
 t=math.radians(theta)
 line=cq.Edge.makeLine((0,0,z),(15*math.cos(t),15*math.sin(t),z))
 op=BRepAlgoAPI_Section(sec.wrapped,line.wrapped);op.Build()
 sh=cq.Shape.cast(op.Shape());vs=sh.Vertices()
 return max(math.hypot(v.Center().x,v.Center().y) for v in vs)
r=cq.importers.importStep('mx-cap-saddle-non-print.step').solids().val()
a=cq.importers.importStep('native-saddle-r6-r1.step').solids().val()
out=[]
for z in [-1.5,-1.,0,1,2,3,4]:
 row={'z':z}
 for name,s in [('ref',r),('native',a)]:
  sec=section(s,z)
  values=[ray_value(sec,theta,z) for theta in [0,15,30,45]]
  h=values[0];radius=(h-values[-1]/math.sqrt(2))/(1-1/math.sqrt(2))
  row[name]={'half_width':h,'diag_effective_corner_r':radius,'rays':values}
 print(row,flush=True);out.append(row)
open('loft-dimension-audit.json','w').write(json.dumps(out,indent=2))
