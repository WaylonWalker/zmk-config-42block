"""Native source center regular U route nominal vs explicit seam overlap.
Full source exact side tooling where available, actual native center only.
No imported reference geometry or electrical net assignment claims.
"""
from pathlib import Path
import sys,json,math,cadquery as cq
V=cq.Vector
R=Path('../porta-geometry').resolve();W=R/'wiring-native';sys.path.insert(0,str(R));sys.path.insert(0,str(R/'lower-v9a'));sys.path.insert(0,str(W))
from serial_ops import cut,intersect,fuse
from lower_integration_v9 import load,marker,placing
from layout_exact import build as layout
from center_return_native import tool as u_tool,pts as u_pts
from right_regular_miter_all import make_tool as right_tool
from left_regular_miter_all import make_tool as left_tool
O=Path('out');O.mkdir(exist_ok=True)
def valid(s):return s.isValid() and len(s.Solids())==1
def box_overlap(a,b):
 x=a.BoundingBox();y=b.BoundingBox();return not(x.xmax<y.xmin or x.xmin>y.xmax or x.ymax<y.ymin or x.ymin>y.ymax or x.zmax<y.zmin or x.zmin>y.zmax)
def common(a,b):return intersect(a,b).Volume() if box_overlap(a,b) else 0.
def choose_side(row,side):
 d=W/'out';file=d/('right-top-row-miter-tool.step' if side=='right' and row==2 else f'{side}-row-{row}-miter-tool.step')
 if file.exists():s=load(file);source=str(file)
 else:s=(right_tool if side=='right' else left_tool)(row)[0];source='regenerated source function same params'
 assert valid(s);return s,source

def run():
 base=load('../center-seam-negatives/out/center-native-equivalent-rim-review.step');stock=load(R/'seam-proof/center-stock.step')
 hardware=[('battery world native cavity',load('../center-battery/out-latch/battery-with-native-latch.step')),('reset world native cavity',load('../center-battery/out-latch/reset-unblended.step')),('original front insert benchmark',load('../center-battery/out-latch/original-front-insert-benchmark.step')),('power world native cavity',load('../center-power/out/power-tool-positioned.step')),('power actual holder',load('../power-holder/out/power-holder-installed.step'))]
 # Source outer cavity wall keepout expanded by 1mm, conservative box not arbitrary copied shape.
 hguards=[]
 for n,t in hardware:
  b=t.BoundingBox();hguards.append((n+' +1mm cavity wall bbox',cq.Solid.makeBox(b.xlen+2,b.ylen+2,b.zlen+2,V(b.xmin-1,b.ymin-1,b.zmin-1))))
 # Actual source M4 station geometry guard from independent native joint source.
 J=Path('../joint-m4/direct-seam-study').resolve();sys.path.insert(0,str(J));from direct_scarf import Joint,cyl,cutters;from screen_direct import seam_point,trans;from rear_underside_target import tunnel_cut
 for n,y,z,slope,acc in [('front',-42.5,12.5,.84,4.1),('rear yaw0',72.5,16,math.tan(math.radians(25)),4.05)]:
  x,y,a=seam_point(y);p=Joint(slope=slope,z_cross=z,body_z=23,shaft_r=2.5,access_r=acc,peak_x_shift=3.2 if n=='front' else 2.9)
  g=trans(cyl(p,p.insert_face,p.insert_od/2+p.wall,p.insert_len),x,y,a)
  cutt=[trans(q,x,y,a) for q in (cutters(p) if n=='front' else tunnel_cut(p))]
  for sign in [1,-1]:
   hguards.append((f'{n} M4 insert guard {sign}',g if sign==1 else g.mirror('YZ')))
   for i,t in enumerate(cutt):hguards.append((f'{n} M4 actual cut {i} side {sign}',t if sign==1 else t.mirror('YZ')))
 rows=[];nominal_unions=[]
 for row in [0,1,2]:
  right,rs=choose_side(row,'right');left,ls=choose_side(row,'left');nom=u_tool(row);ext=u_tool(row,join=True)
  rec=dict(row=row,right_source=rs,left_source=ls,nominal_u_volume_mm3=nom.Volume(),extension_u_mm3=ext.Volume(),right_source_endpoint=u_pts(row)[0],left_source_endpoint=u_pts(row)[-1],nominal_right_tool_common_mm3=common(nom,right),nominal_left_tool_common_mm3=common(nom,left),extension_right_common_mm3=common(ext,right),extension_left_common_mm3=common(ext,left));print('junction',rec,flush=True)
  # Nominal exact shared endpoint face-touch is valid if native union becomes one connected solid.
  for n,t in [('nominal',nom),('explicit_extension',ext)]:
   try:
    u=fuse(t,right,left);rec[n+'_union_valid']=u.isValid();rec[n+'_union_solids']=len(u.Solids());rec[n+'_union_volume_mm3']=u.Volume()
    # Actual source-native center stock clip removes side-only geometry from guard check.
    local=intersect(u,stock);rec[n+'_stock_clipped_mm3']=local.Volume();rec[n+'_actual_center_positive_mm3']=common(base,local)
    rec[n+'_hardware_overlap_mm3']={k:common(local,v) for k,v in hardware+hguards}
    if n=='nominal':nominal_unions.append(u);cq.exporters.export(u,str(O/f'row-{row}-nominal-full-union.step'));cq.exporters.export(local,str(O/f'row-{row}-nominal-center-tool.step'))
   except Exception as e:rec[n+'_error']=str(e)
  print('actual row',rec,flush=True);rows.append(rec);(O/'u-guards-progress.json').write_text(json.dumps(rows,indent=2))
 pairs=[]
 for i,a in enumerate(nominal_unions):
  for j,b in enumerate(nominal_unions):
   if i<j:pairs.append(dict(rows=[i,j],actual_source_tool_overlap_mm3=common(a,b)))
 print('row pair common',pairs,flush=True);(O/'u-guards.json').write_text(json.dumps(dict(status='all source near-floor row nominal miter plus actual side tools, no source R1 or electrical isolation proof',rows=rows,row_pair_overlap=pairs),indent=2))
if __name__=='__main__':run()
