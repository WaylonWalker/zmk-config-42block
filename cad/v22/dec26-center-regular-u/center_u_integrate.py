"""Actual source-native center regular U route integration.
Nominal exact source centerline sharp miter because authored R1 edge fillet
not supported by native OCC; do not alter source geometry or discard bodies.
Only actual positive center material from source nominal+side tool unions.
"""
from u_guard import *
from mesh_audit import mesh_audit
import time
base=load('../center-seam-negatives/out/center-native-equivalent-rim-review.step');body=base;rows=[]
for row in [0,1,2]:
 for _ in range(240):
  try:records=json.loads((O/'u-guards-progress.json').read_text());check=next(x for x in records if x['row']==row);break
  except (FileNotFoundError,StopIteration,json.JSONDecodeError):time.sleep(2)
 else:raise RuntimeError('source guard check pending or failed')
 assert check['nominal_union_valid'] and check['nominal_union_solids']==1 and max(abs(v) for v in check['nominal_hardware_overlap_mm3'].values())<1e-7
 p=O/f'row-{row}-nominal-center-tool.step';tool=cq.importers.importStep(str(p)).val();assert tool.isValid()
 pre=body.Volume();ov=common(body,tool);assert ov>0;after=cut(body,tool);r=dict(row=row,source='nominal U plus actual center-positive source side miter tool portions',native_positive_common_mm3=ov,valid=after.isValid(),solids=len(after.Solids()),removed_mm3=pre-after.Volume());print(r,flush=True);rows.append(r);(O/'integration-progress.json').write_text(json.dumps(rows,indent=2))
 if not valid(after):
  # Save diagnostic shape component volumes; never delete disconnected material.
  r['component_volumes_mm3']=[s.Volume() for s in after.Solids()];(O/'integration-progress.json').write_text(json.dumps(rows,indent=2));print('BLOCKED no components discarded',r,flush=True);raise SystemExit(2)
 body=after;cq.exporters.export(body,str(O/f'center-through-u-row-{row}.step'))
 # Verify entire actual same row source nominal cutter has no residual material.
 r['actual_center_residual_mm3']=common(body,tool);print('row source clearance',r,flush=True);(O/'integration-progress.json').write_text(json.dumps(rows,indent=2))
# Protect existing source upper geometry by exact scoped native difference.
g=cq.Solid.makeBox(400,250,25,V(-200,-125,2.1));a=intersect(base,g);b=intersect(body,g);upper=dict(old_mm3=a.Volume(),new_mm3=b.Volume(),missing_mm3=cut(a,b).Volume(),extra_mm3=cut(b,a).Volume());print('upper guard',upper,flush=True);assert max(abs(upper['missing_mm3']),abs(upper['extra_mm3']))<1e-5
step=O/'center-regular-u-miter-review.step';cq.exporters.export(body,str(step));rep=dict(status='valid native center U source miter; original R1 blocked; raw guard pending',rows=rows,source_upper_guard=upper,before_volume_mm3=base.Volume(),after_volume_mm3=body.Volume(),raw=[])
for tol,ang,relative in [(.025,.1,True),(.03,.12,True),(.04,.15,True),(.025,.1,False),(.015,.08,True)]:
 s=load(step);f=O/'center-regular-u-miter-RAW-REVIEW.stl';s.exportStl(str(f),tol,ang,relative=relative);m=mesh_audit(f);m.update(tol=tol,ang=ang,relative=relative);rep['raw'].append(m);print('raw',m,flush=True);(O/'integration-audit.json').write_text(json.dumps(rep,indent=2))
 if m['topology_pass']:
  f.rename(O/'center-regular-u-miter-RAW-CLEAN-REVIEW.stl');rep['status']='native U miter interim valid and raw clean; source R1 not recovered; no physical print/electrical claim';(O/'integration-audit.json').write_text(json.dumps(rep,indent=2));break
else:rep['status']='valid BRep but raw GATE FAIL';(O/'integration-audit.json').write_text(json.dumps(rep,indent=2))
