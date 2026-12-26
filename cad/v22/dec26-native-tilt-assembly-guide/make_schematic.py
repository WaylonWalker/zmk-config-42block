"""Source-only SVG schematic, exact validated nominal dimensions, not a CAD mesh."""
import json,math,html
from pathlib import Path
q=json.loads(Path('exact-data.json').read_text());W,H=1440,980;s=[]
def add(x):s.append(x)
def txt(x,y,t,size=23,fill='#203349',weight='normal',anchor='start'):
 add(f'<text x="{x}" y="{y}" font-family="Inter,Arial,sans-serif" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}">{html.escape(t)}</text>')
def rect(x,y,w,h,fill,stroke='none',rx=0):add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}"/>')
def path(p,fill,stroke='none',sw=1):add(f'<path d="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>')
def line(x1,y1,x2,y2,stroke='#536678',sw=2,dash=''):add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}" {"stroke-dasharray="+chr(34)+dash+chr(34) if dash else ""}/>')
def circle(x,y,r,fill,stroke='none'):add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
rect(0,0,W,H,'#f6f8fa');txt(45,54,'Interchangeable macropad bases',38,'#173045','bold');txt(45,89,'Exact nominal source dimensions · schematic side profiles and tool paths, not a CAD render',21,'#506375')
txt(45,139,'Side profile · front at left, rear at right',25,'#173045','bold')
cols=[('flat','Flat panel',0),('15','15° everyday',15),('30-low','30° low wireless',30),('30-raised','30° raised wired',30)]
for i,model in enumerate(['macro15','macro9']):
 r=q[model];name='Macro15' if i==0 else 'Compact Macro9';base=340+i*230;d=r['body_depth_mm'];txt(45,base-113,name,28,'#173045','bold');txt(45,base-81,f'{r["body_width_mm"]} × {d} mm body',19,'#506375')
 for j,(key,label,a)in enumerate(cols):
  cx=280+j*288;beg=cx;scale=1.12;proj=d*math.cos(math.radians(a))*scale
  v=r['variants'][key];f=v.get('front_mm',2)*scale;rear=v.get('rear_mm',2)*scale
  rect(cx-17,base-153,265,194,'#ffffff','#dce4ea',12)
  txt(cx,base-122,label,20,'#203349','bold')
  line(cx-4,base,cx+238,base,'#b0bdc9',2)
  path(f'M {beg} {base} L {beg+proj} {base} L {beg+proj} {base-rear} L {beg} {base-f} Z','#57707b','#344b57',1)
  # The gray band denotes unchanged body; schematic, not exact CAD profile.
  th=7;path(f'M {beg} {base-f} L {beg+proj} {base-rear} L {beg+proj-3} {base-rear-th} L {beg-3} {base-f-th} Z','#a7c3c5')
  if j==0:txt(cx,base+28,'2 mm panel',18,'#506375')
  else:txt(cx,base+25,f'{v["front_mm"]:.1f} / {v["rear_mm"]:.1f} mm rise',17,'#506375')
txt(45,678,'Broad cover screws · viewed from underside',27,'#173045','bold')
for i,model in enumerate(['macro15','macro9']):
 r=q[model];name='Macro15' if i==0 else 'Compact Macro9';px=55+i*685;py=708;sc=1.35;ww=r['body_width_mm']*sc;hh=r['body_depth_mm']*sc;xx=px+16;yy=py;front,rear=r['source_plate_y_extent_mm']
 rect(px,py-12,650,244,'#ffffff','#dce4ea',12)
 rect(xx,yy,ww,hh,'#e2eced','#7c9297',9)
 def mapxy(x,y):return xx+(x+r['body_width_mm']/2)*sc,yy+(rear-y)*sc
 for x,y in r['broad_cover_screws_xy_mm']:
  X,Y=mapxy(x,y);rearport=model=='macro15'and y>0;circle(X,Y,7,'#d28a3c'if rearport else '#24877f','#ffffff')
 txt(xx+ww+35,yy+25,name,23,'#173045','bold')
 if i==0:
  circle(xx+ww+43,yy+55,6,'#24877f');txt(xx+ww+60,yy+62,'2 front: underside tool paths',18,'#506375')
  circle(xx+ww+43,yy+89,6,'#d28a3c');txt(xx+ww+60,yy+96,'2 rear: recessed rear tool ports',18,'#506375')
  txt(xx+ww+35,yy+133,'Flat: all four underneath',18,'#506375')
  txt(xx+ww+35,yy+163,'Battery door accessible via base',18,'#203349','bold')
 else:
  circle(xx+ww+43,yy+55,6,'#24877f');txt(xx+ww+60,yy+62,'All 3: underside tool paths',18,'#506375')
  txt(xx+ww+35,yy+102,'Flat: separate door directly',18,'#506375')
  txt(xx+ww+35,yy+133,'Tilt: remove broad base first',18,'#203349','bold')
 txt(xx+ww/2,yy+hh+21,'FRONT',15,'#536678','bold','middle')
txt(45,967,'Same M4×8 SHCS and original seating geometry · 45° rejected by modeled tipping checks · physical print and actual plug fit pending',18,'#506375')
add('</svg>');Path('accessory-schematic.svg').write_text('\n'.join(s))
