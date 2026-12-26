"""Actual source-corridor successor positive assembly wire guard check, including
native positive reset holder and updated owner-common service door. No hookup.
"""
from source_battery_corridor import *
import sys
R=Path('..');sys.path.insert(0,str((R/'porta-geometry/lower-v9a').resolve()));from serial_ops import intersect
def ld(p):return cq.importers.importStep(str(p)).val()
def ov(a,b):return intersect(a,b).Volume()
items={'actual_center':O/'center-source-corridor-review.step','reset_holder':R/'reset-hardware/out/reset-holder-installed.step','power_holder':R/'power-holder/out/power-holder-installed.step','power_grip':R/'power-holder/out/power-grip-installed.step','door_standard':R/'center-door-standard-recess/out/door-standard-world.step','plate0':R/'broad-plate-service-v2/out/plate-0-M4-service.step','plate1':R/'broad-plate-service-v2/out/plate-1-M4-service.step','battery_foil':O/'flipped-foil-world.step'};qs={n:ld(p)for n,p in items.items()};rows=[]
for i in [0,1]:
 g=ld(O/f'source-lead-v2-guard-{i}-world.step');s=ld(O/f'source-lead-v2-{i}-world.step');r={'i':i,'guard_mm3':{},'nominal_wire_mm3':{}}
 for n,q in qs.items():
  r['guard_mm3'][n]=ov(g,q);r['nominal_wire_mm3'][n]=ov(s,q);print(i,n,r['guard_mm3'][n],r['nominal_wire_mm3'][n],flush=True)
 rows.append(r)
(O/'source-lead-v2-actual-case-guard.json').write_text(json.dumps(rows,indent=2))
