"""Actual candidate mechanical solder-tail axes (no electrical assignments).
Test actual current native case and sled. Wire approach routes separate."""
from round_header_native_v2 import *
from pathlib import Path
import json
R=Path(__file__).resolve().parent;S=R.parent;D=R/'out-capture-gap-v2';p=Header(mating_face_gap=.75)
def ld(f):return cq.importers.importStep(str(f)).val()
def v(q):return sum(x.Volume()for x in q.Solids())
def co(a,b):return v(a.intersect(b))
case=ld(S/'macro15/mechanical-assembly-review/latest-controller-local-case.step');main=ld(D/'sled-main-native.step');keeper=ld(D/'sled-keeper-native.step')
r=[];guards=[]
for i,x in enumerate(p.xs):
 for j,y in enumerate(p.ys):
  # nominal solder bead/strain guard OD1.25, z11.33..12.63 around real
  # round tail, not an OEM electrical connection or complete harness.
  q=cq.Solid.makeCylinder(.625,1.3,V(x,y,11.33));tail=cq.Solid.makeCylinder(p.male_pin_d/2,p.female_tail,V(x,y,p.female_top))
  d=dict(row=i,index=j,xyz=[x,y,11.98],tail_z=[p.female_top,p.tail_tip],guard_d_mm=1.25,guard_z=[11.33,12.63],case_guard_overlap=co(q,case),sled_guard_overlap=co(q,main)+co(q,keeper),case_tail_overlap=co(tail,case));r.append(d);guards.append(q)
  print(d,flush=True)
allg=cq.Compound.makeCompound(guards);cq.exporters.export(allg,str(D/'all-26-solder-tail-guards-REVIEW.step'));allg.exportStl(str(D/'all-26-solder-tail-guards-REVIEW.stl'),.025,.1,relative=False)
(D/'actual-solder-tail-guard-map.json').write_text(json.dumps(dict(scope='actual provisional four-strip source stack; native mechanical terminal guard only, unconfirmed purchased dimensions and electrical mapping',rows=r,max_case_guard_overlap=max(x['case_guard_overlap']for x in r),max_sled_guard_overlap=max(x['sled_guard_overlap']for x in r),max_case_tail_overlap=max(x['case_tail_overlap']for x in r)),indent=2))
