"""Actual source-informed center mouth tool independent cross-row/marker/hardware/M4 checks."""
from u_guard import *
x1,x2,z1,z2=-101.33,-100.,.8,.9;d=math.hypot(x2-x1,z2-z1);zi=(z1+z2)/2-math.sqrt(1-(d/2)**2)*(x2-x1)/d
s=cq.Solid.makeBox(x2-x1,7,zi+.1,V(x1,52.6,-.1)).rotate((0,0,0),(0,0,1),-6);s=intersect(s,load(R/'seam-proof/center-stock.step'))
rows=[]
def record(n,t):
 v=common(s,t);r=dict(name=n,overlap_mm3=v);rows.append(r);print(r,flush=True)
for row in [0,1]:record(f'other center row {row}',cq.importers.importStep(str(O/f'row-{row}-nominal-center-tool.step')).val())
for side in ['right','left']:
 for i,k in enumerate(layout(),1):record(f'{side} source marker {i}',marker(k,side))
for n,p in [('battery','../center-battery/out-latch/battery-with-native-latch.step'),('reset','../center-battery/out-latch/reset-unblended.step'),('power','../center-power/out/power-tool-positioned.step')]:record(n,load(p))
for side in ['right','left']:
 t=cq.importers.importStep(str(W/'out'/f'{side}-column-rail-guards.step')).val();record(f'{side} rail guards',t)
(O/'mouth-extra-guards.json').write_text(json.dumps(rows,indent=2));assert max(abs(x['overlap_mm3']) for x in rows)<1e-7
