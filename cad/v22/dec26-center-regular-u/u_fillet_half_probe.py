"""Native original half-U sweep then actual mid-cap edge R1 fillet, mirror.
Actual source edge selection: both elbows of half path. OCC may split analytic elliptical edge into multiple segments; select all segments of same elbow.
"""
from u_guard import *
from row_route_native import sweep
from center_return_native import pts
for row in [0,1,2]:
 P=pts(row);half=P[:3]+[(0,P[2][1],P[2][2])];s=sweep(half,1.,'right');groups={i:[] for i in range(2)}
 for e in s.Edges():
  if e.geomType()!='ELLIPSE':continue
  ds=[(e.Center()-V(*p)).Length for p in half[1:3]];i=ds.index(min(ds));
  if min(ds)<1.5:groups[i].append(e)
 print(row,[(i,len(es),[round(e.Length(),4) for e in es]) for i,es in groups.items()],flush=True)
 try:
  q=s.fillet(1.,groups[0]+groups[1]);assert valid(q);r=fuse(q,q.mirror('YZ'));assert valid(r);print('native authored half-U R1 successful',row,r.Volume(),flush=True);cq.exporters.export(r,str(O/f'row-{row}-u-source-r1.step'))
 except Exception as e:
  print('full exact R1 blocked',row,repr(e),flush=True)
  for i in range(2):
   try:
    q=s.fillet(1.,groups[i]);assert valid(q);print('single elbow R1 succeeded',row,i,q.Volume(),flush=True)
   except Exception as e:print('single elbow blocked',row,i,repr(e),flush=True)
