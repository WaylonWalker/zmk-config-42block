"""Produce diagnostic under-budget STL from original STEP. No repair or strict-mode claim."""
import sys,json
from pathlib import Path
import cadquery as cq,trimesh
from OCP.BRepTools import BRepTools
root,out=map(Path,sys.argv[1:3]); (out/'assets').mkdir(parents=True,exist_ok=True)
solids=cq.importers.importStep(str(root/'reference/porta-john-hotswap.step')).solids().vals(); s=min(solids,key=lambda s:s.BoundingBox().xmin)
reference=trimesh.load(root/'assets/porta-left_body.stl',force='mesh'); rows=[]
for tol,ang in [(.025,.25),(.04,.35),(.06,.45),(.08,.55)]:
 BRepTools.Clean_s(s.wrapped);p=out/'assets/porta-left-body-under-budget.stl';s.exportStl(str(p),tolerance=tol,angularTolerance=ang,relative=False,parallel=True)
 m=trimesh.load(p,force='mesh');m.update_faces(m.unique_faces()&m.nondegenerate_faces());m.remove_unreferenced_vertices(); m.export(p)
 r={'linear_deflection_mm':tol,'angular_deflection_rad':ang,'triangles':len(m.faces),'watertight':bool(m.is_watertight),'consistent_winding':bool(m.is_winding_consistent),'volume_mm3':m.volume,'volume_delta_pct':(m.volume/reference.volume-1)*100,'components':len(m.split(only_watertight=False))};rows.append(r);print(r,flush=True)
 if len(m.faces)<195000 and m.is_watertight and m.is_winding_consistent and r['components']==1:break
else:
 p.unlink(missing_ok=True)
(out/'left-import-report.json').write_text(json.dumps({'reference_step_valid':s.isValid(),'attempts':rows,'status':'diagnostic only; no global intersection or wall check; Sculta not executed'},indent=2))
