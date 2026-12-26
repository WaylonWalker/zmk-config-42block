"""Actual owner-measured native positive battery pack from source generator,
source chamber no compression, proposed open under-cover cable path and
detached conservative plug envelope. No board purchase/tape assumptions hidden."""
from narrow_merged import *
from full_depth_routing import path
D=Path('narrow-merged/complete');p=Narrow();L=Layout(width=p.stock_width,back=p.back_y);S=Slack();by=L.battery_y+S.battery_shift_y
Q=Path('../center-battery-m4-successor/out-measured-battery')
hw=native_hardware(p);cavity=hw['battery_cavity'];nrf=hw['nRF']
def lod(n):return place(cq.importers.importStep(str(Q/(n+'-local.step'))).val(),L.battery_x,by,-90,0)
pack=lod('pack');clearance=lod('clearance');terminal=lod('terminal_guard');plug=lod('plug_guard_service').translate((-7,0,0))
doorpart=valid(cq.importers.importStep(str(D/'battery-door.step')).val(),'actual native door')
cover=valid(cq.importers.importStep(str(D/'bottom-cover.step')).val(),'actual native cover')
r={'status':'actual independently generated measured EEMB positive pack/guard in source-defined battery cavity; terminal 8.58 and connector guard conservative uncertain','actual_pack_outside_source_cavity':cut(pack,cavity).Volume(),'clearance_guard_outside_source_cavity':cut(clearance,cavity).Volume(),'uncertain_terminal_guard_outside_source_cavity':cut(terminal,cavity).Volume(),'pack_door_overlap':overlap(pack,doorpart),'pack_cover_overlap':overlap(pack,cover),'clearance_door_overlap':overlap(clearance,doorpart),'terminal_door_overlap':overlap(terminal,doorpart),'plug_service_guard_outside_full_nrf_cavity':cut(plug,nrf).Volume(),'plug_service_guard_door_overlap':overlap(plug,doorpart),'note':'Pack native corners with .4mm lateral and .6mm top proposed margin, floor .35; alternate uncertainty terminal thickness tested but not treated as fact. Plug guard detached service pose, NOT simultaneous board fit.'}
print('pouch/terminal/plug',r,flush=True)
# Candidate wire throat in front-side source battery extension avoids latch.
t=roof_prism(-22,-8,-71,0,4.5,4)
# Analytic R4 curved wire pair path: start just outside measured taped
# left end, lead exits near front (+local X). Source actual initial wire
# direction unconfirmed, proposed route must not pull on terminal.
pts=[(-10.85,-65.5,1.2),(-10.85,-71,1.2),(-28.75,-71,1.2),(-28.75,-65.5,1.2)]
w=path(pts,4);wire=valid(cq.Solid.sweep(cq.Wire.makeCircle(.8,V(*pts[0]),V(0,-1,0)),[],w,makeSolid=True,isFrenet=False),'actual proposed pair wire envelope')
void=valid(fuse(cavity,t,nrf).clean(),'battery-open-throat-nRF intended service channel')
r['proposed_throat_overlap_hardware']={k:overlap(t,v) for k,v in hw.items()};r['throat_door_overlap']=overlap(t,doorpart);r['throat_pack_overlap']=overlap(t,pack)
r['throat_M4_guard_overlap']=[overlap(t,cylinder(6,12,x,y,0)) for x,y in mounts(p)]
r['wire_path_length_mm']=w.Length();r['lead_reach_mm']=78.04;r['lead_residual_mm']=78.04-w.Length()
r['wire_pair_envelope_outside_void_mm3']=cut(wire,void).Volume();r['wire_pair_pouch_overlap_mm3']=overlap(wire,pack);r['wire_pair_door_overlap_mm3']=overlap(wire,doorpart);r['wire_pair_cover_overlap_mm3']=overlap(wire,cover)
r['wire_pair_M4_guard_overlap']=[overlap(wire,cylinder(6,12,x,y,0)) for x,y in mounts(p)]
g=cylinder(6,14,44.5,-53.5,0)
r['battery_door_M4_guard_overlap']={'pack':overlap(pack,g),'wire_pair':overlap(wire,g),'throat':overlap(t,g),'plug_service':overlap(plug,g)}
print(json.dumps(r,indent=2),flush=True);(D/'measured-pack-native-path-audit.json').write_text(json.dumps(r,indent=2))
for k,v in [('measured-pack',pack),('measured-clearance',clearance),('uncertain-terminal-guard',terminal),('detached-service-plug-guard',plug),('proposed-wire-throat',t),('proposed-wire-pair-path',wire)]:cq.exporters.export(v,str(D/(k+'-REVIEW.step')))
