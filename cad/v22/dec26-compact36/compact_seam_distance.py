"""Exact native seam swept cutter vs unchanged actual battery tool distance.
The gap must retain at least 1mm native material around hardware before seam.
"""
from family import *
from compact_screen import load,candidate
from pathlib import Path
import sys
batt=load('center-roof-orientation/out/battery-transverse.step').rotate((0,0,0),(0,0,1),-90).translate((0,25,1));new=load('center-battery/door-variant-v2/battery-new-m4-tool.step').rotate((0,0,0),(0,0,1),-90).translate((0,25,1));tool=build_seam('narrow36')
for d in [float(x) for x in sys.argv[1:]]:
 t=tool.translate((-d,0,0));r=[]
 # source left hardware reach less than right, but check both.
 for hand,shape in [('right',t),('left',t.mirror('YZ'))]:
  for n,b in [('original_battery_tool',batt),('new_M4_battery_tool',new)]:
   v=shape.distance(b);q=dict(hand=hand,hardware=n,minimum_exact_seam_distance_mm=v);r.append(q);print(d,q,flush=True)
 q=dict(inward_shift_mm=d,stock_width_mm=322-2*d,shoulder_gap_mm=140-2*d,minimum_exact_distance_mm=min(x['minimum_exact_seam_distance_mm'] for x in r),rows=r);Path('seam-distance-'+str(d)+'.json').write_text(json.dumps(q,indent=2));print('RESULT',q,flush=True)
