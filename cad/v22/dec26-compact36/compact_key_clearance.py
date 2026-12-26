"""Fast exact actual V9a lower material envelope vs source-native hardware/positive battery.
All actual booleans clipped to original case material z>=0; no mesh proxies.
"""
from compact_screen import *
from itertools import product
from math import sin,cos,radians

def main(ds):
 base,hw,pos=hardware();t=common(load('porta-geometry/lower-v9a/generated-native-negative.step'),cq.Solid.makeBox(60,60,10.1,V(-30,-30,0)));assert valid(t)
 # Actual source cut volume within case. Include 1mm lateral safety offsets.
 zones=[(n,q) for n,s,q in hw];zones.append(('positive_battery',pos));reports=[]
 bb=t.BoundingBox()
 for d in ds:
  keys=build_layout(candidate(d));r=[]
  for hand in ['right','left']:
   for i,k in enumerate(keys):
    px=k['x'] if hand=='right' else -k['x'];py=k['y'];ang=radians(k['rotation'] if hand=='right' else -k['rotation']);cc,ss=cos(ang),sin(ang)
    pts=[(px+cc*x-ss*y,py+ss*x+cc*y) for x,y in product((bb.xmin,bb.xmax),(bb.ymin,bb.ymax))]
    xmin=min(x for x,y in pts);xmax=max(x for x,y in pts);ymin=min(y for x,y in pts);ymax=max(y for x,y in pts)
    hits=[]
    for n,s in zones:
     z=s.BoundingBox();
     if z.xmax+1<xmin or z.xmin-1>xmax or z.ymax<ymin or z.ymin>ymax:continue
     hits.append((n,s))
    if not hits:continue
    a=placed(t,k,hand)
    for n,s in hits:
     v=overlap(a,s);g=max(overlap(a,s.translate((x,0,0))) for x in [-1,1]);
     if max(v,g)>1e-6:r.append(dict(hand=hand,key=i+1,component=n,actual_overlap_mm3=v,X1mm_guard_overlap_mm3=g))
  q=dict(inward_shift_mm=d,shoulder_gap_mm=140-2*d,stock_width_mm=322-2*d,conflicts=r);reports.append(q);print('FAST',q,flush=True)
  Path('compact-key-clearance-'+str(d)+'.json').write_text(json.dumps(q,indent=2))
if __name__=='__main__':main([float(x) for x in sys.argv[1:]])
