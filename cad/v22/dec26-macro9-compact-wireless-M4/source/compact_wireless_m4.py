"""Native 4 vertical M4×8 joining stations on actual compact wireless modules.
No rear screws, accessed from underneath. Same Ø7.5+.4 entry head counterbore,
deep seat z7 and source-equivalent flat-tip 45° roof. Separate bottom plate
retention and final hardware/electrical fit not asserted."""
from pathlib import Path
import sys,json,math,cadquery as cq
sys.path[:0]=['.'];from narrow_merged import *
from plate_m4_recess import PlateRecess,plate_m4_recess
from door_m4 import screw
from raw_mesh_audit_vector import audit
D=Path('../macro9/compact-native/wireless-modular');O=D/'M4-joining';O.mkdir(exist_ok=True);V=cq.Vector;ld=lambda p:cq.importers.importStep(str(p)).val()
top=ld(D/'upper-key-module.step');base=ld(D/'lower-electronics-base.step');shield=ld(D/'nonconductive-barrier-envelope.step');pack=ld(D/'measured-pack-clearance.step');terminal=ld(D/'measured-terminal-guard.step')
stations=[(-38,34),(38,34),(-10,-35),(38,-34)];screws=[];r={'scope':'actual native module-to-module joining geometry, nominal M4×8 vertical from bottom; heat-set supplier and actual print/service plate unverified','stations':[],'seat_z':7.,'head_bottom_z':3.,'screw_tip_z':15.,'insert_start_z':11.,'nominal_insert_engagement_mm':4.,'tool_pilot_radius_mm':2.8,'insert_outer_radius_mm':3.15,'pilot_flat_tip_diameter_mm':.1}
# Explicit 45 degree roof on upper pilot, at new purposeful fastening feature.
profile=[(0,10.9),(2.8,10.9),(2.8,15.5),(.05,18.25),(0,18.25)]
native_pilot=cq.Workplane('XZ').polyline(profile).close().revolve(360,(0,0),(0,1)).val();assert native_pilot.isValid()
for x,y in stations:
 low=plate_m4_recess(PlateRecess(plate_bottom=0,seat_z=7,boss_top=11),(x,y));up=native_pilot.translate((x,y,0));bg=cq.Solid.makeCylinder(6,11,V(x,y,0));tg=cq.Solid.makeCylinder(6,7.3,V(x,y,11));low_stock=cut(bg,base).Volume();upper_stock=cut(tg,top).Volume();a={'xy':[x,y],'base_stock_guard_missing_mm3':low_stock,'upper_stock_guard_missing_mm3':upper_stock,'hardware_guard':{k:overlap(t,v)for k,v in [('noncompression',pack),('terminal',terminal),('shield',shield)]for t in [cq.Compound.makeCompound([low,up])]},'source_tool_actual_removed':{'base':overlap(low,base),'top':overlap(up,top)}}
 print('preproof',a,flush=True);assert max(low_stock,upper_stock,*a['hardware_guard'].values())<1e-6
 base=valid(cut(base,low),'native deep underside M4 head and through shaft');top=valid(cut(top,up),'native upper M4 blind insert roof')
 q=screw(Battery(),replace(Hardware(),seat_z=7)).translate((x,y-Battery().screw_y,0));screws.append(q);driver=cq.Solid.makeCylinder(3.6,7,V(x,y,0));a['actual_screw_base_mm3']=overlap(q,base);a['actual_screw_top_mm3']=overlap(q,top);a['actual_driver_base_mm3']=overlap(driver,base);assert max(a['actual_screw_base_mm3'],a['actual_screw_top_mm3'],a['actual_driver_base_mm3'])<1e-6;r['stations'].append(a);print('actual',a,flush=True)
r['actual_mating']={'top_base':overlap(top,base),'pack_top':overlap(top,pack),'pack_base':overlap(base,pack),'shield_top':overlap(shield,top),'shield_base':overlap(shield,base)};assert max(r['actual_mating'].values())<1e-6
mr=[cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,13.2))for x in (-10,9,28)for y in (-19,0,19)];mv=[q.Volume()for q in intersect(top,cq.Compound.makeCompound(mr)).Solids()];assert len(mv)==9 and max(abs(v-math.pi*.025**2*.5)for v in mv)<1e-10;r['marker_volumes']=mv
r['raw']={}
for stem,q in [('upper-key-module-M4',top),('lower-electronics-base-M4',base),('four-common-SHCS',cq.Compound.makeCompound(screws))]:
 cq.exporters.export(q,str(O/(stem+'.step')));f=O/(stem+'-RAW-REVIEW.stl');q.translate((0,0,-q.BoundingBox().zmin)).exportStl(str(f),.025,.1);r['raw'][stem]=audit(f);print(stem,r['raw'][stem],flush=True)
(O/'actual-modular-M4-audit.json').write_text(json.dumps(r,indent=2));print(r,flush=True)
