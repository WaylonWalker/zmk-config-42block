"""Separate native full-body row mouth successor after exact local guards.
Preserve asym current candidate; only new lower lips relative to old routes.
"""
from native_row_mouth_relief import *
from raw_mesh_audit_vector import audit
P=Path('narrow-merged/natural-manifold-asymmetric-successor');C=Path('narrow-merged/original-plate-recess-successor');D=Path('narrow-merged/row-mouth-full-successor');D.mkdir(exist_ok=True);p=Narrow();m=Mouth();keys=[(x,y) for y in(-8,11,30) for x in(-38,-19,0,19,38)];local=json.loads(Path('narrow-merged/row-mouth-proof/native-row-mouth-local-audit.json').read_text());assert max(local['M4_guard_overlap']+list(local['hardware_overlap'].values()))<1e-5
b=valid(cq.importers.importStep(str(P/'case.step')).val(),'asym native body baseline');body=b;stages=[]
rows=[row_relief(y,p,m) for y in(-8,11,30)];branches=[branch_relief(x,y,p,m) for x,y in keys]
for name,tools in [('3 straight rows',rows)]+[(f'5 local branch mouths row{i+1}',branches[i*5:i*5+5]) for i in range(3)]:
 v=body.Volume()
 try:body=valid(cut(body,*tools),name);method='native simultaneous'
 except Exception:
  for t in tools:body=valid(cut(body,t),name+' native serial')
  method='native serial'
 stages.append({'stage':name,'removed_mm3':v-body.Volume(),'method':method});print(stages[-1],flush=True)
step=D/'case.step';cq.exporters.export(body,str(step));f=D/'case-RAW-REVIEW.stl';body.exportStl(str(f),.025,.1);raw=audit(f);print(raw,flush=True)
mr=[cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,2.2)) for x,y in keys];mv=sorted([s.Volume() for s in intersect(body,cq.Compound.makeCompound(mr)).Solids()]);assert len(mv)==15 and all(abs(v-math.pi*.025**2*.5)<1e-10 for v in mv)
# Material difference exact: no additions, newly removed solid lies only at
# underside lower lip; verify actual difference bbox not just source formula.
added=cut(body,b).Volume();lost=cut(b,body);bb=bbox(lost);assert bb[5]<.301 and added<1e-5
r={'status':'separate actual native full body lower-only row access improvement, no cutter change, physical fit pending','stages':stages,'full_raw':raw,'total_removed_mm3':b.Volume()-body.Volume(),'added_material_mm3':added,'actual_removed_material_bbox':bb,'marker_volumes':mv}
print('actual native difference',r,flush=True);(D/'row-mouth-full-audit.json').write_text(json.dumps(r,indent=2))
c=valid(cq.importers.importStep(str(C/'bottom-cover.step')).val(),'new cover');d=valid(cq.importers.importStep(str(C/'battery-door.step')).val(),'new door');sc=cq.importers.importStep(str(C/'all-five-common-SHCS.step')).val();r.update(body_cover=overlap(body,c),body_door=overlap(body,d),cover_door=overlap(c,d),screw_body=overlap(sc,body),screw_cover=overlap(sc,c),screw_door=overlap(sc,d));assert max(r[k] for k in ('body_cover','body_door','cover_door','screw_body','screw_cover','screw_door'))<1e-5
(D/'row-mouth-full-audit.json').write_text(json.dumps(r,indent=2));print('all final mating',r,flush=True)
