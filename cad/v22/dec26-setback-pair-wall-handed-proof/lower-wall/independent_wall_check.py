"""Independent per native solid check of saved local source/candidate floor.
No geometry edits. Report invalid Booleans; do not promote compound result."""
from pathlib import Path
import argparse,json,math
import cadquery as cq
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut,BRepAlgoAPI_Common
P=argparse.ArgumentParser();P.add_argument('proof',type=Path);A=P.parse_args();d=A.proof
def load(n):return cq.importers.importStep(str(d/(n+'.step'))).val()
def vol(q):return sum(s.Volume(1e-8)for s in q.Solids())
def boxes(a,b):
 x,y=a.BoundingBox(),b.BoundingBox();return x.xmax>=y.xmin and x.xmin<=y.xmax and x.ymax>=y.ymin and x.ymin<=y.ymax and x.zmax>=y.zmin and x.zmin<=y.zmax
def bo(a,b,op):
 f=a._bool_op((a,),(b,),op(),parallel=False).clean()
 if not f.isValid():return None,dict(error='invalid native Boolean',solids=len(f.Solids()),untrusted_volume=vol(f))
 return f,dict(volume_mm3=vol(f),solids=len(f.Solids()))
def com(a,b):
 if not boxes(a,b):return None,dict(volume_mm3=0,solids=0)
 try:return bo(a,b,BRepAlgoAPI_Common)
 except Exception as e:return None,dict(error=repr(e))
def cut(a,b):
 if not boxes(a,b):return a,dict(volume_mm3=vol(a),solids=len(a.Solids()))
 try:return bo(a,b,BRepAlgoAPI_Cut)
 except Exception as e:return None,dict(error=repr(e))
def cm_pair(a,b):
 rows=[];ss=[]
 for i,x in enumerate(a.Solids()):
  for j,y in enumerate(b.Solids()):
   z,v=com(x,y);v.update(first=i,second=j);rows.append(v)
   if z is not None:ss+=z.Solids()
 return ss,rows
def vrecords(rows):return sum(r.get('volume_mm3',0)for r in rows)if all('volume_mm3'in r for r in rows)else 'ERROR'
def loss(a,b):
 rows=[]
 for i,x in enumerate(a):
  w=x
  for j,y in enumerate(b):
   if not boxes(w,y):continue
   z,v=cut(w,y)
   if z is None:rows.append(dict(source=i,target=j,**v));w=None;break
   w=z
   if not w.Solids():break
  if w is not None:rows.append(dict(source=i,remaining_mm3=vol(w)))
 return rows
C0,S0,C1,S1,raw=map(load,['source-original-center-floor','source-original-side-floor','center-floor-revised-LOCAL','side-floor-revised-LOCAL','source-local-unsplit-floor'])
out={'scope':'Independent per-solid native replay from saved source-generated local BReps; no actual upper case, hole or root integration. Error rows invalidate exact proof.','solids':{n:len(q.Solids())for n,q in [('old_center',C0),('old_side',S0),('new_center',C1),('new_side',S1),('raw',raw)]},'volumes':{n:vol(q)for n,q in [('old_center',C0),('old_side',S0),('new_center',C1),('new_side',S1),('raw',raw)]},'walls':[]}
for i in (0,1):
 g=load(f'original-U{i}-guard-local')
 res={'row':i}
 for owner,old,new in [('center',C0,C1),('side',S0,S1)]:
  a,ar=cm_pair(old,g);b,br=cm_pair(new,g)
  l=loss(a,b);m=loss(b,a)
  res[owner]=dict(source_common_mm3=vrecords(ar),new_common_mm3=vrecords(br),source_common=ar,new_common=br,source_minus_new=l,new_minus_source=m)
 out['walls'].append(res)
 print('WALL PER SOLID',json.dumps(res),flush=True)
 (d/'independent-per-solid-wall.json').write_text(json.dumps(out,indent=2))
out['new_parts_common_rows']=cm_pair(C1,S1)[1]
# Every revised local solid must be fully in pre-split source native material.
# If coincident BRep directional cut fails, report explicitly, no pass.
out['new_center_outside_source']=loss(C1.Solids(),raw.Solids())
out['new_side_outside_source']=loss(S1.Solids(),raw.Solids())
(d/'independent-per-solid-wall.json').write_text(json.dumps(out,indent=2));print('UNION OUTSIDE',out['new_center_outside_source'],out['new_side_outside_source'],flush=True)
