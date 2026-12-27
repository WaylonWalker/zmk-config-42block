"""Native R02 partial anti-error fences and orientation fiducials; exact R04 unchanged."""
from pathlib import Path
import sys,math,json,hashlib
import cadquery as cq,numpy as np
from cadquery import Vector as V
from screen_orientations import load,poses,volume,overlap,bb,EXPECTED
def box(x0,x1,y0,y1,z0,z1):return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0))
def valid(a,label):assert a.isValid() and len(a.Solids())==1,(label,a.isValid(),len(a.Solids()));return a
def run(src,out):
 p,s,s0,base,plane,seat,to_jig=load(src)
 out.mkdir(exist_ok=True,parents=True)
 # Fences only outside actual correct R04 projected extrema. Upright prism from
 # base, full footprint intersected with R01 stock; no trapping overheads.
 # Nominal 0.25 mm+ clearance to the correct actual projected envelope.
 keys=[('left guard/sight fence',box(-18,-13.55,-6,13,0,24)),('front keyed fence',box(-8,-2,-10,-4.45,0,22))]
 # External vertical sight post on left fence, safely away from iron axis.
 before=base;report=[]
 for name,key in keys:
  assert overlap(key,s0)<1e-8 and key.distance(s0)>.25
  assert overlap(key,base)>1
  report.append(dict(name=name,correct_clearance_mm=key.distance(s0),added_mm3=volume(key.cut(base)),bbox_mm=bb(key)))
  base=valid(base.fuse(key).clean(),name)
 # Existing native three planes untouched; clear deep central relief unchanged.
 assert overlap(base,s0)<1e-8
 # Front base extension uses underside-open engraved text and orientation pointer.
 # Clear text scaled to physical plate land; native grooves, not flat render label.
 label=cq.Workplane('XY').workplane(offset=2.5).text('TMK-J01 R02',3.4,.6,combine=False,font='DejaVu Sans Mono',kind='bold').translate((0,-20.5,0)).val()
 orient=cq.Workplane('XY').workplane(offset=2.5).text('FRONT   ^',2.5,.6,combine=False,font='DejaVu Sans Mono',kind='bold').translate((0,-15.8,0)).val()
 for q in (label,orient):
  assert q.BoundingBox().ymax<-13.
  base=valid(base.cut(q).clean(),'engraving')
 # Engrave simple 2mm-high visual witness on top of left fence, not touch coupon.
 # Fixture exterior vertical side itself is vertical sight reference.
 # Full-height mechanical approach guard identical R01 interpretation.
 approach=cq.Solid.makeCylinder(7.,45,V(seat.x,seat.y,seat.z-2))
 assert overlap(approach,base)<1e-8
 assert max(overlap(s0.translate((0,0,z)),base) for z in [.25,1,3,10,25,40])<1e-8
 contacts={}
 for name,n in [('X',(1,0,0)),('Y',(0,1,0)),('Z',(0,0,1))]:
  faces=[f for f in s.Faces()if f.geomType()=='PLANE' and f.normalAt().dot(V(*n))>.99999 and f.Area()>100]
  vals=[sum(q.Area() for q in to_jig(f).intersect(b).Faces()) for f in faces for b in [before,base]]
  a=[sum(q.Area() for q in to_jig(f).intersect(before).Faces()) for f in faces]
  b=[sum(q.Area() for q in to_jig(f).intersect(base).Faces()) for f in faces]
  x,y=max(a,default=0),max(b,default=0);assert abs(x-y)<1e-6
  contacts[name]=dict(before=x,after=y)
 rows=[]
 for name,q,correct,corner in poses(p,s,to_jig):
  v0=overlap(q,before);v1=overlap(q,base);print('pose',name,v0,v1,flush=True)
  rows.append(dict(pose=name,correct=correct,corner=corner,original_overlap_mm3=v0,new_overlap_mm3=v1,blocked_at_nominal_registration=(v1>1.)))
 # Proven exact in legal nominal 24 orientations only; no global position search.
 blocked=[r for r in rows if not r['correct'] and r['blocked_at_nominal_registration']]
 unblocked=[r['pose'] for r in rows if not r['correct'] and not r['blocked_at_nominal_registration']]
 from raw_audit import raw
 shape=out/'TMK-J01-R02-partial-keyed-cradle.step';mesh=out/'TMK-J01-R02-partial-keyed-cradle.stl'
 cq.exporters.export(base,str(shape));base.exportStl(str(mesh),.03,.10,relative=False)
 r=raw(mesh);assert r['pass'],r
 # Preserve original source exact positive parts and export rendering only.
 cq.exporters.export(s0,str(out/'R04-intended-pose-render-only.step'))
 s0.exportStl(str(out/'R04-intended-pose-render-only.stl'),.03,.10,relative=False)
 result=dict(scope='R02 partial-keyed anti-error engineering candidate; no universal mistake-proof, no physical test or heating',source_id='TMK-9006-R04',source_sha256=EXPECTED,fences=report,fixture_bbox=bb(base),contacts=contacts,actual_part_overlap_mm3=overlap(s0,base),approach_overlap_mm3=overlap(approach,base),lift=[dict(z=z,overlap_mm3=overlap(s0.translate((0,0,z)),base))for z in [.25,1,3,10,25,40]],bore_axis=plane.toLocalCoords(-p.n+V(p.right_x,p.half_y,p.h)).toTuple(),orientation_rows=rows,blocked_wrong_count=len(blocked),remaining_unblocked=unblocked,raw=r,notes='Vertical side fences have no undercut; one or more wrong registered poses may still seat. Use FRONT and bore-up left-of-center witness. Real correct heat-set tool, no rocking etc remain owner checks.')
 (out/'r02-audit.json').write_text(json.dumps(result,indent=2));print(json.dumps({k:v for k,v in result.items()if k!='orientation_rows'},indent=2),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]).resolve(),Path(sys.argv[2]).resolve())
