"""Deliberate native M4×8 flush service door variant; not original source replay.
2mm visible panel flush with broad plate underside world z−3. Native upper
registration ring keeps source case latch and M4 seat at same local/world position.
Source v2 door remains historical. No copied reference geometry.
"""
from native_battery_m4_tool import *
from mesh_audit import mesh_audit
from dataclasses import asdict
O=Path('out-flush-door');O.mkdir(exist_ok=True)
p=Battery();h=Hardware()
# Existing v2 actual native positive, not owner original imported material.
old=door(p,h)
# Original 2mm local panel z−2..0 becomes a genuine upper locating rib;
# interior clearance matches cavity-constrained illustrative battery footprint.
f=cq.Sketch().rect(30,48).vertices().fillet(3)._faces.Faces()[0]
inner=cq.Solid.extrudeLinear(f.outerWire(),[],V(0,0,2)).translate((0,0,-2));upper=valid(old.cut(inner).clean(),'native upper locating ring with preserved latch and boss')
# Source outer door footprint stepped down 2mm; visible panel remains2mm.
from battery import rim_outline
panel=valid(cq.Solid.extrudeLinear(rim_outline(p,0,-4),[],V(0,0,2)),'native visible 2mm panel')
es=[e for e in panel.Edges() if abs(e.BoundingBox().zmin-e.BoundingBox().zmax)<1e-6 and (abs(e.BoundingBox().zmin+4)<1e-6 or abs(e.BoundingBox().zmin+2)<1e-6)]
panel=valid(panel.chamfer(.4,None,es),'native visible panel perimeter chamfer')
s=valid(panel.fuse(upper).clean(),'2mm panel and upper registration ring')
head=cq.Solid.makeCylinder(h.head_access_radius,h.seat_z+4+.2,V(0,p.screw_y,-4.1));s=valid(s.cut(head).clean(),'continuous same M4 cap-head access from flush face')
sc=screw(p,h);case=cq.importers.importStep(str(B/'door-variant-v2/mating-case.step')).val()
assert case.isValid();w=positioned(s,p);b=w.BoundingBox();print('flush native bbox',b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax,flush=True)
static=dict(door_case_overlap_mm3=s.intersect(case).Volume(),screw_door_overlap_mm3=s.intersect(sc).Volume(),screw_case_overlap_mm3=sc.intersect(case).Volume());print('static',static,flush=True)
for name,t in [('door-flush-local',s),('door-flush-world',w),('door-flush-screw-world',positioned(sc,p))]:
 cq.exporters.export(t,str(O/(name+'.step')));cq.exporters.export(t,str(O/(name+'.stl')),tolerance=.025,angularTolerance=.1)
local=s.translate((0,0,4));raw=O/'door-flush-RAW-PRINT-CANDIDATE.stl';cq.exporters.export(local,str(raw),tolerance=.025,angularTolerance=.1);m=mesh_audit(raw);print('raw',m,flush=True)
rows=[]
for angle,dy,dz in [(-10,1,z) for z in [-4,-3,-2,-1,0]]+[(-10,y,0) for y in [.75,.5,.25,0]]+[(a,0,0) for a in [-7.5,-5,-2.5,0]]:
 t=s.rotate((0,-27,1.5),(1,-27,1.5),angle).translate((0,dy,dz));r=dict(angle=angle,dy=dy,dz=dz,local_case_overlap_mm3=t.intersect(case).Volume());rows.append(r);print(r,flush=True)
report=dict(status='deliberate flush 2mm visible panel design; local mating case geometry and sampled path, actual world assembly/plate aperture pending',visible_panel_thickness_mm=2,world_underside_z_mm=b.zmin,head_recess_from_panel_mm=h.seat_z-h.head_height+4,nominal_thread_engagement_mm=4,static=static,path=rows,mesh=m,world_bbox_mm=[b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax],limitations=['upper ring is deliberate redesign, original broad plate had no aperture','no actual physical insert or battery/door print fit','plate aperture and actual integrated center path pending'])
(O/'door-flush-audit.json').write_text(json.dumps(report,indent=2))
