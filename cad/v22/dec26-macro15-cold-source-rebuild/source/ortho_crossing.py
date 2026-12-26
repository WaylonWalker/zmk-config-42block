"""Audit 19mm ortholinear local adjacency using checkpoint geometry generated
from V9a native source, no protected reference imports."""
import cadquery as cq,json
from serial_ops import intersect
from pathlib import Path
V=cq.Vector
n=cq.importers.importStep('../negative-refinement/v9-final-checkpoint/negative-0.05.step').val()
clip=cq.Solid.makeBox(60,60,10.1,V(-30,-30,0))
low=intersect(n,clip)
def tube(a,b,r=1):
 aa,bb=V(*a),V(*b);return cq.Solid.makeCylinder(r,(bb-aa).Length,aa,bb-aa)
tr=tube((-19,14,.9),(19,14,.9));br=tube((6.9,6,.8),(6.9,14.6,.8))
r={}
for dx,dy in [(19,0),(0,19),(19,19),(-19,19)]:
 t=low.translate((dx,dy,0))
 r[str((dx,dy))]={'lower_negative_overlap_mm3':intersect(low,t).Volume(),'row_trace_foreign_overlap_mm3':intersect(tr,t).Volume(),'branch_foreign_overlap_mm3':intersect(br,t).Volume()}
 print(dx,dy,r[str((dx,dy))],flush=True)
r['own_branch']=intersect(br,low).Volume();r['own_trunk']=intersect(tr,low).Volume();r['branch_trunk']=intersect(br,tr).Volume()
(Path('hardware-layout')/'ortholinear-crossing-audit.json').write_text(json.dumps(r,indent=2));print(r,flush=True)
