from pathlib import Path
import numpy as np, trimesh as tm, json, zipfile, shutil, re
P=Path('/mnt/data'); O=P/'porta-v7'; A=O/'assets'; G=O/'generated'; X=O/'exact'; R=O/'reference'
layout=json.loads(zipfile.ZipFile(P/'porta-john-v3.zip').read('porta-john-v3/layout/key-layout.json'))
# Keep the raw mesh assets. For visualization only, discard isolated triangles on the caps.
for n in ['mx-cap-non-print','mx-cap-saddle-non-print','battery-tool-solid-1-1']:
 m=tm.load(A/(n+'.stl')); q=max(m.split(only_watertight=False),key=lambda m:len(m.faces)); q.export(A/(n+'-review.stl'))
body_names=['v7-board-left','v7-board-center','v7-board-right','v7-part-4','v7-part-5','v7-part-6','v7-part-7','v7-part-8','v7-sled','v7-plate-left','v7-plate-right']
colors={n:[91,130,164,255] for n in body_names}; colors.update({n:[50,60,68,255] for n in ['v7-plate-left','v7-plate-right']}); colors['v7-sled']=[204,151,74,255]
for n in body_names:
 if n.startswith('v7-part-'): colors[n]=[150,160,170,255]
# Z-up design coordinates in mm -> glTF metres, Y up
T=np.array([[.001,0,0,0],[0,0,.001,0],[0,-.001,0,0],[0,0,0,1]])
meshes={n:tm.load(A/(n+'.stl'),force='mesh') for n in body_names}
for n,m in meshes.items(): m.visual=tm.visual.ColorVisuals(mesh=m,face_colors=colors[n])
cap_names=['mx-cap-non-print','mx-cap-saddle-non-print']; caps={n:tm.load(A/(n+'-review.stl'),force='mesh') for n in cap_names}
for i,(n,m) in enumerate(caps.items()): m.visual=tm.visual.ColorVisuals(mesh=m,face_colors=([223,229,233,255] if i==0 else [234,160,73,255]))
placements=[]; z=15.0
for hand,keys in layout.items():
 for i,k in enumerate(keys,1):
  name=cap_names[i>=19]; p=dict(hand=hand,key=i,profile='saddle' if i>=19 else 'standard',x=k['x'],y=k['y'],z=z,rotation=k['rotation']); placements.append(p)
(O/'layout'/'cap-placements.json').write_text(json.dumps(dict(units='mm',status='visual placement; Z origin not switch-fit validated',count=42,standard=36,saddle=6,placements=placements),indent=2))

def mk_scene(withcaps,plates=True,explode=False):
 s=tm.Scene()
 for n,m in meshes.items():
  if not plates and 'plate-' in n: continue
  t=np.eye(4)
  if explode:
   if 'plate-' in n:t[2,3]=-24
   elif n.startswith('v7-part-') or n=='v7-sled':t[2,3]=-10
  s.add_geometry(m.copy(),node_name=n,geom_name=n,transform=T@t)
 if withcaps:
  for n,m in caps.items(): s.geometry[n]=m.copy()
  for p in placements:
   n=cap_names[p['profile']=='saddle']; t=tm.transformations.rotation_matrix(np.deg2rad(p['rotation']),[0,0,1]); t[:3,3]=[p['x'],p['y'],p['z']+(10 if explode else 0)]; s.graph.update(frame_to=f"cap-{p['hand']}-{p['key']:02d}-{p['profile']}",matrix=T@t,geometry=n)
 return s
for n,c,p,e in [('porta-v7-with-plates',False,True,False),('porta-v7-with-caps',True,True,False),('porta-v7-exploded',True,True,True)]:
 s=mk_scene(c,p,e); (G/(n+'.glb')).write_bytes(s.export(file_type='glb')); print(n,len(s.graph.nodes_geometry),flush=True)
# Sculta files for individual reference meshes. Strict may reject source defects; no permissive flag.
for f in sorted(A.glob('*.stl')):
 name=f.stem; (X/(name+'.sculta')).write_text(f'# STEP-derived review mesh. Not a native parametric reconstruction.\nunits("mm")\npart = load("assets/{f.name}")\n')
# Optional reference assembly, expected to stop on unresolved mesh errors.
lines=['# Reference only; strict import may fail on source mesh defects.','units("mm")']
for n in body_names: lines.append(f'{n.replace("-","_")} = load("assets/{n}.stl")')
lines += ['_standard = load("assets/mx-cap-non-print-review.stl")','_saddle = load("assets/mx-cap-saddle-non-print-review.stl")','cap_z = 15 # provisional visualization datum']
for p in placements:
 name=f"cap_{p['hand']}_{p['key']:02d}"; lines.append(f'{name} = _{p["profile"]} | rot(0,0,{p["rotation"]}) | move({p["x"]},{p["y"]},cap_z)')
(X/'porta-v7-with-caps.sculta').write_text('\n'.join(lines)+'\n')
# 2048 pixel renders, independent VTK renderer; actual meshes, not fabricated images
import vtk
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray

def render(scene,out,look,up=(0,0,1)):
 r=vtk.vtkRenderer(); r.SetBackground(.94,.95,.97)
 for node in scene.graph.nodes_geometry:
  M,gn=scene.graph[node]; m=scene.geometry[gn]; v=tm.transform_points(m.vertices,M); v=v[:,[0,2,1]]*1000; v[:,1]*=-1
  f=np.asarray(m.faces,dtype=np.int64); pts=vtk.vtkPoints(); pts.SetData(numpy_to_vtk(np.ascontiguousarray(v),deep=True)); cells=vtk.vtkCellArray(); cells.SetData(numpy_to_vtkIdTypeArray(np.arange(0,3*(len(f)+1),3,dtype=np.int64),deep=True),numpy_to_vtkIdTypeArray(np.ascontiguousarray(f.ravel()),deep=True)); poly=vtk.vtkPolyData();poly.SetPoints(pts);poly.SetPolys(cells); normal=vtk.vtkPolyDataNormals();normal.SetInputData(poly);normal.ComputeCellNormalsOn();normal.ComputePointNormalsOff();normal.SplittingOff();normal.ConsistencyOff();mapper=vtk.vtkPolyDataMapper();mapper.SetInputConnection(normal.GetOutputPort());actor=vtk.vtkActor();actor.SetMapper(mapper);actor.GetProperty().SetColor(*(m.visual.face_colors[0,:3]/255));actor.GetProperty().SetAmbient(.3);actor.GetProperty().SetDiffuse(.7);actor.GetProperty().SetSpecular(.12);r.AddActor(actor)
 c=np.array([0,-15,8]); cam=r.GetActiveCamera();cam.SetFocalPoint(*c);cam.SetPosition(*(c+np.array(look)*600));cam.SetViewUp(*up);cam.ParallelProjectionOn();r.ResetCamera();cam.Zoom(1.09);r.ResetCameraClippingRange();w=vtk.vtkRenderWindow();w.SetOffScreenRendering(1);w.SetSize(2048,1500);w.SetMultiSamples(4);w.AddRenderer(r);w.Render();filt=vtk.vtkWindowToImageFilter();filt.SetInput(w);filt.Update();writer=vtk.vtkPNGWriter();writer.SetFileName(str(out));writer.SetInputConnection(filt.GetOutputPort());writer.Write();w.Finalize();print(out,flush=True)
render(mk_scene(True),G/'capped-iso.png',(0.4,-.9,1.25))
render(mk_scene(True),G/'capped-top.png',(0,0,1),(0,1,0))
render(mk_scene(False,True,True),G/'plates-underside.png',(.3,-1,-1.15))
