"""Actual latest native center + source corridor guard; no reference CAD operand.
Exact owner original reference comparisons performed separately read-only.
"""
from source_battery_corridor import *
import sys
R=Path('..');P=R/'porta-geometry';W=P/'wiring-native/out';U=R/'center-regular-u/out';C=R/'center-thumb-u';B=R/'center-battery-m4-successor'
sys.path.insert(0,str((P/'lower-v9a').resolve()));sys.path.insert(0,str(P.resolve()));sys.path.insert(0,str((R/'center-regular-u').resolve()))
from serial_ops import cut,intersect,fuse
from lower_integration_v9 import marker,placing,load
from layout_exact import build as layout
def common(a,b):
 q=a.BoundingBox();r=b.BoundingBox()
 if q.xmax<r.xmin or q.xmin>r.xmax or q.ymax<r.ymin or q.ymin>r.ymax or q.zmax<r.zmin or q.zmin>r.zmax:return 0.
 return intersect(a,b).Volume()
stock=load(P/'seam-proof/center-stock.step');base=load(C/'out/center-u-m4-thumb-review.step');tool=valid(fuse(load(O/'connector-world.step'),load(O/'battery-curved-sweep-10.step'),load(O/'battery-diagonal-sweep-9.step')),'actual source connector+sweeps union');local=intersect(stock,tool);assert local.isValid();cq.exporters.export(tool,str(O/'source-battery-corridor-full.step'));cq.exporters.export(local,str(O/'source-battery-corridor-center-tool.step'))
rep={'source_union_valid':tool.isValid(),'source_union_solids':len(tool.Solids()),'native_center_positive_mm3':common(base,local),'local_tool_volume_mm3':local.Volume(),'local_tool_solids':len(local.Solids()),'guards':{}}
print('actual positive overlap',rep,flush=True)
obs={
 'battery_void':R/'battery-cone-native-equivalent/out-flat/battery-m4-roof-flat-world.step','measured_pack':B/'out-measured-battery/pack-world.step','measured_guard':B/'out-measured-battery/clearance-world.step','flush_battery_door':B/'out-flush-door/door-flush-world.step','reset_void':R/'center-battery/out-latch/reset-unblended.step','reset_holder':R/'reset-hardware/out/reset-holder-installed.step','power_void':R/'center-power/out/power-tool-positioned.step','power_holder':R/'power-holder/out/power-holder-installed.step','original_center_insert':R/'center-battery/out-latch/original-front-insert-benchmark.step','service_plate0':R/'broad-plate-service-v2/out/plate-0-M4-service.step','service_plate1':R/'broad-plate-service-v2/out/plate-1-M4-service.step','regular0':U/'row-0-nominal-center-tool.step','regular1':U/'row-1-nominal-center-tool.step','regular2':U/'row-2-nominal-center-tool.step','thumb':C/'out/thumb-native-center-tool.step'}
for n,p in obs.items():
 s=cq.importers.importStep(str(p)).val();rep['guards'][n]=common(local,s);print(n,rep['guards'][n],flush=True)
# Actual source key marker guards, all 42.
for side in ['right','left']:
 for i,k in enumerate(layout(),1):rep['guards'][f'{side} marker{i}']=common(local,marker(k,side))
# Current native seam M4 independent guard and tunnel geometry; no final merge claim.
J=R/'joint-m4/direct-seam-study';sys.path.insert(0,str(J.resolve()));sys.path.insert(0,str((W.parent).resolve()));from direct_scarf import Joint,cyl,cutters;from screen_direct import seam_point,trans;from rear_underside_target import tunnel_cut
for n,y,z,slope,acc in [('front',-42.5,12.5,.84,4.1),('rear',72.5,16,math.tan(math.radians(25)),4.05)]:
 x,y,a=seam_point(y);p=Joint(slope=slope,z_cross=z,body_z=23,shaft_r=2.5,access_r=acc,peak_x_shift=3.2 if n=='front' else 2.9);t=[trans(cyl(p,p.insert_face,p.insert_od/2+p.wall,p.insert_len),x,y,a)]+[trans(q,x,y,a)for q in(cutters(p)if n=='front'else tunnel_cut(p))]
 for side in [1,-1]:
  for j,q in enumerate(t):rep['guards'][f'{n} M4 {side} guard/cutter{j}']=common(local,q if side==1 else q.mirror('YZ'))
# Five broad plate retaining bosses source guard (most outside center). Center x0,y−4 critical.
rep['guards']['center broad M4 insert reserve']=common(local,cq.Solid.makeCylinder(6,14,V(0,-4,0)))
# Actual full stock containment within center is deliberate. No further case cut until guards reviewed.
print(rep,flush=True);(O/'source-corridor-actual-guards.json').write_text(json.dumps(rep,indent=2))
