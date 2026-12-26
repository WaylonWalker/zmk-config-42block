"""Sampled normals and sharp-edge exclusion, no claim of analytic certification."""
import json
import cadquery as cq, vtk, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray
from pathlib import Path
import sys
def load(path):
 s=cq.importers.importStep(str(path)).solids().val()
 v,f=s.tessellate(.015,.1);v=np.array([p.toTuple() for p in v]);f=np.array(f,dtype=np.int64)
 pts=vtk.vtkPoints();pts.SetData(numpy_to_vtk(v,deep=True));cells=vtk.vtkCellArray();cells.SetData(numpy_to_vtkIdTypeArray(np.arange(0,(len(f)+1)*3,3,dtype=np.int64),deep=True),numpy_to_vtkIdTypeArray(f.reshape(-1),deep=True));pd=vtk.vtkPolyData();pd.SetPoints(pts);pd.SetPolys(cells);return pd
def prep(path):
 pd=load(path)
 clean=vtk.vtkCleanPolyData();clean.SetInputData(pd);clean.ToleranceIsAbsoluteOn();clean.SetAbsoluteTolerance(1e-5);clean.Update();pd=clean.GetOutput()
 fe=vtk.vtkFeatureEdges();fe.SetInputData(pd);fe.SetFeatureAngle(20);fe.BoundaryEdgesOff();fe.NonManifoldEdgesOff();fe.FeatureEdgesOn();fe.ManifoldEdgesOff();fe.Update()
 loc=vtk.vtkStaticCellLocator();loc.SetDataSet(pd);loc.BuildLocator()
 ed=vtk.vtkStaticCellLocator();ed.SetDataSet(fe.GetOutput());ed.BuildLocator()
 t=np.array([[pd.GetPoint(pd.GetCell(i).GetPointId(j)) for j in range(3)] for i in range(pd.GetNumberOfCells()) if pd.GetCell(i).GetNumberOfPoints()==3])
 n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);w=np.linalg.norm(n,axis=1);good=w>1e-12
 return pd,loc,ed,t[good],n[good]/w[good,None],w[good]
def near(loc,p):
 q=[0.,0.,0.];c=vtk.reference(0);s=vtk.reference(0);d=vtk.reference(0.);loc.FindClosestPoint(p,q,c,s,d);return np.array(q),int(c),float(d)
def compare(src,dst,seed):
 _,_,edge,t,n,w=src;pd,loc,e2,*_=dst;rng=np.random.default_rng(seed);ids=rng.choice(len(t),60000,p=w/w.sum());t=t[ids];n=n[ids];u=rng.random((len(t),2));u[u.sum(axis=1)>1]=1-u[u.sum(axis=1)>1];p=t[:,0]+u[:,:1]*(t[:,1]-t[:,0])+u[:,1:]*(t[:,2]-t[:,0]);angles=[];interior=[]
 for a,v in zip(p,n):
  q,c,_=near(loc,a);cell=pd.GetCell(c)
  if cell.GetNumberOfPoints()!=3:continue
  x=np.array([pd.GetPoint(cell.GetPointId(i)) for i in range(3)]);w=np.cross(x[1]-x[0],x[2]-x[0]);m=np.linalg.norm(w)
  if m<1e-12:continue
  theta=float(np.degrees(np.arccos(np.clip((w/m)@v,-1,1))))
  angles.append(theta)
  if near(edge,a)[2]>.05**2 and near(e2,q)[2]>.05**2: interior.append(theta)
 def m(a):return {'count':len(a),'p95_deg':float(np.quantile(a,.95)),'max_deg':float(max(a))}
 return {'all':m(angles),'away_from_sharp_edges':m(interior)}
a=prep(sys.argv[1]);b=prep(sys.argv[2]);r={'sharp_edge_angle_deg':20,'exclusion_distance_mm':.05,'reference_to_candidate':compare(a,b,12),'candidate_to_reference':compare(b,a,34)};print(json.dumps(r,indent=2),flush=True);Path(sys.argv[3]).write_text(json.dumps(r,indent=2)+'\n')
