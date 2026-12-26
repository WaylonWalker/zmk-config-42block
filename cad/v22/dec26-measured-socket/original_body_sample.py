"""Read-only actual original/right body sampled occupancy audit, no original geometry used as operative source.
Pose sweep with real owner-measured socket native positive; sampled evidence only, not exact fit.
"""
from pathlib import Path
import json,numpy as np, vtk
from vtk.util.numpy_support import numpy_to_vtk,vtk_to_numpy
R=Path(__file__).resolve().parent;S=R.parent
def pd(path):
 r=vtk.vtkSTLReader();r.SetFileName(str(path));r.Update();return r.GetOutput()
def select(surface,points):
 p=vtk.vtkPoints();p.SetData(numpy_to_vtk(np.ascontiguousarray(points,dtype=np.float64),deep=True));q=vtk.vtkPolyData();q.SetPoints(p)
 s=vtk.vtkSelectEnclosedPoints();s.SetInputData(q);s.SetSurfaceData(surface);s.SetTolerance(1e-7);s.Update()
 return vtk_to_numpy(s.GetOutput().GetPointData().GetArray('SelectedPoints')).astype(bool)
step=.10;parts=[]
for p in sorted((R/'out/socket-measured').glob('*-material-*.stl')):
 m=pd(p);b=m.GetBounds();axes=[np.arange(np.floor(b[2*i]/step)*step+step/2,b[2*i+1],step) for i in range(3)]
 pts=np.array(np.meshgrid(*axes,indexing='ij')).reshape(3,-1).T
 inside=select(m,pts);parts.append((p.stem,pts[inside]));print('samples',p.name,inside.sum(),flush=True)
orig=pd(S/'center-hardware/private-audit/original-right.stl');native=pd(S/'porta-geometry/rim-chamfer-proof/right-rim-chamfer-v1.stl')
key=next(p for p in json.loads((S/'configurator/full-native-42-studio/cap-layout.json').read_text())['placements'] if p['hand']=='right' and p['key']==2)
a=np.deg2rad(key['rotation']);c,s=np.cos(a),np.sin(a);rot=np.array([[c,-s,0],[s,c,0],[0,0,1]])
rows=[]
for z in [1.8,1.,0.,-.6]:
 for label,p in parts:
  q=p@rot.T+[key['x'],key['y'],z];o=select(orig,q);n=select(native,q)
  row=dict(source_z=z,part=label,original_material_overlap_mm3=float(o.sum()*step**3),native_material_overlap_mm3=float(n.sum()*step**3),difference_samples=int((o!=n).sum()))
  rows.append(row);print(row,flush=True)
  (R/'out/socket-measured/actual-body-sampled-audit.json').write_text(json.dumps(dict(source_key=key,grid_step_mm=step,rows=rows,scope='actual original/right body sampled mesh; not exact BRep, no geometry modifications'),indent=2))
