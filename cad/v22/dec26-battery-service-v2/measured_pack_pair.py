"""Exact actual measured native EEMB positive pack/clearance against flush service assembly.
World pose supplied by source measured native pack task; no pouch compression or
invented installed plug route. Door opening checked at same 45 actual poses.
"""
from service_aperture import *
from pathlib import Path
root=Path('../center-battery-m4-successor');bp=root/'out-measured-battery';doorroot=root/'out-flush-door';door=load(doorroot/'door-flush-local.step');dw=load(doorroot/'door-flush-world.step');screw=load(doorroot/'door-flush-screw-world.step');plates=[load('out/plate-0-M4-service.step'),load('out/plate-1-M4-service.step')];route=load('../joined-compact36/shared-route/shared-center-route.step');guard=load('../joined-compact36/shared-route/shared-center-route-guard.step');
# Actual pack, safe clearance witness and conservative separately flagged ambiguous tape guard.
files=[('actual_pack','pack-world.step'),('noncompression_clearance','clearance-world.step'),('terminal_tape_worst_case','terminal_guard-world.step')]
rows=[]
for name,fn in files:
 path=bp/fn
 if not path.exists():print('missing optional',name,flush=True);continue
 q=load(path);B=q.BoundingBox();r=dict(envelope=name,bbox_mm=[B.xmin,B.ymin,B.zmin,B.xmax,B.ymax,B.zmax],left_plate_overlap_mm3=vol(bcommon(q,plates[0])),right_plate_overlap_mm3=vol(bcommon(q,plates[1])),closed_door_overlap_mm3=vol(bcommon(q,dw)),door_screw_overlap_mm3=vol(bcommon(q,screw)),compact_shared_route_overlap_mm3=vol(bcommon(q,route)),compact_shared_route_guard_overlap_mm3=vol(bcommon(q,guard)))
 cp=Path('../joined-compact36/shared-route/integrated-successor/center-hardware-shared-route-successor.step')
 if cp.exists():r['actual_compact_center_overlap_mm3']=vol(bcommon(q,load(cp)))
 paths=[]
 for a,y,z in poses():
  t=pose(door,a,y,z);v=vol(bcommon(q,t));paths.append(dict(angle_deg=a,rearward_mm=y,vertical_mm=z,door_pack_overlap_mm3=v))
 r['max_sampled_door_motion_overlap_mm3']=max(v['door_pack_overlap_mm3'] for v in paths);r['path']=paths;rows.append(r);print({k:v for k,v in r.items() if k!='path'},flush=True)
Path('actual-measured-pack-service-proof.json').write_text(json.dumps(dict(rows=rows,note='Measured pack43.50×29.92×6.46; safe clearance envelope and ambiguous worst tape thickness separately. Plug guard is detached service only; installed lead/connector route not yet proven. All pose checks sampled native BRep.'),indent=2))
