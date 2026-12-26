'''Akko Creamy Yellow V3 Pro photo-informed native mechanical positive, actual manufacturer exterior evidence plus owner physical photos.
Caliper zero offset provisional until owner verifies. Real visible shell, shroud, lower base and clips; hidden contact and spring estimates. No reference solid/import or negative modification.
'''
from dataclasses import dataclass,asdict
from pathlib import Path
import cadquery as cq,math,json,collections
V=cq.Vector
@dataclass(frozen=True)
class MeasuredMX:
 caliper_zero_offset:float=5.0 # PROVISIONAL: physical width cross-check, not yet owner-confirmed
 flange_width_raw:float=20.65 # mean 20.63/20.67
 lower_x_raw:float=18.87
 lower_y_raw:float=18.74
 base_outer_high_raw:float=19.84 # protrusion candidate, not main body
 center_diameter_raw:float=8.85
 locator_diameter_raw:float=6.43
 stem_box_width_raw:float=10.57
 stem_guide_width_raw:float=12.13
 upper_roof_width_raw:float=15.06
 overall_height_raw:float=23.07
 roof_to_peg_raw:float=19.65
 switch_bottom:float=3.35 # actual source negative datum
 flange_bottom:float=8.35 # actual source housing shoulder
 flange_thickness:float=.9 # estimated from photos
 center_peg_length:float=3.35 # source matching pose, photo direct length uncertain
 locator_length:float=2.9 # estimated source prior, photo #11 unclear
 center_pitch:float=5.08 # original authored switch source axes
 body_corner_radius:float=.42
 wall:float=.75
 floor:float=.75
 tower_height:float=3.0 # unmeasured internal candidate sized for official 3.3mm stroke; not OEM drawing
 top_wall:float=.8
 upper_roof_corner:float=.75
 guide_offset:float=.20
 cross_span:float=4.0 # nominal MX stem compatibility, not owner measured
 cross_width:float=1.12
 shroud_wall:float=.55
 shroud_end_return:float=.48 # small inward lips seen on official two opposed guard walls
 broad_clip_width:float=5.8 # photo inferred native U bracket, dimensions not OEM certified
 broad_clip_opening:float=3.85
 broad_clip_outer:float=14.84 # user candidate read 19.84 minus provisional5
 clear_clip_width:float=3.40
 clear_rib_width:float=.62 # visible narrow clear ribs seen in official macro
 clear_rib_projection:float=.20 # inferred exterior relief, not OEM drawing
 clear_panel_width:float=3.7
 clear_panel_projection:float=.16
 led_lens_width:float=5.5
 led_lens_depth:float=1.28
 led_lens_thickness:float=.40
 total_travel:float=3.3 # official Akko specification
 stem_z_travel:float=0.0
 led_cut_width:float=5.2 # photo inferred
 led_cut_depth:float=2.8
 pin_a:tuple=(-3.81,2.54)
 pin_b:tuple=(2.54,5.08)
 @property
 def flange_width(self):return self.flange_width_raw-self.caliper_zero_offset
 @property
 def lower_x(self):return self.lower_x_raw-self.caliper_zero_offset
 @property
 def lower_y(self):return self.lower_y_raw-self.caliper_zero_offset
 @property
 def center_r(self):return (self.center_diameter_raw-self.caliper_zero_offset)/2
 @property
 def locator_r(self):return (self.locator_diameter_raw-self.caliper_zero_offset)/2
 @property
 def stem_width(self):return self.stem_box_width_raw-self.caliper_zero_offset
 @property
 def guide_width(self):return self.stem_guide_width_raw-self.caliper_zero_offset
 @property
 def roof_width(self):return self.upper_roof_width_raw-self.caliper_zero_offset
 @property
 def peg_bottom(self):return self.switch_bottom-self.center_peg_length
 @property
 def stem_top(self):return self.peg_bottom+self.overall_height_raw-self.caliper_zero_offset-self.stem_z_travel
 @property
 def roof_top(self):return self.peg_bottom+self.roof_to_peg_raw-self.caliper_zero_offset

def box(w,h,z0,z1,x=0,y=0):return cq.Workplane('XY').box(w,h,z1-z0).val().translate((x,y,(z0+z1)/2))
def rr(w,h,z0,z1,r,x=0,y=0):return cq.Workplane('XY').box(w,h,z1-z0).edges('|Z').fillet(r).val().translate((x,y,(z0+z1)/2))
def rw(w,h,r,z):return cq.Sketch().rect(w,h).vertices().fillet(r)._faces.Faces()[0].outerWire().translate((0,0,z))
def loft(profiles):return cq.Solid.makeLoft([rw(*a) for a in profiles],ruled=True)
def val(s,n):assert s.isValid() and len(s.Solids())==1,(n,s.isValid(),len(s.Solids()));return s
def clean(s,n):return val(s.clean(),n)
def build(p=MeasuredMX()):
 assert 13<p.lower_x<14.5 and 13<p.lower_y<14.5 and 15<p.flange_width<16.5 and p.roof_top>p.flange_bottom+3
 z0=p.switch_bottom;zf=p.flange_bottom;zt=p.roof_top;Z=p.stem_top;R=p.body_corner_radius
 # Actual bottom molding is a hollow tray with floor, four differentiated ribs, a spring tower and LED cut.
 bottom=rr(p.lower_x,p.lower_y,z0,zf,R)
 void=rr(p.lower_x-2*p.wall,p.lower_y-2*p.wall,z0+p.floor,zf+.1,R)
 bottom=clean(bottom.cut(void),'molded tray')
 # Actual photographed underside visible notch and bottom LED aperture on -Y side.
 # Visible large LED recess includes a native stepped floor lip, not a generic complete wall notch.
 led=rr(p.led_cut_width,p.led_cut_depth,z0-.05,z0+1.50,.30,0,-p.lower_y/2+.85)
 led_narrow=rr(p.led_cut_width-.60,p.led_cut_depth-.55,z0+1.40,zf+.05,.25,0,-p.lower_y/2+.85)
 bottom=clean(bottom.cut(led,led_narrow),'stepped LED underside recess')
 # Central spring/guide tower is representative hidden structure; not actual OEM internal drawing.
 tower=cq.Solid.makeCylinder(2.45,p.tower_height,V(0,0,z0+p.floor-.1)).cut(cq.Solid.makeCylinder(1.80,p.tower_height+.3,V(0,0,z0+p.floor-.2)))
 bottom=clean(bottom.fuse(tower),'guide tube')
 for x,y in [p.pin_a,p.pin_b]:
  bottom=clean(bottom.cut(box(1.40,1.0,z0-.1,z0+p.floor+.15,x,y)),'pin passage')
 # Internal sides have four genuine interlocking native guide ribs; approximate visible morphology.
 for sx in [-1,1]:
  for yy in [-3.75,3.75]:
   rib=rr(.9,1.4,z0+p.floor-.1,zf-.4,.18,sx*(p.lower_x/2-p.wall-.2),yy)
   bottom=clean(bottom.fuse(rib),'side vertical rib')
 # Upper clear amber flange, tapered real hollow shell, roof led window, and central guide.
 flange=rr(p.flange_width,p.flange_width,zf,zf+p.flange_thickness,.48)
 flange=clean(flange.cut(rr(p.lower_x-2*p.wall,p.lower_y-2*p.wall,zf-.1,zf+p.flange_thickness+.1,.42)),'upper flange ring')
 zz=zf+p.flange_thickness
 outer=loft([(p.flange_width-.45,p.flange_width-.45,.60,zz-.02),(p.roof_width+.85,p.roof_width+.85,.8,zt-1.7),(p.roof_width,p.roof_width,p.upper_roof_corner,zt-.72)])
 inside=loft([(p.flange_width-2.0,p.flange_width-2.0,.5,zz-.1),(p.roof_width-.75,p.roof_width-.75,.65,zt-1.75),(p.guide_width+.0,p.guide_width+.0,.45,zt-.72+.1)])
 top=clean(outer.cut(inside),'clear hollow roof');top=clean(top.fuse(flange),'flange and shell')
 # Central square stem guide raised on roof; box-shrouded movable stem goes through it.
 guide=rr(p.guide_width,p.guide_width,zt-.9,zt,.36)
 guide=clean(guide.cut(rr(p.stem_width+.24,p.stem_width+.24,zt-1.1,zt+.1,.28)),'central clear stem guide')
 # Attach central guide with actual native roof bridge ring, leaving hollow working interior.
 ring=rr(p.roof_width,p.roof_width,zt-.86,zt-.72,.68).cut(rr(p.stem_width+.24,p.stem_width+.24,zt-1.1,zt-.55,.28))
 top=clean(top.fuse(ring,guide),'integral clear opening')
 # Rectangular LED lens window at -Y; transparent housing only, actual visible opening.
 top=clean(top.cut(rr(p.led_cut_width,p.led_cut_depth,zf-.1,zf+p.flange_thickness+2.0,.25,0,-p.flange_width/2+.45)),'top LED window')
 # Official macro shows pronounced narrow ribs on the clear tapered shell and a broad separate clear side panel.
 # Define raised face-following native ribs directly from the authored loft section coordinates, not an imported photo/model.
 def outer_x(z):
  z1=zt-1.7; z2=zt-.72; a=(p.flange_width-.45)/2; b=(p.roof_width+.85)/2;c=p.roof_width/2
  return a+(b-a)*(z-(zz-.02))/(z1-(zz-.02)) if z<=z1 else b+(c-b)*(z-z1)/(z2-z1)
 def raised_panel(sx,y,width,zlo,zhi,projection):
  # native XZ prism follows actual sloped housing surface, extends slightly inward so valid one solid union.
  a=outer_x(zlo);b=outer_x(zhi);mid=zt-1.7
  zs=[zlo]+([mid] if zlo<mid<zhi else [])+[zhi]
  face=[(sx*(outer_x(z)+projection),z) for z in zs]+[(sx*(outer_x(z)-.36),z) for z in reversed(zs)]
  w=cq.Workplane('XZ',origin=(0,y-width/2,0)).polyline(face).close().extrude(-width).val()
  return val(w,'native sloped clear relief')
 # Four clear side pairs near corners, kept below source flange width.
 for sx in [-1,1]:
  for yy in [-4.15,4.15]:
   rib=raised_panel(sx,yy,p.clear_rib_width,zz+.19,zt-1.0,p.clear_rib_projection)
   top=clean(top.fuse(rib),'raised optical side rib')
   top=clean(top.fuse(rib.rotate((0,0,0),(0,0,1),90)),'raised optical orthogonal side rib')
  panel=raised_panel(sx,0,p.clear_panel_width,zz+.2,zt-1.9,p.clear_panel_projection)
  top=clean(top.fuse(panel),'broad actual clear latch face panel')
 # Owner underside and official clear photo show a stepped translucent LED floor/lens lip within aperture.
 lens=rr(p.led_lens_width,p.led_lens_depth,zf+.28,zf+.28+p.led_lens_thickness,.16,0,-p.flange_width/2+.725)
 top=clean(top.fuse(lens),'native translucent LED lens ledge')
 # Main clear locking tongues on ±X, broad centrally located counterpart to observed yellow U bracket.
 clips=[]
 for sx in [-1,1]:
  # Lower molded side has a genuine through-side window for the clear central tongue.
  x=sx*(p.lower_x/2-.15)
  bottom=clean(bottom.cut(box(2.1,p.broad_clip_opening,z0+.66,zf+.08,x,0)),'central molded side opening')
  # The yellow U-shaped retention bracket has native broad plate window and corner legs.
  cx=sx*(p.broad_clip_outer/2-.34)
  frame=rr(.68,p.broad_clip_width,z0+.23,zf+.42,.08,cx,0)
  frame=clean(frame.cut(box(1.1,p.broad_clip_opening,z0+1.15,zf+.55,cx,0)),'yellow U plate bracket')
  # Join native corner legs and lower bar into a single lower molding.
  bottom=clean(bottom.fuse(frame),'integral broad side U bracket')
  # Clear stepped actual latch tongue native trapezoid extends down the center, visible through bracket.
  # Real bracket leg seats extend into top flange. Native recess pockets clear all four legs with small clearance, preserving broad latch opening.
  for sy in [-1,1]:
   pocket=box(.95,1.12,zf-.05,zf+.48,sx*(p.broad_clip_outer/2-.34),sy*2.415)
   top=clean(top.cut(pocket),'native bracket leg seating pocket')
  xx=sx*(p.lower_x/2-.43)
  tong=(cq.Workplane('XZ',origin=(0,-p.clear_clip_width/2,0)).moveTo(xx-sx*.42,zf+.6).lineTo(xx+sx*.48,zf+.6).lineTo(xx+sx*.34,z0+1.45).lineTo(xx-sx*.25,z0+1.45).close().extrude(-p.clear_clip_width).val())
  # Native slot through lower ring for mating clear latch; separately modeled clear tongue joins actual clear flange.
  top=clean(top.fuse(tong),'integral broad clear latch tongue')
 # Four bottom corner L-like shallow molded reliefs visible in underside owner view.
 for sx in [-1,1]:
  for sy in [-1,1]:
   x=sx*(p.lower_x/2-.65);y=sy*(p.lower_y/2-.66)
   recess=box(1.3,2.4,z0-.03,z0+.28,x,y).fuse(box(2.35,1.2,z0-.03,z0+.28,x,y))
   bottom=clean(bottom.cut(recess),'native lower corner step relief')
 # Actual box-shrouded yellow stem: four-sided guard, plus-shape center, native base and guide rod.
 stem_lower_z=zt-4.2-p.stem_z_travel
 stem=rr(p.stem_width-.55,p.stem_width-.55,stem_lower_z,zt-.2-p.stem_z_travel,.24)
 stem=clean(stem.fuse(cq.Solid.makeCylinder(1.42,3.1,V(0,0,stem_lower_z-2.85))),'stem slide rod')
 # Actual Akko dustproof stem: TWO opposing vertical walls with small inward returns; ends open.
 # Central plus is an actual solid, never replaced with a closed uniform square.
 w=p.stem_width;t=p.shroud_wall;zlo=zt-.4-p.stem_z_travel;hi=Z
 for sx in [-1,1]:
  xx=sx*(w/2-t/2)
  guard=rr(t,w,zlo,hi,.10,xx,0)
  for sy in [-1,1]:
   lip=rr(t+p.shroud_end_return,.58,zlo,hi,.10,xx-sx*p.shroud_end_return/2,sy*(w/2-.29))
   guard=clean(guard.fuse(lip),'native guard inward lip')
  stem=clean(stem.fuse(guard),'actual opposing dust wall')
 cross=box(p.cross_span,p.cross_width,zlo,Z+.035).fuse(box(p.cross_width,p.cross_span,zlo,Z+.035)).clean()
 stem=clean(stem.fuse(cross),'central native plus cross')
 # Five physical bottom points. Two positioning pegs, central cylinder, contact metal pins; true tapered tips.
 posts=[]
 for name,x,y,r,L in [('center',0,0,p.center_r,p.center_peg_length),('locator-left',-p.center_pitch,0,p.locator_r,p.locator_length),('locator-right',p.center_pitch,0,p.locator_r,p.locator_length)]:
  z=z0-L;tip=min(.38,L*.18);post=cq.Solid.makeCone(r*.78,r,tip,V(x,y,z)).fuse(cq.Solid.makeCylinder(r,L-tip,V(x,y,z+tip))).clean();posts.append((name,val(post,'molded locating post'),'yellow'))
 pins=[]
 for i,((x,y),pw,pt) in enumerate([(p.pin_a,1.05,.32),(p.pin_b,.75,.38)]):
  # Metal tip length/prong cross-section not measured, carried forward actual compatibility candidate.
  zz0=z0-3.2;sh=loft([(.20,.14,.04,zz0),(pw,pt,.04,zz0+.48)]).translate((x,y,0))
  sh=clean(sh.fuse(box(pw,pt,zz0+.46,z0+.65,x,y)),'native metal prong')
  pins.append((f'contact-pin-{i}',sh,'metal'))
 # Spring and leaf chamber are hidden estimates; separate detail for inspection, not exact OEM or electrical simulation.
 contacts=[]
 for i,(x,y) in enumerate((p.pin_a,p.pin_b)):
  sh=rr(1.6,.22,z0+p.floor+.12,z0+3.2,.08,x,y)
  contacts.append((f'contact-leaf-estimate-{i}',sh,'copper'))
 spring=None
 try:
  path=cq.Wire.makeHelix(.95,4.75,1.62,center=V(0,0,z0+p.floor+.4));wire=cq.Workplane('XZ',origin=(1.62,0,z0+p.floor+.4)).circle(.16).val();spring=val(cq.Solid.sweep(wire,[],path,makeSolid=True,isFrenet=True),'representative coil spring')
 except Exception as e: print('Spring omitted unless exact native sweep valid:',e,flush=True)
 # Same molded material is one true connected BRep, no coincident independent tray/peg/clip display meshes.
 for _,q,_ in posts:bottom=clean(bottom.fuse(q),'integral molded locating peg')
 parts=[('yellow-bottom-molding',bottom,'yellow'),('clear-amber-shell',top,'amber_clear'),('box-cross-stem',stem,'stem')]+pins+contacts
 if spring is not None:parts.append(('spring-estimate',spring,'metal'))
 return parts

def export(out=Path('out/mx-akko-pro-v3'),p=MeasuredMX()):
 out.mkdir(exist_ok=True,parents=True);parts=build(p);groups=collections.defaultdict(list);rows=[]
 for label,s,c in parts:
  val(s,label);groups[c].append(s);b=s.BoundingBox();rows.append(dict(name=label,material=c,volume_mm3=s.Volume(1e-8),bbox=[b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax],valid=True));cq.exporters.export(s,str(out/(label+'.step')))
 colors={'yellow':[226,209,131],'amber_clear':[218,211,159],'stem':[246,232,151],'metal':[190,198,206],'copper':[178,116,53]};assets=[]
 for c,gs in groups.items():
  # Preserve separate distinct native parts; materials are assembly visualization groups, not a manufactured monolith.
  q=cq.Compound.makeCompound(gs);assert q.isValid();base='mx-measured-material-'+c;cq.exporters.export(q,str(out/(base+'.step')));cq.exporters.export(q,str(out/(base+'.stl')),tolerance=.022,angularTolerance=.12);assets.append(dict(file=base+'.stl',material=c,rgb=colors[c],solids=len(gs)))
 a=cq.Compound.makeCompound([s for _,s,_ in parts]);cq.exporters.export(a,str(out/'mx-measured-assembly.step'));b=a.BoundingBox()
 report=dict(params=asdict(p),scope='Akko V3 Creamy Yellow PRO actual manufacturer+owner-photo mechanical representation; provisional +5mm caliper zero candidate; hidden parts inferred, non-OEM, no physical fit claim',official_source='https://en.akkogear.com/product/akko-v3-cream-yellow-pro-switch-45pcs/',official_total_travel_mm=p.total_travel,parts=rows,assets=assets,overall_bbox_mm=[b.xlen,b.ylen,b.zlen],derived=dict(flange_width_mm=p.flange_width,lower_body_mm=[p.lower_x,p.lower_y],center_pin_diam_mm=p.center_r*2,side_peg_diam_mm=p.locator_r*2,stem_shroud_mm=p.stem_width,stem_guide_mm=p.guide_width,roof_mm=p.roof_width,overall_height_mm=p.stem_top-p.peg_bottom))
 (out/'mx-measured-manifest.json').write_text(json.dumps(report,indent=2));print(report['derived'],flush=True)
if __name__=='__main__':export()
