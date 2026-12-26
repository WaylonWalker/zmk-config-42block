"""Deliberate wide36 2 mm lower plate candidate; source outline and five native
bosses unchanged. 3mm origin legacy hook recess omitted (would break 2mm skin).
Native common M4x8 cap recess and matching source receiving socket. Battery
outline source translated to 2mm underside plane, door NOT integrated.
No imported reference or cached CAD. Case sockets separately guarded.
"""
import argparse,json
from pathlib import Path
from dataclasses import asdict
import cadquery as cq
from broad_m4 import M4,vol,bcut,bcommon,bfuse,safe,socket,guard,screw,insert
from plate_boss import Plate,Boss,positive,plate_stock,split,centers,valid,V
from plate_m4_recess import PlateRecess,plate_m4_recess
from service_aperture import Service,aperture

def build(service=True):
 q=Plate(thickness=2.,split_x=-38.005);b=Boss(base_thickness=q.thickness);m=M4();s=plate_stock(q);p=positive(b);r=PlateRecess(plate_bottom=-q.thickness,seat_z=m.screw_seat,boss_top=b.height+.5,head_bore_d=7.5,entry_chamfer=.4,shaft_bore_d=4.5);n=plate_m4_recess(r);stations=centers(q)
 for x,y in stations:s=valid(safe(bfuse(s,p.translate((x,y,0)))));s=valid(safe(bcut(s,n.translate((x,y,0)))))
 parts=list(split(s,q));basevol=parts[1].Volume();tool=aperture(Service()).translate((0,0,1.0)) # only exterior plane +1 revision
 if service:
  assert vol(bcommon(parts[0],tool))<1e-8;assert all(vol(bcommon(p.translate((x,y,0)),tool))<1e-8 for x,y in stations);parts[1]=valid(safe(bcut(parts[1],tool)))
 rows=[]
 for x,y in stations:
  i=0 if x<q.split_x else 1;S=parts[i];T=lambda z:z.translate((x,y,0));sc=T(screw(m));D=T(cq.Solid.makeCylinder(1.6,m.head_face+12,V(0,0,-12)));bearing=T(cq.Solid.makeCylinder(m.head_radius,.05,V(0,0,m.screw_seat)) .cut(cq.Solid.makeCylinder(m.shaft_clearance_radius,.05,V(0,0,m.screw_seat))))
  barea=vol(bcommon(S,bearing))/.05;row=dict(x=x,y=y,plate=i,static_screw_overlap_mm3=vol(bcommon(S,sc)),driver_overlap_mm3=vol(bcommon(S,D)),bearing_area_mm2=barea,expected_bearing_area_mm2=bearing.Volume()/.05);assert max(row['static_screw_overlap_mm3'],row['driver_overlap_mm3'])<1e-6 and abs(barea-row['expected_bearing_area_mm2'])<1e-5,row;rows.append(row)
 return q,m,parts,tool,dict(plate_params=asdict(q),boss_params=asdict(b),M4=asdict(m),recess=asdict(r),head_recess_from_visible_underside_mm=m.head_face+q.thickness,nominal_insert_engagement_mm=m.insert_length,service_aperture=service,service_aperture_removed_mm3=basevol-parts[1].Volume(),stations=rows,scope='2mm sheet, five retained positive bosses, same M4 cap recess, no legacy clips; revised door/service sweep and actual case joint/socket proof separate')
def main():
 a=argparse.ArgumentParser();a.add_argument('--out',type=Path,required=True);a.add_argument('--no-service-aperture',action='store_true');k=a.parse_args();o=k.out;o.mkdir(parents=True,exist_ok=True);p,m,parts,tool,report=build(not k.no_service_aperture)
 for i,s in enumerate(parts):cq.exporters.export(s,str(o/f'plate-{i}-world.step'));s.exportStl(str(o/f'plate-{i}-world.stl'),.025,.1,relative=False);s.translate((0,0,p.thickness)).exportStl(str(o/f'plate-{i}-upright-review.stl'),.025,.1,relative=False)
 for n,s in [('receiving-socket-tool',socket(m)),('service-aperture-tool',tool),('insert-wall-guard',guard(m))]:cq.exporters.export(s,str(o/(n+'.step')))
 (o/'plate-proof.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
if __name__=='__main__':main()
