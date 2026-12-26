"""Render untouched native STL triangles using repository depth-buffer rasterizer."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess,sys,tempfile,numpy as np
R=Path(__file__).resolve().parent; P=R/'out'
def read(f):
 return np.frombuffer(f.read_bytes(),dtype=[('normal','<f4',(3,)),('tri','<f4',(3,3)),('attr','<u2')],offset=84)['tri'].astype(float)
def main(cadroot):
 raster=(cadroot/'native-proof-ci/raster.cpp').resolve()
 with tempfile.TemporaryDirectory(dir=R) as td:
  w=Path(td); src=w/'draw.cpp'
  src.write_text(f'#define main upstream_main\n#include "{raster}"\n#undef main\nint main(int n,char**a){{auto t=read(a[1],{{239,206,111}});render(t,{{.20,.15,-1}},{{0,1,0}},a[2],1300,1200);return 0;}}')
  exe=w/'draw';subprocess.run(['g++','-O2','-std=c++17',str(src),'-o',str(exe)],check=True)
  sheet=Image.new('RGB',(1520,1300),'#13202c');d=ImageDraw.Draw(sheet)
  def font(n,b=False):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
  d.text((40,20),'AKKO CREAM V3 · NATIVE LOWER MOLDING',font=font(37,True),fill='#f4d77a')
  d.text((40,70),'Photo-informed terminal pocket detail · same operational negative',font=font(26),fill='#d8e3ec')
  for i,(name,title,detail) in enumerate([('old','V3 · BASELINE','Uniform pin opening'),('new','V4 · CANDIDATE','Shallow drafted entry and recessed shoulder')]):
   f=P/(name+'-lower.stl');o=w/(name+'.ppm');subprocess.run([str(exe),str(f),str(o)],check=True)
   im=Image.open(o).convert('RGB');x=20+i*760
   d.text((x+14,125),title,font=font(25,True),fill='#f5e6b7')
   sheet.paste(im.resize((720,665),Image.Resampling.LANCZOS),(x,160))
   # Project true contact center using exact renderer camera/scale, use display crop only.
   tri=read(f);v=np.array([.20,.15,-1]);v/=np.linalg.norm(v);u=np.cross([0,1,0],v);u/=np.linalg.norm(u);up=np.cross(v,u)
   uv=tri@np.stack([u,up],axis=1);lo=uv.min(axis=(0,1));hi=uv.max(axis=(0,1));sc=min((1300-70)/(hi[0]-lo[0]),(1200-50)/(hi[1]-lo[1]));p=np.array([-3.81,2.54,3.35])@np.stack([u,up],axis=1);k=(p-(lo+hi)/2)*sc;k=np.array([650+k[0],600-k[1]]);cx,cy=map(int,k)
   im=im.crop((cx-230,cy-120,cx+230,cy+120)).resize((720,376),Image.Resampling.LANCZOS);sheet.paste(im,(x,865))
   d.text((x+14,832),detail,font=font(23),fill='#d8e3ec')
  d.text((40,1260),'Native CAD visualization; pocket microdimensions inferred. Physical seating remains unverified.',font=font(22),fill='#a9b9c7')
  sheet.save(P/'native-before-after.png',optimize=True)
if __name__=='__main__':main(Path(sys.argv[1]).resolve())
