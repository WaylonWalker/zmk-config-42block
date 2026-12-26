"""Actual final compact integrated source mesh, CPU depth raster illustration. Display-only translation."""
from pathlib import Path
import cadquery as cq,subprocess,tempfile
from PIL import Image,ImageDraw,ImageFont
R=Path.cwd();F=R/'full-fit';D=R.parent/'center-door-standard-recess/out';from broad_m4 import Plate,M4,centers,load
from service_aperture import Service
from dataclasses import replace
from m4_shcs import positive
with tempfile.TemporaryDirectory(prefix='compact-exploded-') as t:
 t=Path(t);args=[]
 def item(p,dz,col):args.append(str(p)+'|'+str(dz)+'|'+'|'.join(map(str,col)))
 for h in ['left','center','right']:
  p=F/'rim-equivalence/center-native-source-equivalent-RAW.stl' if h=='center' else F/f'{h}-native-M4-socket-RAW.stl';item(p,0,(196,153,97) if h=='center' else (102,162,176))
 for i in (0,1):item(R/f'out/plate-{i}-M4-service-upright.stl',-103,(129,141,160))
 def render_source(s,n,dz,col):
  p=t/(n+'.stl');s.exportStl(str(p),.05,.2,relative=False);item(p,dz,col)
 p=M4();q=replace(Plate(),split_x=Plate().split_x+Service().plate_split_shift_mm);sc=positive()
 for i,(x,y) in enumerate(centers(q)):render_source(sc.translate((x,y,p.screw_seat)),f'common-m4-{i}',-118,(211,215,218))
 render_source(load(str(D/'door-standard-world.step')),'door',-145,(226,170,70));render_source(load(str(D/'door-standard-seated-screw-world.step')),'door-screw',-160,(211,215,218))
 subprocess.run(['g++','-O3','-std=c++17',str(R/'raster_exploded.cpp'),'-o',str(t/'raster')],check=True);subprocess.run([str(t/'raster'),*args],cwd=t,check=True)
 im=Image.open(t/'exploded.ppm').convert('RGB');a=Image.new('RGB',(im.width,im.height+175),'#101b27');d=ImageDraw.Draw(a);font=lambda n,b=False:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',n);d.text((35,15),'PORTA JOHN / Compact 36 · native case and service plates',font=font(38,True),fill='#8de7d1');d.text((35,70),'Actual three native body parts, two standard M4 plates, flush 2mm battery door, common M4×8',font=font(27),fill='#edf6fa');d.text((35,112),'289mm · engineering candidate only · full rear seam, complete wire routes, controller and print pending',font=font(25),fill='#efc078');a.paste(im,(0,175));a.save(R/'porta-john-compact-standard-native-exploded-final.png',optimize=True)
