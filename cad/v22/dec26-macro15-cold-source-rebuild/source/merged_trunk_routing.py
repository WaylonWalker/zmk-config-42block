"""User-corrected shared full-depth wire cavity.
Three row traces meet dedicated deep side channel, which merges into the
horizontal column channel. Shared deep spur and nRF tail permit access.
Native stock with 3.6mm top skin and nominal 10mm side web. No donor CAD.
"""
from full_depth_routing import *
@dataclass(frozen=True)
class Merged(Route):
    col_depth:float=2.1
    stock_width:float=138
    row_side_x:float=-52.75
    row_side_width:float=4.5
    row_side_depth:float=14.4
    shared_spur_x:float=-49
    shared_spur_end_y:float=-45.5
    bend_end_radius:float=5
def row_main(p=Merged()):
 return roof_prism(p.y,44,0,0,p.row_side_width,p.row_side_depth).rotate((0,0,0),(0,0,1),90).translate((p.row_side_x,0,0))
def spur(p=Merged()):
 return roof_prism(p.shared_spur_end_y,p.y+.1,0,0,p.row_side_width,p.row_side_depth).rotate((0,0,0),(0,0,1),90).translate((p.shared_spur_x,0,0))
def shared_trunk(p=Merged()):
 a=trunk(p);b=row_main(p);c=spur(p)
 # Both intentional overlaps are real finite CAD volumes. Native end bulb
 # gives nominal ≥4mm wire turn space at shared junction.
 s=valid(fuse(a,b,c).clean(),'native merged full-depth row/column trunk')
 return s,dict(row_column_overlap_mm3=overlap(a,b),spur_column_overlap_mm3=overlap(a,c),row_spur_overlap_mm3=overlap(b,c))
def col_guide(x,p=Merged()):return col(x,p)
if __name__=='__main__':
 p=Merged();out=Path('merged-trunk');out.mkdir(exist_ok=True)
 s,j=shared_trunk(p);a=trunk(p);b=row_main(p);c=spur(p)
 neg=Path('negative-0.05.step');neg=neg if neg.exists() else Path('../negative-refinement/v9-final-checkpoint/negative-0.05.step')
 if neg.exists():n=cq.importers.importStep(str(neg)).val()
 else:
  from assemble_negative_v9 import build as native_negative
  n=native_negative(marker_diameter=.05)
 keys=[(x,y) for y in (-8,11,30) for x in (-38,-19,0,19,38)]
 # Bounding boxes prove many pairs disjoint; actual boolean checks at any
 # potential intersections. No operative original files.
 mx=[n.translate((x,y,0)) for x,y in keys]
 mk=[cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,2.2)) for x,y in keys]
 d=Path('horizontal-slack');S=Slack();L=Layout(width=p.stock_width)
 if all((d/(k+'.step')).exists() for k in ['battery','battery_M4','nRF','power','reset']):
  hw={k:cq.importers.importStep(str(d/(k+'.step'))).val() for k in ['battery','battery_M4','nRF','power','reset']}
  hw['reset']=hw['reset'].translate((0,S.reset_shift_y,0))
  latch_path=Path('../center-roof-orientation/transverse-latch.step')
  if latch_path.exists():latch=cq.importers.importStep(str(latch_path)).val()
  else:
   from latch_transverse import build as native_latch
   latch=native_latch(width=30)
  hw['battery_latch']=place(latch,L.battery_x,L.battery_y+S.battery_shift_y,-90,0)
 else:
  hw,_,_,_=build_tools(L);hw.pop('wire_service',None)
  for k in ['battery','battery_M4']:hw[k]=hw[k].translate((0,S.battery_shift_y,0))
  hw['reset']=hw['reset'].translate((0,S.reset_shift_y,0))
 from nrf_holder import posts,Holder
 post=[place(q,L.nrf_x,L.front,-90,0) for q in posts(Holder())]
 r={'status':'actual own-native merged routing preflight; no physical fit','params':asdict(p),'junction':j,'trunk_volume_mm3':s.Volume(),'bbox':bbox(s),'top_skin_mm':p.body-p.depth,'side_web_mm':p.stock_width/2-max(abs(bbox(s)[0]),abs(bbox(s)[1])),'keywell_wall_mm':-49-(p.row_side_x+p.row_side_width/2),'mx_overlap_mm3':[overlap(s,t) for t in mx],'marker_overlap_mm3':[overlap(s,t) for t in mk],'row_trace_connections':[overlap(b,row(y,p)) for y in (-8,11,30)],'all_col_guide_connections':[overlap(a,col_guide(x,p)) for x in (-38,-19,0,19,38)],'hardware_overlap':{k:overlap(s,t) for k,t in hw.items()},'post_overlap':[overlap(s,t) for t in post],'post_min_distance':[s.distance(t) for t in post],'M4_guard':[]}
 for x in (-p.stock_width/2+7,p.stock_width/2-7):
  for y in (-83,43):r['M4_guard'].append(overlap(s,cylinder(6,12,x,y,0)))
 # No extra crossing pocket: actual deeper column guide and native row tube.
 rr=.4;xx=p.col_x_offset;yy=p.row_y_offset
 rrtool=row(0,p);cc=col_guide(0,p)
 union=valid(fuse(rrtool,cc).clean(),'plain native row/col intersection')
 wr=tube((xx-1.5,yy,.4),(xx+1.5,yy,.4),rr)
 wc=tube((xx,yy-1.5,1.3),(xx,yy+1.5,1.3),rr)
 r['plain_crossing_wire_test']={'wire_wire_overlap':overlap(wr,wc),'nominal_surface_gap_mm':wr.distance(wc),'row_wire_outside_native_channel':cut(wr,union).Volume(),'column_wire_outside_native_channel':cut(wc,union).Volume(),'column_own_socket_overlap':overlap(cc,n),'column_foreign_left_overlap':overlap(cc,n.translate((-19,0,0))),'column_foreign_right_overlap':overlap(cc,n.translate((19,0,0))),'column_marker_overlap':overlap(cc,cq.Solid.makeCylinder(.025,.5,V(-.635,3.81,2.2)))}
 print(json.dumps(r,indent=2),flush=True);(out/'merged-preflight.json').write_text(json.dumps(r,indent=2));cq.exporters.export(s,str(out/'merged-native-routing-tool.step'))
