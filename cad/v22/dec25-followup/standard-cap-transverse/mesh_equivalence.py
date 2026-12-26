"""Independent mesh equivalence comparison; does not alter exported mesh.
Avoids costly unstable OCP adaptive numerical integration of transverse shell.
"""
import sys,json,numpy as np,vtk
from pathlib import Path
from vtk.util.numpy_support import vtk_to_numpy
from compare_caps import compare,occupancy
def load(fn):
 r=vtk.vtkSTLReader();r.SetFileName(fn);r.Update();pd=r.GetOutput()
 tri=vtk_to_numpy(pd.GetPoints().GetData())[vtk_to_numpy(pd.GetPolys().GetConnectivityArray()).reshape(-1,3)].astype(float)
 loc=vtk.vtkStaticCellLocator();loc.SetDataSet(pd);loc.BuildLocator()
 vol=float(np.einsum('ij,ij->i',tri[:,0],np.cross(tri[:,1],tri[:,2])).sum()/6)
 return pd,tri,loc,dict(volume_mm3=vol,bbox=list(pd.GetBounds()),triangles=len(tri))
a,t,l,m=load(sys.argv[1]);b,u,k,n=load(sys.argv[2])
r={'a':m,'b':n,'a_to_b':compare(t,k,121),'b_to_a':compare(u,l,234),'occupancy':[]}
for spacing in [.1,.05]:
 x=occupancy(a,spacing);y=occupancy(b,spacing);v=spacing**3
 r['occupancy'].append({'spacing':spacing,'a_mm3':float(x.sum()*v),'b_mm3':float(y.sum()*v),'missing_mm3':float((x&~y).sum()*v),'extra_mm3':float((y&~x).sum()*v),'mismatch_mm3':float((x^y).sum()*v)})
print(json.dumps(r,indent=2));Path(sys.argv[3]).write_text(json.dumps(r,indent=2))
