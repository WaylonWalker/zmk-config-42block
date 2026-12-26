import cadquery as cq,json
from pathlib import Path
from OCP.BRepCheck import BRepCheck_Analyzer
a,b=(cq.importers.importStep(n).solids().val() for n in ['standard-v22-shell09.step','standard-v22-shell09-wide.step'])
def row(s,nominal):
 assert s.isValid() and len(s.Solids())==1
 # Mid-arm at x=1.4, z=0, away from corner and entry blends.
 x=1.4;z=0
 lo,hi=.4,1.1
 assert not s.isInside(cq.Vector(x,lo,z),1e-7) and s.isInside(cq.Vector(x,hi,z),1e-7)
 for i in range(36):
  y=(lo+hi)/2
  if s.isInside(cq.Vector(x,y,z),1e-7): hi=y
  else: lo=y
 width=lo+hi
 assert abs(width-nominal)<1e-4
 return {'nominal_width_mm':nominal,'measured_width_mm':width,'valid':True}
r={'baseline':row(a,1.42),'variant':row(b,1.52)}
print(json.dumps(r,indent=2));Path('parameter-test.json').write_text(json.dumps(r,indent=2)+'\n')
a.exportStl('standard-v22-shell09-review.stl',tolerance=.015,angularTolerance=.10,relative=False)
