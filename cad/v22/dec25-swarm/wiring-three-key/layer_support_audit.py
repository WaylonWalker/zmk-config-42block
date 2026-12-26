"""Screen upright full negative coupon for horizontal growth per 0.2 mm layer.
A geometry-only conservative screen, not a slicer or physical proof."""
import json,sys
from pathlib import Path
import numpy as np
import vtk
from vtk.util.numpy_support import vtk_to_numpy
from scipy.ndimage import distance_transform_edt,label
def occupancy(path,step=.05,layer=.2):
    r=vtk.vtkSTLReader();r.SetFileName(str(path));r.Update();pd=r.GetOutput()
    bx=pd.GetBounds();origin=(bx[0]+step/2,bx[2]+step/2,bx[4]+.1)
    dims=(int(np.ceil((bx[1]-bx[0])/step)),int(np.ceil((bx[3]-bx[2])/step)),int(np.ceil((bx[5]-bx[4])/layer)))
    sten=vtk.vtkPolyDataToImageStencil();sten.SetInputData(pd);sten.SetOutputOrigin(origin);sten.SetOutputSpacing(step,step,layer);sten.SetOutputWholeExtent(0,dims[0]-1,0,dims[1]-1,0,dims[2]-1);sten.Update()
    im=vtk.vtkImageStencilToImage();im.SetInputConnection(sten.GetOutputPort());im.SetInsideValue(1);im.SetOutsideValue(0);im.SetOutputScalarTypeToUnsignedChar();im.Update()
    return vtk_to_numpy(im.GetOutput().GetPointData().GetScalars()).reshape(dims[2],dims[1],dims[0]).astype(bool),origin
def audit(path,xy=.05,layer=.2):
    occ,o=occupancy(path,xy,layer)
    # A point more than one layer height horizontally from prior material
    # is beyond the conservative 45-degree growth rule. This still may be
    # bridgeable or be supported by perimeter width, not a print fail.
    reports=[]
    for i in range(1,len(occ)):
        if not occ[i-1].any(): continue
        d=distance_transform_edt(~occ[i-1],sampling=(xy,xy))
        risk=(d>layer+1e-8)&occ[i]
        if not risk.any():continue
        labels,count=label(risk)
        biggest=[]
        for j in range(1,count+1):
            coords=np.argwhere(labels==j)
            if len(coords)<8:continue
            yy,xx=coords[np.argmax(d[labels==j])]
            biggest.append(dict(area_mm2=len(coords)*xy**2,max_growth_mm=float(d[yy,xx]),xy_mm=[float(o[0]+xx*xy),float(o[1]+yy*xy)],region_span_xy_mm=[float((coords[:,1].max()-coords[:,1].min()+1)*xy),float((coords[:,0].max()-coords[:,0].min()+1)*xy)]))
        biggest.sort(key=lambda a:a['area_mm2'],reverse=True)
        reports.append(dict(z_mm=o[2]+i*layer,original_z_mm=o[2]+i*layer,risk_area_mm2=float(risk.sum()*xy**2),max_growth_mm=float(d[risk].max()),largest_regions=biggest[:4]))
    reports.sort(key=lambda r:r['risk_area_mm2'],reverse=True)
    out=dict(path=Path(path).name,xy_resolution=xy,layer_height=layer,origin=o,printed_z_extent=occ.shape[0]*layer,risk_layers=len(reports),worst_area_layers=reports[:12],max_growth=max([r['max_growth_mm'] for r in reports],default=0))
    # Find actual triangles facing below, more than 45 degrees from vertical.
    reader=vtk.vtkSTLReader();reader.SetFileName(str(path));reader.Update();pd=reader.GetOutput()
    v=vtk_to_numpy(pd.GetPoints().GetData());cells=vtk_to_numpy(pd.GetPolys().GetConnectivityArray()).reshape(-1,3)
    t=v[cells];norm=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);aa=np.linalg.norm(norm,axis=1)/2;nz=norm[:,2]/np.maximum(2*aa,1e-20)
    downward=(nz<-2**-.5)&(t[:,:,2].mean(1)>.01)
    horizontal=(nz<-.999)&(t[:,:,2].mean(1)>.01)
    out.update(downward_beyond_45_deg_area_mm2=float(aa[downward].sum()),downward_horizontal_area_mm2=float(aa[horizontal].sum()))
    return out
if __name__=='__main__':
    r=audit(sys.argv[1]);print(json.dumps(r,indent=2))
    if len(sys.argv)>2:Path(sys.argv[2]).write_text(json.dumps(r,indent=2)+'\n')
