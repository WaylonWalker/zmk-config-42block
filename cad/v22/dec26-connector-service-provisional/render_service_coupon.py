"""Actual native raw diagnostic views (no mesh alteration except exploded-view presentation translation)."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess,tempfile,sys
R=Path(__file__).resolve().parent;P=R/'out'
def main(cad):
 cpp=(cad/'native-proof-ci/raster.cpp').resolve()
 with tempfile.TemporaryDirectory(dir=R) as t:
  T=Path(t);C=T/'view.cpp';E=T/'view'
  C.write_text(f'''#define main upstream_main
#include "{cpp}"
#undef main
int main(int argc,char**argv){{
auto c=read(argv[1],{{125,182,205}}),s=read(argv[2],{{123,200,155}}),e=read(argv[3],{{237,177,70}}),b=read(argv[4],{{86,120,90}});
c.insert(c.end(),e.begin(),e.end());c.insert(c.end(),b.begin(),b.end());
for(int i=5;i<8;i++){{auto w=read(argv[i],i==5?V{{220,84,88}}:i==6?V{{227,164,100}}:V{{156,137,233}});c.insert(c.end(),w.begin(),w.end());}}
auto both=c;both.insert(both.end(),s.begin(),s.end());
render(both,{{0,0,-1}},{{0,1,0}},"bottom.ppm",1500,1000);
render(both,{{.3,-.55,-1}},{{0,1,0}},"iso.ppm",1500,1000);
auto sc=read(argv[2],{{123,200,155}});for(auto &q:sc)for(auto &p:q.p)p.x+=12;
c.insert(c.end(),sc.begin(),sc.end());render(c,{{.3,-.55,-1}},{{0,1,0}},"exploded.ppm",1500,1000);
return 0;}}''')
  subprocess.run(['g++','-O2','-std=c++17',str(C),'-o',str(E)],check=True)
  subprocess.run([str(E),*map(str,[P/'center.stl',P/'side.stl',P/'gh-mated-envelope.stl',P/'board-envelope.stl',*[P/f'pigtail-{i}-guard.stl' for i in [1,2,3]]])],cwd=T,check=True)
  out=Image.new('RGB',(1536,1880),'#13202c');d=ImageDraw.Draw(out)
  font=lambda n,b=False:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
  d.text((26,16),'TMK-9061 / 9062 R01 · SERVICE COUPON',font=font(37,True),fill='#9adfc7')
  d.text((26,66),'Genuine two-key V9a / M4 source lap · manufacturer-envelope study only',font=font(25),fill='#cddce8')
  d.text((26,105),'Blue: center · Green: key side · Gold: GH body envelope · Colored wires: clearance guards',font=font(22),fill='#cddce8')
  for name,y,title in [('bottom',145,'UNDERSIDE ASSEMBLED · access and wire guards'),('iso',715,'ASSEMBLED ISOMETRIC · envelope, not OEM connector model'),('exploded',1285,'PRESENTATION SEPARATION · wires shown at assembled reference, not withdrawal proof')]:
   d.text((26,y),title,font=font(23,True),fill='#e5f3f5');im=Image.open(T/(name+'.ppm')).resize((810,540),Image.Resampling.LANCZOS);out.paste(im,((1536-810)//2,y+33))
  d.text((26,1850),'Engineering coupon · real connector, board keeper, pigtail flex and physical solder still unverified.',font=font(20),fill='#d1dce3')
  out.save(P/'native-service-coupon.png',optimize=True)
if __name__=='__main__': main(Path(sys.argv[1]).resolve())
