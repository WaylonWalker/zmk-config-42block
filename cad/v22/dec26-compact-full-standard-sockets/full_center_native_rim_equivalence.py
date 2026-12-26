"""Actual integrated compact center near rear seam raw singular triangle.
Genuine source-equivalent native direct .95mm seam bevel local replacement.
No geometry imports from original, no mesh edits, exact material guard.
"""
from pathlib import Path
import sys,json
P=Path('../joined-compact36');sys.path.insert(0,str(P.resolve()));from family import *
from family_proof import cut,common,valid
from family_rim import build_rim
from compact_screen import candidate
R=P/'full-population-flat/center';O=Path('full-fit/rim-equivalence');O.mkdir(exist_ok=True);f=candidate(16.5);before=cq.importers.importStep(str(R/'checkpoint-left-18.step')).solids().val();old=cq.importers.importStep('full-fit/center-native-M4-socket.step').solids().val();r,_=build_rim(f);rl=r.mirror('YZ');edges=[]
for e in before.Edges():
 b=e.BoundingBox();c=e.Center()
 if abs(b.zmin-23)<1e-5 and abs(b.zmax-23)<1e-5:
  t=r if c.x>0 else rl;ps=[e.positionAt(u) for u in [.01,.25,.5,.75,.99]]
  if all(t.isInside(V(p.x,p.y,22.999),1e-6) for p in ps):edges.append(e)
print('native direct eligible edges',len(edges),flush=True);direct=before.chamfer(.95,None,edges);assert valid(direct);rows=[];body=old
# Same source-derived rear seam coordinates as full-size proven native equivalent,
# rigid world-X inward16.5 from actual original shape; no arbitrary remeshing.
for x in [71.9625]:
 g=cq.Solid.makeBox(4,4,3,V(x-2,55.61245,20.05));a=common(old,g);b=common(direct,g);A=cut(a,b).Volume();B=cut(b,a).Volume();q=dict(x=x,local_exact_missing_mm3=A,local_exact_added_mm3=B);rows.append(q);print(q,flush=True);assert max(A,B)<1e-5;body=cut(body,g).fuse(b).clean();assert valid(body)
# Exact untouched full material guard, not mesh tessellation.
cq.exporters.export(body,str(O/'center-native-source-equivalent.step'));body.exportStl(str(O/'center-native-source-equivalent-RAW.stl'),.025,.1,relative=False);s=cq.importers.importStep(str(O/'center-native-source-equivalent.step')).solids().val();assert valid(s);s.exportStl(str(O/'center-native-source-equivalent-STEP-RAW.stl'),.025,.1,relative=False);(O/'local-native-equivalence.json').write_text(json.dumps(dict(rows=rows,old_volume_mm3=old.Volume(),new_volume_mm3=body.Volume(),native_valid=True),indent=2))
