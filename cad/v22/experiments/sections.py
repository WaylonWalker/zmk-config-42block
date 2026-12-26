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
def section(pd,y):
 plane=vtk.vtkPlane();plane.SetOrigin(0,y,0);plane.SetNormal(0,1,0);cut=vtk.vtkCutter();cut.SetInputData(pd);cut.SetCutFunction(plane);cut.Update();q=cut.GetOutput();lines=[]
 for i in range(q.GetNumberOfCells()):
  c=q.GetCell(i)
  x=[q.GetPoint(c.GetPointId(j)) for j in range(c.GetNumberOfPoints())];lines.append(np.asarray(x)[:,[0,2]])
 return lines
ref,base,new=[load(f) for f in sys.argv[1:4]]
fig,ax=plt.subplots(2,1,figsize=(12,8),gridspec_kw={'height_ratios':[1.2,1]},facecolor='#f2f4f7')
for a in ax:
 a.set_facecolor('#ffffff');a.set_aspect('equal');a.grid(alpha=.2);a.set_xlabel('X (mm)');a.set_ylabel('Z (mm)')
 for pd,color,style,name in [(ref,'#151a24','-','Original STEP'),(base,'#d65a31','--','v17 approximate cavity'),(new,'#0079a8','-','v22 native shell')]:
  a.add_collection(LineCollection(section(pd,.2),colors=color,linestyles=style,linewidths=1.6,alpha=.9,label=name))
ax[0].set_xlim(-9.6,9.6);ax[0].set_ylim(-2.5,6.3);ax[0].set_title('Full keycap section, Y = 0.2 mm',loc='left',weight='bold')
ax[1].set_xlim(4.4,7.6);ax[1].set_ylim(2.1,4.8);ax[1].set_title('Inside roof-to-wall transition • enlarged',loc='left',weight='bold')
ax[0].legend(loc='upper center',bbox_to_anchor=(.5,-.23),ncol=3,frameon=False)
fig.suptitle('Porta John — standard cap reconstruction',weight='bold',fontsize=19,x=.1,ha='left')
fig.subplots_adjust(top=.88,hspace=.6,bottom=.08);fig.savefig(sys.argv[4],dpi=180,bbox_inches='tight')
