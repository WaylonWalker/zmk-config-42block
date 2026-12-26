"""Clearance-derived native positive Durock-compatible socket.
Not an inverted negative. Editable independent molded body, post bores and native curved sheet terminals.
Source original contact datums; physical OEM dimensions not measured. Retained core is unresolved.
"""
from dataclasses import dataclass,asdict
from pathlib import Path
import sys,math,json,collections
import cadquery as cq
V=cq.Vector
def rr(w,h,d,r,at):return cq.Workplane('XY').box(w,h,d).edges('|Z').fillet(r).val().translate(at)
def rounded(w,h,z0,z1,r):
 # exact stadium possible with slot2D
 if abs(r-h/2)<1e-7 and w>h:return cq.Workplane('XY',origin=(0,0,z0)).slot2D(w,h).extrude(z1-z0).val()
 return rr(w,h,z1-z0,r,(0,0,(z0+z1)/2))
def boxs(w,h,z0,z1,x=0,y=0):return cq.Workplane('XY').box(w,h,z1-z0).val().translate((x,y,(z0+z1)/2))
@dataclass(frozen=True)
class PositiveSocket:
 body_left:float=-6.08
 body_right:float=4.82
 cavity_front_left:float=.79
 cavity_front_right:float=2.58
 body_back:float=6.43
 diagonal_start_x:float=-1.83
 diagonal_end_x:float=.52
 thickness:float=1.8
 post_radius:float=1.4
 post_height:float=1.25
 # Actual modeled native relief pin axes from Pins and original source.
 contact_a:tuple=(-3.81,2.54)
 contact_b:tuple=(2.54,5.08)
 # Candidate shown at legacy source SOCKET_Z; not physical verified.
 installed_z:float=1.8
 side_clearance:float=.17
 @property
 def body_front_left(self):return self.cavity_front_left+self.side_clearance
 @property
 def body_front_right(self):return self.cavity_front_right+self.side_clearance
def build(p=PositiveSocket()):
 A=p.contact_a;B=p.contact_b;x0=p.body_left;x1=p.body_right;y0=p.body_front_left;y1=p.body_back
 pts=[(x0,y0),(p.diagonal_start_x,y0),(p.diagonal_end_x,p.body_front_right),(x1,p.body_front_right),(x1,y1),(x0,y1)]
 face=cq.Sketch().polygon(pts)._faces.Faces()[0]
 # Real independent molded profile with source-envelope-derived forward relief and R fillets.
 for i,r in [(0,.75),(1,.45),(2,.45),(3,.30),(4,1.0),(5,.45)]:
  v=min(face.Vertices(),key=lambda a:(a.Center()-V(*pts[i],0)).Length)
  assert (v.Center()-V(*pts[i],0)).Length<1e-6
  face=face.fillet2D(r,[v]);assert face.isValid()
 outline=cq.Solid.extrudeLinear(face.outerWire().translate((0,0,-p.thickness)),[],V(0,0,p.thickness));assert outline.isValid()
 # correct orientation: this outline should be mirrored in y about 3.81? Body lower on left, upper on right. keep pin centers inside body.
 for x,y in [A,B]:
  post=cq.Workplane('XY',origin=(x,y,-.02)).circle(p.post_radius).extrude(p.post_height+.02).val()
  try: post=post.fillet(.22,[e for e in post.Edges() if e.geomType()=='CIRCLE' and abs(e.Center().z-p.post_height)<1e-5])
  except Exception: pass
  outline=outline.fuse(post).cut(boxs(1.35,.82,-2,1.4,x,y),rounded(2.5,2.1,-1.81,-.60,.12).translate((x,y,0))).clean()
 # Real solder tabs project from both ends, with a bent U metal terminal and a gold spring contact in the window.
 # Dimensions controlled by Kailh compatibility drawing; internal stamp shape is a photo-derived candidate.
 # Thin slit and deep folded contact cup, NOT verified DUROCK die dimensions.
 TERMINAL = dict(slot_width_mm=.16, slot_length_mm=1.55, sheet_mm=.18, cup_depth_mm=.95, terminal_width_mm=1.8, extension_mm=1.8, contact_window_depth_mm=1.55)
 term=[];leaf=[]
 for (x,y),sign in [(A,-1),(B,1)]:
  end=x0 if sign<0 else x1; outer=end+sign*TERMINAL['extension_mm'];inner=x+sign*.25
  length=abs(outer-inner);xc=(outer+inner)/2; w=TERMINAL['terminal_width_mm'];t=TERMINAL['sheet_mm']; depth=TERMINAL['cup_depth_mm']; ext=TERMINAL['extension_mm']
  # Actual constant-thickness curved U section, formed by concentric quarter arcs.
  # This is a photo-derived stamp profile, not an exact DUROCK die specification.
  ro=.36;ri=ro-t;h=w/2;c=h-ro;z0=-1.78;zb=z0+ro;zt=z0+depth
  xstart=min(end-sign*.07,outer);xstop=max(end-sign*.07,outer)
  sq=math.sqrt(.5)
  channel=(cq.Workplane('YZ',origin=(xstart,y,0)).moveTo(-h,zt).lineTo(-h,zb)
           .threePointArc((-c-ro*sq,zb-ro*sq),(-c,z0)).lineTo(c,z0)
           .threePointArc((c+ro*sq,zb-ro*sq),(h,zb)).lineTo(h,zt)
           .lineTo(h-t,zt).lineTo(h-t,zb)
           .threePointArc((c+ri*sq,zb-ri*sq),(c,z0+t)).lineTo(-c,z0+t)
           .threePointArc((-c-ri*sq,zb-ri*sq),(-h+t,zb)).close().extrude(xstop-xstart).val())
  # Keep the connecting strap out of the trough; a short bridge joins it to the floor.
  bridge_end=end+sign*.14;sl=abs(bridge_end-inner)
  p=boxs(sl,2*c-.04,z0,z0+t,(bridge_end+inner)/2,y).fuse(channel).clean()
  p=p.cut(boxs(TERMINAL['slot_length_mm'],TERMINAL['slot_width_mm'],-1.90,-.65,outer-sign*.65,y)).clean()
  # A deeper open contact window in the black molding, with metal leaves inside.
  outline=outline.cut(rounded(2.60,2.12,-1.81,-.25,.13).translate((x,y,0)),boxs(length+.06,1.62,-1.81,-1.56,xc,y),boxs(.14,w+.08,-1.81,-.78,end,y)).clean()
  term.append(p)
  leaf.extend([boxs(1.9,.18,-1.55,-.40,x,y-.47),boxs(1.9,.18,-1.55,-.40,x,y+.47)])
 result=[('molded-socket',outline,'socket')]+[(f'solder-tab-{i}',q,'metal') for i,q in enumerate(term)]+[(f'contact-leaf-{i}',q,'gold') for i,q in enumerate(leaf)]
 assert all(q.isValid() for _,q,_ in result)
 return result

def export(out=Path('out/socket-refined'),p=PositiveSocket()):
 out.mkdir(exist_ok=True,parents=True);parts=build(p);g=collections.defaultdict(list)
 color={'socket':[49,53,59],'metal':[194,199,205],'gold':[208,169,80]}
 for name,s,c in parts:
  g[c].extend(s.Solids());cq.exporters.export(s,str(out/(name+'.step')))
 assets=[]
 for c,ss in g.items():
  s=cq.Compound.makeCompound(ss);base='durock-refined-material-'+c
  cq.exporters.export(s,str(out/(base+'.step')));cq.exporters.export(s,str(out/(base+'.stl')),tolerance=.022,angularTolerance=.14)
  assets.append(dict(file=base+'.stl',material=c,rgb=color[c],solids=len(ss)))
 (out/'socket-refined-manifest.json').write_text(json.dumps(dict(params=asdict(p),assets=assets,scope='Native independent positive review model; source cutter relief dimensions used for clearance; retained support/knockout intent unresolved'),indent=2))
 return parts
if __name__=='__main__':export()
