"""Exact native BRep minimum distances for critical battery/key proximity.
Full source-native cutter and both battery cutter variants; conservative actual
3D clearance without clipping outside case, exact extrema (not meshing).
"""
from family import *
from family_proof import valid,placed
from compact_screen import load,candidate
from itertools import product
from math import cos,sin,radians
from pathlib import Path
import sys
T=load('porta-geometry/lower-v9a/generated-native-negative.step')
batt=load('center-roof-orientation/out/battery-transverse.step').rotate((0,0,0),(0,0,1),-90).translate((0,25,1));new=load('center-battery/door-variant-v2/battery-new-m4-tool.step').rotate((0,0,0),(0,0,1),-90).translate((0,25,1));tb=T.BoundingBox();r=[]
for d in [float(x) for x in sys.argv[1:]]:
 keys=build_layout(candidate(d));rows=[]
 for hand in ['right','left']:
  for i,k in enumerate(keys):
   sg=1 if hand=='right' else -1;px=sg*k['x'];py=k['y'];aa=radians(sg*k['rotation']);cc,ss=cos(aa),sin(aa)
   ps=[(px+cc*x-ss*y,py+ss*x+cc*y) for x,y in product([tb.xmin,tb.xmax],[tb.ymin,tb.ymax])]
   xl,xh=min(x for x,y in ps),max(x for x,y in ps);yl,yh=min(y for x,y in ps),max(y for x,y in ps)
   # Bbox lower bound; if >5mm, cannot be limiting for the tested 1mm guard.
   q=batt.BoundingBox();dx=max(q.xmin-xh,xl-q.xmax,0);dy=max(q.ymin-yh,yl-q.ymax,0)
   if math.hypot(dx,dy)>5:continue
   t=placed(T,k,hand)
   for n,s in [('original_battery_tool',batt),('new_M4_battery_tool',new)]:
    dist=t.distance(s);row=dict(hand=hand,index=i+1,component=n,exact_distance_mm=dist);rows.append(row);print(d,row,flush=True)
 result=dict(inward_shift_mm=d,stock_width_mm=322-2*d,shoulder_gap_mm=140-2*d,minimum_exact_distance_mm=min((q['exact_distance_mm'] for q in rows),default=5),rows=rows);r.append(result);print('RESULT',result,flush=True);Path('distance-'+str(d)+'.json').write_text(json.dumps(result,indent=2))
