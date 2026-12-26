"""Independent exact replay of refined source-contour wedge against actual original
cover and actual battery-door motion. Baseline body guard0 + no new material
above source outer plane proves body mating not changed; direct source screws.
"""
from build_wedge import *
p=argparse.ArgumentParser();p.add_argument('model');a=p.parse_args();m=a.model;small=m=='macro9-wireless'
D=Path('macro9-src/macro9/compact-native/wireless-modular/service-plate')if small else Path('t3-macro15/cad');O=Path('out')/m/'refined/preview';w=ld(O/'wedge-replacement-cover.step');cover=ld(D/'bottom-cover.step');door=ld(D/'battery-door.step');s=.5;c=math.sqrt(.75);tz=FRONT-((-42 if small else -91)*s-2*c)
def rot(q):return q.rotate((0,0,0),(1,0,0),30).translate((0,0,tz))
def unrot(q):return q.translate((0,0,-tz)).rotate((0,0,0),(1,0,0),-30)
local=unrot(w);miss=rot(cover).cut(w).Volume();added=local.intersect(box(-200,-200,-2+1e-6,400,400,80)).cut(cover).Volume();r={'scope':'actual refined native wedge replay, unchanged source cover and exact no added above-plane; existing body source baseline exact overlap0','source_cover_missing_mm3':miss,'above_plane_extra_mm3':added,'closed_door_overlap_mm3':overlap(w,rot(door)),'screws':[],'motions':[]}
assert max(abs(miss),abs(added),r['closed_door_overlap_mm3'])<1e-5
for hole in bottomface(cover).Wires():
 a=cq.Face.makeFromWires(hole).Area();rad=math.sqrt(a/math.pi)
 if abs(rad-4.15)>.08:continue
 x,y,z=hole.Center().toTuple();driver=rot(circle(3.6,x,y,2.45-.0001,200));q=rot(circle(3.5,x,y,-1.55,4,(0,0,1)).fuse(circle(2,x,y,2.45,8,(0,0,1))).clean());t={'xy':[x,y],'driver_overlap':overlap(w,driver),'screw_overlap':overlap(w,q)};r['screws'].append(t);print(t,flush=True)
if small:
 for z in [0,-.5,-1,-2,-4,-8,-15,-30,-70]:
  t={'local_cover_removal_z':z,'door_overlap':overlap(rot(local.translate((0,0,z))),rot(door))};r['motions'].append(t);print(t,flush=True)
else:
 seq=[(0,0,0),(-2.5,0,0),(-5,0,0),(-7.5,0,0)]+[(-7.5,y,0)for y in [.0625,.125,.1875,.25]]+[(a,.25,0)for a in [-8.125,-8.75,-9.375,-10]]+[(-10,y,0)for y in [.5,.75,1]]+[(-10,1,z)for z in [-1,-2,-3,-4,-8,-15,-25,-45,-70,-100]]
 for a,dy,dz in seq:
  t={'pose':[a,dy,dz],'door_overlap':overlap(w,rot(pose_door15(door,a,dy,dz)))};r['motions'].append(t);print(t,flush=True)
r['passed_static_and_motion']=max([a['door_overlap']for a in r['motions']]+[a['driver_overlap']for a in r['screws']]+[a['screw_overlap']for a in r['screws']])<1e-5
(O/'refined-exact-replay.json').write_text(json.dumps(r,indent=2));print(r,flush=True)
