from source_battery_corridor import *
import sys
R=Path('..');sys.path.insert(0,str((R/'porta-geometry/lower-v9a').resolve()));from serial_ops import cut,intersect,fuse
def ld(p):return cq.importers.importStep(str(p)).val()
vac=valid(fuse(ld(R/'battery-cone-native-equivalent/out-flat/battery-m4-roof-flat-world.step'),ld(O/'source-battery-corridor-full.step')),'actual source native vacancy');rows=[]
for i in [0,1]:
 s=ld(O/f'source-lead-{i}-world.step');g=ld(O/f'source-lead-guard-{i}-world.step');a=cut(g,vac);b=cut(s,vac);r={'i':i,'guard_outside_mm3':a.Volume(),'wire_outside_mm3':b.Volume(),'guard_outside_components':[{'bounds':box(q),'volume_mm3':q.Volume()}for q in a.Solids()]};rows.append(r);print(r,flush=True)
(O/'source-lead-guard-localization.json').write_text(json.dumps(rows,indent=2))
