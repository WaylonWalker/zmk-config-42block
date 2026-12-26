"""Distinct reference nice!nano v2 native positive mechanical visual model; 13 header positions each side as documented official V2 pinout. Preserve earlier source proxy separately.
Primary evidence: manufacturer pinout-v2 image + product images + schematic.
Not OEM PCB artwork, electrical circuit or measured purchased board. Coordinates visually estimated.
All geometry analytic native features; no reference mesh/CAD imported.
"""
from pathlib import Path
import json,math,collections
import cadquery as cq,numpy as np
from dataclasses import dataclass,asdict
V=cq.Vector
@dataclass(frozen=True)
class Nano:
 board_width:float=18.
 board_length:float=33.
 board_thickness:float=1.6
 corner_radius:float=.85
 header_pitch:float=2.54
 header_x:float=7.62
 pin_diameter:float=1.
 usb_width:float=8.9
 usb_length:float=7.4
 usb_height:float=3.2
 usb_center_y:float=13.1
 usb_center_z:float=.8
 usb_notch_width:float=9.05
 usb_notch_depth:float=6.45
 seated_local_z:float=3.8
def box(size,center):return cq.Workplane('XY').box(*size).val().translate(tuple(center))
def cyl(r,h,c):return cq.Solid.makeCylinder(r,h,V(c[0],c[1],c[2]-h/2))
def ring(ro,ri,h,c):return cyl(ro,h,c).cut(cyl(ri,h+.02,c)).clean()
def rr(w,h,d,r,center):return cq.Workplane('XY').box(w,h,d).edges('|Z').fillet(r).val().translate(tuple(center))
def valid(s):assert s.isValid() and len(s.Solids())>=1;return s
def build(p=Nano()):
 top=p.board_thickness
 holes=[(x,(i-6)*p.header_pitch) for x in [-p.header_x,p.header_x] for i in range(13)]
 # Official v2 front pinout image has extra top battery holes on each side;
 # 13 centers at 2.54mm pitch. Relative labels verified, absolute geometric
 # center datum is a symmetric native representative assumption.
 # Manufacturer v2 pinout top/bottom shows four additional plated round pads below MCU. Estimated XY pitch.
 aux=[(-4.2,-10.15),(-1.4,-10.15),(1.4,-10.15),(4.2,-10.15)]
 allholes=holes+aux
 b=rr(p.board_width,p.board_length,p.board_thickness,p.corner_radius,(0,0,top/2))
 notch=box((p.usb_notch_width,p.usb_notch_depth+.2,top+.2),(0,p.board_length/2-p.usb_notch_depth/2+.1,top/2))
 b=valid(b.cut(notch,*[cyl(p.pin_diameter/2,top+.2,(x,y,top/2)) for x,y in allholes]).clean())
 q=[('matte-black-PCB',b,'pcb')]
 q += [(f'header-or-aux-pad-{i}-{j}',ring(.95,.5,.06,(x,y,z)),'gold') for i,(x,y) in enumerate(allholes) for j,z in enumerate([-.03,top+.03])]
 # Native mid-mount USB-C mechanical shell, open at outer end. Confirmed 3.2mm total thickness.
 h=cq.Workplane('XY').box(p.usb_width,p.usb_length,p.usb_height).edges('|Y').fillet(.4).val()
 inner=cq.Workplane('XY').box(p.usb_width-1.3,p.usb_length+.1,p.usb_height-1.1).edges('|Y').fillet(.3).val().translate((0,1,0))
 h=valid(h.cut(inner).clean().translate((0,p.usb_center_y,p.usb_center_z)))
 q += [('midmount-USB-C-shell',h,'metal'),('USB-C-insulating-tongue',box((6.8,5.0,.50),(0,13.8,p.usb_center_z)),'chip')]
 q += [(f'USB-contact-{i}-{side}',box((.18,1.6,.05),(x,14.5,p.usb_center_z+side*.275)),'gold') for i,x in enumerate(np.linspace(-2.6,2.6,12)) for side in (-1,1)]
 # Product photographs show four side solder-anchor tabs around USB shell.
 q += [(f'USB-anchor-{side}-{i}',rr(1.25,1.15,.13,.15,(side*4.85,y,top+.065)),'metal') for side in (-1,1) for i,y in enumerate((11.1,15.05))]
 # Two distinct battery terminals adjacent to midmount port, manufacturer pinout B±.
 # Battery + and - are the top actual plated header hole in each side's
 # 13-position row, not an invented small SMT pad next to the USB anchor.
 # Visible major packages: main nRF52840, upper-right charging/power QFN and regulator,
 # visible silver resonator/oscillator package, package identity from schematic where inferable.
 # XY and height visually estimated from manufacturer pinout/photo; not layout/netlist.
 packages=[
 ('nRF52840-main-package',(7.,7.,.68),(.0,-3.55),'chip'),
 ('charge-power-QFN-package',(3.2,3.2,.55),(3.1,6.18),'chip'),
 ('upper-left-regulator-package',(3.0,1.75,.62),(-3.8,6.3),'chip'),
 ('visible-silver-resonator',(2.5,1.7,.52),(1.7,2.85),'metal'),
 ('silver-component-right-below-MCU',(1.7,2.4,.54),(5.45,-7.35),'metal'),
 ('left-LED-package',(1.6,.85,.48),(-6.1,10.4),'cream'),
 ('right-LED-package',(1.6,.85,.48),(6.1,10.4),'cream')]
 for name,size,(x,y),c in packages:
  q.append((name,rr(size[0],size[1],size[2],min(.10,size[0]/5,size[1]/5),(x,y,top+size[2]/2)),c))
 # Photo-visible arrays of small discrete packages surrounding these major devices.
 # Dimensions/centers are visual mechanical approximation, not component values or electrical mapping.
 passives=[(-4.9,9.1,1.1,.6),(-3.15,9.05,1.0,.65),(-1.25,8.65,1.1,.65),(.45,8.75,.8,.55),
 (-5.1,4.75,1.1,.7),(-3.9,3.7,.85,.60),(-2.25,4.5,1.2,.80),(-.65,4.2,.8,.55),
 (-4.9,1.8,1.0,.64),(-3.3,1.15,.95,.65),(-1.7,1.5,1.0,.70),(-.25,1.25,.75,.5),
 (3.8,3.8,.9,.65),(4.9,4.2,.7,.6),(5.3,2.4,.8,.65),(4.3,1.35,.7,.55),
 (4.45,-.25,.7,.5),(5.55,-.25,.7,.5),(-4.75,-1.1,.65,.6),(-4.8,-2.45,.65,.55),
 (-4.55,-5.15,.7,.55),(3.9,-8.0,.75,.55),(2.1,-8.25,.7,.5),(.55,-8.15,.7,.5),
 (3.3,-9.1,.8,.6),(5.35,-9.5,.9,.65),(5.8,-11.0,.7,.6),(4.3,-11.4,.8,.5)]
 for i,(x,y,w,l) in enumerate(passives):
  h=.32 if i%3 else .38
  q.append((f'photo-passive-{i:02}',box((w,l,h),(x,y,top+h/2)),'cream' if i%3==0 else 'chip'))
  # plated caps on visible ceramic/surface-mount bodies, native positive cubes
  q += [(f'passive-{i:02}-end-{side}',box((.18,l,h),(x+side*(w/2-.09),y,top+h/2)),'metal') for side in (-1,1)]
 # Main package visible perimeter solder pads: visual proxy, not true mapped pad count.
 for i,a in enumerate(np.linspace(-3.15,3.15,12)):
  for side in (-1,1):
   q.append((f'MCU-edge-X-{side}-{i}',box((.20,.42,.08),(a,-3.55+side*3.65,top+.04)),'metal'))
   q.append((f'MCU-edge-Y-{side}-{i}',box((.42,.20,.08),(side*3.65,-3.55+a,top+.04)),'metal'))
 # Actual manufacturer backside pinout marks unbridged BOOST jumper and SWD/SWC pads.
 # Backside active devices are not apparent on official photo: don't invent backside ICs.
 for i,y in enumerate((6.4,5.2)):q.append((f'BOOST-jumper-back-{i}',rr(.95,.75,.06,.15,(-4.9,y,-.03)),'gold'))
 for i,y in enumerate((-5.8,-7.0)):q.append((f'SWD-SWC-back-{i}',rr(1.35,.65,.06,.12,(5.5,y,-.03)),'gold'))
 # Preserve lower antenna keepout region seen on product image as unpopulated substrate.
 # Actual hidden PCB trace/net geometry is not released; don't fake antenna trace pattern.
 return [(n,valid(s),c) for n,s,c in q]
def holder_pose(s,p=Nano()):
 return s.rotate((0,0,0),(0,0,1),180).translate((0,0,p.seated_local_z)).translate((0,19.1,-8)).rotate((0,0,0),(0,1,0),180).rotate((0,0,0),(0,0,1),90).translate((180,-60,0))
def export(out=Path('out/nrf-v2-ref13-reference-13-position'),p=Nano()):
 out.mkdir(exist_ok=True,parents=True);parts=build(p);g=collections.defaultdict(list)
 colors={'pcb':[38,42,43],'gold':[208,164,66],'metal':[181,187,191],'chip':[55,58,61],'cream':[185,175,153]}
 for n,s,c in parts:g[c].extend(s.Solids())
 assets=[]
 for c,ss in g.items():
  s=valid(cq.Compound.makeCompound(ss));base='nrf-v2-ref13-material-'+c;pos=holder_pose(s,p)
  for stem,q in [(base,s),('nrf-v2-ref13-installed-'+c,pos)]:
   cq.exporters.export(q,str(out/(stem+'.step')));cq.exporters.export(q,str(out/(stem+'.stl')),tolerance=.024,angularTolerance=.15)
  assets.append(dict(file=base+'.stl',installed_file='nrf-v2-ref13-installed-'+c+'.stl',material=c,rgb=colors[c],solids=len(ss)))
 allshape=valid(cq.Compound.makeCompound([s for _,s,_ in parts]));b=allshape.BoundingBox()
 report=dict(status='official reference nice!nano v2 13-position pinout native representative mechanical variant; not OEM or actual owner-measured board',parameters=asdict(p),assets=assets,solids=sum(len(v) for v in g.values()),bbox=[b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax],thickness=b.zlen,source=['https://nicekeyboards.com/nice-nano/','https://nicekeyboards.com/docs/nice-nano/pinout-schematic/'],limitations=['source 18×33mm board estimate retained, exact purchased board unknown','photo-informed visible component positions not actual PCB layout/Netlist','antenna traces inside PCB not reconstructed','actual holder alignment fit to be audited'])
 (out/'nrf-v2-ref13-manifest.json').write_text(json.dumps(report,indent=2));print('valid',report['solids'],'total thickness',b.zlen,flush=True)
if __name__=='__main__':export()

