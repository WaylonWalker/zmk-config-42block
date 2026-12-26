"""Independent cap comparison. Never consumed by native generator."""
import cadquery as cq, numpy as np, vtk, json, sys
from pathlib import Path
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray,vtk_to_numpy
def load(f):
 s=cq.importers.importStep(str(f)).solids().val();bb=Bnd_Box();BRepBndLib.AddOptimal_s(s.wrapped,bb,False,False)
 raw=s.Volume(); adaptive=s.Volume(1e-4)
 v,face=s.tessellate(.015,.10);v=np.array([p.toTuple() for p in v]);face=np.array(face,dtype=np.int64);tri=v[face];pts=vtk.vtkPoints();pts.SetData(numpy_to_vtk(v,deep=True));cells=vtk.vtkCellArray();cells.SetData(numpy_to_vtkIdTypeArray(np.arange(0,(len(face)+1)*3,3,dtype=np.int64),deep=True),numpy_to_vtkIdTypeArray(face.reshape(-1),deep=True));pd=vtk.vtkPolyData();pd.SetPoints(pts);pd.SetPolys(cells)
 clean=vtk.vtkCleanPolyData();clean.SetInputData(pd);clean.ToleranceIsAbsoluteOn();clean.SetAbsoluteTolerance(1e-5);clean.Update();pd=clean.GetOutput()
 fe=vtk.vtkFeatureEdges();fe.SetInputData(pd);fe.BoundaryEdgesOn();fe.NonManifoldEdgesOn();fe.FeatureEdgesOff();fe.ManifoldEdgesOff();fe.Update()
 n=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
 metrics={'valid_brep':bool(s.isValid()),'solids':len(s.Solids()),'bbox_mm':list(bb.Get()),'default_volume_mm3':raw,'adaptive_volume_mm3':adaptive,'triangulated_signed_volume_mm3':float(np.einsum('ij,ij->i',tri[:,0],np.cross(tri[:,1],tri[:,2])).sum()/6),'triangle_count':len(tri),'boundary_or_nonmanifold_edges':fe.GetOutput().GetNumberOfCells(),'zero_area_triangles':int(np.sum(np.linalg.norm(n,axis=1)<1e-10))}
 print(f,metrics,flush=True)
 loc=vtk.vtkStaticCellLocator();loc.SetDataSet(pd);loc.BuildLocator()
 return metrics,tri,loc,pd
def compare(tri,loc,seed):
 rng=np.random.default_rng(seed);w=np.linalg.norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),axis=1);t=tri[rng.choice(len(tri),100000,p=w/w.sum())];u=rng.random((len(t),2));u[u.sum(axis=1)>1]=1-u[u.sum(axis=1)>1];p=t[:,0]+u[:,:1]*(t[:,1]-t[:,0])+u[:,1:]*(t[:,2]-t[:,0])
 d=[];closest=[];cellids=[];pn=[0.,0.,0.];cell=vtk.reference(0);sub=vtk.reference(0);dist=vtk.reference(0.)
 for a in p:
  loc.FindClosestPoint(a,pn,cell,sub,dist);d.append(float(dist)**.5);closest.append(pn.copy());cellids.append(int(cell))
 d=np.array(d);closest=np.array(closest);i=d.argmax()
 return {'p95_mm':float(np.quantile(d,.95)),'max_sample_mm':float(d.max()),'mean_mm':float(d.mean()),'worst_point_mm':p[i].tolist(),'nearest_point_mm':closest[i].tolist(),'samples':len(p)}
def occupancy(pd,spacing):
 # VTK rasterizes closed triangles to a common voxel grid; cell-center samples.
 origin=(-9.5+spacing/2,-9.5+spacing/2,-2.5+spacing/2);dims=(round(19/spacing),round(19/spacing),round(9/spacing))
 stencil=vtk.vtkPolyDataToImageStencil();stencil.SetInputData(pd);stencil.SetOutputOrigin(origin);stencil.SetOutputSpacing(spacing,spacing,spacing);stencil.SetOutputWholeExtent(0,dims[0]-1,0,dims[1]-1,0,dims[2]-1);stencil.Update()
 image=vtk.vtkImageStencilToImage();image.SetInputConnection(stencil.GetOutputPort());image.SetInsideValue(1);image.SetOutsideValue(0);image.SetOutputScalarTypeToUnsignedChar();image.Update()
 return vtk_to_numpy(image.GetOutput().GetPointData().GetScalars()).astype(bool)
def main(ref,can,out):
 a,t,l,p=load(ref);b,u,k,q=load(can)
 r={'reference':a,'candidate':b,'reference_to_candidate':compare(t,k,121),'candidate_to_reference':compare(u,l,234),'adaptive_volume_delta_pct':100*(b['adaptive_volume_mm3']/a['adaptive_volume_mm3']-1),'mesh_volume_delta_pct':100*(b['triangulated_signed_volume_mm3']/a['triangulated_signed_volume_mm3']-1),'max_bbox_delta_mm':float(np.max(np.abs(np.array(a['bbox_mm'])-b['bbox_mm']))),'occupancy':[]}
 for spacing in [.10,.05]:
  x=occupancy(p,spacing);y=occupancy(q,spacing);v=spacing**3
  r['occupancy'].append({'spacing_mm':spacing,'reference_mm3':float(x.sum()*v),'candidate_mm3':float(y.sum()*v),'missing_mm3':float((x&~y).sum()*v),'extra_mm3':float((y&~x).sum()*v),'symmetric_difference_mm3':float((x^y).sum()*v)})
 print(json.dumps(r,indent=2),flush=True);Path(out).write_text(json.dumps(r,indent=2)+'\n')
if __name__=='__main__':main(*sys.argv[1:])
