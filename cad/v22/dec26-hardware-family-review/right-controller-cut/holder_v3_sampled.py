import numpy as np,vtk,json
from pathlib import Path
from vtk.util.numpy_support import vtk_to_numpy
from compare_caps import load,compare
def occ(pd,sp,z0,z1):
 origin=(-63+sp/2,-18+sp/2,z0+sp/2);dims=(round(64/sp),round(36/sp),round((z1-z0)/sp))
 st=vtk.vtkPolyDataToImageStencil();st.SetInputData(pd);st.SetOutputOrigin(origin);st.SetOutputSpacing(sp,sp,sp);st.SetOutputWholeExtent(0,dims[0]-1,0,dims[1]-1,0,dims[2]-1);st.Update()
 im=vtk.vtkImageStencilToImage();im.SetInputConnection(st.GetOutputPort());im.SetInsideValue(1);im.SetOutsideValue(0);im.SetOutputScalarTypeToUnsignedChar();im.Update();return vtk_to_numpy(im.GetOutput().GetPointData().GetScalars()).astype(bool)
r,t,l,p=load('../center-hardware/private-audit/nrf-micro-holder-v3.step')
rows={}
for k in ['True']:
 if not Path('holder-v3-'+k+'.step').exists():continue
 a,u,m,q=load('holder-v3-'+k+'.step');o={'reference':r,'candidate':a,'reference_to_candidate':compare(t,m,42),'candidate_to_reference':compare(u,l,43),'voxels':[]}
 for sp in [.1,.05]:
  counts=np.zeros(4,dtype=np.int64)
  for z0,z1 in zip(range(-4,15,2),range(-2,17,2)):
   x=occ(p,sp,z0,z1);y=occ(q,sp,z0,z1);counts+=np.array([x.sum(),y.sum(),(x&~y).sum(),(y&~x).sum()])
  row=dict(spacing=sp,reference_mm3=float(counts[0]*sp**3),candidate_mm3=float(counts[1]*sp**3),missing_mm3=float(counts[2]*sp**3),extra_mm3=float(counts[3]*sp**3),unsigned_pct=100*float(counts[2]+counts[3])/float(counts[0]))
  o['voxels'].append(row);print(k,row,flush=True)
 print(k,o['reference_to_candidate'],o['candidate_to_reference'],flush=True);rows[k]=o;Path('holder-v3-sampled-audit.json').write_text(json.dumps(rows,indent=2))
