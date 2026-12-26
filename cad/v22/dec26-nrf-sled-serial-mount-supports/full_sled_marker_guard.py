import cadquery as cq,json,math
from pathlib import Path
D=Path('full-mount-successor')
q=cq.importers.importStep(str(D/'case.step')).val()
keys=[(x,y)for y in(-8,11,30)for x in(-38,-19,0,19,38)]
mr=[cq.Solid.makeCylinder(.025,.5,cq.Vector(x-.635,y+3.81,2.2))for x,y in keys]
v=sorted(s.Volume()for s in q.intersect(cq.Compound.makeCompound(mr)).Solids())
assert len(v)==15 and max(abs(x-math.pi*.025**2*.5)for x in v)<1e-10
r={'actual_exact_marker_volumes':v,'count':15,'all_exact':True};(D/'full-mount-marker-guard.json').write_text(json.dumps(r,indent=2));print(r,flush=True)
