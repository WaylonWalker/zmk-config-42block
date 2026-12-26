"""Actual near-square native USB-only case candidate. Shape and 4 common
M4 cover stations; smaller detachable board sled not yet validated.
No battery or power switch silently substituted into this USB-only variant."""
from pathlib import Path
import sys,json,math,cadquery as cq
sys.path[:0]=['.'];from narrow_merged import *
from plate_m4_recess import PlateRecess,plate_m4_recess
from door_m4 import screw
from raw_mesh_audit_vector import audit
R=Path('..');D=R/'macro9/compact-native/usb-only-side-sled';O=R/'macro9/compact-native/usb-only-housing';O.mkdir(exist_ok=True);B=Path('power-harness/reference13');V=cq.Vector;ld=lambda p:cq.importers.importStep(str(p)).val()
def roof(y0,y1):
 # True source-native extrusion with 45° side shoulders and flat 16mm
 # plateau over provisional socket-tail height. Upper roof z14.0.
 p=[(-44,0),(-22,0),(-22,11),(-25,14),(-41,14),(-44,11)]
 w=cq.Wire.makePolygon([V(x,y0,z)for x,z in p],close=True);return valid(cq.Solid.extrudeLinear(w,[],V(0,y1-y0,0)),'native compact 45 shoulder bay')
body=ld(D/'nine-key-native-layout.step');bay=roof(-40,-3);usb=roof(-42.2,-39.7).intersect(cq.Solid.makeBox(13,3,8,V(-39.5,-42.2,-.1)))
# Actual first candidate USB access open from underside; when plate fitted,
# front exterior aperture is bounded above, not a full open side mouth.
body=valid(cut(body,bay,usb),'native compact USB access');C=Path('narrow-merged/complete')
cq.exporters.export(body,str(O/'pre-mount-native-case.step'));pp={k:ld(B/f'ref13-macro-{k}.step').translate((3,49,0))for k in ['pcb','gold','metal','chip','cream']};crop=intersect(body,cq.Solid.makeBox(24,40,15,V(-46,-42,0)))
r={'scope':'actual native USB-only compact body and M4 candidate; purchased strip header/holder and external reset not fitted, actual plug insertion pending','body_external_mm':[92,84,18],'assembled_with_bottom_cover_mm':[92,84,20],'actual_reference_positive_body_overlap_mm3':{k:overlap(crop,v)for k,v in pp.items()},'mounts':[]}
assert max(r['actual_reference_positive_body_overlap_mm3'].values())<1e-5
# Known useful candidate station ordering; choose from actual full solid
# guard, not case outer bounds alone. Front-left outside controller bay.
candidates=[(-38,34),(35,36),(-10,-36),(35,-36),(-8,-36),(10,-36),(28,-36),(-35,29),(37,36)]
sets=[candidates[:4],[(x,y)for x,y in [(-38,34),(38,34),(10,-35),(38,-34)]]]
mounts=[]
for x,y in candidates:
 q=cylinder(6,12,x,y,0);v=cut(q,body).Volume();print('mount guard',x,y,v,flush=True);r['mounts'].append({'xy':[x,y],'stock_guard_missing_mm3':v})
 if v<1e-5 and len(mounts)<4 and all(math.hypot(x-a,y-b)>20 for a,b in mounts):mounts.append((x,y))
r['selected_mounts']=mounts;assert len(mounts)>=3
p=Battery();h=Hardware()
for x,y in mounts:body=valid(cut(body,new_rear_tool(p,h).translate((x,y-p.screw_y,0))),'native common M4 pilot')
cover=rounded(92,84,5,-2,2,0,0);ss=[]
for x,y in mounts:
 cover=valid(fuse(cover,cylinder(h.boss_radius,h.boss_top,x,y,0)).clean(),'native common M4 boss')
 cover=valid(cut(cover,plate_m4_recess(PlateRecess(h.cover_bottom,h.seat_z,h.boss_top),(x,y))),'native shared cap-head recess')
 ss.append(screw(p,h).translate((x,y-p.screw_y,0)))
r['mating']={'body_cover':overlap(body,cover),'body_screws':[overlap(body,s)for s in ss],'cover_screws':[overlap(cover,s)for s in ss]};assert r['mating']['body_cover']<1e-5 and max(r['mating']['body_screws']+r['mating']['cover_screws'])<1e-5
mr=[cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,2.2))for x in (-10,9,28)for y in (-19,0,19)];mv=[q.Volume()for q in intersect(body,cq.Compound.makeCompound(mr)).Solids()];assert len(mv)==9 and max(abs(v-math.pi*.025**2*.5)for v in mv)<1e-10;r['marker_volumes']=mv
r['raw']={}
for name,q in [('case',body),('bottom-cover',cover),('M4-screws',cq.Compound.makeCompound(ss))]:
 cq.exporters.export(q,str(O/(name+'.step')));f=O/(name+'-RAW-REVIEW.stl');q.translate((0,0,-q.BoundingBox().zmin)).exportStl(str(f),.025,.1);r['raw'][name]=audit(f);print(name,r['raw'][name],flush=True)
(O/'compact-usb-housing-audit.json').write_text(json.dumps(r,indent=2));print(r,flush=True)
