"""Exact actual final source groove from case agent, gate actual center candidate
especially latest direct M4 station. No changes if hardware guards overlap.
"""
from pathlib import Path
import cadquery as cq,json,math,sys
R=Path('..');O=Path('out');P=R/'porta-geometry';W=P/'wiring-native/out';J=R/'joint-m4/direct-seam-study';sys.path[:0]=[str((P/'lower-v9a').resolve()),str(W.parent.resolve()),str(J.resolve())]
from serial_ops import intersect,fuse
from direct_scarf import Joint,cyl,cutters
from screen_direct import seam_point,trans
from rear_underside_target import tunnel_cut
V=cq.Vector
def ld(p):return cq.importers.importStep(str(p)).val()
def ov(a,b):return intersect(a,b).Volume()
g=ld(W/'source-front-transverse-groove-tool.step');stock=ld(P/'seam-proof/center-stock.step');local=intersect(stock,g);assert local.isValid();cq.exporters.export(local,str(O/'front-groove-center-tool.step'))
rep={'source_tool_valid':g.isValid(),'source_tool_solids':len(g.Solids()),'center_local_tool_mm3':local.Volume(),'junctions':{},'guards':{}}
for n,y,z,slope,acc in [('front',-42.5,12.5,.84,4.1),('rear',72.5,16,math.tan(math.radians(25)),4.05)]:
 x,y,a=seam_point(y);p=Joint(slope=slope,z_cross=z,body_z=23,shaft_r=2.5,access_r=acc,peak_x_shift=3.2 if n=='front' else 2.9);t=[trans(cyl(p,p.insert_face,p.insert_od/2+p.wall,p.insert_len),x,y,a)]+[trans(q,x,y,a)for q in(cutters(p)if n=='front' else tunnel_cut(p))]
 for side in [1,-1]:
  for j,q in enumerate(t):
   n0=f'{n} M4 {side} guard/cutter{j}';q0=q if side==1 else q.mirror('YZ');rep['guards'][n0]={'full_source_tool_mm3':ov(g,q0),'center_local_mm3':ov(local,q0)};print(n0,rep['guards'][n0],flush=True)
rep['guards']['center broad plate M4 insert reserve']={'center_local_mm3':ov(local,cq.Solid.makeCylinder(6,14,V(0,-4,0)))};print('center broad M4',rep['guards']['center broad plate M4 insert reserve'],flush=True)
for n,p in [('curve',O/'battery-curved-sweep-10.step'),('diagonal',O/'battery-diagonal-sweep-9.step'),('connector',O/'connector-world.step'),('power_void',R/'center-power/out/power-tool-positioned.step'),('reset_void',R/'center-battery/out-latch/reset-unblended.step'),('battery_void',R/'battery-cone-native-equivalent/out-flat/battery-m4-roof-flat-world.step')]:rep['junctions'][n]=ov(local,ld(p));print('junction',n,rep['junctions'][n],flush=True)
for n,p in [('battery_guard',R/'center-battery-m4-successor/out-measured-battery/clearance-world.step'),('reset_holder',R/'reset-hardware/out/reset-holder-installed.step'),('power_holder',R/'power-holder/out/power-holder-installed.step'),('flush_door',R/'center-door-standard-recess/out/door-standard-world.step'),('plate0',R/'broad-plate-service-v2/out/plate-0-M4-service.step'),('plate1',R/'broad-plate-service-v2/out/plate-1-M4-service.step')]:rep['guards'][n]={'center_local_mm3':ov(local,ld(p))};print(n,rep['guards'][n],flush=True)
(O/'front-groove-actual-guard.json').write_text(json.dumps(rep,indent=2))
