"""Reversible alternate compact battery hatch through-service aperture study.
Existing source door and M4 positions retained. Test initial local-normal
boss withdrawal (3.6mm), then vertical desk-directed extraction. Reject
thin outer rear wall rather than forcing an ugly protrusion."""
from build_wedge import *
D=Path('macro9-src/macro9/compact-native/wireless-modular/service-plate');O=Path('out/macro9-wireless/alternate-hatch');O.mkdir(exist_ok=True)
cover=ld(D/'bottom-cover.step');door=ld(D/'battery-door.step');body=ld(D/'lower-electronics-base-M4-service.step');wedge=ld(Path('out/macro9-wireless/preview/wedge-replacement-cover.step'))
s=.5;c=math.sqrt(.75);tz=FRONT-(-42*s-2*c)
def rot(q):return q.rotate((0,0,0),(1,0,0),30).translate((0,0,tz))
# Actual source positive door outer wire (bosses are inside its tabs).
w=bottomface(door).outerWire();a=cq.Face.makeFromWires(w).Area()
offs=w.offset2D(.35,kind='arc');ow=max(offs,key=lambda x:cq.Face.makeFromWires(x).Area());assert cq.Face.makeFromWires(ow).Area()>a
depth=3.6
first=rot(prism(ow.translate((0,0,.05)),V(0,0,-depth-.10)))
# After both source registration bosses clear Z0, remove vertically in desk
# direction; union actual native rounded outline sweeps, not a fake mesh.
last=rot(ow.translate((0,0,-depth+.05)));second=prism(last,V(0,0,-100))
tool=valid(first.fuse(second).clean(),'native two-stage hatch service envelope')
# Tool applied only below original source outer-cover plane, never cuts
# original mating/retention geometry.
below=rot(box(-200,-200,-150,400,400,148));tool=valid(tool.intersect(below),'confine aperture to wedge extension')
bb=wedge.BoundingBox();tb=tool.BoundingBox();gap=bb.ymax-tb.ymax
rep={'scope':'alternate compact through-hatch actual source door trajectory, not a release; required minimum rear wall1.5mm','first_local_normal_drop_mm':depth,'actual_door_outer_wire_offset_mm':.35,'exact_rear_boundary_y_mm':bb.ymax,'exact_aperture_rear_y_mm':tb.ymax,'minimum_rear_wall_mm':gap,'preferred_min_wall_mm':1.5,'decision':'REJECT thin rear wall; retain wedge-removal service' if gap<1.5 else 'candidate passes rear wall; exact fit still required'}
print(rep,flush=True)
q=valid(wedge.cut(tool).clean(),'alternate native service opening');rep['source_cover_material_missing_mm3']=rot(cover).cut(q).Volume();rep['actual_closed_door_overlap']=overlap(q,rot(door));rep['moves']=[]
for z in [0,-.3,-.6,-1,-2,-3,-3.6]:
 p=rot(door.translate((0,0,z)));rep['moves'].append({'phase':'local normal','z':z,'wedge_overlap_mm3':overlap(p,q),'body_overlap_mm3':overlap(p,rot(body))})
for z in [0,-1,-3,-6,-10,-20,-30,-50,-80]:
 p=rot(door.translate((0,0,-depth))).translate((0,0,z));rep['moves'].append({'phase':'vertical desk','z':z,'wedge_overlap_mm3':overlap(p,q),'body_overlap_mm3':overlap(p,rot(body))})
print(rep['moves'],flush=True)
cq.exporters.export(q,str(O/'alternate-wedge.step'));q.exportStl(str(O/'alternate-wedge.stl'),.025,.1);rep['raw']=raw(O/'alternate-wedge.stl');rep['motion_sample_pass']=all(max(a['wedge_overlap_mm3'],a['body_overlap_mm3'])<1e-6 for a in rep['moves']);(O/'audit.json').write_text(json.dumps(rep,indent=2));print(rep,flush=True)
