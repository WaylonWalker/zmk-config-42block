"""Bounded service flex screen: same-length R0 only, other two held stationary."""
from pathlib import Path
import json
from scipy.optimize import brentq
from build_service_coupon import *
def run(out):
 side=cq.importers.importStep(str(out/'side.step')).val();center=cq.importers.importStep(str(out/'center.step')).val()
 other=[cq.importers.importStep(str(out/f'pigtail-{i}-guard.step')).val() for i in (2,3)]
 def pts(d,a):return [(-33.85+d,3.125,4.45),(-27,3.125,4.45+a),(-21,4.5,2.2),(-16,4.5,.45),(-14.9,4.5,.45)]
 baseline=filleted_wire(pts(0,0),.8)[0].Length()
 rows=[]
 for d in (0,1.25,2.5,3.75,5):
  if d==0: amp=0.
  else: amp=brentq(lambda a:filleted_wire(pts(d,a),.8)[0].Length()-baseline,0,8,xtol=1e-9)
  guard,L,rs=swept(pts(d,amp),bend=.8)
  overlaps=[common(guard,q) for q in [side,center,*other]]
  row=dict(travel=d,amp=amp,length=L,baseline=baseline,guard_OD=1.0,min_bend=min(rs),guard_overlap=overlaps)
  print(row,flush=True); rows.append(row)
  if max(overlaps)<1e-7: cq.exporters.export(guard,str(out/f'R0-flex-{d:g}mm.step'))
 result=dict(scope='actual same-run native one-wire mechanical flex witness only; other two guards held fixed, no full bundle motion nor actual GH latch and cable fit',pass_all=all(max(r['guard_overlap'])<1e-7 for r in rows),poses=rows)
 (out/'R0-flex-screen.json').write_text(json.dumps(result,indent=2))
if __name__=='__main__':run(R/'out')
