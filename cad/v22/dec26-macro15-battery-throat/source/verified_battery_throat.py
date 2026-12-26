"""Optional native two-wire battery service path using measured pack,
explicit tiny entry bell only where prior curve missed void. Effective cut
above body bottom, no door/latch/pouch impact; no source negative modifications."""
from narrow_merged import *
D=Path('narrow-merged/complete');p=Narrow()
def ld(n):return valid(cq.importers.importStep(str(D/n)).val(),n)
t=ld('proposed-wire-throat-REVIEW.step');w=ld('proposed-wire-pair-path-REVIEW.step')
pack=ld('measured-pack-REVIEW.step');clearance=ld('measured-clearance-REVIEW.step');plug=ld('detached-service-plug-guard-REVIEW.step');doorpart=ld('battery-door.step');cover=ld('bottom-cover.step')
# Named native entry bell only around the actual 0.0614mm³ outside-wire
# fragment. Rounded tapered roof, finite .04mm diameter tip (no cone pole).
def entry_bell():
 x,y=-11.7,-68.65;r=.8;z=1.05
 c=cq.Solid.makeCylinder(r,z+.1,V(x,y,-.1))
 q=cq.Solid.makeCone(r,.02,r-.02,V(x,y,z))
 return valid(fuse(c,q).clean(),'native wire bend entry bell')
bell=entry_bell();s=valid(fuse(t,bell).clean(),'native battery wire throat and entry relief')
hw=native_hardware(p)
# Do not include any already-authored latch negative in the new feature.
s=valid(cut(s,hw['battery_latch']),'service throat with existing latch void excluded')
clip=cq.Solid.makeBox(160,170,18,V(-80,-100,0));effective=intersect(s,clip)
void=valid(fuse(hw['battery_cavity'],hw['battery_latch'],s,hw['nRF']).clean(),'native connected battery/nRF wire path')
g=cylinder(6,14,44.5,-53.5,0)
r={'status':'optional native battery cable service throat; no pouch compression, actual measured pack, source cavity unchanged until integrated','entry_relief_params':{'x':-11.7,'y':-68.65,'radius':.8,'vertical_top':1.05,'roof_tip_radius':.02},'wire_pair_outside_void_mm3':cut(w,void).Volume(),'effective_throat_door_overlap_mm3':overlap(effective,doorpart),'throat_pack_overlap':overlap(s,pack),'wire_pair_pack_overlap':overlap(w,pack),'wire_pair_door_overlap':overlap(w,doorpart),'wire_pair_positive_door_min_distance_mm':w.distance(doorpart),'wire_pair_pack_min_distance_mm':w.distance(pack),'wire_pair_cover_overlap':overlap(w,cover),'effective_throat_battery_latch_overlap':overlap(effective,hw['battery_latch']),'effective_throat_battery_M4_overlap':overlap(effective,hw['battery_M4']),'battery_door_M4_guard':{'pack':overlap(pack,g),'wire':overlap(w,g),'throat':overlap(s,g),'detached_plug_guard':overlap(plug,g)},'cover_M4_guard':[{'wire':overlap(w,cylinder(6,12,x,y,0)),'throat':overlap(s,cylinder(6,12,x,y,0))} for x,y in mounts(p)],'effective_throat_to_battery_cavity_mm3':overlap(effective,hw['battery_cavity']),'effective_throat_to_nrf_cavity_mm3':overlap(effective,hw['nRF']),'entry_bell_added_cavity_mm3':cut(bell,t).Volume(),'wire_length_mm':25.466370614359167,'measured_lead_reach_including_plug_mm':78.04,'residual_before_actual_connector_mm':52.57362938564084}
print(json.dumps(r,indent=2),flush=True);(D/'verified-battery-throat-audit.json').write_text(json.dumps(r,indent=2))
cq.exporters.export(s,str(D/'battery-wire-throat-verified-native.step'))
