"""Separate source-exact native broad front groove actual center successor.
Owner explicitly approved preserving source groove and relocating provisional
front M4 access. This source candidate is PRE-new-joinery; no M4 compatibility
claim. Case agent native exact source Sweep8 Chamfer3=4 + R1 body Fillet9.
"""
from source_battery_corridor import *
import sys
R=Path('..');sys.path[:0]=[str((R/'porta-geometry/lower-v9a').resolve()),str((R/'center-regular-u').resolve())]
from serial_ops import cut,intersect
from mesh_audit import mesh_audit
def ld(p):return cq.importers.importStep(str(p)).val()
b=ld(O/'center-source-corridor-review.step');t=ld(O/'front-groove-center-tool.step');assert b.isValid() and len(b.Solids())==1 and t.isValid();q=cut(b,t);rep={'status':'separate original-authored broad groove center native successor BEFORE NEW DIRECT JOINTS; prior front M4 access invalid, relocation separate','native_valid':q.isValid(),'native_solids':len(q.Solids()),'removed_mm3':b.Volume()-q.Volume(),'components':[{'volume_mm3':s.Volume(),'bounds':box(s)}for s in q.Solids()]};print(rep,flush=True);(O/'front-groove-center-integration.json').write_text(json.dumps(rep,indent=2))
if not q.isValid() or len(q.Solids())!=1:cq.exporters.export(q,str(O/'center-front-groove-BLOCKED.step'));raise RuntimeError('Native source groove center not one valid solid; preserve diagnostic, no deletion')
s=O/'center-battery-front-groove-review.step';cq.exporters.export(q,str(s))
for tol,ang,relative in [(.025,.1,True),(.03,.12,True),(.04,.15,True),(.025,.1,False),(.015,.08,True)]:
 a=ld(s);f=O/'center-battery-front-groove-RAW-REVIEW.stl';a.exportStl(str(f),tol,ang,relative=relative);m=mesh_audit(f);m.update(tol=tol,ang=ang,relative=relative);rep.setdefault('raw',[]).append(m);print(m,flush=True);(O/'front-groove-center-integration.json').write_text(json.dumps(rep,indent=2))
 if m['topology_pass']:f.rename(O/'center-battery-front-groove-RAW-CLEAN-REVIEW.stl');rep['status']='actual native source center broad groove topology pass; pre-new-joinery, current front M4 station invalid, relay source groove keepouts to revised joint';(O/'front-groove-center-integration.json').write_text(json.dumps(rep,indent=2));break
else:rep['status']='native BRep valid one solid but raw GATE FAIL; no production claim';(O/'front-groove-center-integration.json').write_text(json.dumps(rep,indent=2))
