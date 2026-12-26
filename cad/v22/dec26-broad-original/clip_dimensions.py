"""Read-only analytic source plate clip pocket surfaces, dimensions only."""
import cadquery as cq,json,sys
from OCP.BRepAdaptor import BRepAdaptor_Surface
r=cq.importers.importStep(sys.argv[1]).solids().vals()[3]
rows=[]
for i,f in enumerate(r.Faces()):
 b=f.BoundingBox();ifslot=b.xmin>-35.1 and b.xmax<-28 and b.ymin>-2.6 and b.ymax<2.6 and b.zmax<=1e-6
 if not ifslot:continue
 ad=BRepAdaptor_Surface(f.wrapped);t=f.geomType();d=dict(idx=i,type=t,bbox=[b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax],parameters=[ad.FirstUParameter(),ad.LastUParameter(),ad.FirstVParameter(),ad.LastVParameter()]);
 def datum(c):return dict(center=[c.Location().X(),c.Location().Y(),c.Location().Z()],axis=[c.Axis().Direction().X(),c.Axis().Direction().Y(),c.Axis().Direction().Z()])
 if t=='TORUS':
  c=ad.Torus();d.update(datum(c),major=c.MajorRadius(),minor=c.MinorRadius())
 if t=='CYLINDER':
  c=ad.Cylinder();d.update(datum(c),radius=c.Radius())
 if t=='CONE':
  c=ad.Cone();d.update(datum(c),radius=c.RefRadius(),angle=c.SemiAngle())
 rows.append(d)
print(json.dumps(rows,indent=2));open('clip-dimensions.json','w').write(json.dumps(rows,indent=2))
