"""Native parametric socket-head fastener geometry envelopes for assembly visualization.
M4x8, head Ø7×4 as agreed. Hex socket visual nominal AF3, recess2.4. No threads,
knurl, purchased model or independent fit claim. Direct station source Joint and exact seam point used.
"""
import math,sys,json
from pathlib import Path
from dataclasses import asdict
import cadquery as cq
V=cq.Vector
root=Path(__file__).resolve().parents[2]
joint=root/'joint-m4/direct-seam-study'
sys.path.insert(0,str(joint))
from direct_scarf import Joint
from screen_direct import seam_point,trans
def valid(s):
 assert s.isValid() and len(s.Solids())==1
 return s
def screw(p=Joint()):
 a=p.head_face;n=p.n;u=p.up;v=V(0,1,0)
 h=cq.Solid.makeCylinder(p.head_r,p.head_h,a,n)
 sh=cq.Solid.makeCylinder(p.shank_r,p.screw_length,p.seat,n)
 # regular hex true prismatic socket. Actual thread not reconstructed.
 R=3/math.sqrt(3);points=[a-n*.05+u*(R*math.cos(j*math.pi/3))+v*(R*math.sin(j*math.pi/3)) for j in range(6)]
 w=cq.Wire.makePolygon(points,close=True)
 recess=cq.Solid.extrudeLinear(w,[],n*2.45)
 return valid(h.fuse(sh).clean().cut(recess).clean())
def insert(p=Joint()):
 a=p.insert_face;n=p.n
 a1=cq.Solid.makeCylinder(p.insert_od/2,p.insert_len,a,n)
 b=cq.Solid.makeCylinder(2,p.insert_len+.2,a-n*.1,n)
 return valid(a1.cut(b).clean())
def save(out,name,s):
 cq.exporters.export(s,str(out/(name+'.step')))
 cq.exporters.export(s,str(out/(name+'.stl')),tolerance=.02,angularTolerance=.12)
def main():
 out=Path('hardware');out.mkdir(exist_ok=True)
 ss=[]
 for name,y,p in [('front',-42.5,Joint(z_cross=12.5,body_z=23,shaft_r=2.5,access_r=4.1,peak_x_shift=3.2)),('rear',72.5,Joint(slope=math.tan(math.radians(25)),z_cross=16,body_z=23,shaft_r=2.5,access_r=4.05,pilot_length=5.7))]:
  x,y,yaw=seam_point(y)
  if name=='rear':yaw=0
  for hand,sign in [('right',1),('left',-1)]:
   tr=lambda s:trans(s,x,y,yaw) if sign==1 else trans(s,x,y,yaw).mirror('YZ')
   for kind,q in [('m4x8-socket-head',screw(p)),('insert-envelope',insert(p))]:
    save(out,hand+'-'+name+'-'+kind,tr(q))
   ss.append(dict(station=name,hand=hand,cross_x=sign*x,cross_y=y,cross_z=p.z_cross,yaw=sign*yaw,axis_about_horizontal_deg=math.degrees(p.th),params=asdict(p),fit_scope='exact local source pose; full integration only when joint agent passes'))
 (out/'hardware-manifest.json').write_text(json.dumps(ss,indent=2))
 print(json.dumps(ss,indent=2))
if __name__=='__main__':main()
