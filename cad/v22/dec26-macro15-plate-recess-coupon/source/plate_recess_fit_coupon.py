"""Small native paired plate + actual screw pilot fit coupon for owner standard.
Exact same seat/roof dimensions as Macro15; not an authorization to print full body.
"""
from narrow_merged import *
from plate_m4_recess import PlateRecess,plate_m4_recess
from raw_mesh_audit_vector import audit
import sys
sys.path.insert(0,str(Path('../joint-m4/direct-seam-study').resolve()))
from m4_shcs import M4,positive,pose
D=Path('plate-recess-fit-coupon');D.mkdir(exist_ok=True);h=Hardware();bp=Battery();q=PlateRecess(h.cover_bottom,h.seat_z,h.boss_top);r=valid(rounded(22,22,2,0,18),'coupon matching actual 18mm case stock');tool=new_rear_tool(bp,h).translate((0,-bp.screw_y,0));b=valid(cut(r,tool),'same actual M4 peaked insert pilot');plate=rounded(22,22,2,-2,2);plate=valid(fuse(plate,cylinder(h.boss_radius,h.boss_top,0,0,0)).clean(),'same2mm plate+boss');plate=valid(cut(plate,plate_m4_recess(q)),'exact original profile plate recess');sc=pose(positive(M4(),False),(0,0,h.seat_z),(0,0,1));rep={'status':'native small coupon matching actual visible plate and case insert pilot; physical fit test required','case_cover_overlap':overlap(b,plate),'screw_case_overlap':overlap(sc,b),'screw_cover_overlap':overlap(sc,plate),'head_recess_mm':h.seat_z-h.head_height-h.cover_bottom,'radial_head_clearance_mm':q.head_bore_d/2-h.head_radius,'pilot_d_mm':2*h.pilot_radius,'insert_nominal_d_mm':2*h.insert_outer_radius,'insert_length_mm':h.insert_length,'nominal_thread_engagement_mm':4.0,'coupon_size_mm':[22,22,20],'profile':asdict(q)}
for n,s in [('case-pilot',b),('plate-seat',plate)]:
 cq.exporters.export(s,str(D/(n+'.step')));f=D/(n+'-PRINT-REVIEW.stl');s.translate((0,0,-s.BoundingBox().zmin)).exportStl(str(f),.025,.1);rep[n+'_raw']=audit(f);assert rep[n+'_raw']['topology_pass']
cq.exporters.export(cq.Compound.makeCompound([b,plate,sc]),str(D/'coupon-assembly.step'));assert max(rep[k] for k in ('case_cover_overlap','screw_case_overlap','screw_cover_overlap'))<1e-5;(D/'audit.json').write_text(json.dumps(rep,indent=2));print(json.dumps(rep,indent=2))
