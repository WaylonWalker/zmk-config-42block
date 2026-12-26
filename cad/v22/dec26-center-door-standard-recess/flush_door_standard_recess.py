"""Native owner-authorized standard original-shaped M4 cap recess on existing
flush 2mm PortaJohn service door. Original owner geometry not CAD operand.
Preserve prior positive shape, bolt bearing shoulder local z2.55, actual screw
seated at shoulder (prior nominal envelope had .1mm clearance)."""
import sys,json
from pathlib import Path
from dataclasses import replace,asdict
R=Path('..');B=R/'center-battery';Q=R/'center-roof-orientation';sys.path.insert(0,str(B.resolve()));sys.path.insert(0,str(Q.resolve()));sys.path.insert(0,str((R/'center-regular-u').resolve()))
from battery import *
from door_m4 import Hardware,door,screw
from plate_m4_recess import PlateRecess,plate_m4_recess
from mesh_audit import mesh_audit
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
O=Path('out');p=Battery();h=replace(Hardware(),head_access_radius=3.75,seat_z=2.55)
# Actual native v2 positive registration geometry, regenerated with same standard
# cylindrical bore; no donor fill or copied original. The final canonical recess
# is separately source-defined using true visible exterior z−4 and flat seat z2.55.
old=door(p,h);f=cq.Sketch().rect(30,48).vertices().fillet(3)._faces.Faces()[0];inner=cq.Solid.extrudeLinear(f.outerWire(),[],V(0,0,2)).translate((0,0,-2));upper=valid(old.cut(inner).clean(),'native upper locating ring')
panel=valid(cq.Solid.extrudeLinear(rim_outline(p,0,-4),[],V(0,0,2)),'native visible 2mm panel')
es=[e for e in panel.Edges() if abs(e.BoundingBox().zlen)<1e-6 and (abs(e.BoundingBox().zmin+4)<1e-6 or abs(e.BoundingBox().zmin+2)<1e-6)];panel=valid(panel.chamfer(.4,None,es),'visible native peripheral chamfer');blank=valid(panel.fuse(upper).clean(),'2mm exterior + source upper registration')
recess=PlateRecess(plate_bottom=-4,seat_z=h.seat_z,boss_top=h.boss_top,head_bore_d=7.5,entry_chamfer=.4,shaft_bore_d=4.5);t=plate_m4_recess(recess,xy=(0,p.screw_y));s=valid(blank.cut(t).clean(),'canonical source head bore and entry chamfer');sc=screw(p,h);w=positioned(s,p);sw=positioned(sc,p)
# Driver envelope assumes Ø3.2mm straight shaft only; actual hex socket geometry not supplied.
driver=cq.Solid.makeCylinder(1.6,h.seat_z-h.head_height+12,V(0,p.screw_y,-12));dw=positioned(driver,p)
def load(path):return cq.importers.importStep(str(path)).val()
def ov(a,b):
 q=a.BoundingBox();r=b.BoundingBox()
 if q.xmax<r.xmin or q.xmin>r.xmax or q.ymax<r.ymin or q.ymin>r.ymax or q.zmax<r.zmin or q.zmin>r.zmax:return 0.
 return a._bool_op((a,),(b,),BRepAlgoAPI_Common(),parallel=False).Volume()
# Prior verified actual full center remains frozen. Local shape crop only for fit.
center=load(R/'center-thumb-u/out/center-u-m4-thumb-review.step');roi=cq.Solid.makeBox(100,65,35,V(-50,-5,-15));case=center.intersect(roi);plate=[load(R/'broad-plate-service-v2/out'/f'plate-{i}-M4-service.step').intersect(roi) for i in range(2)];battery=load(R/'center-battery-m4-successor/out-measured-battery/clearance-world.step')
rep={'status':'distinct native standard cap recess flush door successor; original source Ø7.50 + .4×45 Ø8.30, no reference geometry operative','profile':asdict(recess),'nominal_M4':asdict(h),'world_visible_underside_z':w.BoundingBox().zmin,'visible_panel_thickness_mm':2,'nominal_head_inset_mm':h.seat_z-h.head_height+4,'thread_engagement_mm':max(0,min(h.seat_z+h.screw_length,h.insert_start+h.insert_length)-max(h.seat_z,h.insert_start)),'pilot_tip_clearance_mm':h.insert_start+h.pilot_depth-h.seat_z-h.screw_length,'head_radial_clearance_mm':(recess.head_bore_d-2*h.head_radius)/2,'static':{}}
for n,a,b in [('case_door',case,w),('case_screw',case,sw),('door_screw',w,sw),('door_battery_guard',w,battery),('driver_case',dw,case),('driver_door',dw,w)]+[(f'plate{i}_{name}',q,t)for i,q in enumerate(plate)for name,t in [('door',w),('screw',sw),('driver',dw)]]:rep['static'][n]=ov(a,b)
print('static',rep['static'],flush=True);assert max(rep['static'].values())<1e-5
for name,q in [('door-standard-local',s),('door-standard-world',w),('door-standard-seated-screw-world',sw),('driver-access-guard-world',dw),('standard-recess-tool-local',t)]:cq.exporters.export(q,str(O/(name+'.step')))
poses=[(-10,1,z)for z in [-4,-3,-2,-1,0]]+[(-10,y,0) for y in [.75,.5,.25,0]]+[(a,0,0)for a in [-7.5,-5,-2.5,0]];rep['door_path']=[]
for a,y,z in poses:
 q=positioned(s.rotate((0,-27,1.5),(1,-27,1.5),a).translate((0,y,z)),p);row={'a':a,'y':y,'z':z,'case_overlap':ov(q,case),'battery_guard_overlap':ov(q,battery),'plate_overlap':[ov(q,t)for t in plate]};rep['door_path'].append(row);print(row,flush=True)
rep['screw_path']=[]
for z in [-10,-8,-6,-4,-2,-1,0]:
 q=positioned(sc.translate((0,0,z)),p);row={'z':z,'case_overlap':ov(q,case),'door_overlap':ov(q,w),'plate_overlap':[ov(q,t)for t in plate]};rep['screw_path'].append(row);print(row,flush=True)
raw=O/'door-standard-RAW-REVIEW.stl';s.translate((0,0,4)).exportStl(str(raw),.025,.1,relative=True);rep['raw']=mesh_audit(raw);print('raw',rep['raw'],flush=True);(O/'door-standard-audit.json').write_text(json.dumps(rep,indent=2))
