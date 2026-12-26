"""Actual owner-standard plate cap recess, every station with common native SHCS.
No original reference geometry used. Existing source case sockets unchanged.
"""
from broad_m4 import *
from dataclasses import replace
from pathlib import Path
from service_aperture import Service
from m4_shcs import positive as screw_model,M4 as ScrewSpec
import math,json,sys
compact='compact' in Path.cwd().name;root=Path('..');prior=root/('compact-broad-service-v2' if compact else 'broad-plate-service-v2')/'out';p=M4();q=replace(Plate(),split_x=Plate().split_x+Service().plate_split_shift_mm);out=Path('standard-fit');out.mkdir(exist_ok=True);new=[load(f'out/plate-{i}-M4-service.step') for i in range(2)];old=[load(str(prior/f'plate-{i}-M4-service.step')) for i in range(2)]
files={h:root/'compact-broad-service/fit'/f'{h}-native-M4-socket.step' if compact else root/'broad-plate-m4/out'/f'{h}-M4-socket-case.step' for h in ('left','right','center')};case={h:load(str(f)) for h,f in files.items()};sc=screw_model();spec=ScrewSpec();newtool=bore(p);oldtool=revolve([(0,-3.2),(4.5,-3.2),(3.8,-2.5),(3.8,p.screw_seat),(2.25,p.screw_seat),(2.25,6),(0,6)],{});rows=[]
for x,y in centers(q):
 h='center' if x==0 else 'right' if x>0 else 'left';i=0 if x<q.split_x else 1;T=lambda a:a.translate((x,y,0));s=sc.translate((x,y,p.screw_seat));driver=T(cq.Solid.makeCylinder(1.5,p.head_face+1.8+8,V(0,0,-8)));seat=T(cq.Solid.makeCylinder(spec.head_d/2-spec.head_seat_chamfer,.01,V(0,0,p.screw_seat)).cut(cq.Solid.makeCylinder(p.shaft_clearance_radius,.01,V(0,0,p.screw_seat))));localbody=local(case[h],x,y,p);clocal=local(new[i],x,y,p);plate_overlap=vol(bcommon(localbody,clocal));r=dict(hand=h,xy_mm=[x,y],common_native_screw_to_plate_overlap_mm3=vol(bcommon(s,clocal)),common_native_screw_to_case_overlap_mm3=vol(bcommon(s,localbody)),driver_to_plate_overlap_mm3=vol(bcommon(driver,clocal)),bearing_annulus_supported_mm2=seat.Volume()/.01,bearing_annulus_missing_mm3=vol(bcut(seat,clocal)),plate_to_existing_case_socket_overlap_mm3=plate_overlap,nominal_engagement_mm=p.insert_length,head_face_recess_from_plate_underside_mm=p.head_face+3,nominal_head_radial_clearance_mm=p.head_clearance_radius-p.head_radius,shaft_radial_clearance_mm=p.shaft_clearance_radius-p.shank_radius);print(r,flush=True);assert max(r[k] for k in ['common_native_screw_to_plate_overlap_mm3','common_native_screw_to_case_overlap_mm3','driver_to_plate_overlap_mm3','bearing_annulus_missing_mm3','plate_to_existing_case_socket_overlap_mm3'])<1e-5;rows.append(r);cq.exporters.export(s,str(out/f'{h}-{x:g}-{y:g}-common-M4.step'));(out/'fit-progress.json').write_text(json.dumps(rows,indent=2))
# Old operative BRep comparison includes only changed native recess region; outside exact preservation.
deltas=[]
for i in range(2):
 a=vol(bcut(old[i],new[i]));d=bcut(new[i],old[i]);whole_added=vol(d);remaining=d
 for x,y in centers(q):
  if (0 if x<q.split_x else 1)==i:remaining=bcut(remaining,oldtool.translate((x,y,0)))
 r=dict(part=i,old_material_removed_mm3=a,new_material_added_mm3=whole_added,changed_material_outside_old_recess_mm3=vol(remaining));deltas.append(r);print(r,flush=True);assert max(a,vol(remaining))<1e-5
report=dict(standard=dict(head_d_mm=2*p.head_clearance_radius,entry_d_mm=2*(p.head_clearance_radius+p.entry_chamfer),entry_chamfer_mm=p.entry_chamfer,shaft_d_mm=2*p.shaft_clearance_radius,bearing_z_mm=p.screw_seat,nominal_head_depth_mm=p.head_height,plate_thickness_mm=q.thickness),stations=rows,native_material_deltas=deltas,scope='actual standard broad plate BReps with prior source-native case M4 sockets unchanged; no physical screw/insert/slicer validation, compact prior case representative only');(out/'standard-recess-fit.json').write_text(json.dumps(report,indent=2))
