"""Source-native 2 mm M4 plate telescoping upper taper + station-specific tip clearance.
Read-only actual Macro15 source assets, local proof only. No actual plate/insert alterations."""
from pathlib import Path
import sys,json,math
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'dec26-common-m4-station-dfm'))
from station import *
from raw_audit import raw
from dataclasses import dataclass
@dataclass(frozen=True)
class Fill:
 top_z:float=5.80
 taper_start:float=3.80
 top_r:float=3.25
 # .25mm radial installation relief and .65mm below insert.
def filled_boss(p,f=Fill()):
 r=p.boss_r;R=r+p.root_flare
 pts=[(0,-.15),(R,-.15),(R,0),(r,p.root_flare),(r,f.taper_start),(f.top_r,f.top_z),(0,f.top_z)]
 q=rev(pts)
 es=[e for e in q.Edges() if abs(e.BoundingBox().zmin-p.root_flare)<1e-7 and abs(e.BoundingBox().zmax-p.root_flare)<1e-7 and e.geomType()=='CIRCLE']
 assert len(es)==1
 return valid(q.fillet(p.root_fillet,es))
def filled_recess(p,f=Fill()):
 return plate_m4_recess(PlateRecess(plate_bottom=-p.thickness,seat_z=p.seat,boss_top=f.top_z,head_bore_d=p.head_bore_d,entry_chamfer=p.entry,shaft_bore_d=p.shaft_d))
def vol(q):return q.Volume() if q.Solids() else 0.
def longer_screw(p,L):
 return valid(cyl(7.22/2,p.seat-4,p.seat).fuse(cyl(2,p.seat,p.seat+L)).clean())
def top_material_guard(p):
 # Continuous .8mm shell outside the straight pilot and peaked roof, and
 # actual .8mm tip material beyond its end. Also protect insert OD wall.
 return cyl(p.pilot_r+p.wall,p.insert_start,p.roof_top+p.wall).cut(socket(p)).clean()
def select(b,T,old,p0):
 # Candidate comparison against positive source material. No hole allowed to
 # extend into any existing source cavity/wall. Use .1mm straight increments.
 for j in range(40,-1,-1):
  # maximum explicit straight tip beyond intended M4x8 = 4.0mm. Ensures
  # accidental M4x12 no bottoming only if geometry and head fit.
  ex=j/10.; p=replace(p0,tip_extra=ex)
  if ex<1.4:continue
  d=socket(p).cut(socket(old)).clean().intersect(box(20,0,30)).clean()
  if vol(T(d).cut(b))>1e-6:continue
  bn=valid(b.cut(T(d)).clean())
  if vol(T(top_material_guard(p)).cut(bn))>1e-6:continue
  return p,d,bn
 raise ValueError('No candidate preserving >=1.4 straight relief and .8 roof')
def main():
 root=Path(sys.argv[1]);body=cq.importers.importStep(str(root/'case.step')).val();cover=cq.importers.importStep(str(root/'bottom-cover.step')).val();door=cq.importers.importStep(str(root/'battery-door.step')).val()
 out=Path('wall16-all');out.mkdir(exist_ok=True)
 p0=Station(wall=1.6);old=macro_old();f=Fill()
 # Adding the upper taper to the plate must not recreate material in the
 # existing 4.5mm shaft, or change the original flat bearing.
 newboss=filled_boss(p0,f).cut(filled_recess(p0,f)).clean()
 priorboss=rooted_boss(old).cut(recess(old)).clean()
 add=newboss.cut(priorboss).clean();assert add.isValid() and add.Solids();foot=cyl(p0.boss_r+p0.root_flare,-.1,0).cut(cyl(p0.boss_r,-.1,0)).clean()
 rows=[]
 for x,y,kind in [(-38,49.5,'cover'),(38,49.5,'cover'),(10,-83.5,'cover'),(49,-83.5,'cover'),(44.5,-53.5,'door')]:
  T=lambda q:q.translate((x,y,0));roi=T(box(16,-2.2,30));b=valid(body.intersect(roi).clean());a=valid((door if kind=='door'else cover).intersect(roi).clean())
  p,d,bn=select(b,T,old,p0)
  an=valid(a.fuse(T(add)).clean());r=dict(x=x,y=y,kind=kind,tip_extra=p.tip_extra,straight_end=p.pilot_end,roof_top=p.roof_top,min_plate_radial_wall=f.top_r-p.shaft_d/2,top_to_insert=p.insert_start-f.top_z,min_socket_radial_clearance=p.socket_clear,added_positive_boss_mm3=vol(T(add).cut(a)),extra_socket_cut_mm3=vol(d),foot_missing=vol(T(foot).cut(a)),case_plate_overlap=ov(an,bn),native_1p6_pilot_roof_wall_missing=vol(T(top_material_guard(p)).cut(bn)),native_1p6_insert_wall_missing=vol(T(wall(p)).cut(bn)),max_driver_overlap=ov(T(driver(p)),an)+ov(T(driver(p)),bn),flat_bearing_max_head_mm2=ov(an,T(bearing(p,7.22)))/.05)
  r['screw_lengths']=[]
  for L in (8,10,12):
   e=T(longer_screw(p,L));r['screw_lengths'].append(dict(length=L,straight_tip_extra_mm=p.pilot_end-(p.seat+L),case_overlap_mm3=ov(e,bn),plate_overlap_mm3=ov(e,an)))
  assert max(r['foot_missing'],r['case_plate_overlap'],r['native_1p6_pilot_roof_wall_missing'],r['native_1p6_insert_wall_missing'],r['max_driver_overlap'])<1e-6,r
  assert abs(r['flat_bearing_max_head_mm2']-bearing(p,7.22).Volume()/.05)<1e-5
  print(r,flush=True);rows.append(r)
  if x==-38:
   for name,q in [('old-case',b),('old-plate',a),('new-case',bn),('new-plate',an),('new-socket',T(socket(p))),('new-screw',T(screw(p))),('insert',T(insert(p)))]:
    q=q.translate((-x,-y,0));cq.exporters.export(q,str(out/(name+'.step')))
    if name in ('new-case','new-plate'):
     fn=out/(name+'-ZUP.stl');q.translate((0,0,-q.BoundingBox().zmin)).exportStl(str(fn),.015,.08,relative=False);r[name+'_raw']=raw(fn);assert r[name+'_raw']['pass'],r
  (out/'report.json').write_text(json.dumps(dict(scope='actual source-local Macro15 direct-board candidate, not full body or different stations. Wrong screws are NOT approved; envelope only.',fill=asdict(f),rows=rows),indent=2))
if __name__=='__main__':main()
