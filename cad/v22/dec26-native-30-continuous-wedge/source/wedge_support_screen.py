"""Actual raw native wedge desk-down geometric layer support audit.
0.2mm layer, 0.25mm raster (45-degree + half-pixel guard), not slicer proof.
Vectorized two-axis actual previous layer anchor spans; analytic triangle
down-facing normals supplementary. No mesh editing."""
import vtk,numpy as np,json,sys
from vtk.util.numpy_support import vtk_to_numpy
from scipy.ndimage import distance_transform_edt,label
from pathlib import Path
def spans(p,xy):
 x=np.arange(p.shape[1],dtype=float)[None,:];x=np.broadcast_to(x,p.shape)
 l=np.maximum.accumulate(np.where(p,x,-np.inf),axis=1);r=np.minimum.accumulate(np.where(p,x,np.inf)[:,::-1],axis=1)[:,::-1]
 a=np.where(np.isfinite(l)&np.isfinite(r),(r-l-1)*xy,np.inf);a[p]=0
 return a
def audit(path,xy=.25,layer=.2):
 r=vtk.vtkSTLReader();r.SetFileName(str(path));r.Update();pd=r.GetOutput();bx=pd.GetBounds()
 origin=(bx[0]+xy/2,bx[2]+xy/2,bx[4]+layer/2+.00013);dims=(int(np.ceil((bx[1]-bx[0])/xy)),int(np.ceil((bx[3]-bx[2])/xy)),int(np.ceil((bx[5]-bx[4])/layer)))
 sten=vtk.vtkPolyDataToImageStencil();sten.SetInputData(pd);sten.SetOutputOrigin(origin);sten.SetOutputSpacing(xy,xy,layer);sten.SetOutputWholeExtent(0,dims[0]-1,0,dims[1]-1,0,dims[2]-1);sten.Update()
 im=vtk.vtkImageStencilToImage();im.SetInputConnection(sten.GetOutputPort());im.SetInsideValue(1);im.SetOutsideValue(0);im.SetOutputScalarTypeToUnsignedChar();im.Update()
 occ=vtk_to_numpy(im.GetOutput().GetPointData().GetScalars()).reshape(dims[2],dims[1],dims[0]).astype(bool);rows=[]
 for i in range(1,len(occ)):
  prev=occ[i-1]
  if not prev.any() or not occ[i].any():continue
  d=distance_transform_edt(~prev,sampling=(xy,xy));risk=(d>layer+xy/2)&occ[i]
  if not risk.any():continue
  span=np.minimum(spans(prev,xy),spans(prev.T,xy).T);bounded=risk&np.isfinite(span);unbound=risk&~np.isfinite(span);labs,n=label(unbound);largest=(np.bincount(labs.ravel())[1:].max()*xy*xy) if n else 0
  p=np.argwhere(risk);mx=p[np.argmax(d[risk])];rows.append({'z':float(origin[2]+i*layer),'risk_area_mm2':float(risk.sum()*xy*xy),'max_layer_growth_mm':float(d[risk].max()),'bounded_shortest_xy_span_mm':float(span[bounded].max())if bounded.any()else 0,'unbounded_xy_area_mm2':float(unbound.sum()*xy*xy),'largest_unbounded_xy_patch_mm2':float(largest),'max_growth_xy_mm':[float(origin[0]+mx[1]*xy),float(origin[1]+mx[0]*xy)]})
 v=vtk_to_numpy(pd.GetPoints().GetData());cells=vtk_to_numpy(pd.GetPolys().GetConnectivityArray()).reshape(-1,3);t=v[cells];nn=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);area=np.linalg.norm(nn,axis=1)/2;raw_nz=nn[:,2]/np.maximum(2*area,1e-20);z=t[:,:,2].mean(1)
 down=(raw_nz < -np.cos(np.radians(45.1))) & (z>.05)
 horiz=(raw_nz<-.999)&(z>.05)
 loc=t[down].reshape(-1,3)
 return {'scope':'actual raw desk-down geometry-only support screen, no slicer/material/print claim','sampling':{'xy_pixel_mm':xy,'layer_mm':layer,'guard_growth_mm':layer+xy/2},'layers':len(occ),'risk_layers':len(rows),'max_growth_mm':max((q['max_layer_growth_mm']for q in rows),default=0),'max_shortest_xy_bridge_mm':max((q['bounded_shortest_xy_span_mm']for q in rows),default=0),'max_unbounded_xy_patch_mm2':max((q['largest_unbounded_xy_patch_mm2']for q in rows),default=0),'worst_layers_by_growth':sorted(rows,key=lambda q:q['max_layer_growth_mm'],reverse=True)[:10],'worst_layers_by_unbounded':sorted(rows,key=lambda q:q['largest_unbounded_xy_patch_mm2'],reverse=True)[:10],'total_downfacing_more_than45deg_area_mm2':float(area[down].sum()),'horizontal_downfacing_above_bed_area_mm2':float(area[horiz].sum()),'downfacing_region_bbox':[float(v) for v in [*loc.min(0),*loc.max(0)]]if len(loc)else None}
if __name__=='__main__':
 p=Path(sys.argv[1]);r=audit(p);p.with_name('wedge-support-screen.json').write_text(json.dumps(r,indent=2));print(json.dumps(r,indent=2),flush=True)
