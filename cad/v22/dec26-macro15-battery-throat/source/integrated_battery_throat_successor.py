"""Optional native cable-route successor; never changes primary checkpoint or MX cutter."""
from narrow_merged import *
from raw_mesh_audit_vector import audit
base=Path('narrow-merged/final-candidate');d=Path('narrow-merged/complete');out=Path('narrow-merged/battery-throat-successor');out.mkdir(exist_ok=True)
def ld(p):return valid(cq.importers.importStep(str(p)).val(),str(p))
b=ld(base/'case.step');c=ld(base/'bottom-cover.step');dp=ld(base/'battery-door.step');t=ld(d/'battery-wire-throat-verified-native.step');w=ld(d/'proposed-wire-pair-path-REVIEW.step');pack=ld(d/'measured-pack-REVIEW.step');p=Narrow()
q=valid(cut(b,t),'native battery wire throat successor');loss=b.Volume()-q.Volume();print('cut complete',loss,flush=True)
keys=[(x,y) for y in (-8,11,30) for x in (-38,-19,0,19,38)];marks=[cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,2.2)) for x,y in keys];mv=sorted([s.Volume() for s in intersect(q,cq.Compound.makeCompound(marks)).Solids()]);expected=math.pi*.025**2*.5
assert len(mv)==15 and all(abs(v-expected)<1e-10 for v in mv)
r={'status':'optional native cable throat successor; no actual simultaneous connector/controller/physical fit proof','removed_mm3':loss,'case_added_mm3':cut(q,b).Volume(),'marker_volumes':mv,'measured_pack_case':overlap(pack,q),'wire_case':overlap(w,q),'wire_cover':overlap(w,c),'wire_door':overlap(w,dp),'case_cover':overlap(q,c),'case_door':overlap(q,dp),'cover_door':overlap(c,dp),'M4_guard_throat_overlap':[overlap(t,cylinder(6,12,x,y,0)) for x,y in mounts(p)]+[overlap(t,cylinder(6,14,44.5,-53.5,0))]}
print(json.dumps(r,indent=2),flush=True);assert loss>0 and max(r[k] for k in ('case_added_mm3','measured_pack_case','wire_case','wire_cover','wire_door','case_cover','case_door','cover_door'))<1e-5 and max(r['M4_guard_throat_overlap'])<1e-5
cq.exporters.export(q,str(out/'case.step'));f=out/'case-RAW-REVIEW.stl';q.translate((0,0,-q.BoundingBox().zmin)).exportStl(str(f),.025,.1);r['raw']=audit(f);(out/'full-battery-throat-audit.json').write_text(json.dumps(r,indent=2));print(r['raw'],flush=True)
