from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
font=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
def write(name,render,legend,scope,subtitle):
 img=Image.open(render);W=img.width+80
 H=img.height+142+((len(legend)+1)//2)*34+16+len(scope)*28+22
 canvas=Image.new('RGB',(W,H),'#13202c');canvas.paste(img,(40,126));d=ImageDraw.Draw(canvas)
 d.text((40,20),name,font=font(45),fill='#f3f6fb')
 d.text((44,86),subtitle,font=font(24),fill='#b0ccda')
 y=img.height+142
 for i,(label,c) in enumerate(legend):
  col=i%2;row=i//2;px=44+col*W//2;py=y+row*34
  d.rounded_rectangle((px,py+3,px+21,py+24),radius=4,fill=c)
  d.text((px+32,py),label,font=font(22),fill='#dbe5ef')
 y+=((len(legend)+1)//2)*34+16
 for i,l in enumerate(scope):d.text((44,y+i*28),l,font=font(20),fill='#e2c288')
 canvas.save(name.lower().replace(' ','-')+'.png')
write('EXPLODED DESIGN REVIEW','staged-full-open.ppm',[
 ('36 native standard caps + 6 native saddle caps','#dcccaa'),
 ('Native rounded, rim-chamfered side case pair','#579aa5'),
 ('Partial native center case','#5c6c79'),
 ('Native broad plates, original screw-boss benchmark','#768595'),
 ('Native reset, power and nRF holder candidates','#7ed4b4'),
 ('Proposed source-station M4 socket-head screws','#d3d9e1'),
 ('Proposed brass insert envelopes / tactile stems','#d5a75e'),
 ('Generic switch / PCB envelopes (not OEM models)','#bb8fe0')
 ],['Actual native CAD parts, exploded transforms only. No complete case/plate/M4 integration or fit certification.',
 'Plate clip pockets and M4 attachment redesign pending; cap seating Z provisional; nRF PCB is illustrative; MX switches not shown.'],
 'PORTA JOHN 42 • actual component geometry • design-stage exploded positions')
write('UNDERSIDE HARDWARE REVIEW','staged-hardware.ppm',[
 ('M4×8 socket-head candidate at direct seam stations','#d3d9e1'),
 ('Short insert envelopes Ø6.3 × 4','#e1a44a'),
 ('Native battery door local M4 proof','#79b9ac'),
 ('Native reset/power/nRF positive holder candidates','#7ed4b4'),
 ('Generic tactile/slide/PCB envelopes','#bb8fe0'),
 ('Actuator stems and native power grip','#d5a75e')
 ],['Local candidate positions and exploded offsets; none are represented as proven integrated installation.',
 'No measured purchased PCB/switch/insert models, no threads or strength/print-fit certification.'],
 'PORTA JOHN 42 • isolated from case for visibility • native solids and explicit envelopes')
