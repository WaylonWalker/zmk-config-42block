"""Try genuine source-equivalent native Chamfer29 as direct .95mm equal offset
on actual .05-offset center seam top edges where source cap and seam profiles match.
Exact source geometry benchmark retained. No mesh edit or actual tolerance change.
"""
from center_propagation import *
s=load(O/'after-42-valid.step');r,_=rim(Rim());rl=r.mirror('YZ');edges=[]
for e in s.Edges():
 b=e.BoundingBox()
 if abs(b.zmin-23)<1e-5 and abs(b.zmax-23)<1e-5 and abs(e.Center().x)>40:
  t=r if e.Center().x>0 else rl;pts=[e.positionAt(u) for u in [.01,.25,.5,.75,.99]]
  if all(t.isInside(V(p.x,p.y,22.999),1e-6) for p in pts):edges.append(e)
print('eligible true matching edges',len(edges),flush=True)
try:
 direct=s.chamfer(.95,None,edges);assert valid(direct);print('direct actual analytic equal-offset valid',direct.Volume(),len(direct.Faces()),flush=True)
 old=load(O/'center-all-crossovers.step');guards=[]
 for x in [88.4625,-88.4625]:
  g=cq.Solid.makeBox(4,4,3,V(x-2,55.61245,20.05));a=intersect(old,g);b=intersect(direct,g);guards.append(dict(x=x,missing=cut(a,b).Volume(),extra=cut(b,a).Volume()))
 print('native exact local direct guards',guards,flush=True)
 q=O/'center-direct-equivalent-review.step';cq.exporters.export(direct,str(q));report=dict(status='native direct chamfer on matching seam edges, actual benchmark guard',old_volume_mm3=old.Volume(),new_volume_mm3=direct.Volume(),local_exact_difference=guards)
 # Only allow local recomposition if exact source geometry is equal within strict CAD integration tolerance.
 if max(max(abs(g['missing']),abs(g['extra'])) for g in guards)<1e-5:
  body=old
  for x in [88.4625,-88.4625]:
   g=cq.Solid.makeBox(4,4,3,V(x-2,55.61245,20.05));part=intersect(direct,g);body=cut(body,g).fuse(part).clean();assert valid(body)
  print('local native source-equivalent compositing valid',body.Volume(),flush=True)
  p=O/'center-native-equivalent-rim-review.step';cq.exporters.export(body,str(p));rr=load(p);f=O/'center-native-equivalent-rim-RAW-REVIEW.stl';rr.exportStl(str(f),.025,.1);m=mesh_audit(f);report['raw']=m;print(m,flush=True)
 else:report['status']='BLOCKED source geometry differs, no substitution'
 (O/'direct-equivalent-audit.json').write_text(json.dumps(report,indent=2))
except Exception as e:print('BLOCKED genuine native direct chamfer',repr(e),flush=True)
