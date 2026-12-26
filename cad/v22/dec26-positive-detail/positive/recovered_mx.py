"""Recovered authored v17 MX and Durock-compatible socket source.
Feature construction unchanged; export native BRep directly, no old mesh-repair/render pipeline.
No original mesh/STEP imported by generator. Photo/dimensions derived review only.
"""
from pathlib import Path
import cadquery as cq,math,json,collections
V=cq.Vector
def rr(w,h,d,r,at):return cq.Workplane('XY').box(w,h,d).edges('|Z').fillet(r).val().translate(at)
def rounded(w,h,z0,z1,r):
 # exact stadium possible with slot2D
 if abs(r-h/2)<1e-7 and w>h:return cq.Workplane('XY',origin=(0,0,z0)).slot2D(w,h).extrude(z1-z0).val()
 return rr(w,h,z1-z0,r,(0,0,(z0+z1)/2))
def boxs(w,h,z0,z1,x=0,y=0):return cq.Workplane('XY').box(w,h,z1-z0).val().translate((x,y,(z0+z1)/2))
# MX socket: use dimensioned Kailh-compatible body outline, original pin axes; actual DUROCK molded silhouette via photos.
# Body width 10.9; two contact centers 6.35 apart, 2.54 stagger. Overall 14.5 incl. solder legs.
# underside-facing model; positive Z is switch-facing. body extends -1.8..0, posts reach +1.25.
A=(-3.81,2.54);B=(2.54,5.08);x0=-6.08;x1=4.82;y0=.54;y1=6.43
outline=cq.Workplane('XY').moveTo(x0,y0+1.35).threePointArc((x0+.4,y0+.35),(x0+1.35,y0)).lineTo(-2.25,y0).threePointArc((-1.55,y0+.2),(-1.15,y0+1.0)).threePointArc((-.55,2.23),(.25,2.54)).lineTo(x1-.35,2.54).threePointArc((x1-.10,2.64),(x1,2.89)).lineTo(x1,y1-1.30).threePointArc((x1-.38,y1-.38),(x1-1.30,y1)).lineTo(x0+.45,y1).threePointArc((x0+.13,y1-.13),(x0,y1-.45)).close().extrude(1.8).val().translate((0,0,-1.8))
# correct orientation: this outline should be mirrored in y about 3.81? Body lower on left, upper on right. keep pin centers inside body.
for x,y in [A,B]:
 post=cq.Workplane('XY',origin=(x,y,-.02)).circle(1.45).extrude(1.27).val()
 try: post=post.fillet(.22,[e for e in post.Edges() if e.geomType()=='CIRCLE' and abs(e.Center().z-1.25)<1e-5])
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
# Detailed switch photo-based proxy, standard MX mating datum base z3.35 (original cutter).
# Flange and separate tapered top/lower housing, latch cutouts, central recessed guide, north LED relief.
lower=rounded(13.8,13.8,3.35,8.35,.45)
for side_sign in [-1,1]:
 lower=lower.cut(boxs(1.3,3.6,5.2,8.36,side_sign*6.65,0))
# bottom molded detail, separate locating posts and contact pins
fl=rounded(15.6,15.6,8.35,9.35,.45)
profiles=[rounded(14.7,14.7,9.35,9.40,.65),rounded(11.6,11.6,13.7,13.75,1.05),rounded(10.9,10.9,14.5,14.55,1.25),rounded(10.1,10.1,14.95,15.0,1.4)]
w=[min(q.Faces(),key=lambda f:f.Center().z).outerWire() for q in profiles];roof=cq.Solid.makeLoft(w,ruled=True).cut(rounded(6.0,6.0,9.30,15.05,.4)).clean()
# upper shell should expose stem shoulder, LED opening on front, distinct corner clips
roof=roof.cut(boxs(4.6,2.9,9.45,11.65,0,-5.6)).clean()
for sx in [-1,1]:
 for yy in [-4.65,4.65]:roof=roof.cut(boxs(1.15,1.7,9.35,11.60,sx*6.5,yy))
fl=fl.cut(rounded(5.8,5.8,8.30,9.4,.35))
collar=rounded(7.3,7.3,14.65,14.95,.5).cut(rounded(5.6,5.6,14.55,15.05,.4))
# 4.0 x 1.10 mm mating cross candidate, rounded corners and entry chamfer.
cross=boxs(4.0,1.10,14.90,18.55).fuse(boxs(1.10,4.0,14.90,18.55)).clean()
cross=cross.fillet(.17,[e for e in cross.Edges() if e.BoundingBox().zlen>3.5])
cross=cross.chamfer(.12,None,[e for e in cross.Edges() if abs(e.Center().z-18.55)<1e-5])
stem=rounded(5.2,5.2,13.45,14.95,.25).fuse(cross).clean()
loc=[cq.Solid.makeCylinder(r,3.35-z-.5,cq.Vector(x,0,z+.5)).fuse(cq.Solid.makeCone(r*.72,r,.5,cq.Vector(x,0,z))).clean() for x,r,z in [(-5.08,.85,.45),(0,2,.05),(5.08,.85,.45)]]
pins=[]
for (x,y),pw,pt in [(A,1.05,.32),(B,.75,.38)]:
 tip=cq.Solid.makeLoft([min(rounded(a,b,z,z+.03,.04).Faces(),key=lambda f:f.Center().z).outerWire() for z,a,b in [(.05,.20,.14),(.50,pw,pt)]],ruled=True).translate((x,y,0))
 pins.append(boxs(pw,pt,.49,3.35,x,y).fuse(tip).clean())
clips=[boxs(.85,2.8,5.35,9.6,sx*6.95,0) for sx in [-1,1]]
models={'durock-socket':[('molded-socket',outline,'socket')]+[(f'solder-tab-{i}',p,'metal') for i,p in enumerate(term)]+[(f'contact-leaf-{i}',p,'gold') for i,p in enumerate(leaf)], 'mx-switch':[('lower-housing',lower,'socket'),('flange',fl,'clear'),('upper-shell',roof,'clear'),('stem-guide',collar,'clear'),('stem',stem,'stem')]+[(f'clip-{i}',p,'clear') for i,p in enumerate(clips)]+[(f'locator-{i}',p,'socket') for i,p in enumerate(loc)]+[(f'pin-{i}',p,'gold') for i,p in enumerate(pins)]}

def export(out=Path('out')):
 out.mkdir(exist_ok=True,parents=True)
 manifest={}
 colors={'socket':[49,53,59],'clear':[150,165,180],'stem':[62,153,154],'metal':[194,199,205],'gold':[208,169,80]}
 for name,parts in models.items():
  rows=[];groups=collections.defaultdict(list)
  for label,s,c in parts:
   assert s.isValid() and len(s.Solids())>=1,(name,label)
   groups[c].extend(s.Solids());b=s.BoundingBox()
   rows.append(dict(label=label,material=c,valid=s.isValid(),solids=len(s.Solids()),volume_mm3=s.Volume(),bbox=[b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]))
   cq.exporters.export(s,str(out/(name+'-'+label+'.step')))
  allsolids=[q for v in groups.values() for q in v]
  assembly=cq.Compound.makeCompound(allsolids);assert assembly.isValid();cq.exporters.export(assembly,str(out/(name+'.step')))
  assets=[]
  for c,sh in groups.items():
   q=cq.Compound.makeCompound(sh);assert q.isValid()
   stem=name+'-material-'+c
   cq.exporters.export(q,str(out/(stem+'.step')))
   cq.exporters.export(q,str(out/(stem+'.stl')),tolerance=.022,angularTolerance=.14)
   assets.append(dict(file=stem+'.stl',material=c,rgb=colors[c],solids=len(sh)))
  manifest[name]=dict(components=rows,assets=assets,solids=len(allsolids),valid=True)
 (out/'mx-native-manifest.json').write_text(json.dumps(manifest,indent=2));print(json.dumps({k:(v['solids'],len(v['assets'])) for k,v in manifest.items()}),flush=True)
if __name__=='__main__':export()
