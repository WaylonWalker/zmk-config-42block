"""Actual native BRep geometry inventory, no edits: source outer/well cylinder
radii, true planar chamfer face slopes, short native edges in top well band.
Tiny edges are reported for review, not automatically assumed printable or bad.
"""
import argparse,json,math
from pathlib import Path
import cadquery as cq
from OCP.BRepAdaptor import BRepAdaptor_Surface
from OCP.GeomAbs import GeomAbs_Cylinder,GeomAbs_Plane

def main():
 a=argparse.ArgumentParser();a.add_argument('step',type=Path);a.add_argument('--out',type=Path,required=True);k=a.parse_args();q=cq.importers.importStep(str(k.step));solids=q.solids().vals();assert len(solids)==1 and solids[0].isValid();s=solids[0];b=s.BoundingBox();cyl={};ch=[];ed=[]
 for f in s.Faces():
  a=BRepAdaptor_Surface(f.wrapped,True);bb=f.BoundingBox();typ=a.GetType()
  if typ==GeomAbs_Cylinder:
   c=a.Cylinder();d=c.Axis().Direction();r=c.Radius();ax=abs(d.Z());key=f'{r:.6g}mm__'+('vertical' if ax>.999999 else 'horizontal' if ax<1e-6 else 'oblique');cyl.setdefault(key,dict(faces=0,area_mm2=0.,top_well_faces=0));cyl[key]['faces']+=1;cyl[key]['area_mm2']+=f.Area();cyl[key]['top_well_faces']+=bool(bb.zmin>9.8 and bb.zmax>20)
  elif typ==GeomAbs_Plane:
   d=a.Plane().Axis().Direction();nz=abs(d.Z());angle=math.degrees(math.asin(min(1,nz)))
   if abs(angle-45)<.001:ch.append(dict(area_mm2=f.Area(),zrange=[bb.zmin,bb.zmax],center=list(f.Center().toTuple())))
 for e in s.Edges():
  bb=e.BoundingBox();l=e.Length()
  if bb.zmin>=9.8 and l<.5:ed.append(dict(length_mm=l,type=e.geomType(),center=list(e.Center().toTuple()),zrange=[bb.zmin,bb.zmax]))
 rep=dict(source=k.step.name,valid_one_native_solid=True,bounds_mm=[b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax],native_faces=len(s.Faces()),cylinder_radius_axis_inventory=cyl,planar_45_chamfer_faces=len(ch),planar_45_total_area_mm2=sum(x['area_mm2'] for x in ch),top_band_short_native_edge_count=len(ed),shortest_top_edges=sorted(ed,key=lambda x:x['length_mm'])[:30],scope='actual native geometric surface inventory; short edges may be true intersection seams and are not automatically knife edges; no physical strength or FDM clearance claim')
 k.out.write_text(json.dumps(rep,indent=2));print(json.dumps(rep),flush=True)
if __name__=='__main__':main()
