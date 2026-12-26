"""Compose actual native renderer outputs. No generated or fabricated geometry."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json
F='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
f=ImageFont.truetype(F,21);b=ImageFont.truetype(B,34);h=ImageFont.truetype(B,26);smallf=ImageFont.truetype(F,18)
for m,mt in [('macro15','Macro15'),('macro9-wireless','Compact Macro9')]:
 r=Path('angle-family/out');a=r/'15'/m/'preview';low=Path('out')/m/'refined/preview';raised=r/'30-raised'/m/'preview';steep=r/'45-raised'/m/'preview'
 if not all((p/'side.ppm').exists() and (p/'hero.ppm').exists() for p in [a,low,raised,steep]):continue
 im=Image.new('RGB',(2200,1120),(238,241,245));d=ImageDraw.Draw(im)
 d.text((45,25),mt+' | Interchangeable native base family',font=b,fill=(24,41,54))
 d.text((45,79),'True CAD review · same original body and M4 hardware · no protruding feet · actual physical cable and printing pending',font=f,fill=(58,74,88))
 tags=[(a,'15° · Everyday','4.5 mm front','Candidate'),(low,'30° · Low','4.5 mm front','Bluetooth / short cable'),(raised,'30° · Raised','10.5 mm front','Wired-envelope candidate'),(steep,'45° · Raised','15 mm front','Rejected stability')]
 for i,(p,title,front,lbl) in enumerate(tags):
  x=38+i*540;col=(147,49,49)if i==3 else(25,45,58)
  d.text((x,140),title,font=h,fill=col);d.text((x,181),front+' | '+lbl,font=smallf,fill=col)
  for j,n in enumerate(['hero','side']):
   q=Image.open(p/(n+'.ppm'));q.thumbnail((518,345));im.paste(q,(x+(518-q.width)//2,220+j*365+(345-q.height)//2))
  # Read actual numeric values (low existing stability plus new desk supplement)
  st=json.loads((p/'final-refined-stability-pack-service.json').read_text());guardpath=(r/'30'/m/'preview'/'port-desk-clearance-supplement.json') if i==1 else p/'port-desk-clearance-supplement.json'
  guard=json.loads(guardpath.read_text());uv=next(v['minimum_desk_clearance_mm']for k,v in guard['guards'].items()if k.startswith('USB'))
  d.text((x,962),f"Modeled press hull: {st['minimum_scenario_hull_margin_mm']:+.2f} mm",font=smallf,fill=col)
  d.text((x,993),f"Nominal straight cable desk: {uv:+.2f} mm",font=smallf,fill=col)
 d.text((45,1065),'Positive margins are digital design checks only. 45° is not released; 15° and raised 30° are physical-review candidates.',font=f,fill=(64,78,89))
 im.save(Path('angle-family')/(m+'-native-base-angle-family.png'))
