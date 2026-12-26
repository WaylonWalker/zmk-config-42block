"""Actual latest owner-standard battery flush door and plate standard recess pair.
Both source-native BReps, exact dense opening path and actual screw/driver.
"""
from service_aperture import *
from pathlib import Path
R=Path('../center-door-standard-recess/out');parts=[load(f'out/plate-{i}-M4-service.step') for i in range(2)];dl=load(R/'door-standard-local.step');dw=load(R/'door-standard-world.step');screw=load(R/'door-standard-seated-screw-world.step');driver=load(R/'driver-access-guard-world.step');static=[]
for i,p in enumerate(parts):
 r=dict(plate=i,door_overlap_mm3=vol(bcommon(dw,p)),seated_screw_overlap_mm3=vol(bcommon(screw,p)),driver_overlap_mm3=vol(bcommon(driver,p)));static.append(r);print(r,flush=True)
# Native local region safely encloses the whole actual door opening envelope.
region=cq.Solid.makeBox(100,60,18,V(-45,0,-10));local=bcommon(parts[1],region);rows=[]
for a,y,z in poses():
 t=pose(dl,a,y,z);v=vol(bcommon(t,local));rows.append(dict(angle_deg=a,rearward_mm=y,vertical_mm=z,plate_overlap_mm3=v));assert v<1e-5
report=dict(static=static,path_samples=rows,maximum_path_overlap_mm3=max(q['plate_overlap_mm3'] for q in rows),scope='actual latest standard Ø7.5+.4 entry 2mm flush door with actual seated common M4×8 and each new native standard broad plate; physical assembly not verified');print('max',report['maximum_path_overlap_mm3'],flush=True);Path('standard-door-pair-proof.json').write_text(json.dumps(report,indent=2));assert max(q[k] for q in static for k in ['door_overlap_mm3','seated_screw_overlap_mm3','driver_overlap_mm3'])<1e-5
