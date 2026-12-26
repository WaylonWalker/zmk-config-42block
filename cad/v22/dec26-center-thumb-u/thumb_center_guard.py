"""Native fourth thumb row U and actual stacked source-side tools. Guards only pending M4 cone raw clean."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path('../center-regular-u').resolve()))
from u_guard import *
source=load(W/'out/center-thumb-return-source-miter.step');right=load(W/'out/right-thumb-all-stacked-miter-tool.step');left=load(W/'out/left-thumb-all-stacked-miter-tool.step');stock=load(R/'seam-proof/center-stock.step');base=load('../center-battery-m4-successor/out/center-u-battery-m4-review.step');actual=fuse(source,right,left);assert actual.isValid() and len(actual.Solids())==1
local=intersect(actual,stock);assert local.isValid();cq.exporters.export(local,str(O/'thumb-native-center-tool.step'));rep={'source_union_valid':actual.isValid(),'source_union_solids':len(actual.Solids()),'actual_center_tool_volume_mm3':local.Volume(),'center_positive_mm3':common(base,local),'guards':{}}
paths=[('battery', '../center-battery-m4-successor/out/battery-m4-new-tool-world.step'),('battery measured guard','../center-battery-m4-successor/out-measured-battery/clearance-world.step'),('reset','../center-battery/out-latch/reset-unblended.step'),('front insert','../center-battery/out-latch/original-front-insert-benchmark.step'),('power','../center-power/out/power-tool-positioned.step'),('power holder','../power-holder/out/power-holder-installed.step')]+[(f'regular row{i}',f'../center-regular-u/out/row-{i}-nominal-center-tool.step')for i in range(3)]
for n,p in paths:
 s=cq.importers.importStep(p).val();q=common(local,s);rep['guards'][n]=q;print(n,q,flush=True)
 if n in ['battery','reset','front insert','power']:
  b=s.BoundingBox();g=cq.Solid.makeBox(b.xlen+2,b.ylen+2,b.zlen+2,V(b.xmin-1,b.ymin-1,b.zmin-1));rep['guards'][n+' +1mm bbox']=common(local,g)
J=Path('../joint-m4/direct-seam-study').resolve();sys.path.insert(0,str(J));from direct_scarf import Joint,cyl,cutters;from screen_direct import seam_point,trans;from rear_underside_target import tunnel_cut
for n,y,z,slope,acc in [('front',-42.5,12.5,.84,4.1),('rear yaw0',72.5,16,math.tan(math.radians(25)),4.05)]:
 x,y,a=seam_point(y);p=Joint(slope=slope,z_cross=z,body_z=23,shaft_r=2.5,access_r=acc,peak_x_shift=3.2 if n=='front' else 2.9);g=trans(cyl(p,p.insert_face,p.insert_od/2+p.wall,p.insert_len),x,y,a);t=[trans(q,x,y,a) for q in (cutters(p) if n=='front' else tunnel_cut(p))]
 for side in [1,-1]:
  for j,q in enumerate([g]+t):rep['guards'][f'{n} {side} tool/guard {j}']=common(local,q if side==1 else q.mirror('YZ'))
for i,k in enumerate(layout()):
 for side in ['right','left']:
  try:g=marker(k,side);rep['guards'][f'{side} marker{i}']=common(local,g)
  except Exception as e:rep['marker_error']=str(e);break
(O/'thumb-center-guard.json').write_text(json.dumps(rep,indent=2));print(rep,flush=True)
