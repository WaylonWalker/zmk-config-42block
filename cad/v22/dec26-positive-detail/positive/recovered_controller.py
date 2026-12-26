"""Recovered v17 authored nice!nano-style board and CHANZON illustrative switch representations.
All old procedural box/cylinder/ring parts re-expressed as native editable CadQuery solids.
Archived source geometry conventions preserved. Not OEM model nor exact PCB design.
"""
from pathlib import Path
import math,json,collections,sys
import cadquery as cq,numpy as np
V=cq.Vector
def box(size,center):return cq.Workplane('XY').box(*size).val().translate(tuple(center))
def cyl(r,h,center):return cq.Solid.makeCylinder(r,h,V(center[0],center[1],center[2]-h/2))
def ring(ro,ri,h,center):return cyl(ro,h,center).cut(cyl(ri,h+.02,center)).clean()
def valid(s):assert s.isValid() and len(s.Solids())>=1;return s
colors={'pcb':[25,43,45],'gold':[208,164,66],'metal':[181,187,191],'chip':[34,38,43],'rubber':[30,33,36]}
def nano():
 # Exact archived v17 render-source.py native PCB and USB-shell recipe; original mesh-only primitives now CAD solids.
 holes=[(x,-13.97+2.54*i) for x in [-7.62,7.62] for i in range(12)]
 b=cq.Workplane('XY').box(18,33,1.6,centered=(True,True,False)).faces('>Z').workplane().pushPoints(holes).hole(1.0).val()
 shell=cq.Workplane('XY').box(8.9,7.4,3.2).edges('|Y').fillet(.4).val().cut(cq.Workplane('XY').box(7.6,7.5,2.1).edges('|Y').fillet(.3).val().translate((0,1,0))).translate((0,13.1,1.6))
 parts=[('pcb',b,'pcb'),('usb-shell',shell,'metal'),('usb-tongue',box([6.8,5,.5],[0,13.8,1.6]),'chip'),('mcu',box([7,7,.85],[0,0,2.025]),'chip'),('antenna',box([5,2,.75],[0,-14,1.975]),'chip')]
 parts += [(f'pad-{i}-{j}',ring(.95,.5,.1,[x,y,z]),'gold') for i,(x,y) in enumerate(holes) for j,z in enumerate([-.05,1.65])]
 parts += [(f'usb-contact-{i}',box([.18,2,.08],[x,14.6,1.89]),'gold') for i,x in enumerate(np.linspace(-2.6,2.6,12))]
 parts += [(f'radio-passive-{i}',box([1.6,.85,.65],[x,y,1.925]),'metal') for i,(x,y) in enumerate([(-5,-5),(5,-5),(-5,5),(5,5),(-3,7),(3,7),(0,8)])]
 return parts
def slide():
 # Prior authored slide proxy, old source; exact vendor/SKU never established.
 parts=[('body',box([8.5,4.3,3.5],[0,0,1.75]),'metal'),('actuator',box([2,2,3],[0,0,5]),'chip')]
 parts += [(f'pin-{i}',box([.6,.6,3],[x,0,-1.5]),'gold') for i,x in enumerate([-2.54,0,2.54])]
 return parts
def reset():
 # Prior authored reset proxy, actual positive shapes as source but not measured purchased component.
 return [('body',box([6,6,3.4],[0,0,1.7]),'chip'),('top',box([6,6,.3],[0,0,3.55]),'metal'),('actuator',cyl(1.7,1.3,[0,0,4.35]),'chip'),*[('pin-'+str(i),box([.55,.55,3],[x,0,-1.5]),'gold') for i,x in enumerate([-3.25,3.25])]]
def old_pose(s):return s.rotate((0,0,0),(0,0,1),-90).translate((160.5,-60,5.1))
def holder_pose(s,z=3.05):
 # Native actual holder local board pocket z3..7 open toward decreasing world Z,
 # source USB faces local -Y, so local rotate Z180 then actual holder transform.
 return s.rotate((0,0,0),(0,0,1),180).translate((0,0,z)).translate((0,19.1,-8)).rotate((0,0,0),(0,1,0),180).rotate((0,0,0),(0,0,1),90).translate((180,-60,0))
def export(out=Path('out')):
 out.mkdir(exist_ok=True,parents=True);models={'nrf':nano(),'old-slide':slide(),'old-reset':reset()};manifest={}
 for name,parts in models.items():
  gs=collections.defaultdict(list);rows=[]
  for label,s,c in parts:
   valid(s);gs[c].extend(s.Solids());b=s.BoundingBox();rows.append(dict(label=label,material=c,valid=True,volume=s.Volume(),bbox=[b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]))
  assets=[]
  for c,sh in gs.items():
   q=valid(cq.Compound.makeCompound(sh));base=name+'-material-'+c
   cq.exporters.export(q,str(out/(base+'.step')));cq.exporters.export(q,str(out/(base+'.stl')),tolerance=.022,angularTolerance=.14)
   assets.append({'file':base+'.stl','rgb':colors[c],'material':c,'solids':len(sh)})
   if name=='nrf':
    for pose,t in [('historical',old_pose),('holder-aligned',holder_pose)]:
     placed=valid(t(q));stem=name+'-'+pose+'-'+c
     cq.exporters.export(placed,str(out/(stem+'.step')));cq.exporters.export(placed,str(out/(stem+'.stl')),tolerance=.022,angularTolerance=.14)
  manifest[name]={'assets':assets,'parts':rows,'valid':True,'solids':sum(len(v) for v in gs.values())}
  cq.exporters.export(cq.Compound.makeCompound([s for _,s,_ in parts]),str(out/(name+'.step')))
 (out/'controller-native-manifest.json').write_text(json.dumps(manifest,indent=2));print({k:v['solids'] for k,v in manifest.items()},flush=True)
if __name__=='__main__':export()
