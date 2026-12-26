"""Independent sampled/voxel power geometry audit (whole Boolean may be invalid)."""
import json
from pathlib import Path
import numpy as np,vtk
from vtk.util.numpy_support import vtk_to_numpy
from compare_caps import load,compare
def occ(pd,sp):
 origin=(-9+sp/2,-1+sp/2,-6+sp/2);dims=tuple(round(x/sp) for x in [18,20,12])
 st=vtk.vtkPolyDataToImageStencil();st.SetInputData(pd);st.SetOutputOrigin(origin);st.SetOutputSpacing(sp,sp,sp);st.SetOutputWholeExtent(0,dims[0]-1,0,dims[1]-1,0,dims[2]-1);st.Update()
 im=vtk.vtkImageStencilToImage();im.SetInputConnection(st.GetOutputPort());im.SetInsideValue(1);im.SetOutsideValue(0);im.SetOutputScalarTypeToUnsignedChar();im.Update();return vtk_to_numpy(im.GetOutput().GetPointData().GetScalars()).astype(bool)
r,t,l,p=load('../center-hardware/private-audit/power-switch-tool.step')
rows={}
for kind in ['False','True']:
 a,u,k,q=load('power-v2-'+kind+'.step')
 o={'reference':r,'candidate':a,'reference_to_candidate':compare(t,k,42),'candidate_to_reference':compare(u,l,43),'sampled_voxels':[]}
 for sp in [.1,.05]:
  x=occ(p,sp);y=occ(q,sp);v=sp**3
  row=dict(spacing_mm=sp,ref_mm3=float(x.sum()*v),candidate_mm3=float(y.sum()*v),missing_mm3=float((x&~y).sum()*v),extra_mm3=float((y&~x).sum()*v),unsigned_pct=100*float((x^y).sum())/float(x.sum()))
  o['sampled_voxels'].append(row);print(kind,row,flush=True)
 rows[kind]=o;print(kind,o['reference_to_candidate'],o['candidate_to_reference'],flush=True);Path('power-v2-sampled-audit.json').write_text(json.dumps(rows,indent=2))
