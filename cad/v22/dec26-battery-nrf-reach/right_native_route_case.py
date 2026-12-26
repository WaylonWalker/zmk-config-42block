"""Separate route-screen candidate, actual latest native right row+thumb case
with existing actual source controller negative. Does not mutate canonical
right/M4/center; direct M4 guards remain independent per joint agent.
"""
import sys,json
from pathlib import Path
import cadquery as cq
P=Path('../porta-geometry');sys.path.insert(0,str((P/'lower-v9a').resolve()));sys.path.insert(0,str(Path('../center-regular-u').resolve()))
from serial_ops import cut,intersect
from mesh_audit import mesh_audit
D=Path('out');W=P/'wiring-native/out';C=Path('../right-controller')
def load(p):return cq.importers.importStep(str(p)).val()
def valid(s):return s.isValid() and len(s.Solids())==1
b=load(W/'right-regular-thumb-stacked-miter.step');t=load(C/'out-v3/controller-positioned.step');h=load(C/'positive-holder/out-v4-fit/nrf-holder-native-positioned.step');assert valid(b) and valid(t) and valid(h)
# Actual original source key fit guard already validated independent source case;
# current cut on latest source right, exact positive checks below.
rep={'source_right_valid':valid(b),'source_controller_tool_valid':valid(t),'source_row_tool_intersection_mm3':{}}
for p in [W/'right-top-row-miter-tool.step',W/'right-row-0-miter-tool.step',W/'right-row-1-miter-tool.step',W/'right-thumb-all-stacked-miter-tool.step']:
 s=load(p);rep['source_row_tool_intersection_mm3'][p.name]=intersect(s,t).Volume()
print('route-to-controller tool intersects',rep,flush=True)
q=cut(b,t);rep.update(native_valid=q.isValid(),native_solids=len(q.Solids()),removed_mm3=b.Volume()-q.Volume());print('actual native side cut',rep,flush=True);assert valid(q)
step=D/'right-source-routes-controller-review.step';cq.exporters.export(q,str(step));rep['actual_holder_overlap_mm3']=intersect(h,q).Volume();print('actual holder fit',rep['actual_holder_overlap_mm3'],flush=True);assert rep['actual_holder_overlap_mm3']<1e-5
# Position representative positive board and all material group solids, exact fit prior retained.
for p in Path('../recovered-positive-hardware/out/nrf-v2-refined').glob('nrf-v2-installed-*.step'):
 s=load(p);rep.setdefault('representative_positive_group_overlap_mm3',{})[p.name]=intersect(s,q).Volume()
print('positive groups overlap',rep.get('representative_positive_group_overlap_mm3'),flush=True)
(D/'right-native-route-case.json').write_text(json.dumps(rep,indent=2))
# Raw direct export is independent review, not a merge of final joinery and plates.
for tol,ang,relative in [(.025,.1,True),(.03,.12,True),(.04,.15,True),(.025,.1,False)]:
 s=load(step);path=D/'right-source-routes-controller-RAW-REVIEW.stl';s.exportStl(str(path),tol,ang,relative=relative);m=mesh_audit(path);m.update(tol=tol,ang=ang,relative=relative);rep.setdefault('raw',[]).append(m);(D/'right-native-route-case.json').write_text(json.dumps(rep,indent=2));print(m,flush=True)
 if m['topology_pass']:
  path.rename(D/'right-source-routes-controller-RAW-CLEAN-REVIEW.stl');break
