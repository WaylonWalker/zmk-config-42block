from narrow_merged import *
from native_clean_ledge import tools
from raw_mesh_audit_vector import audit
from pathlib import Path
D=Path('narrow-merged/clean-ledge-successor');r=json.loads((D/'local-guard.json').read_text());p=Narrow()
B=Path('narrow-merged/row-mouth-full-successor/case.step')
def ld(f):return valid(cq.importers.importStep(str(f)).val(),str(f))
b=ld(B);T=valid(fuse(*tools()).clean(),'native ledge relief')
q=valid(cut(b,T),'actual full native cleaned ledge successor');r['full_removed_mm3']=b.Volume()-q.Volume()
print('full removed',r['full_removed_mm3'],flush=True)
cq.exporters.export(q,str(D/'case.step'));q.exportStl(str(D/'case-RAW-REVIEW.stl'),.025,.1,relative=False);r['full_raw']=audit(D/'case-RAW-REVIEW.stl');print(r['full_raw'],flush=True)
r['full_added_mm3']=cut(q,b).Volume();keys=[(x,y)for y in(-8,11,30)for x in(-38,-19,0,19,38)]
marks=[cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,2.2))for x,y in keys]
mv=sorted([s.Volume()for s in intersect(q,cq.Compound.makeCompound(marks)).Solids()]);r['actual_marker_volumes']=mv
assert len(mv)==15 and all(abs(v-math.pi*.025**2*.5)<1e-10 for v in mv)
P=Path('narrow-merged/original-plate-recess-successor');c=ld(P/'bottom-cover.step');d=ld(P/'battery-door.step')
r['mating']={'case-cover':overlap(q,c),'case-door':overlap(q,d),'cover-door':overlap(c,d)}
assert r['full_added_mm3']<1e-5 and max(r['mating'].values())<1e-5
(D/'full-clean-ledge-audit.json').write_text(json.dumps(r,indent=2));print('final guard all pass',flush=True)
