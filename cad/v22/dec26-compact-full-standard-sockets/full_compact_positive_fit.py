"""Actual standard common SHCS installed in fully populated compact case bodies and
standard plate, exact native bearing/clearance plus actual latest door and pack.
"""
from broad_m4 import *
from service_aperture import Service,pose,poses
from m4_shcs import positive as screw_model,M4 as ScrewSpec
from pathlib import Path
from dataclasses import replace
import json,sys,math
p=M4();q=replace(Plate(),split_x=Plate().split_x+Service().plate_split_shift_mm);O=Path('full-fit');R=Path('..');case={h:load(str(O/f'{h}-native-M4-socket.step')) for h in ['left','right','center']};plates=[load(f'out/plate-{i}-M4-service.step') for i in range(2)];sc=screw_model();spec=ScrewSpec();rows=[]
for x,y in centers(q):
 h='center' if x==0 else 'right' if x>0 else 'left';i=0 if x<q.split_x else 1;T=lambda a:a.translate((x,y,0));s=sc.translate((x,y,p.screw_seat));d=T(cq.Solid.makeCylinder(1.5,p.head_face+1.8+8,V(0,0,-8)));seat=T(cq.Solid.makeCylinder(spec.head_d/2-spec.head_seat_chamfer,.01,V(0,0,p.screw_seat)).cut(cq.Solid.makeCylinder(p.shaft_clearance_radius,.01,V(0,0,p.screw_seat))));c=local(case[h],x,y,p);pl=local(plates[i],x,y,p);r=dict(part=h,station=[x,y],positive_screw_case_overlap_mm3=vol(bcommon(s,c)),positive_screw_plate_overlap_mm3=vol(bcommon(s,pl)),driver_case_overlap_mm3=vol(bcommon(d,c)),driver_plate_overlap_mm3=vol(bcommon(d,pl)),bearing_material_missing_mm3=vol(bcut(seat,pl)),bearing_area_mm2=seat.Volume()/.01,plate_case_overlap_mm3=vol(bcommon(pl,c)));print(r,flush=True);assert max(v for k,v in r.items() if k.endswith('_mm3'))<1e-5;rows.append(r);(O/'full-common-fit-progress.json').write_text(json.dumps(rows,indent=2))
# Full actual mating body positive interference, native bounding crops for speed.
whole=[]
for h,c in case.items():
 for i,pl in enumerate(plates):
  z=cq.Solid.makeBox(400,300,6,V(-200,-150,0));pos=bcommon(pl,z);v=vol(bcommon(c,pos));r=dict(part=h,plate=i,actual_positive_overlap_mm3=v);whole.append(r);print(r,flush=True);assert v<1e-5
# Latest standard flush battery door actual seated screw/driver and noncompression witness.
D=R/'center-door-standard-recess/out';hw=[('door',load(str(D/'door-standard-world.step'))),('door_seated_screw',load(str(D/'door-standard-seated-screw-world.step'))),('door_driver',load(str(D/'driver-access-guard-world.step'))),('measured_pack_noncompression',load(str(R/'center-battery-m4-successor/out-measured-battery/clearance-world.step')))];hwrows=[]
for n,a in hw:
 r=dict(hardware=n,body_intersections={h:vol(bcommon(c,a)) for h,c in case.items()},plate_intersections={i:vol(bcommon(p,a)) for i,p in enumerate(plates)});hwrows.append(r);print(r,flush=True);assert max([*r['body_intersections'].values(),*r['plate_intersections'].values()])<1e-5
(O/'full-common-positive-fit.json').write_text(json.dumps(dict(stations=rows,whole_plate_case_intersections=whole,latest_standard_door_and_pack=hwrows,scope='actual source native fully populated 36 with standard broad retention sockets/plates and latest flush door, complete direct rear scarf, row/column paths, controller and physical assembly pending'),indent=2))
