"""Exact same native physical rail, alternative closed-front-end down print
orientation. No change to any mating dimensions."""
from pathlib import Path
import sys,json,cadquery as cq
R=Path(__file__).resolve().parent;S=R.parent;D=R/'physical-fit'
sys.path.insert(0,str(S/'macro15'));from raw_mesh_audit_vector import audit
q=cq.importers.importStep(str(D/'4pin-C-rail.step')).val();q=q.rotate((0,0,0),(1,0,0),90);b=q.BoundingBox();q=q.translate((0,0,-b.zmin));f=D/'4pin-C-rail-END-DOWN-PRINT-REVIEW.stl';q.exportStl(str(f),.025,.1,relative=False);r=audit(f);assert r['topology_pass'];(D/'rail-end-down-raw.json').write_text(json.dumps(r,indent=2));print(r,flush=True)
