"""Deterministic source replay of verified analytic center-only near-floor mouth
height. QC already exact original0 and actual fragment coverage; no original
geometry used here. Export native candidate immediately, separate path; exact
upper material audit runs independently. No mesh repair.
"""
from u_guard import *
from mesh_audit import mesh_audit
q=json.loads((O/'left-mouth-center-qc.json').read_text());assert q['original_readonly_center_intersection_mm3']==0 and q['new_center_valid'] and q['new_center_solids']==1
p=q['parameters'];s=cq.Solid.makeBox(p['trunk_x']-p['branch_x'],p['source_y_max']-p['source_y_min'],q['analytic_lower_circle_intersection_z_mm']-p['zfloor'],V(p['branch_x'],p['source_y_min'],p['zfloor'])).rotate((0,0,0),(0,0,1),p['yaw']);local=intersect(s,load(R/'seam-proof/center-stock.step'))
body=load(O/'center-through-u-row-1.step');row=cq.importers.importStep(str(O/'row-2-nominal-center-tool.step')).val();tool=fuse(row,local);assert tool.isValid();after=cut(body,tool);assert valid(after)
step=O/'center-regular-u-miter-replay-review.step';cq.exporters.export(after,str(step));print('valid actual replay source center',after.Volume(),flush=True)
rows=[]
for tol,ang,rel in [(.025,.1,True),(.03,.12,True),(.04,.15,True),(.025,.1,False),(.015,.08,True)]:
 r=load(step);f=O/'center-regular-u-miter-replay-RAW-REVIEW.stl';r.exportStl(str(f),tol,ang,relative=rel);m=mesh_audit(f);m.update(tol=tol,ang=ang,relative=rel);rows.append(m);print(m,flush=True);(O/'replay-raw-audit.json').write_text(json.dumps(rows,indent=2))
 if m['topology_pass']:
  f.rename(O/'center-regular-u-miter-replay-RAW-CLEAN-REVIEW.stl');break
