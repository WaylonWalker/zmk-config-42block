"""Audit measured-positive fit to actual original and accepted native cavity; source negatives read-only.
No material deletion, no core removal assumption. Pose sweep is evidence, not mounting recommendation.
"""
from pathlib import Path
import cadquery as cq,json,math
R=Path(__file__).resolve().parent;S=R.parent;W=S.parent.parent
V=cq.Vector
def load(p):return cq.importers.importStep(str(p)).val()
def v(q):return sum(s.Volume(1e-8) for s in q.Solids())
def bbox(s):b=s.BoundingBox();return [b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax]
parts=[]
for p in sorted((R/'out/socket-measured').glob('*.step')):
 if '-material-' in p.name:continue
 s=load(p);assert s.isValid();parts.append((p.stem,s))
ref=load(S/'negative-refinement/key-tool-hot-swap.step')
nat=load(S/'negative-refinement/v9-final-checkpoint/negative-0.05.step')
assert ref.isValid() and nat.isValid()
# Actual stock build plane z0..23; upper boundary irrelevant for socket but keep exact.
stock=cq.Solid.makeBox(30,32,23,V(-15,-16,0))
# Fit against reference negative and native negative from same stock, read-only diagnostics.
# Use separate exact part at each candidate Z; no assumed geometry removal.
rows=[]
for z in [1.8,1.5,1.0,.5,0.,-.3,-.6]:
 row=dict(z_mm=z,parts=[])
 for label,s in parts:
  q=s.translate((0,0,z));inside=q.intersect(stock)
  if v(inside)==0:row['parts'].append(dict(part=label,stock_overlap_mm3=0,original_uncut_mm3=0,v9a_uncut_mm3=0));continue
  rr=inside.cut(ref);nn=inside.cut(nat)
  r=dict(part=label,stock_overlap_mm3=v(inside),original_uncut_mm3=v(rr),v9a_uncut_mm3=v(nn),original_valid=rr.isValid(),v9a_valid=nn.isValid())
  row['parts'].append(r)
 row['sum_original_uncut_mm3']=sum(p['original_uncut_mm3'] for p in row['parts']);row['sum_v9a_uncut_mm3']=sum(p['v9a_uncut_mm3'] for p in row['parts'])
 rows.append(row);print(row,flush=True)
 (R/'out/socket-measured/negative-pose-sweep.json').write_text(json.dumps(dict(scope='actual original and native cutter against true z0 stock plane; no assumed core removal',rows=rows),indent=2))
# Original actual body and native right body at real nominal key pose.
orig_path=W/'porta-v21-audit/original-keyboard.step'
orig_solids=cq.importers.importStep(str(orig_path)).solids().vals()
for i,x in enumerate(orig_solids):
 b=x.BoundingBox();print('ORIGINAL PART',i,bbox(x),x.isValid(),flush=True)
right=max([s for s in orig_solids if s.BoundingBox().xmax>170 and s.BoundingBox().zmax>20 and s.BoundingBox().ylen>150],key=lambda q:q.Volume())
new=load(S/'porta-geometry/rim-chamfer-proof/right-rim-chamfer-v1.step')
key=next(p for p in json.loads((S/'configurator/full-native-42-studio/cap-layout.json').read_text())['placements'] if p['hand']=='right' and p['key']==2)
x,y,a=key['x'],key['y'],key['rotation'];bounds=cq.Solid.makeBox(28,26,8,V(-14,-13,-1)).rotate((0,0,0),(0,0,1),a).translate((x,y,0))
bodies={'original':right,'native':new};local={}
for n,s in bodies.items():
 try:q=s.intersect(bounds);local[n]=q;print(n,'source valid',s.isValid(),'crop valid',q.isValid(),'solids',len(q.Solids()),flush=True)
 except Exception as e:print(n,'crop failed',repr(e),flush=True)
result=[]
for z in [1.8,0.0]:
 for n,q in local.items():
  for tag,p in parts:
   s=p.rotate((0,0,0),(0,0,1),a).translate((x,y,z))
   try:o=q.intersect(s);row=dict(body=n,z=z,part=tag,overlap_mm3=v(o),valid=o.isValid(),source_valid=bodies[n].isValid(),crop_valid=q.isValid())
   except Exception as e:row=dict(body=n,z=z,part=tag,error=repr(e))
   result.append(row);print(row,flush=True)
   (R/'out/socket-measured/actual-body-pose-audit.json').write_text(json.dumps(dict(key=key,rows=result,scope='read-only actual original/native source bodies, no altered geometry; invalid original crop means diagnostic only'),indent=2))
