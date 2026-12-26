"""Inspect numerical sliver at actual compact center native seam/rim; genuine
source-equivalent direct native bevel only if exact local material preserved.
No exported mesh edits or tolerance changes.
"""
from family import *
from family_proof import cut,common,valid
from family_rim import build_rim
from compact_screen import candidate
from pathlib import Path
import json,math
P=Path('full-population-flat/center');f=candidate(16.5);before=cq.importers.importStep(str(P/'checkpoint-left-18.step')).solids().val();old=cq.importers.importStep(str(P/'center-full-native.step')).solids().val();r,_=build_rim(f);rl=r.mirror('YZ');edges=[];rows=[]
for i,e in enumerate(before.Edges()):
 b=e.BoundingBox();c=e.Center()
 if abs(b.zmin-23)<1e-5 and abs(b.zmax-23)<1e-5:
  t=r if c.x>0 else rl;ins=[t.isInside(V(p.x,p.y,22.999),1e-6) for u in [.01,.25,.5,.75,.99] for p in [e.positionAt(u)]]
  row=dict(i=i,center=c.toTuple(),length_mm=e.Length(),inside_rim=ins);rows.append(row)
  if all(ins):edges.append(e);print('eligible',row,flush=True)
print('eligible all',len(edges),flush=True);(P/'numerical-sliver-native-edge-screen.json').write_text(json.dumps(rows,indent=2))
try:
 direct=before.chamfer(.95,None,edges);assert valid(direct);print('direct valid',direct.Volume(),flush=True)
 out=P/'equivalent-rim';out.mkdir(exist_ok=True);x,y=-40.793724,-4.1148195;g=cq.Solid.makeBox(3,3,3,V(x-1.5,y-1.5,20.05));a=common(old,g);b=common(direct,g);A=cut(a,b).Volume();B=cut(b,a).Volume();print('local source-equivalent guard',A,B,flush=True);assert max(A,B)<1e-5
 body=cut(old,g).fuse(b).clean();assert valid(body);print('native valid recomposition',body.Volume(),flush=True);cq.exporters.export(body,str(out/'center-native-source-equivalent.step'));body.exportStl(str(out/'center-native-source-equivalent-RAW.stl'),.025,.1,relative=False);(out/'equivalence.json').write_text(json.dumps(dict(local_exact_missing_mm3=A,local_exact_added_mm3=B,whole_old_volume_mm3=old.Volume(),whole_new_volume_mm3=body.Volume(),native_valid=True),indent=2))
except Exception as e:print('BLOCKED no native equivalent substitution',repr(e),flush=True)
