import cadquery as cq,numpy as np,json
from pathlib import Path
R=Path(__file__).resolve().parents[1];faces={f['face']:f for f in json.loads((R/'layout/original-cylinder-evidence.json').read_text())['faces'] if f['body']=='center'}
chains=[[169,87,85,83,81],[163,90,92,94,172],[161,75,77,79,162],[64,66,68]]
def path(ids):
 f=faces[ids[0]]; p=np.array([f['start_mm'],f['end_mm']]); nxt=np.array([faces[ids[1]][k] for k in ('start_mm','end_mm')]);
 if min(np.linalg.norm(p[0]-nxt,axis=1))<min(np.linalg.norm(p[1]-nxt,axis=1)):p=p[::-1]
 out=list(p)
 for n in ids[1:]:
  f=faces[n]; q=np.array([f['start_mm'],f['end_mm']]); i=np.argmin(np.linalg.norm(q-out[-1],axis=1)); assert np.linalg.norm(q[i]-out[-1])<.001;out.append(q[1-i])
 return np.array(out)
def sweep(p,r):
 v=[cq.Vector(*q) for q in p]; direction=(v[1]-v[0]).normalized(); circle=cq.Wire.makeCircle(r,v[0],direction); wire=cq.Wire.makePolygon(v); return cq.Solid.sweep(circle,[],wire,transitionMode='right')
import sys,math,trimesh
R=Path(__file__).resolve().parents[1]
base=cq.importers.importStep(sys.argv[1]).solids().val(); assert base.isValid()
clip=cq.Solid.makeBox(400,400,30,cq.Vector(-200,-200,0));s=base
lines=(R/'native/center-v6-base.sculta').read_text().rstrip().splitlines()
lines+=['','# v9 experimental continuous return paths measured from STEP.','# No terminal or net assignments; explicit 0.5mm end extension.']
report=[]
for i,ids in enumerate(chains):
 p=path(ids); q=p.copy();q[0]+=2*(q[1]-q[0])/np.linalg.norm(q[1]-q[0]);q[-1]+=2*(q[-2]-q[-1])/np.linalg.norm(q[-2]-q[-1]);
 guard=sweep(q,1.4).intersect(clip); missing=guard.cut(s).Volume(); guard_inside=guard.intersect(s).Volume();
 c=p.copy();c[0]+=.5*(p[0]-p[1])/np.linalg.norm(p[0]-p[1]);c[-1]+=.5*(p[-1]-p[-2])/np.linalg.norm(p[-1]-p[-2]);c=np.round(c,8)
 tool=sweep(c,1); assert tool.isValid(); new=s.cut(tool); removed=s.Volume()-new.Volume(); valid=new.isValid() and len(new.Solids())==1
 print('G',i+1,'guard missing',missing,'inside',guard_inside,'guard total',guard.Volume(),'removed',removed,'valid',valid,flush=True)
 assert valid and removed>100,(i,removed)
 report.append(dict(id=f'G{i+1}',candidate_net=f'R{i}',net_verified=False,original_face_ids=ids,original_points_mm=p.tolist(),cutter_points_mm=c.tolist(),original_length_mm=float(np.linalg.norm(np.diff(p,axis=0),axis=1).sum()),end_extension_mm=.5,guard_radius_mm=1.4,guard_end_exclusion_mm=2,guard_volume_mm3=guard.Volume(),guard_outside_mm3=missing,guard_inside_mm3=guard_inside,removed_mm3=removed,valid=valid))
 lines += [f'_row_return_{i+1} = tube({[tuple(x) for x in c.tolist()]},r=1,segs=64)',f'center_body = center_body | cut(_row_return_{i+1})']; s=new
(R/'native/porta-center-returns.sculta').write_text('\n'.join(lines)+'\n')
cq.exporters.export(s,str(R/'reference-preview/center-returns.step'));cq.exporters.export(s,str(R/'reference-preview/center-returns.stl'),tolerance=.025,angularTolerance=.25)
m=trimesh.load(R/'reference-preview/center-returns.stl');out=dict(status='experimental; native Sculta not executed',grooves=report,initial_volume_mm3=base.Volume(),final_volume_mm3=s.Volume(),watertight=bool(m.is_watertight),winding=bool(m.is_winding_consistent),components=len(m.split(only_watertight=False)),triangles=len(m.faces),limitations=['Guard checks on independent CAD before each cut, not final Sculta surface. Open underside and 2mm end exclusions intentional.','Candidate R0–R3 associations are inferred from row order; no continuity confirmation.','Remaining side body routes, column nets, pin role and controller connections outstanding.'])
(R/'generated/return-report.json').write_text(json.dumps(out,indent=2)); print(out['watertight'],out['components'],out['final_volume_mm3'],flush=True)
