"""Separate actual native Macro15 reset/access successor on final power body.
No key/column/row modification and no mesh repair. Reference13 terminals
mechanical validation only; actual bought controller/reset terminal pending.
"""
from pathlib import Path
import sys,json,math,cadquery as cq
sys.path[:0]=['.'];from narrow_merged import *
from raw_mesh_audit_vector import audit
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
D=Path('power-harness/reference13-harness-v2');M=Path('narrow-merged');O=M/'reset-harness-successor';O.mkdir(exist_ok=True);P=M/'original-plate-recess-successor';C=M/'complete';ld=lambda p:cq.importers.importStep(str(p)).val();V=cq.Vector
base=valid(ld(M/'power-harness-successor/case.step'),'actual native final power body');t=ld(D/'reset-wire-source-tool.step');q=valid(cut(base,t),'native local reset access ramp');r={'scope':'actual native separate reset harness body; physical tactile terminal and wire bends unconfirmed','valid':q.isValid(),'solids':len(q.Solids()),'nominal_removed_mm3':base.Volume()-q.Volume()};print(r,flush=True)
step=O/'case.step';cq.exporters.export(q,str(step));raw=O/'case-RAW-REVIEW.stl';ld(step).exportStl(str(raw),.025,.1);r['raw']=audit(raw);print('raw',r['raw'],flush=True);assert r['raw']['topology_pass'];(O/'reset-harness-audit.json').write_text(json.dumps(r,indent=2))
def v(q):p=GProp_GProps();e=BRepGProp.VolumeProperties_s(q.wrapped,p,1e-8,True,False);return p.Mass(),e
roi=cq.Solid.makeBox(30,15,15,V(-30,-90,0));before=intersect(base,roi);after=intersect(q,roi);change=intersect(before,t);a,b,c=v(before),v(after),v(change);r.update(adaptive_crop_before=a,adaptive_crop_after=b,actual_removed_mm3=a[0]-b[0],adaptive_common=c,delta_mm3=a[0]-b[0]-c[0]);assert abs(r['delta_mm3'])<.005
keys=[(x,y)for y in(-8,11,30)for x in(-38,-19,0,19,38)];mr=[cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,2.2))for x,y in keys];mv=sorted(s.Volume()for s in intersect(q,cq.Compound.makeCompound(mr)).Solids());assert len(mv)==15 and max(abs(x-math.pi*.025**2*.5)for x in mv)<1e-10;r['all15_marker_volumes']=mv
crop=intersect(q,cq.Solid.makeBox(92,36,13,V(-51,-91,0)));r['all_wire_body_overlap']={}
for name in ['battery-positive-feed','switch-positive-return','battery-negative-direct','reset-RST','reset-GND']:
 r['all_wire_body_overlap'][name]=overlap(crop,ld(D/f'{name}-guard.step'))
for name in ['B+','B-','RST','GND']:r['all_wire_body_overlap'][name+'-nominal-solder']=overlap(crop,ld(D/f'{name}-solder-proxy.step'))
print('actual body guards',r['all_wire_body_overlap'],flush=True);assert max(r['all_wire_body_overlap'].values())<1e-5
parts={'cover':ld(P/'bottom-cover.step'),'door':ld(P/'battery-door.step'),'M4':ld(P/'all-five-common-SHCS.step'),'pack':ld(C/'measured-pack-REVIEW.step'),'pack-clearance':ld(C/'measured-clearance-REVIEW.step'),'reset-holder':ld(C/'reset_holder-positive-REVIEW.step'),'power-holder':ld(C/'power_holder-positive-REVIEW.step'),'nrf-holder':ld(D.parent/'macro-nrf-holder.step')};r['actual_removed_guard_overlap']={k:overlap(change,p)for k,p in parts.items()};assert max(r['actual_removed_guard_overlap'].values())<1e-5;r['mating']={k:overlap(q,parts[k])for k in ['cover','door','M4']};assert max(r['mating'].values())<1e-5
(O/'reset-harness-audit.json').write_text(json.dumps(r,indent=2));print(r,flush=True)
