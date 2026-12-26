"""Actual native center local source regeneration for deliberate M4×8 battery door.
Restores old-only cavity material from original source stock, never imported owner geometry.
Proves old local cavity-only source reconstruction equal to actual current center scope
before changing it, then explicit new source tool, actual positive door/screw audit.
"""
from native_battery_m4_tool import *
from mesh_audit import mesh_audit
import time,os
O=Path("out-flat-pilot");O.mkdir(exist_ok=True)
APEX=Path("out")
NEW_TOOL=Path(os.environ["NEW_BATTERY_TOOL"])
P=Path('../porta-geometry').resolve();sys.path.insert(0,str(P/'lower-v9a'))
from serial_ops import cut,intersect,fuse
U=Path('../center-regular-u/out')
def shape(p):s=cq.importers.importStep(str(p)).val();assert s.isValid() and len(s.Solids())==1,p;return s
def chk(s):return s.isValid() and len(s.Solids())==1
def overlap(a,b):return intersect(a,b).Volume()
def local_pose(d,angle,dy=0,dz=0):return d.rotate((0,-27,1.5),(1,-27,1.5),angle).translate((0,dy,dz))
def main():
 p=Battery();h=Hardware();newtool=shape(NEW_TOOL);oldtool=shape(APEX/'battery-old-tool-world.step');source_stock=shape(P/'seam-proof/center-stock.step')
 # Require verified actual native U raw clean source checkpoint to preserve all prior completed work.
 for _ in range(300):
  if (U/'center-regular-u-miter-replay-RAW-CLEAN-REVIEW.stl').exists():break
  if (U/'integration-audit.json').exists() and 'raw GATE FAIL' in (U/'integration-audit.json').read_text():raise RuntimeError('U source raw gate blocked; do not integrate new battery until resolved')
  time.sleep(2)
 else:raise RuntimeError('U source checkpoint not ready')
 current=shape(U/'center-regular-u-miter-replay-review.step')
 a=oldtool.BoundingBox();b=newtool.BoundingBox();lo=[min(a.xmin,b.xmin)-1,min(a.ymin,b.ymin)-1,min(a.zmin,b.zmin)-1];hi=[max(a.xmax,b.xmax)+1,max(a.ymax,b.ymax)+1,max(a.zmax,b.zmax)+1];scope=cq.Solid.makeBox(*[y-x for x,y in zip(lo,hi)],V(*lo))
 pristine=intersect(source_stock,scope);old_expected=cut(pristine,oldtool);actual=intersect(current,scope)
 x=cut(old_expected,actual);y=cut(actual,old_expected);guard=dict(valid=x.isValid() and y.isValid(),expected_only_mm3=x.Volume(),actual_only_mm3=y.Volume(),scope=lo+hi);print('exact source scope prerequisite',guard,flush=True)
 rep=dict(status='native local battery successor with deliberately flat source pilot tip, exact sharp apex retained as historical export failure',scope_source_old_equivalence=guard)
 # Exact local source prerequisite ensures no previous source features are forgotten.
 if not guard['valid'] or max(abs(guard['expected_only_mm3']),abs(guard['actual_only_mm3']))>1e-5:
  rep['status']='BLOCKED scope contains additional source geometry; recover it first';(O/'actual-battery-integration-audit.json').write_text(json.dumps(rep,indent=2));return
 new_local=cut(pristine,newtool);assert chk(new_local)
 restored=cut(new_local,actual);removed=cut(actual,new_local);assert restored.isValid() and removed.isValid()
 rep.update(actual_material_restored_mm3=restored.Volume(),actual_material_removed_mm3=removed.Volume());print('native replacement restores/removes',restored.Volume(),removed.Volume(),flush=True)
 outside=cut(current,scope);body=fuse(outside,new_local).clean();assert chk(body);print('actual native final center one BRep',body.Volume(),flush=True)
 step=O/'center-u-battery-m4-review.step';cq.exporters.export(body,str(step));
 # Exact outside protection: only local source material may change.
 # Outside operand is unchanged by construction; exact source scope guard above.
 rep['outside_guard']=dict(method='unchanged outside operand fused solely with stock-derived replacement clipped to scope',outside_volume_mm3=outside.Volume());
 fit_scope=cq.Solid.makeBox(100,60,35,V(-50,-5,-15));fit_body=intersect(body,fit_scope);assert fit_body.isValid()
 d=shape(Path('out-flush-door/door-flush-local.step'));sc=shape(B/'door-variant-v2/screw-envelope.step');dw=positioned(d,p);sw=positioned(sc,p)
 battery_example=shape(Path('out-measured-battery/pack-world.step'));battery_guard=shape(Path('out-measured-battery/clearance-world.step'));terminal_guard=shape(Path('out-measured-battery/terminal_guard-world.step'))
 rep['static']=dict(door_case_overlap_mm3=overlap(dw,fit_body),screw_case_overlap_mm3=overlap(sw,fit_body),screw_door_overlap_mm3=overlap(sw,dw),battery_case_overlap_mm3=overlap(battery_example,fit_body),door_battery_overlap_mm3=overlap(dw,battery_example),battery_clearance_case_overlap_mm3=overlap(battery_guard,fit_body),terminal_worst_case_overlap_mm3=overlap(terminal_guard,fit_body));print('static',rep['static'],flush=True);(O/'actual-battery-integration-audit.json').write_text(json.dumps(rep,indent=2))
 # Reproduce actual local verified candidate insertion path in assembled world case.
 poses=[(-10,1,z) for z in [-4,-3,-2,-1,0]]+[(-10,y,0) for y in [.75,.5,.25,0]]+[(ang,0,0) for ang in [-7.5,-5,-2.5,0]]
 rep['door_path_samples']=[]
 for angle,dy,dz in poses:
  t=positioned(local_pose(d,angle,dy,dz),p);row=dict(angle=angle,dy=dy,dz=dz,case_overlap_mm3=overlap(t,fit_body),example_battery_overlap_mm3=overlap(t,battery_example));rep['door_path_samples'].append(row);print('actual world insertion',row,flush=True);(O/'actual-battery-integration-audit.json').write_text(json.dumps(rep,indent=2))
 rep['screw_path_samples']=[]
 for dz in [-10,-8,-6,-4,-2,-1,0]:
  t=positioned(sc.translate((0,0,dz)),p);row=dict(dz=dz,case_overlap_mm3=overlap(t,fit_body),door_overlap_mm3=overlap(t,dw));rep['screw_path_samples'].append(row);print('actual screw path',row,flush=True)
 # M4×8 same head envelope. Nominal short heatset insert expected interference
 # during actual thermal installation is not a zero-clearance fit requirement.
 insert_end=h.insert_start+h.insert_length;engage=max(0,min(h.seat_z+h.screw_length,insert_end)-max(h.seat_z,h.insert_start));rep['nominal_hardware']=dict(M4_socket_head_diameter_mm=2*h.head_radius,head_height_mm=h.head_height,length_mm=h.screw_length,pilot_diameter_mm=2*h.pilot_radius,insert_outer_diameter_mm=2*h.insert_outer_radius,insert_length_mm=h.insert_length,thread_engagement_mm=engage,head_recess_mm=h.seat_z-h.head_height+4)
 rep['status']='actual native center battery M4 with 2mm flush visible service door and original registration; static/path samples, plate aperture separate';rep['raw']=[]
 for tol,ang,rel in [(.025,.1,True),(.03,.12,True),(.04,.15,True),(.025,.1,False),(.015,.08,True)]:
  q=shape(step);f=O/'center-u-battery-m4-RAW-REVIEW.stl';q.exportStl(str(f),tol,ang,relative=rel);m=mesh_audit(f);m.update(tol=tol,ang=ang,relative=rel);rep['raw'].append(m);print('raw',m,flush=True);(O/'actual-battery-integration-audit.json').write_text(json.dumps(rep,indent=2))
  if m['topology_pass']:
   f.rename(O/'center-u-battery-m4-RAW-CLEAN-REVIEW.stl');rep['status']='actual native center battery M4 geometry valid and raw clean, sampled static/path only; physical hardware unknown';(O/'actual-battery-integration-audit.json').write_text(json.dumps(rep,indent=2));break
 else:rep['status']='actual native BRep valid, RAW GATE FAIL';(O/'actual-battery-integration-audit.json').write_text(json.dumps(rep,indent=2))
if __name__=='__main__':main()
