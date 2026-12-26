"""Exact assembly STEP datum, preliminary nominal battery pair and front raceway guards.
No part mutation; native representative electronics only, not actual purchased devices.
"""
import sys, json,cadquery as cq,math
from pathlib import Path
sys.path[:0]=['.'];from narrow_merged import *
D=Path('power-harness');M=Path('narrow-merged');R=Path('..');P=M/'original-plate-recess-successor';C=M/'complete';V=cq.Vector
ld=lambda p:cq.importers.importStep(str(p)).val()
def b(q):return bbox(q)
def pose(q):return q.translate((-180,60,0)).rotate((0,0,0),(0,0,1),-90).translate((-36,-91,0))
cover=ld(P/'bottom-cover.step');door=ld(P/'battery-door.step');sc=ld(P/'all-five-common-SHCS.step');holder=pose(ld(R/'right-controller/positive-holder/out-v4-fit/nrf-holder-native-positioned.step'));board=pose(ld(R/'recovered-positive-hardware/out/nrf-v2-refined/nrf-v2-installed-pcb.step'));pack=ld(C/'measured-pack-REVIEW.step');plug=ld(C/'detached-service-plug-guard-REVIEW.step');reset=ld(C/'reset_holder-positive-REVIEW.step');ph=ld(C/'power_holder-positive-REVIEW.step');w=ld(C/'proposed-wire-pair-path-REVIEW.step');
qs={'cover':cover,'door':door,'M4':sc,'holder':holder,'PCB':board,'pack':pack,'plug-detached':plug,'reset-holder':reset,'power-holder':ph,'battery-source-pair':w};print('actual assembly bounds',{k:b(q)for k,q in qs.items()},flush=True)
# Small native front straight witness OD.7, guard OD.9, two independent lane offsets.
def cyl(a,b,r):a=V(*a);b=V(*b);d=b-a;return cq.Solid.makeCylinder(r,d.Length,a,d.normalized())
front=[cyl((-18,y,.55),(24,y,.55),.45)for y in [-75.05,-75.95]]
report={'assembly_bounds':{k:b(q)for k,q in qs.items()},'prior_battery_pair_actual_positive_overlap':{k:overlap(w,v)for k,v in qs.items()if k not in ['battery-source-pair']},'detached_plug_actual_positive_overlap':{k:overlap(plug,v)for k,v in qs.items()if k not in ['plug-detached']},'front_witness':[{k:overlap(a,v)for k,v in qs.items()if k not in ['battery-source-pair','plug-detached']}for a in front]}
print(report,flush=True);(D/'actual-assembly-preflight.json').write_text(json.dumps(report,indent=2))
for n,q in [('macro-nrf-holder',holder),('macro-nrf-representative-pcb',board)]:cq.exporters.export(q,str(D/(n+'.step')))
