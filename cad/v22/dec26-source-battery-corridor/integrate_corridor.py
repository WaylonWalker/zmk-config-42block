"""Separate actual latest native center successor with authored source battery
connector+curved and diagonal conduit. Source current complete center remains
unchanged; owner original BRep audit independent and no reference operative.
Broad transverse groove separate source feature / later integration.
"""
from source_battery_corridor import *
import sys
R=Path('..');P=R/'porta-geometry';sys.path.insert(0,str((P/'lower-v9a').resolve()));sys.path.insert(0,str((R/'center-regular-u').resolve()));from serial_ops import cut,intersect;from mesh_audit import mesh_audit
def load(p):return cq.importers.importStep(str(p)).val()
b=load(R/'center-thumb-u/out/center-u-m4-thumb-review.step');tool=load(O/'source-battery-corridor-center-tool.step');g=json.loads((O/'source-corridor-actual-guards.json').read_text());assert g['source_union_valid'] and all(v<1e-5 for k,v in g['guards'].items()if 'marker' in k or 'M4' in k or k in ['regular0','regular1','regular2','thumb','service_plate0','service_plate1','flush_battery_door','power_holder'])
q=cut(b,tool);rep={'status':'separate authored source corridor successor, not full front transverse groove or final assembly','native_valid':q.isValid(),'native_solids':len(q.Solids()),'removed_material_mm3':b.Volume()-q.Volume(),'actual_source_overlap_predict_mm3':g['native_center_positive_mm3'],'components':[{'volume_mm3':s.Volume(),'bounds':box(s)}for s in q.Solids()]};print(rep,flush=True);(O/'source-corridor-integrated.json').write_text(json.dumps(rep,indent=2))
if not q.isValid() or len(q.Solids())!=1:cq.exporters.export(q,str(O/'center-corridor-BLOCKED.step'));raise RuntimeError('Native candidate not one solid; no fragment deletion')
s=O/'center-source-corridor-review.step';cq.exporters.export(q,str(s));
for tol,ang,relative in [(.025,.1,True),(.03,.12,True),(.04,.15,True),(.025,.1,False),(.015,.08,True)]:
 r=load(s);f=O/'center-source-corridor-RAW-REVIEW.stl';r.exportStl(str(f),tol,ang,relative=relative);m=mesh_audit(f);m.update(tol=tol,ang=ang,relative=relative);rep.setdefault('raw',[]).append(m);print(m,flush=True);(O/'source-corridor-integrated.json').write_text(json.dumps(rep,indent=2))
 if m['topology_pass']:f.rename(O/'center-source-corridor-RAW-CLEAN-REVIEW.stl');rep['status']='native actual center source corridors topology pass; original read-only feature comparison and full front groove pending; physical fit unverified';(O/'source-corridor-integrated.json').write_text(json.dumps(rep,indent=2));break
else:rep['status']='BRep valid one solid, raw GATE FAIL';(O/'source-corridor-integrated.json').write_text(json.dumps(rep,indent=2))
