"""All five true common SHCS positives, actual case/cover/door counterbore and
bearing-seat audit. Native hex recess; no screw hardware fit certificate."""
from narrow_merged import *
import sys
sys.path.insert(0,str(Path('../joint-m4/direct-seam-study').resolve()))
from m4_shcs import positive,M4,pose
P=Path('narrow-merged/final-candidate');D=Path('narrow-merged/common-m4-actual-heads');D.mkdir(exist_ok=True);p=Narrow();h=Hardware();m=M4()
def ld(k):return valid(cq.importers.importStep(str(P/(k+'.step'))).val(),k)
body=ld('case');cover=ld('bottom-cover');doorpart=ld('battery-door');one=positive(m,False);all_sc=[];all_drv=[];rows=[]
for i,(x,y) in enumerate(mounts(p)+[(44.5,-53.5)]):
 part=cover if i<4 else doorpart;s=pose(one,(x,y,h.seat_z),(0,0,1));all_sc.append(s)
 # Maximum head and driver/tool access envelopes, exact stepped station.
 full_head=cylinder(h.head_radius,h.head_height,x,y,h.seat_z-h.head_height)
 open_head=cylinder(h.head_access_radius-.001,h.seat_z-h.cover_bottom,x,y,h.cover_bottom)
 through=cylinder(h.pass_radius-.001,h.boss_top-h.seat_z,x,y,h.seat_z)
 # Driver actual hex shaft to the modeled depth, slightly undersize for clearance.
 rr=(m.socket_af-.02)/math.sqrt(3);zz=h.cover_bottom-.5
 pts=[V(x+rr*math.cos(math.pi/6+j*math.pi/3),y+rr*math.sin(math.pi/6+j*math.pi/3),zz) for j in range(6)]
 driver=cq.Solid.extrudeLinear(cq.Wire.makePolygon(pts,close=True),[],V(0,0,h.seat_z-h.head_height+m.socket_depth-zz-.01));all_drv.append(driver)
 # Bearing ring begins exact after head ends. .005mm finite witness in seat
 # material, actual screw chamfer reduces bearing radius to3.38.
 thick=.005;ring=cylinder(h.head_radius-m.head_seat_chamfer,thick,x,y,h.seat_z+.001).cut(cylinder(h.pass_radius,thick+.001,x,y,h.seat_z+.0005));area=intersect(part,ring).Volume()/thick
 r={'xy_mm':[x,y],'station':'cover' if i<4 else 'battery door','head_full_envelope_part_overlap':overlap(full_head,part),'head_access_void_overlap':overlap(open_head,part),'pass_clear_overlap':overlap(through,part),'actual_positive_part_overlap':overlap(s,part),'driver_part_overlap':overlap(driver,part),'driver_positive_overlap':overlap(driver,s),'actual_bearing_annulus_mm2':area,'nominal_bearing_annulus_mm2':math.pi*((h.head_radius-m.head_seat_chamfer)**2-h.pass_radius**2),'boss_ligament_radial_mm':h.boss_radius-h.head_access_radius,'seat_thickness_mm':h.boss_top-h.seat_z,'exterior_head_recess_mm':h.seat_z-h.head_height-h.cover_bottom,'nominal_insert_engagement_mm':min(h.insert_start+h.insert_length,h.seat_z+h.screw_length)-max(h.insert_start,h.seat_z)};rows.append(r);print(r,flush=True)
A=cq.Compound.makeCompound(all_sc);r={'status':'actual five native common M4x8 socket-head positives; static geometry not OEM thread/insert actual fit','common':asdict(m),'stations':rows,'all_screws_case_overlap':overlap(A,body),'all_screws_cover_overlap':overlap(A,cover),'all_screws_door_overlap':overlap(A,doorpart)};print(json.dumps(r,indent=2),flush=True);(D/'actual-all-five-heads-audit.json').write_text(json.dumps(r,indent=2));cq.exporters.export(A,str(D/'five-common-m4.step'));A.exportStl(str(D/'five-common-m4.stl'),.01,.08);one.exportStl(str(D/'common-m4-local.stl'),.01,.08)
