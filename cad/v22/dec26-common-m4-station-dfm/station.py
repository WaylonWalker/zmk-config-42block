"""Independent representative M4 station DFM proof, native source geometry.
Preserve owner Ø7.5 counterbore, .4 entry, Ø4.5 shaft, genuine flat cap seat.
No source case alteration, no additional structural hardware.
"""
import cadquery as cq, math,json
from dataclasses import dataclass,asdict,replace
from pathlib import Path
from common_shcs import M4 as Screw,positive as screw_positive
from original_plate_recess import PlateRecess,plate_m4_recess
V=cq.Vector
@dataclass(frozen=True)
class Station:
 family:str='macro2mm'
 thickness:float=2.;seat:float=2.45;boss_top:float=3.5;boss_r:float=5.25
 root_flare:float=.50;root_fillet:float=.15
 head_bore_d:float=7.5;entry:float=.4;shaft_d:float=4.5
 insert_od:float=6.3;insert_len:float=4.;grip:float=4.;screw_len:float=8.
 pilot_r:float=2.8;tip_extra:float=1.4;tip_r:float=.1
 socket_clear:float=.25;axial_clear:float=.30;slope:float=1.
 wall:float=.8;body_height:float=18.;sample_width:float=18.
 @property
 def insert_start(self):return self.seat+self.grip
 @property
 def screw_tip(self):return self.seat+self.screw_len
 @property
 def pilot_end(self):return self.screw_tip+self.tip_extra
 @property
 def straight_start(self):return self.boss_top+self.axial_clear+(self.boss_r+self.socket_clear-self.pilot_r)/self.slope
 @property
 def roof_top(self):return self.pilot_end+(self.pilot_r-self.tip_r)/self.slope
def valid(q):assert q.isValid() and len(q.Solids())==1;return q
def ov(a,b):return a.intersect(b).Volume()
def cyl(r,z0,z1):return cq.Solid.makeCylinder(r,z1-z0,V(0,0,z0))
def box(w,z0,z1):return cq.Solid.makeBox(w,w,z1-z0,V(-w/2,-w/2,z0))
def rev(points):return valid(cq.Workplane('XZ').polyline(points).close().revolve(360,(0,0),(0,1)).val())
def rooted_boss(p):
 # The positive root flares into the 2mm plate, narrowing upward at 45°.
 # A small actual tangent edge fillet on the transition, not a copied face.
 r=p.boss_r;R=r+p.root_flare
 if p.root_flare<=0:return cyl(r,-.1,p.boss_top)
 pts=[(0,-.15),(R,-.15),(R,0),(r,p.root_flare),(r,p.boss_top),(0,p.boss_top)]
 q=rev(pts)
 if p.root_fillet>0:
  es=[e for e in q.Edges() if abs(e.BoundingBox().zmin-p.root_flare)<1e-7 and abs(e.BoundingBox().zmax-p.root_flare)<1e-7 and e.geomType()=='CIRCLE']
  assert len(es)==1
  q=valid(q.fillet(p.root_fillet,es))
 return q
def recess(p):return plate_m4_recess(PlateRecess(plate_bottom=-p.thickness,seat_z=p.seat,boss_top=p.boss_top,head_bore_d=p.head_bore_d,entry_chamfer=p.entry,shaft_bore_d=p.shaft_d))
def socket(p):
 r=p.boss_r+p.socket_clear;R=r+p.root_flare;roof=p.boss_top+p.axial_clear
 # 45 degree internal receiving mouth, then existing cylindrical boss seat,
 # original <=45 roof transition to pilot entry, full straight tip clearance.
 pts=[(0,-.2),(R,-.2),(R,0)]
 if p.root_flare>0:pts.append((r,p.root_flare))
 pts += [(r,roof),(p.pilot_r,p.straight_start),(p.pilot_r,p.pilot_end),(p.tip_r,p.roof_top),(0,p.roof_top)]
 return rev(pts)
def build(p):
 plate=valid(box(p.sample_width,-p.thickness,0).fuse(rooted_boss(p)).clean().cut(recess(p)).clean())
 stock=box(p.sample_width,0,p.body_height);tool=socket(p);case=valid(stock.cut(tool).clean())
 return stock,plate,case,tool
def screw(p,d=7.22):return screw_positive(replace(Screw(),head_d=d),False).translate((0,0,p.seat))
def max_envelope(p):return valid(cyl(7.22/2,p.seat-4,p.seat).fuse(cyl(2,p.seat,p.screw_tip)).clean())
def driver(p):return cyl(3.464101615/2,-12,p.seat-4+.15)
def insert(p):
 return valid(cyl(p.insert_od/2,p.insert_start,p.insert_start+p.insert_len).cut(cyl(2,p.insert_start,p.insert_start+p.insert_len)).clean())
def wall(p):
 return cyl(p.insert_od/2+p.wall,p.insert_start,p.insert_start+p.insert_len).cut(cyl(p.insert_od/2,p.insert_start,p.insert_start+p.insert_len)).clean()
def roof_guard(p):
 return cyl(p.pilot_r+p.wall,p.pilot_end,p.roof_top+p.wall).cut(socket(p)).clean()
def bearing(p,head_d=7.):
 r=head_d/2-Screw().head_seat_chamfer;return cyl(r,p.seat,p.seat+.05).cut(cyl(p.shaft_d/2,p.seat,p.seat+.05)).clean()
def macro_old():
 # Exact original source hardware parameters incl .5mm pilot beyond tip.
 return Station(root_flare=0,root_fillet=0,tip_extra=.5)
def main():
 from raw_audit import raw
 O=Path('out');O.mkdir(exist_ok=True);rows=[]
 for name,p in [('source-macro-station',macro_old()),('rooted-extended-station',Station())]:
  st,a,b,t=build(p);e=max_envelope(p);s=screw(p);drv=driver(p);w=wall(p);roof=roof_guard(p)
  r=dict(name=name,parameters=asdict(p),head_gap_from_visible_underside=p.seat-4+p.thickness,head_max_radial_clearance=(p.head_bore_d-7.22)/2,flat_annulus_radial_span=(p.head_bore_d-p.shaft_d)/2,flat_bearing_nominal_source_mm2=ov(a,bearing(p,7.))/.05,flat_bearing_max_head_mm2=ov(a,bearing(p,7.22))/.05,expected_nominal_bearing_mm2=bearing(p,7.).Volume()/.05,expected_max_head_bearing_mm2=bearing(p,7.22).Volume()/.05,straight_tip_extra=p.pilot_end-p.screw_tip,straight_pilot_start=p.straight_start,insert_face=p.insert_start,roof_top=p.roof_top,static=dict(plate_case=ov(a,b),max_head_screw_plate=ov(e,a),max_head_screw_case=ov(e,b),actual_native_max_head_plate=ov(s,a),actual_native_max_head_case=ov(s,b),driver_plate=ov(drv,a),driver_case=ov(drv,b),insert_wall_missing=w.cut(b).Volume(),roof_guard_missing=roof.cut(b).Volume()))
  print(name,r,flush=True);assert max(r['static'].values())<1e-5 and abs(r['flat_bearing_nominal_source_mm2']-r['expected_nominal_bearing_mm2'])<1e-5 and abs(r['flat_bearing_max_head_mm2']-r['expected_max_head_bearing_mm2'])<1e-5
  for n,q in [('plate',a),('case',b),('socket',t),('maximum-screw',s),('insert',insert(p))]:
   cq.exporters.export(q,str(O/(name+'-'+n+'.step')))
   if n in ['plate','case']:
    q=q.translate((0,0,-q.BoundingBox().zmin));f=O/(name+'-'+n+'-ZUP.stl');q.exportStl(str(f),.015,.08,relative=False);r[n+'_raw']=raw(f);print('raw',name,n,r[n+'_raw'],flush=True);assert r[n+'_raw']['pass']
  rows.append(r)
 (O/'station-report.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':main()
