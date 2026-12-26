import cadquery as cq,numpy as np,vtk,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray
def load(path):
 s=cq.importers.importStep(path).solids().val();v,f=s.tessellate(.005,.07);v=np.array([p.toTuple() for p in v]);f=np.asarray(f,dtype=np.int64);p=vtk.vtkPoints();p.SetData(numpy_to_vtk(v,deep=True));cells=vtk.vtkCellArray();cells.SetData(numpy_to_vtkIdTypeArray(np.arange(0,(len(f)+1)*3,3,dtype=np.int64),deep=True),numpy_to_vtkIdTypeArray(f.reshape(-1),deep=True));pd=vtk.vtkPolyData();pd.SetPoints(p);pd.SetPolys(cells);return pd
ref=load('key-tool-hot-swap.step');can=load('native-negative-experiment.step')
fig,axs=plt.subplots(2,2,figsize=(12,10))
for ax,z in zip(axs.reshape(-1),[-4,-1,2.4,2.65]):
 for pd,col,ls,label in [(ref,'black','-','Original'),(can,'#d95f02','--','Native experiment')]:
  plane=vtk.vtkPlane();plane.SetOrigin(0,0,z);plane.SetNormal(0,0,1);cut=vtk.vtkCutter();cut.SetInputData(pd);cut.SetCutFunction(plane);cut.Update();q=cut.GetOutput();seg=[np.array([q.GetPoint(q.GetCell(i).GetPointId(j)) for j in range(q.GetCell(i).GetNumberOfPoints())])[:,:2] for i in range(q.GetNumberOfCells())];ax.add_collection(LineCollection(seg,colors=col,linewidths=1.2,linestyles=ls,label=label))
 ax.set_xlim(-11,11);ax.set_ylim(-10,13);ax.set_aspect('equal');ax.set_xticks(np.arange(-10,11,2));ax.set_yticks(np.arange(-10,13,2));ax.grid(alpha=.25);ax.set_title(f'Z={z:g} mm')
axs[0,0].legend(loc='lower right');fig.suptitle('Lower negative feature comparison — unfinished',fontsize=18);fig.tight_layout();fig.savefig('native-negative-sections.png',dpi=160)
