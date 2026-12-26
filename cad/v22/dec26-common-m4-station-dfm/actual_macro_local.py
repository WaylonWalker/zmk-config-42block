"""Read-only native actual Macro15 successor station local delta/guard proof.
Actual source-generated BReps, not original reference. No full-body mutation.
"""
from station import *
import sys
def load(p):return cq.importers.importStep(str(p)).val()
def vol(q):return q.Volume() if q.Solids() else 0.
def inter(a,b):
 q=a.intersect(b).clean();assert q.isValid();return q
def main():
 root=Path(sys.argv[1]);body=load(root/'case.step');cover=load(root/'bottom-cover.step');door=load(root/'battery-door.step');O=Path('out');p=Station();old=macro_old()
 oldtool=socket(old);newtool=socket(p);rawdelta=newtool.cut(oldtool).clean();delta=rawdelta.intersect(box(20,0,18)).clean();below=rawdelta.Volume()-delta.Volume()
 addroot=rooted_boss(p).cut(rooted_boss(old)).clean().intersect(box(20,0,4)).clean()
 # Requires existing 2mm plate footprint below root flare at nominal outer ring.
 foot=cyl(p.boss_r+p.root_flare,-.1,0).cut(cyl(p.boss_r,-.1,0)).clean()
 rows=[]
 print('native socket added cut Z>=0',delta.Volume(),'intentional below-body mouth delta',below,'existing source cavity would remain',oldtool.cut(newtool).Volume(),'positive above-plate root addition',addroot.Volume(),flush=True)
 for x,y,h in [(-38,49.5,'cover'),(38,49.5,'cover'),(10,-83.5,'cover'),(49,-83.5,'cover'),(44.5,-53.5,'door')]:
  T=lambda q:q.translate((x,y,0));roi=T(box(16,-2.2,17));b=inter(body,roi);a=inter(door if h=='door' else cover,roi);d=T(delta);ar=T(addroot)
  existing_missing=vol(d.cut(b));root_foot_missing=vol(T(foot).cut(a))
  result=dict(x=x,y=y,part=h,source_local_case_solids=len(b.Solids()),source_local_plate_solids=len(a.Solids()),delta_cut_outside_existing_material_mm3=existing_missing,root_foot_missing_mm3=root_foot_missing)
  # Only local exact source body/plate proof, even if separate existing cavity contacts.
  bn=b.cut(d).clean();an=a.fuse(ar).clean()
  result.update(case_valid=bn.isValid(),case_solids=len(bn.Solids()),plate_valid=an.isValid(),plate_solids=len(an.Solids()),new_plate_case_overlap_mm3=ov(an,bn),insert_wall_missing_mm3=vol(T(wall(p)).cut(bn)),roof_guard_missing_mm3=vol(T(roof_guard(p)).cut(bn)),max_head_case_overlap_mm3=ov(T(max_envelope(p)),bn),max_head_plate_overlap_mm3=ov(T(max_envelope(p)),an),driver_case_overlap_mm3=ov(T(driver(p)),bn),driver_plate_overlap_mm3=ov(T(driver(p)),an))
  print(result,flush=True);rows.append(result)
  # Export one actual representative local source station for truthful section only.
  if x==-38 and y==49.5:
   for n,q in [('actual-source-old-case',b),('actual-source-old-plate',a),('actual-source-new-local-case',bn),('actual-source-new-local-plate',an),('actual-source-delta-tool',d)]:
    cq.exporters.export(q.translate((-x,-y,0)),str(O/(n+'.step')))
 (O/'actual-macro-local-dfm.json').write_text(json.dumps(dict(scope='actual source-generated complete Macro15 direct-board candidate read-only local proof; not full case/other source integration',delta_tool_volume=delta.Volume(),excluded_below_body_mouth_volume=below,added_root_volume=addroot.Volume(),rows=rows),indent=2))
if __name__=='__main__':main()
