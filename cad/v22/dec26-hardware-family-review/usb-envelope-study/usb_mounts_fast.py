from usb_mounts import *
from itertools import product
R=Path('../porta-geometry').resolve();sys.path.insert(0,str(R))
from layout_exact import build as layout
h=shape('holder-v3-True.step'); keytool=shape(R/'lower-v9a/generated-native-negative.step');b=keytool.BoundingBox()
print('loaded actual source holder and key tool bounds',flush=True)
def bbox_tool(k,side):
 x=k['x'] if side=='right' else -k['x']; y=k['y']; angle=math.radians(k['rotation'] if side=='right' else -k['rotation']);c,s=math.cos(angle),math.sin(angle)
 pts=[(x+c*u-s*v,y+s*u+c*v) for u,v in product([b.xmin,b.xmax],[b.ymin,b.ymax])]
 return (min(p[0] for p in pts),max(p[0] for p in pts),min(p[1] for p in pts),max(p[1] for p in pts),b.zmin,b.zmax)
keys=[(side,i,k,bbox_tool(k,side)) for side in ['left','right'] for i,k in enumerate(layout(),1)]
center_tools=[shape('../center-battery/out-latch/battery-with-native-latch.step'),shape('../center-battery/out-latch/reset-unblended.step'),shape('../center-power/out/power-tool-positioned.step')]
candidates=[('original-right','right','right',(180,-60,0)),('left-rotated','left','left',(-180,-60,0)),('rear-right','rear','right',(135,77,0)),('rear-left','rear','left',(-135,77,0)),('rear-center','rear','center',(0,77,0)),('front-right-palm','front','right',(135,-108,0)),('front-left-palm','front','left',(-135,-108,0)),('front-center','front','center',(0,-48,0))]
rows=[];clip=cq.Solid.makeBox(400,300,23.0,V(-200,-150,0));stocks={}
for name,edge,side,loc in candidates:
 t=mount(h,edge,side,loc);req=intersect(t,clip);a=req.BoundingBox()
 potential=[(hand,i,k) for hand,i,k,q in keys if not (q[0]>a.xmax or q[1]<a.xmin or q[2]>a.ymax or q[3]<a.ymin or q[4]>a.zmax or q[5]<a.zmin)]
 print('candidate',name,'bbox overlaps',[(x[0],x[1]) for x in potential],flush=True)
 if side not in stocks:stocks[side]=shape(R/'seam-proof'/f'{side}-stock.step')
 inside=overlap(stocks[side],req);ctr=[overlap(req,t) for t in center_tools]
 row=dict(name=name,edge=edge,side=side,translation_mm=loc,required_z0_23_volume_mm3=req.Volume(),material_inside_native_stock_mm3=inside,required_outside_stock_mm3=req.Volume()-inside,key_bbox_overlaps=[(x[0],x[1]) for x in potential],center_hardware_overlaps_mm3=ctr)
 print(row,flush=True);rows.append(row);Path('usb-mount-fast-audit.json').write_text(json.dumps(dict(status='native stock and center exact BRep common; key conservative bbox only; no electrical or physical fit certification',rows=rows),indent=2))
