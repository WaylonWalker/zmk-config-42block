"""Actual native cap mesh top views with procedural projected legend annotation.
No claim that labels in this display sheet are native CAD inlay until separately generated.
"""
from pathlib import Path
import json,math,xml.sax.saxutils as esc
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.spatial import ConvexHull
R=Path(__file__).resolve().parent
M=json.loads((R/'legends-map.json').read_text());keys=M['entries']
C=['#f4efe2','#5ae5d6','#ffbf64'];BG='#111d29'
FONT='/usr/share/fonts/truetype/artifacts/jost/Jost_700Bold.ttf'
mesh={'standard':R/'../standard-cap-poles/standard-v22-transverse-direct.stl','saddle':R/'../saddle-cap/transverse-sphere/native-saddle-transverse.stl'}
def read_mesh(p):return np.fromfile(p,dtype=np.dtype([('n','<f4',(3,)),('p','<f4',(3,3)),('attr','<u2')]),offset=84)['p'].reshape(-1,3)
def color(c):
 return tuple(bytes.fromhex(c.lstrip('#')))
def pixels(im,col):
 raw=np.asarray(im.convert('RGB')).copy();H,W=raw.shape[:2];y=np.arange(H)[:,None];g=1-y/H
 # C++ raster background exact RGB gradient: 19+7g,32+8g,44+9g.
 b=np.floor(np.concatenate([19+7*g,32+8*g,44+9*g],axis=1)).astype(np.uint8)
 mask=(np.abs(raw.astype(int)-b[:,None,:].astype(int)).sum(2)>0).astype('uint8')*255
 return Image.fromarray(np.dstack([raw,mask]),'RGBA')
# Rendered at W/H500; exact same scale equation as native rasterizer.
assets={}
for name,p in mesh.items():
 pt=read_mesh(p);lo=pt.min(0);hi=pt.max(0);s=min(430/(hi[0]-lo[0]),450/(hi[1]-lo[1]));origin=np.array([250-(lo[0]+hi[0])/2*s,250+(lo[1]+hi[1])/2*s])
 img=pixels(Image.open(R/(name+'-top.ppm')),None)
 assets[name]={'im':img,'scale':s,'origin':origin,'hull':pt[ConvexHull(pt[:,:2]).vertices,:2]}
def short(s):
 return {'L Shift':'LShft','R Shift':'RShft','L Ctrl':'LCtrl','R Ctrl':'RCtrl','L Alt':'LAlt','R Alt':'RAlt','Space':'Space','Enter':'Enter','Hyper':'Hyper'}.get(s,s)
def hold(s):return s.replace('Layer ','L') if s and s.startswith('Layer ') else short(s) if s else ''
def draw_fit(d,x,y,text,fill,s,maxmm,fontsize):
 if not text:return
 size=int(s*fontsize)
 while size>=int(s*1.6):
  f=ImageFont.truetype(FONT,size)
  box=d.textbbox((0,0),text,font=f)
  if box[2]-box[0]<=maxmm*s:break
  size-=1
 box=d.textbbox((0,0),text,font=f);d.text((x-(box[2]-box[0])/2-box[0],y-(box[3]-box[1])/2-box[1]),text,font=f,fill=fill)
def cap(key,mode,pxmm):
 a=assets[key['profile']];img=a['im'].copy();s=a['scale'];ox,oy=a['origin'];d=ImageDraw.Draw(img)
 if mode=='composite':
  ls=key['layers'];base=ls[0];draw_fit(d,ox,oy-3.4*s,short(base['tap']),C[0],s,12.3,5.)
  note=hold(base['hold'])
  if base.get('tap_dance'):note='3×→L3'
  if note:draw_fit(d,ox,oy-.30*s,note,'#bdc7c9',s,11.8,2.55)
  for i,x0 in [(1,-3.1),(2,3.1)]:
   if ls[i]['printed'] is not None:draw_fit(d,ox+x0*s,oy+4.2*s,short(ls[i]['printed']),C[i],s,5.9,3.7)
 else:
  i=int(mode);l=key['layers'][i];text=short(l['resolved_when_only_this_layer_active']);draw_fit(d,ox,oy-.6*s,text,'#89999e' if l['transparent'] else C[i],s,12.8,5.1)
  n=hold(l['hold'])
  if l.get('tap_dance'):n='3×→L3'
  if l['transparent']:n='↳ L0'
  if n:draw_fit(d,ox,oy+4.7*s,n,'#a9b9bb' if l['transparent'] else C[i],s,12.1,2.7)
 # Crop around exact local origin, preserve rotation pivot and scale across profiles.
 dim=int(round(26*s));left=int(round(ox-dim/2));top=int(round(oy-dim/2));im=img.crop((left,top,left+dim,top+dim))
 target=int(round(26*pxmm));im=im.resize((target,target),Image.Resampling.LANCZOS)
 return im.rotate(key['yaw'],resample=Image.Resampling.BICUBIC,expand=True)
def panel(mode,p=9):
 X0=min(k['x'] for k in keys)-13;X1=max(k['x'] for k in keys)+13;Y0=min(k['y'] for k in keys)-13;Y1=max(k['y'] for k in keys)+13
 out=Image.new('RGBA',(int(round((X1-X0)*p)),int(round((Y1-Y0)*p))),BG)
 for k in keys:
  im=cap(k,mode,p);x=(k['x']-X0)*p;y=(Y1-k['y'])*p;out.alpha_composite(im,(int(round(x-im.width/2)),int(round(y-im.height/2))))
 return out.convert('RGB')
def heading(d,title,subtitle,x=40,y=15):
 d.text((x,y),title,font=ImageFont.truetype(FONT,44),fill='#f3f6fa');d.text((x,y+65),subtitle,font=ImageFont.truetype(FONT,25),fill='#9dbfce')
im=panel('composite',10);W=im.width+70;H=im.height+240
cv=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(cv);heading(d,'PORTA JOHN · JOST BOLD · 42 LEGENDS','Actual native cap geometry and physical positions · Jost projected preview, inlay CAD under validation')
cv.paste(im,(35,137))
y=im.height+150
for i,label in enumerate(['L0 DEFAULT / TAP','L1 SYMBOLS','L2 NUMPAD']):
 x=40+int(i*W/3);d.rounded_rectangle((x,y+3,x+30,y+33),radius=5,fill=C[i]);d.text((x+43,y+1),label,font=ImageFont.truetype(FONT,28),fill='#d8e4ee')
d.text((42,y+53),'Muted small hold notes on L0. Transparent L1/L2 keys have no duplicate printed legend. Exact firmware mapping included.',font=ImageFont.truetype(FONT,23),fill='#b1c6d2')
cv.save(R/'portajohn-jost-composite-preview.png')
panels=[panel(str(i),7.1) for i in range(3)];W=panels[0].width+60;H=sum(im.height+80 for im in panels)+125
cv=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(cv);heading(d,'PORTA JOHN · ACTUAL ZMK LAYERS 0 · 1 · 2','42 positions from source matrix; transparent binding shown as dim inherited L0, assuming no other lower layer active.')
y=115
for i,p in enumerate(panels):
 d.text((34,y+10),f'L{i}: {M["layer_names"][i].upper()}',font=ImageFont.truetype(FONT,35),fill=C[i]);cv.paste(p,(30,y+53));y+=p.height+80
cv.save(R/'portajohn-jost-three-layer-preview.png')
# Native projected outline SVG, exact mm placement and yaw, with vector legends.
minx=min(k['x'] for k in keys)-15;maxx=max(k['x'] for k in keys)+15;miny=min(k['y'] for k in keys)-15;maxy=max(k['y'] for k in keys)+15
def txt(s,yp,size,fill,x=0,maxw=12.2):
 s=short(s)
 if not s:return ''
 size=min(size,maxw/(max(1,len(s))*.6))
 return f'<text x="{x}" y="{yp}" fill="{fill}" font-size="{size:.3f}" font-weight="bold" font-family="Jost" text-anchor="middle" dominant-baseline="middle">{esc.escape(s)}</text>'
groups=[]
for k in keys:
 a=assets[k['profile']];pts=' '.join(f'{x:.4f},{-y:.4f}' for x,y in a['hull'])
 ls=k['layers'];base=ls[0];parts=[f'<polygon points="{pts}" fill="#41535e" stroke="#798e98" stroke-width=".15"/>',txt(base['tap'],-3.4,5,C[0]),txt(hold(base['hold']) or ('3×→L3' if base.get('tap_dance') else ''),-.3,2.55,'#bdc7c9'),txt(ls[1]['printed'],4.2,3.7,C[1],-3.1,5.9),txt(ls[2]['printed'],4.2,3.7,C[2],3.1,5.9)]
 groups.append(f'<g id="pos-{k["position"]}" transform="translate({k["x"]:.6f},{-k["y"]:.6f}) rotate({-k["yaw"]:.6f})">'+''.join(parts)+'</g>')
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{maxx-minx:.6f}mm" height="{maxy-miny:.6f}mm" viewBox="{minx:.6f} {-maxy:.6f} {maxx-minx:.6f} {maxy-miny:.6f}"><title>Porta John exact native cap projection and 3-layer legend layout concept</title><rect x="{minx:.6f}" y="{-maxy:.6f}" width="{maxx-minx:.6f}" height="{maxy-miny:.6f}" fill="{BG}"/>'+''.join(groups)+'</svg>'
(R/'portajohn-jost-composite-preview.svg').write_text(svg)
