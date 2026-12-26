"""Deep side row trunk, actual native checkpoint geometry, board post keepout."""
from full_depth_routing import *
from nrf_holder import posts,Holder
D=Path('horizontal-slack');out=Path('full-depth-routing');p=Route();S=Slack();L=Layout()
hw={k:cq.importers.importStep(str(D/(k+'.step'))).val() for k in ['battery','battery_M4','nRF','power','reset']}
hw['reset']=hw['reset'].translate((0,S.reset_shift_y,0))
hw['battery_latch']=place(cq.importers.importStep('../center-roof-orientation/transverse-latch.step').val(),L.battery_x,L.battery_y+S.battery_shift_y,-90,0)
t=trunk(p);side=side_trunk(p)
post=[place(q,L.nrf_x,L.front,-90,0) for q in posts(Holder())]
r={'status':'native DEEP row trunk actual source-generated placement, not assembly or physical fit','params':asdict(p),'side_volume_mm3':side.Volume(),'side_bbox_mm':bbox(side),'top_skin_mm':p.body-p.row_side_depth,'outer_side_web_mm':67-abs(bbox(side)[0]),'column_trunk_to_hardware':{n:overlap(t,q) for n,q in hw.items()},'row_side_to_hardware':{n:overlap(side,q) for n,q in hw.items()},'row_column_trunk_overlap':overlap(side,t),'row_side_post_overlap':[overlap(side,q) for q in post],'row_side_post_min_distance':[side.distance(q) for q in post],'guards':[],'row_connections':[overlap(side,row(y,p)) for y in [-8,11,30]]}
for x in [-60,60]:
 for y in [-83,43]:
  g=cylinder(6,12,x,y,0)
  r['guards'].append({'xy':[x,y],'column_trunk':overlap(g,t),'row_side':overlap(g,side)})
print(json.dumps(r,indent=2),flush=True);(out/'deep-row-hardware-preflight.json').write_text(json.dumps(r,indent=2))
cq.exporters.export(side,str(out/'deep-row-side-native.step'))
