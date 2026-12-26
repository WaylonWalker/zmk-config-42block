"""Native photo-informed round/machined 2.54 pitch header representation.
All dimensions editable, inferred owner caliper +5 offset not verified.
Mechanical models only; no circuit/contact-force or OEM credential."""
from dataclasses import dataclass,asdict
import cadquery as cq,math
V=cq.Vector
@dataclass(frozen=True)
class Header:
 pitch:float=2.54
 positions:int=13
 row_spacing:float=15.24
 width:float=2.60
 male_height:float=2.50
 female_height:float=3.00
 male_pin_d:float=.56
 shoulder_d:float=1.40
 male_tail:float=2.80
 male_mating:float=2.70
 female_tail:float=2.80
 female_bore_d:float=.62
 shoulder_clearance:float=.03
 mating_face_gap:float=.05
 board_top:float=4.2
 board_pad_standoff:float=.08
 first_y:float=-87.14
 center_x:float=-36.
 @property
 def xs(self):return [self.center_x-self.row_spacing/2,self.center_x+self.row_spacing/2]
 @property
 def ys(self):return [self.first_y+i*self.pitch for i in range(self.positions)]
 @property
 def length(self):return self.positions*self.pitch
 @property
 def cy(self):return (self.ys[0]+self.ys[-1])/2
 @property
 def male_base(self):return self.board_top+self.board_pad_standoff
 @property
 def male_face(self):return self.male_base+self.male_height
 @property
 def female_base(self):return self.male_face+self.mating_face_gap
 @property
 def female_top(self):return self.female_base+self.female_height
 @property
 def tail_tip(self):return self.female_top+self.female_tail
def valid(s,n):
 assert s.isValid() and len(s.Solids())==1,n
 return s
def rev(points,x,y):
 return valid(cq.Workplane('XZ').polyline(points).close().revolve(360,(0,0),(0,1)).val().translate((x,y,0)),'native machined round metal')
def housing(p,x,z,h):
 w=p.width;L=p.length
 q=cq.Workplane('XY').box(w,L,h).edges('|Z').fillet(.10).val().translate((x,p.cy,z+h/2))
 # shallow native side grooves align the removable breakaway segments.
 ts=[]
 for y in [p.first_y+(i+.5)*p.pitch for i in range(p.positions-1)]:
  for sg in [-1,1]:
   edge=x+sg*w/2
   pts=[V(edge+sg*.05,y-.14,z-.02),V(edge-sg*.13,y,z-.02),V(edge+sg*.05,y+.14,z-.02)]
   ts.append(cq.Solid.extrudeLinear(cq.Wire.makePolygon(pts,close=True),[],V(0,0,h+.04)))
 holes=[cq.Solid.makeCylinder((p.shoulder_d+p.shoulder_clearance)/2,h+.2,V(x,y,z-.1))for y in p.ys]
 return valid(q.cut(*ts,*holes).clean(),'native continuous breakaway molded strip')
def male_pin(p,x,y):
 r=p.male_pin_d/2;s=p.shoulder_d/2;z=p.male_base;m=p.male_face;t=z-p.male_tail;end=m+p.male_mating
 return rev([(0,t),(r*.55,t),(r,t+.14),(r,z-.08),(s-.12,z),(s-.04,z+.16),(s-.04,m-.16),(s,m-.06),(s,m),(r,m+.05),(r,end-.18),(r*.55,end),(0,end)],x,y)
def female_pin(p,x,y):
 r=p.male_pin_d/2;s=p.shoulder_d/2;b=p.female_base;t=p.female_top;end=p.tail_tip;q=p.female_bore_d/2
 # Receptacle bore depth mechanically exceeds nominal inserted pin by .12.
 # Internal spring fingers unknown; only native machined radial envelope.
 bottom=b+p.male_mating+.08
 outer=rev([(0,b),(s,b),(s-.035,b+.14),(s-.035,t-.14),(s,t),(r+.10,t+.10),(r,t+.2),(r,end-.12),(r*.55,end),(0,end)],x,y)
 bore=rev([(0,b-.08),(q+.10,b-.08),(q+.10,b+.07),(q,b+.17),(q,bottom),(0,bottom)],x,y)
 return valid(outer.cut(bore).clean(),'native hollow receiving metal cylinder')
def build(p=Header()):
 male_h=[housing(p,x,p.male_base,p.male_height)for x in p.xs]
 female_h=[housing(p,x,p.female_base,p.female_height)for x in p.xs]
 male=[male_pin(p,x,y)for x in p.xs for y in p.ys]
 female=[female_pin(p,x,y)for x in p.xs for y in p.ys]
 return {'male-housing':male_h,'female-housing':female_h,'male-metal':male,'female-metal':female}
if __name__=='__main__':
 p=Header();a=build(p);print(asdict(p),{k:len(v)for k,v in a.items()},flush=True)

