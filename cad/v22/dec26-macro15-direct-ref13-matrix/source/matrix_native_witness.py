"""Macro15 native mechanical bus routing study.

No inferred board terminals: row and column buses stop at stacked staging lanes
within the already-native nRF manifold. Source guide axes, floor and key centers
follow the reviewed Narrow layout. Actual terminal-to-bus tap and the final
staging-to-board connection must be separately verified on genuine parts.
"""
from pathlib import Path
import argparse,json,math,hashlib,os
import numpy as np
import cadquery as cq
V=cq.Vector
ROWS=(-8,11,30);COLS=(-38,-19,0,19,38)
WIRE_R=.35;GUARD_R=.40
def valid(s):
 assert s.isValid() and len(s.Solids())==1
 return s
def vv(p):return V(*map(float,p))
def native_path(pts,desired=2.0):
 a=np.array(pts,float);n=len(a);ts=np.zeros(n);rs=np.zeros(n);theta=np.zeros(n);lengths=np.linalg.norm(np.diff(a,axis=0),axis=1)
 assert np.all(lengths>1e-6)
 for i in range(1,n-1):
  u=(a[i]-a[i-1])/lengths[i-1];w=(a[i+1]-a[i])/lengths[i];theta[i]=math.acos(float(np.clip(u@w,-1,1)));t=math.tan(theta[i]/2)
  if t>1e-8:ts[i]=min(desired*t,.45*lengths[i-1],.45*lengths[i]);rs[i]=ts[i]/t
 es=[];start=a[0]
 for i in range(1,n-1):
  if ts[i]<1e-8:continue
  u=(a[i]-a[i-1])/lengths[i-1];w=(a[i+1]-a[i])/lengths[i];x=a[i]-u*ts[i];y=a[i]+w*ts[i];c=x+rs[i]*(w-u*(u@w))/np.linalg.norm(w-u*(u@w));mid=c+rs[i]*(x+y-2*c)/np.linalg.norm(x+y-2*c)
  if np.linalg.norm(x-start)>1e-8:es.append(cq.Edge.makeLine(vv(start),vv(x)))
  es.append(cq.Edge.makeThreePointArc(vv(x),vv(mid),vv(y)));start=y
 if np.linalg.norm(a[-1]-start)>1e-8:es.append(cq.Edge.makeLine(vv(start),vv(a[-1])))
 w=cq.Wire.assembleEdges(es);assert w.isValid();return w,[float(r)for r in rs if r>1e-8]
def sweep(w,r):
 e=w.Edges()[0];p=e.startPoint();v=e.tangentAt(0);return valid(cq.Solid.sweep(cq.Wire.makeCircle(r,p,v),[],w,makeSolid=True,isFrenet=False))
def tube(a,b,r):
 a,b=vv(a),vv(b);v=b-a;return valid(cq.Solid.makeCylinder(r,v.Length,a,v.normalized()))
def overlap(a,b):
 A,B=a.BoundingBox(),b.BoundingBox()
 if A.xmax<B.xmin or B.xmax<A.xmin or A.ymax<B.ymin or B.ymax<A.ymin or A.zmax<B.zmin or B.zmax<A.zmin:return 0.
 return a.intersect(b).Volume()
def circuits():
 for i,y in enumerate(ROWS):
  yy=y+(12 if y==30 else 14);z=7.3+i
  # Need real small enough first bend to stay inside the native deep side
  # trunk; the return path rises to the three dedicated upper staging lanes.
  pts=[(45.5,yy,.45),(-52.75,yy,.45),(-52.75,yy-4,.45),(-52.75,yy-12,z),(-52.75,-32,z),(-39,-32,z),(-39,-41,z)]
  branches=[((x+6.9,y+6,.45),(x+6.9,yy+.15,.45))for x in COLS]
  yield f'row-{i+1}',pts,branches,1.6
 for i,x in enumerate(COLS):
  xx=x-6.9;z=2.3+i
  # Rise only within deep common trunk. Increasing Z keeps later conductors
  # above earlier column rises; enter manifold toward the staging datum.
  pts=[(xx,35,1.3),(xx,-27,1.3),(xx,-30,z),(xx,-33.4,z),(-39,-33.4,z),(-39,-43,z)]
  yield f'column-{i+1}',pts,[],1.6
def main():
 a=argparse.ArgumentParser();a.add_argument('--case',type=Path,required=True);a.add_argument('--output',type=Path,required=True);a.add_argument('--solids',nargs='*',type=Path,default=[]);a.add_argument('--no-body-check',action='store_true',help='Diagnostic native conductor construction only; no fit proof');x=a.parse_args()
 d=x.output;d.mkdir(parents=True,exist_ok=True);body=None if x.no_body_check else valid(cq.importers.importStep(str(x.case)).val());others={} if x.no_body_check else {f.stem:cq.importers.importStep(str(f)).val() for f in x.solids}
 nets={};guards={};rep=dict(source_commit=os.environ.get('GITHUB_SHA'),scope='Native source-axis bus and provisional nRF staging only; no board or switch pin termination; physical fit unverified',wire_od_mm=2*WIRE_R,guard_od_mm=2*GUARD_R,paths={},pairwise_guard_overlaps={},fit_proof_complete=False)
 def save(): (d/'matrix-native-witness.json').write_text(json.dumps(rep,indent=2)+'\n')
 for n,pts,branches,bend in circuits():
  w,rs=native_path(pts,bend);s=sweep(w,WIRE_R);g=sweep(w,GUARD_R)
  joins=[];lens=[]
  for A,B in branches:
   sw=tube(A,B,WIRE_R);gw=tube(A,B,GUARD_R);j=overlap(s,sw);assert j>1e-5;joins.append(j);lens.append((vv(B)-vv(A)).Length);s=valid(s.fuse(sw));g=valid(g.fuse(gw))
  nets[n]=s;guards[n]=g
  rr=dict(control_points=pts,length_mm=w.Length()+sum(lens),main_length_mm=w.Length(),branch_lengths_mm=lens,branch_join_mm3=joins,minimum_arc_radius_mm=min(rs),actual_arc_radii_mm=rs,actual_branch_points=branches,source_staging_z_mm=pts[-1][-1]);rep['paths'][n]=rr
  for lab,q in [('wire',s),('guard',g)]:cq.exporters.export(q,str(d/f'{n}-{lab}.step'));q.exportStl(str(d/f'{n}-{lab}.stl'),.025,.1,relative=False)
  save();print('native net',n,rr,flush=True)
 for i,(n,g) in enumerate(guards.items()):
  for k,h in list(guards.items())[i+1:]:
   v=overlap(g,h);rep['pairwise_guard_overlaps'][n+' / '+k]=v
   if v>1e-7:print('PAIR COLLISION',n,k,v,flush=True)
  save()
 if not x.no_body_check:
  for n,g in guards.items():
   vals={'case':overlap(g,body),**{k:overlap(g,h) for k,h in others.items()}}
   rep['paths'][n]['actual_guard_overlap_mm3']=vals;save();print('guard',n,vals,flush=True)
  rep['fit_proof_complete']=max([*rep['pairwise_guard_overlaps'].values(),*[v for r in rep['paths'].values() for v in r['actual_guard_overlap_mm3'].values()]])<1e-5
 save();print('fit_proof_complete',rep['fit_proof_complete'],flush=True)
if __name__=='__main__':main()
