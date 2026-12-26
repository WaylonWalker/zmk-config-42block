import cadquery as cq,json
from pathlib import Path
r=cq.importers.importStep('key-tool-hot-swap.step').solids().val();a=cq.importers.importStep('socket-base.step').solids().val()
# Negative-Y base section excludes the asymmetric socket retaining core, wire and rail.
clip=cq.Solid.makeBox(24,10,3.5,cq.Vector(-12,-12,-6.65))
r=r.intersect(clip);a=a.intersect(clip)
out={'scope':'Z -6.65..-3.15, Y <= -2, X ±12; no socket core, pin, rail or wire geometry','original_mm3':r.Volume(),'candidate_mm3':a.Volume(),'missing_mm3':r.cut(a).Volume(),'extra_mm3':a.cut(r).Volume()}
print(json.dumps(out,indent=2));Path('socket-base-audit.json').write_text(json.dumps(out,indent=2)+'\n')
