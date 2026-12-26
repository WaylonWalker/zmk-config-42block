"""Owner-confirmed shared original-profile M4 plate recess across Macro15.
Body and all other geometry unchanged. Rebuild cover and battery door directly
from authored native source, no donor geometry and no mesh fixes.
"""
from narrow_merged import *
from plate_m4_recess import PlateRecess,plate_m4_recess
from raw_mesh_audit_vector import audit
from battery import rim_outline
from door_m4 import door_blank
import sys
sys.path.insert(0,str(Path('../joint-m4/direct-seam-study').resolve()))
from m4_shcs import M4,positive,pose
P=Path('narrow-merged/final-candidate');B=Path('narrow-merged/owner-slack-successor');D=Path('narrow-merged/original-plate-recess-successor');D.mkdir(exist_ok=True)
p=Narrow();h=Hardware();q=PlateRecess(h.cover_bottom,h.seat_z,h.boss_top);m=M4();L=Layout(width=p.stock_width,back=p.back_y);S=Slack();bp=Battery();by=L.battery_y+S.battery_shift_y;ry=L.reset_y+S.reset_shift_y
# True native cover stock, source unchanged except subtract shared exact plate profile.
cover=blank(p,height=2,bottom=-2,chamfer=False)
dtool=place(cq.Solid.extrudeLinear(rim_outline(bp,bp.seat_clearance,-3),[],V(0,0,4)),L.battery_x,by,-90,0)
cover=valid(cut(cover,dtool,cylinder(6.4,2.2,L.reset_x,ry,-2.1)),'native cover battery and reset access')
for x,y in mounts(p):
 cover=valid(fuse(cover,cylinder(h.boss_radius,h.boss_top,x,y,0)).clean(),'same localized M4 cover boss')
 cover=valid(cut(cover,plate_m4_recess(q,(x,y))),'shared original plate recess')
# Rebuild same native door source: original body outline, boss, latch, unchanged.
s=door_blank(bp);s=valid(fuse(s,cq.Solid.makeCylinder(h.boss_radius,h.boss_top,V(0,bp.screw_y,0))).clean(),'unchanged rear door boss')
dy=(bp.length-50)/2;x=-h.tab_width/2;yz=[(-26,0),(-26.6,0),(-27,.4),(-27,1.2),(-28.5,2.7),(-28.5,h.tab_height),(-27,h.tab_height),(-25.5,1.5),(-25.5,0)]
w=cq.Wire.makePolygon([V(x,y-dy,z) for y,z in yz],close=True);tab=cq.Solid.extrudeLinear(w,[],V(h.tab_width,0,0));s=valid(fuse(s,tab).clean(),'unchanged front door retention tab')
s=valid(cut(s,plate_m4_recess(q,(0,bp.screw_y))),'shared native door original recess');doorpart=place(s,L.battery_x,by,-90,0)
for name,s in [('bottom-cover',cover),('battery-door',doorpart)]:
 cq.exporters.export(s,str(D/(name+'.step')));f=D/(name+'-RAW-REVIEW.stl');s.translate((0,0,-s.BoundingBox().zmin)).exportStl(str(f),.025,.1);print(name,audit(f),flush=True)
# Same predecessor native body, unchanged case file. Compare new plate material only where profile narrows.
def ld(n):return valid(cq.importers.importStep(str(P/(n+'.step'))).val(),n)
old_cover=ld('bottom-cover');old_door=ld('battery-door');all_xy=mounts(p)+[(44.5,-53.5)]
rows=[];screws=[]
for i,(x,y) in enumerate(all_xy):
 part=cover if i<4 else doorpart;old=old_cover if i<4 else old_door;s=pose(positive(m,False),(x,y,h.seat_z),(0,0,1));screws.append(s)
 # Exact native open bore maximum cylinder over heights and native chamfer endpoints checked by shape intersection.
 full=cylinder(h.head_radius,h.seat_z-h.cover_bottom,x,y,h.cover_bottom);cyl=cylinder(q.head_bore_d/2-.0001,h.seat_z-h.cover_bottom-q.entry_chamfer,x,y,h.cover_bottom+q.entry_chamfer);through=cylinder(h.pass_radius-.0001,h.boss_top-h.seat_z,x,y,h.seat_z)
 open_lip=cq.Solid.makeCone(q.mouth_d/2-.0001,q.head_bore_d/2-.0001,q.entry_chamfer,V(x,y,h.cover_bottom))
 # Driver actual ideal hex geometry, .02 undersize has clearance.
 rr=(m.socket_af-.02)/math.sqrt(3);zz=h.cover_bottom-.5;pts=[V(x+rr*math.cos(math.pi/6+j*math.pi/3),y+rr*math.sin(math.pi/6+j*math.pi/3),zz) for j in range(6)];driver=cq.Solid.extrudeLinear(cq.Wire.makePolygon(pts,close=True),[],V(0,0,h.seat_z-h.head_height+m.socket_depth-zz-.01))
 thick=.005;ring=cylinder(h.head_radius-m.head_seat_chamfer,thick,x,y,h.seat_z+.001).cut(cylinder(h.pass_radius,thick+.001,x,y,h.seat_z+.0005));area=intersect(part,ring).Volume()/thick
 g=cylinder(h.head_access_radius+.01,h.seat_z-h.cover_bottom+.02,x,y,h.cover_bottom-.01);added=intersect(cut(part,old),g).Volume()
 r={'xy':(x,y),'part':'cover' if i<4 else 'battery door','screw_insert_path_overlap':overlap(full,part),'cylindrical_bore_overlap':overlap(cyl,part),'entry_chamfer_overlap':overlap(open_lip,part),'pass_overlap':overlap(through,part),'actual_screw_overlap':overlap(s,part),'driver_part_overlap':overlap(driver,part),'driver_socket_overlap':overlap(driver,s),'bearing_annulus_mm2':area,'nominal_bearing_annulus_mm2':math.pi*((h.head_radius-m.head_seat_chamfer)**2-h.pass_radius**2),'head_radial_clearance_mm':q.head_bore_d/2-h.head_radius,'entry_radial_clearance_mm':q.mouth_d/2-h.head_radius,'boss_wall_at_cylinder_mm':h.boss_radius-q.head_bore_d/2,'head_face_recess_mm':h.seat_z-h.head_height-h.cover_bottom,'seat_thickness_mm':h.boss_top-h.seat_z,'engagement_mm':min(h.insert_start+h.insert_length,h.seat_z+h.screw_length)-max(h.insert_start,h.seat_z),'new_material_local_mm3':added};rows.append(r);print(r,flush=True)
 assert max(r[k] for k in ('screw_insert_path_overlap','cylindrical_bore_overlap','entry_chamfer_overlap','pass_overlap','actual_screw_overlap','driver_part_overlap','driver_socket_overlap'))<1e-5
 assert abs(r['bearing_annulus_mm2']-r['nominal_bearing_annulus_mm2'])<1e-5
cvdelta=cover.Volume()-old_cover.Volume();drdelta=doorpart.Volume()-old_door.Volume();r={'status':'actual source-native five original-profile plate recesses, owner confirmed; no case/negative alteration, no physical fit certification','profile':asdict(q),'mouth_d_mm':q.mouth_d,'stations':rows,'cover_material_added_mm3':cvdelta,'door_material_added_mm3':drdelta,'cover_material_removed_mm3':cut(old_cover,cover).Volume(),'door_material_removed_mm3':cut(old_door,doorpart).Volume(),'cover_delta_outside_local_mm3':cvdelta-sum(v['new_material_local_mm3'] for v in rows[:4]),'door_delta_outside_local_mm3':drdelta-rows[-1]['new_material_local_mm3'],'cover_door_overlap':overlap(cover,doorpart),'cover_raw':audit(D/'bottom-cover-RAW-REVIEW.stl'),'door_raw':audit(D/'battery-door-RAW-REVIEW.stl')}
assert max(abs(r[k]) for k in ('cover_material_removed_mm3','door_material_removed_mm3','cover_delta_outside_local_mm3','door_delta_outside_local_mm3','cover_door_overlap'))<1e-5 and r['cover_raw']['topology_pass'] and r['door_raw']['topology_pass']
(D/'local-plate-recess-audit.json').write_text(json.dumps(r,indent=2));print('local checks complete',json.dumps(r,indent=2),flush=True)
A=cq.Compound.makeCompound(screws);cq.exporters.export(A,str(D/'all-five-common-SHCS.step'));A.exportStl(str(D/'all-five-common-SHCS.stl'),.01,.08)
body=valid(cq.importers.importStep(str(B/'case.step')).val(),'actual owner slack body unchanged');r.update(case_cover_overlap=overlap(body,cover),case_door_overlap=overlap(body,doorpart),screws_case_overlap=overlap(A,body),screws_cover_overlap=overlap(A,cover),screws_door_overlap=overlap(A,doorpart));assert max(r[k] for k in ('case_cover_overlap','case_door_overlap','screws_case_overlap','screws_cover_overlap','screws_door_overlap'))<1e-5
(D/'full-plate-recess-audit.json').write_text(json.dumps(r,indent=2));print('full exact zero overlap complete',flush=True)
