"""Independent original-holder to original-right wall proximity audit.
Both are read-only private references. No generation imports them."""
import numpy as np,vtk,cadquery as cq,json
from pathlib import Path
from vtk.util.numpy_support import numpy_to_vtk,vtk_to_numpy
from compare_caps import load
A='../center-hardware/private-audit/'
r,tri,loc,pd=load(A+'nrf-micro-holder-v3.step')
reader=vtk.vtkSTLReader();reader.SetFileName(A+'original-right.stl');reader.Update()
ref=reader.GetOutput();L=vtk.vtkStaticCellLocator();L.SetDataSet(ref);L.BuildLocator()
# Surface points from holder audit only. Select internal/side faces across
# long holder pocket; exclude z<0 and x near open outer side.
rng=np.random.default_rng(20261225)
w=np.linalg.norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),axis=1)
t=tri[rng.choice(len(tri),18000,p=w/w.sum())]
uv=rng.random((len(t),2));uv[uv.sum(axis=1)>1]=1-uv[uv.sum(axis=1)>1]
p=t[:,0]+uv[:,:1]*(t[:,1]-t[:,0])+uv[:,1:]*(t[:,2]-t[:,0])
p=p[(p[:,2]>.15)&(p[:,2]<12)&(p[:,0]<-1)&(p[:,0]>-61.8)]
print('sample points',len(p),flush=True)
def score(dx,dy,dz):
 pts=p+np.array([dx,dy,dz]);d=[];pn=[0.,0.,0.];cell=vtk.reference(0);sub=vtk.reference(0);dist=vtk.reference(0.)
 for a in pts:
   L.FindClosestPoint(a,pn,cell,sub,dist);d.append(float(dist)**.5)
 d=np.array(d)
 return dict(translation=[dx,dy,dz],median_mm=float(np.median(d)),p90_mm=float(np.quantile(d,.9)),fraction_lt_005=float(np.mean(d<.05)),fraction_lt_025=float(np.mean(d<.25)),mean_clipped_2mm=float(np.minimum(d,2).mean()),samples=len(d))
rows=[]
for dy in np.arange(-65,-56.99,.5):
 row=score(180,float(dy),0);rows.append(row);print(row,flush=True)
best=min(rows,key=lambda a:a['mean_clipped_2mm'])
for dx in [179.5,180,180.5]:
 for dz in [-.5,0,.5]:
  row=score(dx,best['translation'][1],dz);rows.append(row);print(row,flush=True)
rows.sort(key=lambda a:a['mean_clipped_2mm'])
Path('placement-audit.json').write_text(json.dumps(dict(method='sampled holder surface distance to original right STL; not full exact Boolean; candidate placement robust ranking; source authored point x180,-63 and old provisional -60',best=rows[0],rows=rows),indent=2))
