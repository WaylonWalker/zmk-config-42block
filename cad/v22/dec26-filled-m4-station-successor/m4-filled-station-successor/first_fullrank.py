"""Fast exact first actual source-local Macro15 section, source clip immutable."""
from successor import *
p0=Station();old=macro_old();f=Fill();src=Path('out')
b=cq.importers.importStep(str(src/'old-case.step')).val();a=cq.importers.importStep(str(src/'old-plate.step')).val()
newboss=filled_boss(p0,f).cut(filled_recess(p0,f)).clean();priorboss=rooted_boss(old).cut(recess(old)).clean()
add=newboss.cut(priorboss).clean();assert add.isValid()
an=valid(a.fuse(add).clean());print('filled plate volume delta',an.Volume()-a.Volume(),flush=True)
rows=[]
for w in (1.6,1.2,.8):
 # Conservative source-local actual crop top Z17 constrains max roof. No
 # material outside crop may be credited. Start nearest likely candidate.
 for j in range(40,13,-1):
  p=replace(p0,tip_extra=j/10,wall=w)
  if p.roof_top+w>b.BoundingBox().zmax+1e-7: continue
  dt=socket(p).cut(socket(old)).clean().intersect(box(20,0,30)).clean()
  missing=vol(dt.cut(b))
  if missing>1e-6:continue
  bn=valid(b.cut(dt).clean())
  gm=vol(top_material_guard(p).cut(bn))
  if gm>1e-6:continue
  r=dict(wall=w,extension=p.tip_extra,pilot_end=p.pilot_end,roof_top=p.roof_top,roof_guard_missing=gm,positive_cut_outside=missing,plate_case_overlap=ov(an,bn),insert_wall_missing=vol(wall(p).cut(bn)),bearing_area=ov(an,bearing(p,7.22))/.05,screw_lengths=[dict(length=L,margin=p.pilot_end-(p.seat+L),case_overlap=ov(longer_screw(p,L),bn),plate_overlap=ov(longer_screw(p,L),an))for L in (8,10,12)])
  print('rank',r,flush=True);rows.append(r)
  if len(rows)==1:
   o=Path('first-fullrank');o.mkdir(exist_ok=True)
   for name,q in [('old-case',b),('old-plate',a),('new-case',bn),('new-plate',an)]:
    cq.exporters.export(q,str(o/(name+'.step')))
    if name.startswith('new'):
     fn=o/(name+'-ZUP.stl');q.translate((0,0,-q.BoundingBox().zmin)).exportStl(str(fn),.015,.08,relative=False);r[name+'_raw']=raw(fn);assert r[name+'_raw']['pass']
  break
 else:rows.append(dict(wall=w,none=True))
 (Path('first-fullrank')/'rank.json').write_text(json.dumps(rows,indent=2))
