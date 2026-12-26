"""Independent full negative comparison; sampled, not a Boolean certificate."""
import sys,json,numpy as np,vtk
from pathlib import Path
from vtk.util.numpy_support import vtk_to_numpy
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'experiments'))
from compare_caps import load,compare
r,t,l,p=load('key-tool-hot-swap.step');a,u,k,q=load('native-negative-experiment.step')
def occ(pd,spacing):
 origin=(-12+spacing/2,-18+spacing/2,-7+spacing/2);dims=tuple(round(x/spacing) for x in [24,31,36])
 sten=vtk.vtkPolyDataToImageStencil();sten.SetInputData(pd);sten.SetOutputOrigin(origin);sten.SetOutputSpacing(spacing,spacing,spacing);sten.SetOutputWholeExtent(0,dims[0]-1,0,dims[1]-1,0,dims[2]-1);sten.Update()
 im=vtk.vtkImageStencilToImage();im.SetInputConnection(sten.GetOutputPort());im.SetInsideValue(1);im.SetOutsideValue(0);im.SetOutputScalarTypeToUnsignedChar();im.Update();arr=vtk_to_numpy(im.GetOutput().GetPointData().GetScalars()).astype(bool).reshape((dims[2],dims[1],dims[0]))
 return arr,origin[2]+np.arange(dims[2])*spacing
out={'reference':r,'candidate':a,'reference_to_candidate':compare(t,k,345),'candidate_to_reference':compare(u,l,456),'sampled_voxels':[]}
for spacing in [.1,.05]:
 x,z=occ(p,spacing);y,_=occ(q,spacing)
 for region,mask in [('entire',np.ones(len(z),dtype=bool)),('lower',z<3.35)]:
  xx=x[mask];yy=y[mask];v=spacing**3;row={'region':region,'spacing_mm':spacing,'ref_mm3':float(xx.sum()*v),'candidate_mm3':float(yy.sum()*v),'missing_mm3':float((xx&~yy).sum()*v),'extra_mm3':float((yy&~xx).sum()*v)}
  row['symmetric_difference_pct']=100*(row['extra_mm3']+row['missing_mm3'])/row['ref_mm3'];out['sampled_voxels'].append(row);print(row,flush=True)
print(json.dumps(out,indent=2),flush=True);Path('native-negative-sampled-audit.json').write_text(json.dumps(out,indent=2)+'\n')
