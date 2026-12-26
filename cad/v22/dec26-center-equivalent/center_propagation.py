"""Propagate original pre-seam native key cuts into source-native center.
Do not mirror actual V9a cutter on left; use exact x/yaw policy. Cut only measured
positive native material, no reference inputs, no tolerance or mesh edits.
"""
from pathlib import Path
import sys,json,math,time,cadquery as cq
V=cq.Vector
R=Path('../porta-geometry').resolve();sys.path.insert(0,str(R));sys.path.insert(0,str(R/'lower-v9a'))
from serial_ops import cut,intersect
from layout_exact import build as layout
from lower_integration_v9 import placing,marker,load
from cap_well_round import tool as rounded,Well
from cap_rim_chamfer import build as rim,Rim
from mesh_audit import mesh_audit
O=Path('out');O.mkdir(exist_ok=True)
def bbox(a,b):
 x=a.BoundingBox();y=b.BoundingBox()
 return not(x.xmax<y.xmin or x.xmin>y.xmax or x.ymax<y.ymin or x.ymin>y.ymax or x.zmax<y.zmin or x.zmin>y.zmax)
def common(a,b):return intersect(a,b).Volume() if bbox(a,b) else 0.
def valid(s):return s.isValid() and len(s.Solids())==1
def save_report(report): (O/'progress.json').write_text(json.dumps(report,indent=2))
def main():
 original=load('../center-roof-orientation/out/center-transverse.step');body=original
 native=load(R/'lower-v9a/generated-native-negative.step')
 native=intersect(native,cq.Solid.makeBox(60,60,30.1,V(-30,-30,-20)))
 assert valid(native);print('actual native lower clipped z10.1',native.Volume(),flush=True)
 nq=load(R/'thumb-cleanup-probe/rounded-well-cutter.step');rq,_=rim(Rim());print('native rounded cap and rim tools ready',flush=True)
 ops=[]
 nb=native.BoundingBox();bb=body.BoundingBox()
 from itertools import product
 from seam_native import wire
 _,edges,_=wire();seam_edge_bounds=[e.BoundingBox() for e in edges]
 for side in ['right','left']:
  for i,k in enumerate(layout(),1):
   # use actual placement, never mirror full V9a cutter
   x=k['x'] if side=='right' else -k['x'];y=k['y'];a=math.radians(k['rotation'] if side=='right' else -k['rotation']);c,s=math.cos(a),math.sin(a)
   pts=[(x+c*u-s*v,y+s*u+c*v) for u,v in product([nb.xmin,nb.xmax],[nb.ymin,nb.ymax])]
   disjoint=max(q[0] for q in pts)<bb.xmin or min(q[0] for q in pts)>bb.xmax or max(q[1] for q in pts)<bb.ymin or min(q[1] for q in pts)>bb.ymax
   ymin,ymax=min(q[1] for q in pts),max(q[1] for q in pts)
   eligible=[e.xmax for e in seam_edge_bounds if e.ymin<=ymax+.1 and e.ymax>=ymin-.1]
   # Source center lies inside actual original seam path; add full .1mm gap
   # conservatively to path bound. Every native edge's full exact AABB used.
   seam_bound=max(eligible)+.1 if eligible else 0
   outside=min(q[0] for q in pts)>seam_bound if side=='right' else max(q[0] for q in pts)<-seam_bound
   ops.append(('v9a-lower',side,i,None if (disjoint or outside) else k,None))
 for side in ['right','left']:
  for typ,t in [('cap-rounded',nq),('cap-rim',rq)]:ops.append((typ,side,None,t if side=='right' else t.mirror('YZ'),None))
 report={'status':'in_progress','original_native_center_volume_mm3':original.Volume(),'source_chronology':'Original pre-seam cuts cross actual center; source lower z10.1, collective rounded cap well z10.1..28.35, rim chamfer z22..23','rows':[]}
 if (O/'progress.json').exists():
  old_report=json.loads((O/'progress.json').read_text())
  assert old_report['status']=='in_progress',old_report['status']
  checkpoints=sorted(O.glob('after-*-valid.step'));assert checkpoints
  body=load(checkpoints[-1]);report=old_report;print('resume exact native checkpoint',checkpoints[-1],len(report['rows']),flush=True)
 report['prefilter']='native seam edge analytic AABBs intersecting key Y range; .1mm conservative full gap margin; original native center only cut, so bound applies'
 completed={(r['feature'],r['side'],r['key']) for r in report['rows']}
 for n,(typ,side,i,t,m) in enumerate(ops):
  if (typ,side,i) in completed:continue
  if t is None:report['rows'].append(dict(feature=typ,side=side,key=i,status='conservative disjoint analytic bbox or source seam edge bounds'));continue
  if typ=='v9a-lower':m=marker(t,side);t=placing(native,t,side)
  if not bbox(body,t):report['rows'].append(dict(feature=typ,side=side,key=i,status='conservative disjoint bbox'));continue
  pre=body.Volume();ov=common(body,t)
  row=dict(feature=typ,side=side,key=i,positive_intersection_mm3=ov)
  if ov<=1e-7:
   row['status']='no positive material overlap';report['rows'].append(row);print(row,flush=True);save_report(report);continue
  before_marker=common(body,m) if m is not None else 0
  s=cut(body,t);ok=valid(s);post=s.Volume();after_marker=common(s,m) if m is not None and ok else None
  row.update(status='valid native cut' if ok else 'BLOCKED INVALID',valid=ok,solids=len(s.Solids()),removed_mm3=pre-post,marker_before_mm3=before_marker,marker_after_mm3=after_marker)
  report['rows'].append(row);print(row,flush=True);save_report(report)
  if not ok or pre-post<=0 or (before_marker>1e-8 and abs(before_marker-after_marker)>1e-7):
   report['status']='BLOCKED first failed native serial step';save_report(report);return
  body=s
  cq.exporters.export(body,str(O/f'after-{n+1:02d}-valid.step'))
 # Export and reload native BRep, preserve raw direct tessellation.
 step=O/'center-all-crossovers.step';cq.exporters.export(body,str(step));r=load(step);assert valid(r)
 report.update(status='valid BRep; mesh/hardware gates pending',final_volume_mm3=r.Volume(),material_removed_mm3=original.Volume()-r.Volume());save_report(report)
 for tol,ang in [(.025,.1),(.03,.12),(.04,.15),(.015,.08)]:
  rr=load(step);p=O/'center-all-crossovers-RAW-REVIEW.stl';rr.exportStl(str(p),tol,ang);m=mesh_audit(p);m.update(tolerance=tol,angular_tolerance=ang);print('raw',m,flush=True);report['raw_mesh']=m;save_report(report)
  if m['topology_pass']:break
 report['status']='valid native BRep raw clean' if report['raw_mesh']['topology_pass'] else 'valid BRep raw GATE FAIL';save_report(report)
if __name__=='__main__':main()
