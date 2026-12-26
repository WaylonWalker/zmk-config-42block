"""Compare two independently generated native STL meshes (audit only, no repairs)."""
import argparse,json,math,numpy as np,vtk
from pathlib import Path
from vtk.util.numpy_support import vtk_to_numpy
def read(path):
 r=vtk.vtkSTLReader();r.SetFileName(str(Path(path).resolve()));r.Update();return r.GetOutput()
def dist(a,b):
 loc=vtk.vtkStaticCellLocator();loc.SetDataSet(b);loc.BuildLocator()
 pts=vtk_to_numpy(a.GetPoints().GetData());values=[]
 for p in pts:
  c=[0.,0.,0.];cell=vtk.mutable(0);sub=vtk.mutable(0);d=vtk.mutable(0.)
  loc.FindClosestPoint(p,c,cell,sub,d);values.append(math.sqrt(float(d)))
 return {"vertices":len(values),"p95_mm":float(np.percentile(values,95)),"max_mm":max(values),"mean_mm":float(np.mean(values))}
if __name__=="__main__":
 a=argparse.ArgumentParser();a.add_argument("generated_a");a.add_argument("generated_b");args=a.parse_args();x,y=read(args.generated_a),read(args.generated_b)
 print(json.dumps({"a_to_b":dist(x,y),"b_to_a":dist(y,x),"scope":"vertex-to-nearest triangle distances; not a full exact certificate"},indent=2))
