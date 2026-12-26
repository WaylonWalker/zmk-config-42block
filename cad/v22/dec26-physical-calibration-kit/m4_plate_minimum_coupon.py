"""Reduced footprint native production M4 visible plate/pilot registration
coupon. Actual roof, boss, seat and original recess unchanged; 18mm body
height, 18×18mm footprint. Test actual M4×8 + measured insert, not load rating."""
from pathlib import Path
import os,sys,json,cadquery as cq
R=Path(__file__).resolve().parent;S=R.parent
os.chdir(S/'macro15');sys.path.insert(0,str(S/'macro15'))
from narrow_merged import *
from plate_m4_recess import PlateRecess,plate_m4_recess
from raw_mesh_audit_vector import audit
sys.path.insert(0,str(S/'joint-m4/direct-seam-study'))
from m4_shcs import M4,positive,pose
D=R/'output';D.mkdir(exist_ok=True);h=Hardware();bp=Battery()
p=PlateRecess(h.cover_bottom,h.seat_z,h.boss_top)
stock=valid(rounded(18,18,1.5,0,18),'minimum coupon retains full production height')
tool=new_rear_tool(bp,h).translate((0,-bp.screw_y,0))
case=valid(cut(stock,tool),'same production pilot apex and boss clearance')
plate=valid(rounded(18,18,1.5,-2,2),'native 2mm cover plate')
plate=valid(fuse(plate,cylinder(h.boss_radius,h.boss_top,0,0,0)).clean(),'same exact boss')
plate=valid(cut(plate,plate_m4_recess(p)),'same original native visible counterbore')
screw=pose(positive(M4(),False),(0,0,h.seat_z),(0,0,1))
rep=dict(scope='actual common native M4 production recess/pilot and boss registration. Reduced stock footprint, no structural rating. Fit hardware physical pending.',footprint_mm=[18,18],body_height_mm=18.,plate_exterior_thickness_mm=2.,plate_boss_d_mm=2*h.boss_radius,case_boss_recess_d_mm=2*(h.boss_radius+h.boss_clearance),radial_registration_clearance_mm=h.boss_clearance,head_d_mm=2*h.head_radius,head_h_mm=h.head_height,head_recess_mm=h.seat_z-h.head_height-h.cover_bottom,head_radial_clearance_mm=p.head_bore_d/2-h.head_radius,profile=asdict(p),pilot_d_mm=2*h.pilot_radius,pilot_depth_mm=h.pilot_depth,nominal_insert_d_mm=2*h.insert_outer_radius,nominal_insert_length_mm=h.insert_length,nominal_thread_engagement_mm=4.,case_plate_overlap=overlap(case,plate),screw_case_overlap=overlap(screw,case),screw_plate_overlap=overlap(screw,plate))
assert max(rep[k] for k in ['case_plate_overlap','screw_case_overlap','screw_plate_overlap'])<1e-6
for n,q in [('m4-native-case-pilot',case),('m4-native-plate-seat',plate)]:
 cq.exporters.export(q,str(D/(n+'.step')));f=D/(n+'.stl');q.translate((0,0,-q.BoundingBox().zmin)).exportStl(str(f),.025,.1,relative=False);rep[n+'_raw']=audit(f);assert rep[n+'_raw']['topology_pass']
cq.exporters.export(cq.Compound.makeCompound([case,plate,screw]),str(D/'m4-native-assembly-review.step'));(D/'m4-native-assembly-audit.json').write_text(json.dumps(rep,indent=2));print(json.dumps(rep,indent=2),flush=True)
