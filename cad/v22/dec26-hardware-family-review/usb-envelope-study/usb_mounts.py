"""Bounded physical holder placement alternatives on actual source-native
Porta John stock. Mechanical only, no mirrored electronics or dual port wiring.
"""
import cadquery as cq,json,math,sys
from pathlib import Path
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common,BRepAlgoAPI_Cut
V=cq.Vector
def cut(a,b):return a._bool_op((a,),(b,),BRepAlgoAPI_Cut(),parallel=False)
def overlap(a,b):
 x=a.BoundingBox();y=b.BoundingBox()
 if x.xmax<y.xmin or y.xmax<x.xmin or x.ymax<y.ymin or y.ymax<x.ymin or x.zmax<y.zmin or y.zmax<x.zmin:return 0.
 return a._bool_op((a,),(b,),BRepAlgoAPI_Common(),parallel=False).Volume()
def intersect(a,b):return a._bool_op((a,),(b,),BRepAlgoAPI_Common(),parallel=False)
def shape(path):
 s=cq.importers.importStep(str(path)).val();assert s.isValid() and len(s.Solids())==1;return s
def mount(holder,edge,side,location):
 # local X=0 is USB exterior opening, X<0 points into case. Rotation
 # is physical mounting, never reflection of PCB electronics.
 angles={'right':0,'left':180,'rear':90,'front':-90}
 return holder.rotate((0,0,0),(0,0,1),angles[edge]).translate((location[0],location[1],location[2]))
def main():
 R=Path('../porta-geometry').resolve()
 sys.path.insert(0,str(R))
 from layout_exact import build as layout
 h=shape('holder-v3-True.step')
 stocks={side:shape(R/'seam-proof'/f'{side}-stock.step') for side in ['left','center','right']}
 keytool=shape(R/'lower-v9a/generated-native-negative.step')
 keys=[]
 for side in ['left','right']:
  for i,k in enumerate(layout(),1):
   x=k['x'] if side=='right' else -k['x'];angle=k['rotation'] if side=='right' else -k['rotation']
   keys.append((side,i,keytool.rotate((0,0,0),(0,0,1),angle).translate((x,k['y'],0))))
 center_tools=[shape('../center-battery/out-latch/battery-with-native-latch.step'),shape('../center-battery/out-latch/reset-unblended.step'),shape('../center-power/out/power-tool-positioned.step')]
 candidates=[('original-right','right','right',(180,-60,0)),('left-rotated','left','left',(-180,-60,0)),
             ('rear-right','rear','right',(135,77,0)),('rear-left','rear','left',(-135,77,0)),
             ('rear-center','rear','center',(0,77,0)),
             ('front-right-palm','front','right',(135,-108,0)),('front-left-palm','front','left',(-135,-108,0)),
             ('front-center','front','center',(0,-48,0))]
 rows=[]
 clip=cq.Solid.makeBox(400,300,23.0,V(-200,-150,0))
 for name,edge,side,loc in candidates:
  tool=mount(h,edge,side,loc)
  req=intersect(tool,clip);s=stocks[side];inside=overlap(s,req)
  hits=[dict(hand=hand,key=i,volume_mm3=v) for hand,i,t in keys if (v:=overlap(req,t))>1e-5]
  ctr=[overlap(req,t) for t in center_tools]
  row=dict(name=name,edge=edge,side=side,translation_mm=loc,required_z0_23_volume_mm3=req.Volume(),material_inside_native_stock_mm3=inside,required_outside_stock_mm3=req.Volume()-inside,existing_key_cutter_overlaps=hits,center_hardware_overlaps_mm3=ctr)
  rows.append(row);print(row,flush=True);Path('usb-mount-audit.json').write_text(json.dumps(dict(status='bounded mechanical options screen, no electrical or actual fit certification',rows=rows),indent=2))
if __name__=='__main__':main()
