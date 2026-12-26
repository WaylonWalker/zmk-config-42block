"""Actual native Macro15 power harness route successor on verified clean ledge.
No baseline mutation; use separate native CAD tool operands, no mesh edits.
"""
from pathlib import Path
import sys,json,math,cadquery as cq
sys.path[:0]=['.'];from narrow_merged import *
from raw_mesh_audit_vector import audit
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
D=Path('power-harness');M=Path('narrow-merged');S=M/'clean-ledge-successor';O=M/'power-harness-successor';O.mkdir(exist_ok=True);P=M/'original-plate-recess-successor';C=M/'complete';V=cq.Vector
ld=lambda p:cq.importers.importStep(str(p)).val()
def v(q):
 p=GProp_GProps();e=BRepGProp.VolumeProperties_s(q.wrapped,p,1e-8,True,False);return p.Mass(),e
base=valid(ld(S/'case.step'),'source actual native clean ledge');tools={k:ld(D/'v2'/f'{k}-native-tool.step') for k in ['reset-bypass','battery-positive-exit','switch-rise']};rep={'scope':'actual clean-ledge native CAD power raceway successor; mechanical guard only, actual battery connector/board pads/charging not verified','native_tools':{k:{'volume':q.Volume(),'bbox':bbox(q)}for k,q in tools.items()}}
# Full actual cuts, no same-domain cleanup required; preserve original source body.
try:q=valid(cut(base,*tools.values()),'simultaneous native power route');method='simultaneous native cut'
except Exception as e:
 print('simultaneous failed',repr(e),flush=True);q=base
 for k,t in tools.items():q=valid(cut(q,t),k+' native serial')
 method='native serial'
rep.update(native_method=method,valid=q.isValid(),solids=len(q.Solids()),nominal_removed_mm3=base.Volume()-q.Volume());print(rep,flush=True)
step=O/'case.step';cq.exporters.export(q,str(step));f=O/'case-RAW-REVIEW.stl';a=ld(step);a.exportStl(str(f),.025,.1);raw=audit(f);rep['raw']=raw;print('raw',raw,flush=True);(O/'power-harness-full-audit.json').write_text(json.dumps(rep,indent=2));assert raw['topology_pass']
# Local native material conservation: containing box bounds ALL tools and source
# guard; exact adaptive comparison on native body cropped identically. No whole
# source import beyond independently generated native CAD.
roi=cq.Solid.makeBox(65,20,10,V(-24,-84,0));before=intersect(base,roi);after=intersect(q,roi);rem=intersect(before,cq.Compound.makeCompound(list(tools.values())))
# Compound overlaps can double count. Actual local signed difference authoritative,
# exact volume of native merged positive tool is used to compare common.
try:merged=tools['reset-bypass'].fuse(tools['battery-positive-exit'],tools['switch-rise'])
except Exception:merged=cq.Compound.makeCompound(list(tools.values()))
actual_common=intersect(before,merged);b0=v(before);b1=v(after);d=v(actual_common);rep.update(adaptive_crop_before=b0,adaptive_crop_after=b1,adaptive_crop_removed_mm3=b0[0]-b1[0],adaptive_actual_common=d,delta_mm3=b0[0]-b1[0]-d[0]);print('actual adaptive local',rep['adaptive_crop_removed_mm3'],rep['delta_mm3'],flush=True)
assert abs(rep['delta_mm3'])<.005
# 15 actual key markers retained; disjoint tool additionally source bbox.
keys=[(x,y) for y in (-8,11,30)for x in (-38,-19,0,19,38)];mr=[cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,2.2))for x,y in keys];m=intersect(q,cq.Compound.makeCompound(mr));mv=sorted(s.Volume()for s in m.Solids());assert len(mv)==15 and all(abs(x-math.pi*.025**2*.5)<1e-10 for x in mv);rep['actual_marker_volumes']=mv
# Existing assembled native hardware mates/guard exact signed BRep.
wire_dir=D/'v3' if (D/'v3/native-power-wire-witness.json').exists() else D/'v2';crop=intersect(q,cq.Solid.makeBox(92,36,11,V(-51,-91,0)));rep['actual_wire_body_overlap']={}
for n in ['battery-positive-feed','switch-positive-return','battery-negative-direct']:
 g=ld(wire_dir/f'{n}-guard.step');rep['actual_wire_body_overlap'][n]=overlap(g,crop);print('actual final wire/body',n,rep['actual_wire_body_overlap'][n],flush=True)
for n in ['feed-switch','return-switch','return-board','negative-board']:
 g=ld(wire_dir/f'{n}-solder-guard.step');rep['actual_wire_body_overlap'][n]=overlap(g,crop);print('actual final terminal/body',n,rep['actual_wire_body_overlap'][n],flush=True)
assert max(rep['actual_wire_body_overlap'].values())<1e-5
# Actual removed material must remain clear of all true installed hardware and M4.
parts={'pack':ld(C/'measured-pack-REVIEW.step'),'pack-clearance':ld(C/'measured-clearance-REVIEW.step'),'door':ld(P/'battery-door.step'),'cover':ld(P/'bottom-cover.step'),'M4':ld(P/'all-five-common-SHCS.step'),'reset-holder':ld(C/'reset_holder-positive-REVIEW.step'),'power-holder':ld(C/'power_holder-positive-REVIEW.step'),'nrf-holder':ld(D/'macro-nrf-holder.step'),'nrf-PCB':ld(D/'macro-nrf-representative-pcb.step')};rep['actual_removed_positive_overlap']={k:overlap(actual_common,p)for k,p in parts.items()};assert max(rep['actual_removed_positive_overlap'].values())<1e-5
for i,(x,y)in enumerate(mounts(Narrow())):rep.setdefault('M4_mount_guard_overlap',[]).append(overlap(actual_common,cylinder(6,12,x,y,0)))
rep['M4_mount_guard_overlap'].append(overlap(actual_common,cylinder(6,14,44.5,-53.5,0)));assert max(rep['M4_mount_guard_overlap'])<1e-5
rep['final_mating']={'body_cover':overlap(q,parts['cover']),'body_door':overlap(q,parts['door']),'body_screws':overlap(q,parts['M4'])};assert max(rep['final_mating'].values())<1e-5
(O/'power-harness-full-audit.json').write_text(json.dumps(rep,indent=2));print(rep,flush=True)
