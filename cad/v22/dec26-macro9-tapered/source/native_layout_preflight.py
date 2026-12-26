"""Native 3x3 Macro9 sibling footprint screening. Uses source-generated V9a
and Macro15 actual hardware shapes as independent native checkpoint operands,
never model/mesh scaling or donor reuse. Hardware placements editable in mm.
Run from sibling macro15 directory; outputs ../macro9.
"""
import sys,json,math
from pathlib import Path
sys.path[:0]=['.'];from narrow_merged import *
from dataclasses import dataclass,replace,asdict
O=Path('../macro9');O.mkdir(exist_ok=True);Q=Path('power-harness');C=Path('narrow-merged/complete');P=Path('narrow-merged/original-plate-recess-successor');R=Path('..');V=cq.Vector
ld=lambda p:cq.importers.importStep(str(p)).val()
@dataclass(frozen=True)
class Macro9:
 name:str='compact-108x140';left:float=-54.;right:float=54.;front:float=-83.;back:float=57.;body:float=18.;cover_thickness:float=2.;pitch:float=19.;cols:int=3;rows:int=3;row_center:float=11.;nrf_dx:float=2.;battery_dy:float=7.;reset_dx:float=0.;slack_y:float=-23.5;row_side_x:float=-47.75;trunk_x0:float=-46.5;trunk_x1:float=47.;rear_screw_x:float=36.;front_screw_x:float=45.;front_center_screw_x:float=10.
 @property
 def dy(self):return self.front+91.
 @property
 def stock_width(self):return self.right-self.left
 def mounts(self):return [(-self.rear_screw_x,self.back-7.5),(self.rear_screw_x,self.back-7.5),(self.front_center_screw_x,self.front+7.5),(self.front_screw_x,self.front+7.5)]
 def keys(self):return [(self.pitch*(i-(self.cols-1)/2),self.row_center+self.pitch*(j-(self.rows-1)/2)) for j in range(self.rows) for i in range(self.cols)]
 def narrow(self):return replace(Narrow(),stock_left=self.left,stock_right=self.right,stock_width=self.stock_width,front_y=self.front,back_y=self.back,body=self.body,row_side_x=self.row_side_x,x0=self.trunk_x0,x1=self.trunk_x1,y=self.slack_y,shared_spur_x=-43,shared_spur_end_y=-45.5+self.dy,rear_screw_x=self.rear_screw_x,front_screw_y=self.front+7.5,front_right_screw_x=self.front_screw_x)
 def hardware_pose(self,k,q):
  if k.startswith('battery'):return q.translate((0,self.battery_dy,0))
  if k=='nRF':return q.translate((self.nrf_dx,self.dy,0))
  if k=='power':return q.translate((0,self.dy,0))
  if k=='reset':return q.translate((self.reset_dx,self.dy,0))
  raise KeyError(k)
def preflight(p,h0,neg,positive):
 n=p.narrow();stock=blank(n);clip=cq.Solid.makeBox(200,200,18,V(-100,-120,0));hw={k:p.hardware_pose(k,q)for k,q in h0.items()};keys=p.keys();switches=[neg.translate((x,y,0))for x,y in keys];marks=[cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,2.2))for x,y in keys];well=rounded((p.cols-1)*p.pitch+22,(p.rows-1)*p.pitch+22,3,10.1,p.body-10.1+1,0,p.row_center)
 guards=[cylinder(6,12,x,y,0)for x,y in p.mounts()];guards.append(cylinder(6,14,44.5,-53.5+p.battery_dy,0));shared=narrow_shared(n)[0]
 r={'params':asdict(p),'footprint_mm':[p.stock_width,p.back-p.front,p.body+p.cover_thickness],'area_reduction_vs_macro15_percent':100*(1-p.stock_width*(p.back-p.front)/(116*148)),'keys_xy':keys,'well_mm':[(p.cols-1)*p.pitch+22,(p.rows-1)*p.pitch+22], 'hardware_bbox':{k:bbox(q)for k,q in hw.items()},'key_hardware_overlap':{k:[overlap(q,t)for t in switches]for k,q in hw.items()},'hardware_marker_overlap':{k:[overlap(q,t)for t in marks]for k,q in hw.items()},'shared_marker_overlap':[overlap(shared,t)for t in marks],'shared_key_overlap':[overlap(shared,t)for t in switches],'shared_hardware_overlap':{k:overlap(shared,q)for k,q in hw.items()},'hardware_pair_overlap':{a+'/'+b:overlap(hw[a],hw[b])for i,a in enumerate(hw)for b in list(hw)[i+1:]},'hardware_outside_native_stock':{k:cut(intersect(q,clip),stock).Volume()for k,q in hw.items()},'mounts':[]}
 for x,y in p.mounts():
  g=cylinder(6,12,x,y,0);r['mounts'].append({'xy':[x,y],'outside_stock':cut(g,stock).Volume(),'key':sum(overlap(g,t)for t in switches),'hardware':{k:overlap(g,q)for k,q in hw.items()},'well':overlap(g,well),'shared':overlap(g,shared)})
 pos={'battery-pack':positive['battery-pack'].translate((0,p.battery_dy,0)),'battery-clearance':positive['battery-clearance'].translate((0,p.battery_dy,0)),'battery-door':positive['battery-door'].translate((0,p.battery_dy,0)),'nrf-holder':positive['nrf-holder'].translate((p.nrf_dx,p.dy,0)),'pcb':positive['pcb'].translate((p.nrf_dx,p.dy,0)),'reset-holder':positive['reset-holder'].translate((p.reset_dx,p.dy,0)),'power-holder':positive['power-holder'].translate((0,p.dy,0))}
 r['actual_positive_pairs']={a+'/'+b:overlap(pos[a],pos[b])for i,a in enumerate(pos)for b in list(pos)[i+1:] if (a,b)not in [('battery-pack','battery-clearance')]};r['positive_inside_native_cavity']={'pack':cut(pos['battery-pack'],hw['battery_cavity']).Volume(),'pack_guard':cut(pos['battery-clearance'],hw['battery_cavity']).Volume(),'nrf_holder':cut(pos['nrf-holder'],hw['nRF']).Volume(),'reset_holder':cut(pos['reset-holder'],hw['reset']).Volume(),'power_holder':cut(pos['power-holder'],hw['power']).Volume()};print(p.name,json.dumps(r),flush=True);(O/(p.name+'-preflight.json')).write_text(json.dumps(r,indent=2))
 return r,stock,well,hw,pos,shared
if __name__=='__main__':
 h=native_hardware(Narrow());neg=ld(R/'negative-refinement/v9-final-checkpoint/negative-0.05.step');positive={'battery-pack':ld(C/'measured-pack-REVIEW.step'),'battery-clearance':ld(C/'measured-clearance-REVIEW.step'),'battery-door':ld(P/'battery-door.step'),'nrf-holder':ld(Q/'macro-nrf-holder.step'),'pcb':ld(Q/'macro-nrf-representative-pcb.step'),'reset-holder':ld(C/'reset_holder-positive-REVIEW.step'),'power-holder':ld(C/'power_holder-positive-REVIEW.step')}
 for p in [Macro9(),replace(Macro9(),name='conservative-108x148',front=-91,battery_dy=0,slack_y=-30.4),replace(Macro9(),name='nrf-plus4-106x140',left=-52,nrf_dx=4,reset_dx=2.5,row_side_x=-45.75,trunk_x0=-44.5)]:
  r,stock,well,hw,pos,shared=preflight(p,h,neg,positive)
  for k,q in [('stock',stock),('keywell-tool',well),('source-hardware-tools',cq.Compound.makeCompound(list(hw.values()))),('actual-positive-hardware',cq.Compound.makeCompound(list(pos.values()))),('shared-wire-tool',shared)]:cq.exporters.export(q,str(O/f'{p.name}-{k}.step'))
