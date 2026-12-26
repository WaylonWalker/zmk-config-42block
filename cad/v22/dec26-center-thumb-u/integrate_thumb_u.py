"""Genuine source-native fourth center U / stacked side crossover cut.
Use actual raw-clean M4 successor only. No imported original operand or mesh repair.
"""
from pathlib import Path
import sys,time
sys.path.insert(0,str(Path('../center-regular-u').resolve()))
from u_guard import *
from mesh_audit import mesh_audit
BASE=Path('../center-battery-m4-successor/out-flat-pilot');gate=BASE/'center-u-battery-m4-RAW-CLEAN-REVIEW.stl'
for i in range(300):
 if gate.exists():break
 if (BASE/'actual-battery-integration-audit.json').exists() and 'RAW GATE FAIL' in (BASE/'actual-battery-integration-audit.json').read_text():raise RuntimeError('M4 successor raw gate failed; no thumb cut')
 time.sleep(2)
else:raise RuntimeError('M4 successor raw not ready')
base=load(BASE/'center-u-battery-m4-review.step');tool=cq.importers.importStep(str(O/'thumb-native-center-tool.step')).val();assert tool.isValid();q=json.loads((O/'thumb-center-guard.json').read_text());assert q['source_union_valid'] and q['source_union_solids']==1
actual=cut(base,tool);rep=dict(native_valid=actual.isValid(),native_solids=len(actual.Solids()),material_removed_mm3=base.Volume()-actual.Volume(),components=[{'volume_mm3':s.Volume(),'center':[s.Center().x,s.Center().y,s.Center().z],'bounds':[s.BoundingBox().xmin,s.BoundingBox().ymin,s.BoundingBox().zmin,s.BoundingBox().xmax,s.BoundingBox().ymax,s.BoundingBox().zmax]}for s in actual.Solids()]);print(rep,flush=True);(O/'thumb-center-integration.json').write_text(json.dumps(rep,indent=2))
if not valid(actual):
 cq.exporters.export(actual,str(O/'center-thumb-BLOCKED-DIAGNOSTIC.step'));raise RuntimeError('Native actual center not one solid; preserve and diagnose, no fragment deletion')
step=O/'center-u-m4-thumb-review.step';cq.exporters.export(actual,str(step));rep['raw']=[]
for tol,ang,rel in [(.025,.1,True),(.03,.12,True),(.04,.15,True),(.025,.1,False),(.015,.08,True)]:
 s=load(step);f=O/'center-u-m4-thumb-RAW-REVIEW.stl';s.exportStl(str(f),tol,ang,relative=rel);m=mesh_audit(f);m.update(tol=tol,ang=ang,relative=rel);rep['raw'].append(m);print(m,flush=True);(O/'thumb-center-integration.json').write_text(json.dumps(rep,indent=2))
 if m['topology_pass']:
  f.rename(O/'center-u-m4-thumb-RAW-CLEAN-REVIEW.stl');rep['status']='native fourth U actual center direct raw clean topology; physical validation pending';(O/'thumb-center-integration.json').write_text(json.dumps(rep,indent=2));break
else:rep['status']='RAW GATE FAIL';(O/'thumb-center-integration.json').write_text(json.dumps(rep,indent=2))
