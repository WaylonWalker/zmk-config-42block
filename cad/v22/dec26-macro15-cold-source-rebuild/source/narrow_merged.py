"""User-corrected narrow asymmetric Macro15 body with merged full-depth wire
trunks. Lateral edge stock not oversized for corner hardware: M4 stations
relocated to rear band/front central/right. Actual hardware no donor CAD."""
from merged_trunk_routing import *
from pilot_roof_native import roof_tip_tool as new_rear_tool
@dataclass(frozen=True)
class Narrow(Merged):
    stock_left:float=-59
    stock_right:float=57
    stock_width:float=116
    back_y:float=57
    front_y:float=-91
    x0:float=-51.5
    x1:float=50
    row_side_x:float=-52.75
    rear_screw_y:float=49.5
    front_screw_y:float=-83.5
    rear_screw_x:float=38
    center_screw_x:float=10
    front_right_screw_x:float=49
def mounts(p=Narrow()):
 return [(-p.rear_screw_x,p.rear_screw_y),(p.rear_screw_x,p.rear_screw_y),(p.center_screw_x,p.front_screw_y),(p.front_right_screw_x,p.front_screw_y)]
def narrow_row(y,p=Narrow()):
 q=replace(p,row_y_offset=12.) if y==30 else p
 return row(y,q)
def narrow_branch(x,y,p=Narrow()):
 q=replace(p,row_y_offset=12.) if y==30 else p
 return branch(x,y,q)
def narrow_row_main(p=Narrow()):
 return roof_prism(p.y,42.5,0,0,p.row_side_width,p.row_side_depth).rotate((0,0,0),(0,0,1),90).translate((p.row_side_x,0,0))
def narrow_shared(p=Narrow()):
 a=trunk(p);b=narrow_row_main(p);c=spur(p)
 return valid(fuse(a,b,c).clean(),'narrow native shared cavity'),{'row_column_overlap_mm3':overlap(a,b),'spur_column_overlap_mm3':overlap(a,c)}
def blank(p=Narrow(),height=None,bottom=0,chamfer=True):
 h=p.body if height is None else height
 s=rounded(p.stock_width,p.back_y-p.front_y,6,bottom,h,(p.stock_left+p.stock_right)/2,(p.front_y+p.back_y)/2)
 if chamfer:
  top=bottom+h;es=[e for e in s.Edges() if abs(e.BoundingBox().zmin-top)<1e-7 and abs(e.BoundingBox().zmax-top)<1e-7]
  s=valid(s.chamfer(1.2,None,es),'native narrow outer stock')
 return s
def service(p=Narrow()):
 # New front-center M4 station leaves power/reset jumper just above its guard;
 # actual source route near battery must be tested, not guessed.
 def rt(a,b,width=3.2,depth=2.2):
  x0,y0=a;x1,y1=b;return roof_prism(0,math.hypot(x1-x0,y1-y0),0,0,width,depth).rotate((0,0,0),(0,0,1),math.degrees(math.atan2(y1-y0,x1-x0))).translate((x0,y0,0))
 return [rt((-36,-75.5),(30,-75.5)),rt((30,-75.5),(30,-77),4,4.6)]
def source_hardware(p=Narrow()):
 # Source-only replay of the accepted native checkpoint chronology.
 # Latest native nRF datum is Layout().nrf_x, and reset is shifted once
 # in the accepted actual warm checkpoints. Preserve exactly for parity;
 # a future deliberate reset relocation needs independent fit proof.
 S=Slack();L=Layout(width=p.stock_width,back=p.back_y);bp=Battery()
 from roof_native import cavity_transverse
 from latch_transverse import build as native_latch
 from battery import rim
 from nrf_holder import build as source_nrf
 from power_cutter import power as source_power
 from center_tools import reset_tool
 ns,_=source_nrf();ps,_=source_power()
 by=L.battery_y+S.battery_shift_y
 return {
  'battery_M4':place(new_rear_tool(bp,Hardware()),L.battery_x,by,-90,0),
  'nRF':place(ns,L.nrf_x,L.front,-90,0),
  'power':place(ps,L.power_x,L.front,0,L.power_z),
  'reset':place(reset_tool(positioned=False),L.reset_x,L.reset_y+S.reset_shift_y,90,0),
  'battery_cavity':place(cavity_transverse(bp),L.battery_x,by,-90,0),
  'battery_rim':place(rim(bp),L.battery_x,by,-90,0),
  'battery_latch':place(native_latch(width=bp.width-2,length=bp.length),L.battery_x,by,-90,0)}
def native_hardware(p=Narrow(),use_checkpoint=False):
 # Default cold source-only. Own generated checkpoints are an opt-in
 # acceleration for comparison, never references or geometry donors.
 if not use_checkpoint:
  return source_hardware(p)
 d=Path('horizontal-slack');S=Slack();L=Layout(width=p.stock_width,back=p.back_y)
 if not all((d/(k+'.step')).exists() for k in ('battery','battery_M4','power','nRF','reset')):
  raise FileNotFoundError('requested same-source native checkpoints missing')
 tools={k:cq.importers.importStep(str(d/(k+'.step'))).val() for k in ['battery_M4','nRF','power','reset']}
 tools['reset']=tools['reset'].translate((0,S.reset_shift_y,0))
 bp=Battery();by=L.battery_y+S.battery_shift_y
 cv=Path('../center-roof-orientation/transverse-cavity.step');lt=Path('../center-roof-orientation/transverse-latch.step')
 if not cv.is_file() or not lt.is_file():raise FileNotFoundError('requested same-source native transverse checkpoints missing')
 from battery import rim
 tools['battery_M4']=place(new_rear_tool(bp,Hardware()),L.battery_x,by,-90,0)
 tools['battery_cavity']=place(cq.importers.importStep(str(cv)).val(),L.battery_x,by,-90,0)
 tools['battery_rim']=place(rim(bp),L.battery_x,by,-90,0)
 tools['battery_latch']=place(cq.importers.importStep(str(lt)).val(),L.battery_x,by,-90,0)
 return tools
if __name__=='__main__':
 p=Narrow();out=Path('narrow-merged');out.mkdir(exist_ok=True)
 body=blank(p);t,j=narrow_shared(p);hw=native_hardware(p)
 neg=Path('negative-0.05.step');neg=neg if neg.exists() else Path('../negative-refinement/v9-final-checkpoint/negative-0.05.step')
 if neg.exists():n=cq.importers.importStep(str(neg)).val()
 else:
  from assemble_negative_v9 import build as native_negative
  n=native_negative(marker_diameter=.05)
 keys=[(x,y) for y in [-8,11,30] for x in [-38,-19,0,19,38]]
 # Component disjointness exact actual booleans implies union disjointness.
 ts=[trunk(p),narrow_row_main(p),spur(p)]
 kval=[sum(overlap(a,n.translate((x,y,0))) for a in ts) for x,y in keys]
 mr=[sum(overlap(a,cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,2.2))) for a in ts) for x,y in keys]
 # Actual rounded recessed keywell + source top cap clearance. Full body
 # top chamfer contour and all hardware/guard tested at native geometry.
 well=rounded(98,60,3,10.1,8.9,0,11)
 slice_clip=cq.Solid.makeBox(160,170,18,V(-80,-100,0))
 from nrf_holder import posts,Holder
 post=[place(q,Layout().nrf_x,Layout().front,-90,0) for q in posts(Holder())]
 r={'status':'actual narrow source-native placement, no assembled product/physical wire fit','params':asdict(p),'stock_width_mm':p.stock_width,'stock_depth_mm':p.back_y-p.front_y,'area_reduction_vs_134x141_percent':100*(1-p.stock_width*(p.back_y-p.front_y)/(134*141)),'row_keywell_wall_mm':-49-(p.row_side_x+p.row_side_width/2),'row_outer_wall_mm':p.row_side_x-p.row_side_width/2-p.stock_left,'left_trunk_side_web_mm':bbox(t)[0]-p.stock_left,'right_trunk_side_web_mm':p.stock_right-bbox(t)[1],'well_outside_stock_mm3':cut(intersect(well,slice_clip),body).Volume(),'trunk_outside_stock_mm3':cut(intersect(t,slice_clip),body).Volume(),'trunk_mx_overlap':kval,'trunk_marker_overlap':mr,'merge':j,'hardware_overlap':{k:overlap(t,v) for k,v in hw.items()},'post_overlap':[overlap(t,q) for q in post],'hardware_outside_stock':{k:cut(intersect(v,slice_clip),body).Volume() for k,v in hw.items()},'M4_guard':[],'row_connections':[overlap(narrow_row_main(p),narrow_row(y,p)) for y in [-8,11,30]],'rear_row_offset_mm':12.}
 for x,y in mounts(p):
  g=cylinder(6,12,x,y,0)
  r['M4_guard'].append({'xy':[x,y],'outside_stock_mm3':cut(g,body).Volume(),'trunk_overlap':overlap(g,t),'well_overlap':overlap(g,well),'hardware':{k:overlap(g,v) for k,v in hw.items()},'service': [overlap(g,s) for s in service(p)],'key_overlap':[overlap(g,n.translate((x0,y0,0))) for x0,y0 in keys],'row_route_overlap':[overlap(g,narrow_row(y0,p)) for y0 in [-8,11,30]],'column_route_overlap':[overlap(g,col_guide(x0,p)) for x0 in [-38,-19,0,19,38]]})
 r['service_hardware_overlap']=[{k:overlap(s,v) for k,v in hw.items()} for s in service(p)]
 print(json.dumps(r,indent=2),flush=True);(out/'narrow-preflight.json').write_text(json.dumps(r,indent=2))
 cq.exporters.export(body,str(out/'narrow-native-stock.step'));cq.exporters.export(t,str(out/'narrow-merged-trunk.step'))
