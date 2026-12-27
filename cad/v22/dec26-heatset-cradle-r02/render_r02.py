"""Native R02 geometry diagram using exact delivered STL, no photo or mesh edits."""
from pathlib import Path
import sys,tempfile,subprocess
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parent
def main(cad,out):
 cpp=(cad/'native-proof-ci/raster.cpp').resolve()
 with tempfile.TemporaryDirectory(dir=R) as d:
  q=Path(d);s=q/'draw.cpp';e=q/'draw'
  s.write_text(f'''#define main upstream_main
#include "{cpp}"
#undef main
int main(int n,char**argv){{
auto f=read(argv[1],{{102,179,211}});auto p=read(argv[2],{{240,191,92}});
render(f,{{.5,-.9,.65}},{{0,0,1}},"empty.ppm",1150,800);
auto a=f;a.insert(a.end(),p.begin(),p.end());
render(a,{{.5,-.9,.65}},{{0,0,1}},"seated.ppm",1150,800);
render(a,{{0,-1,0}},{{0,0,1}},"front.ppm",1150,800);
return 0;}}''')
  subprocess.run(['g++','-O2','-std=c++17',str(s),'-o',str(e)],check=True)
  subprocess.run([str(e),str(out/'TMK-J01-R02-partial-keyed-cradle.stl'),str(out/'R04-intended-pose-render-only.stl')],cwd=q,check=True)
  im=Image.new('RGB',(1536,1540),'#14222f');d=ImageDraw.Draw(im)
  font=lambda n,b=False:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
  d.text((30,20),'TMK-J01 R02 · ORIENTATION AID',font=font(43,True),fill='#9de0d1')
  d.text((30,80),'Provisional engineering candidate · unchanged R04',font=font(28),fill='#e0edf2')
  for i,(name,title) in enumerate([('empty','A · TWO ASYMMETRIC FENCES'),('seated','B · CORRECT SEAT')]):
   x=15+i*768;d.text((x+12,140),title,font=font(25,True),fill='#e0edf2')
   a=Image.open(q/(name+'.ppm')).resize((748,520),Image.Resampling.LANCZOS);im.paste(a,(x,178))
  d.text((30,720),'C · EDGE-ON FRONT: BORED AXIS UP, NOT LEVEL WITH THE RAMP',font=font(27,True),fill='#e0edf2')
  # Front projection coords for reference from actual renderer bounds: x axis
  # positive screen X, up global Z; reference line explicitly diagram overlay.
  front=Image.open(q/'front.ppm').resize((1150,800));im.paste(front,(193,760))
  # front width 36 and z max31.557 → scale min(1080/36,750/31.557)=23.766.
  sc=min((1150-70)/36,(800-50)/31.5569948364);cx=193+575-3.2011477275*sc;cy=760+400-(26.5256210003-31.5569948364/2)*sc
  d.line((cx,cy-165,cx,cy),fill='#f59175',width=8);d.polygon([(cx,cy),(cx-12,cy-20),(cx+12,cy-20)],fill='#f59175')
  d.text((int(cx)+18,int(cy)-158),'BORE AXIS',font=font(22,True),fill='#f59175')
  d.rectangle((0,1440,1536,1540),fill='#14222f')
  d.text((30,1450),'22 of 23 registered wrong poses blocked in CAD. Remaining pose fails HOLE UP.',font=font(24,True),fill='#9de0d1')
  d.text((30,1490),'Cold alignment only. Do not use fence as a hot-tool guide. Physical fit still unverified.',font=font(21),fill='#c9d9e6')
  im.save(out/'TMK-J01-R02-orientation-aid.png',optimize=True)
if __name__=='__main__':main(Path(sys.argv[1]).resolve(),Path(sys.argv[2]).resolve())
