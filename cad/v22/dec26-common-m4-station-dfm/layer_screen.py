"""Conservative geometry-only 0.2mm upright layer support screen; not slicer proof."""
import vtk,numpy as np,json,sys
from vtk.util.numpy_support import vtk_to_numpy
from scipy.ndimage import distance_transform_edt,label
from pathlib import Path
def audit(path,xy=.05,layer=.2):
 r=vtk.vtkSTLReader();r.SetFileName(str(path));r.Update();pd=r.GetOutput();bx=pd.GetBounds()
 origin=(bx[0]+xy/2,bx[2]+xy/2,bx[4]+layer/2);dims=(int(np.ceil((bx[1]-bx[0])/xy)),int(np.ceil((bx[3]-bx[2])/xy)),int(np.ceil((bx[5]-bx[4])/layer)))
 sten=vtk.vtkPolyDataToImageStencil();sten.SetInputData(pd);sten.SetOutputOrigin(origin);sten.SetOutputSpacing(xy,xy,layer);sten.SetOutputWholeExtent(0,dims[0]-1,0,dims[1]-1,0,dims[2]-1);sten.Update()
 im=vtk.vtkImageStencilToImage();im.SetInputConnection(sten.GetOutputPort());im.SetInsideValue(1);im.SetOutsideValue(0);im.SetOutputScalarTypeToUnsignedChar();im.Update()
 occ=vtk_to_numpy(im.GetOutput().GetPointData().GetScalars()).reshape(dims[2],dims[1],dims[0]).astype(bool);rows=[]
 for i in range(1,len(occ)):
  if not occ[i-1].any():continue
  d=distance_transform_edt(~occ[i-1],sampling=(xy,xy));risk=(d>layer+1e-8)&occ[i]
  if not risk.any():continue
  labs,count=label(risk);regions=[]
  for j in range(1,count+1):
   m=labs==j;q=np.argwhere(m)
   if len(q)<3:continue
   z=q[np.argmax(d[m])];regions.append(dict(area=len(q)*xy**2,growth=float(d[m].max()),xy=[float(origin[0]+z[1]*xy),float(origin[1]+z[0]*xy)],span=[float((q[:,1].max()-q[:,1].min()+1)*xy),float((q[:,0].max()-q[:,0].min()+1)*xy)]))
  rows.append(dict(z=origin[2]+i*layer,area=float(risk.sum()*xy**2),growth=float(d[risk].max()),regions=sorted(regions,key=lambda q:q['area'],reverse=True)[:5]))
 v=vtk_to_numpy(pd.GetPoints().GetData());cells=vtk_to_numpy(pd.GetPolys().GetConnectivityArray()).reshape(-1,3);t=v[cells];norm=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);aa=np.linalg.norm(norm,axis=1)/2;nz=norm[:,2]/np.maximum(2*aa,1e-20);down=(nz<-.999)&(t[:,:,2].mean(1)>.01)
 return dict(name=Path(path).name,xy=xy,layer=layer,max_growth=max(r['growth'] for r in rows),horizontal_down_area=float(aa[down].sum()),risk_layers=len(rows),largest_growth=sorted(rows,key=lambda r:r['growth'],reverse=True)[:5],largest_area=sorted(rows,key=lambda r:r['area'],reverse=True)[:5])
if __name__=='__main__':
 paths=[Path(a) for a in sys.argv[1:]] if len(sys.argv)>1 else [Path('out')/(n+'-'+q+'-ZUP.stl')for n in ['source-macro-station','rooted-extended-station']for q in ['plate','case']]
 for p in paths:
  r=audit(p);(p.parent/(p.stem+'-layer-screen.json')).write_text(json.dumps(r,indent=2));print(p.name,r,flush=True)
