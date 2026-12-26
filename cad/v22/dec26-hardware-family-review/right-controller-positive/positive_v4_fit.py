"""Source-native positive nRF holder, actual active FS feature order/scoped analytic
transitions. Measured source frame and reference dimension QC only; no geometry imports.
"""
from positive_holder import *
from dataclasses import replace

def rr(w,l,r,z,y):return cq.Sketch().rect(w,l).vertices().fillet(r)._faces.Faces()[0].outerWire().translate((0,y,z))
def prismwire(w,h):return cq.Solid.extrudeLinear(w,[],V(0,0,h))
def rounded_outer(p,base_bevel=1.15):
 L=p.rear-p.front;cy=(p.rear+p.front)/2
 def wire(z,d):return rr(p.width-2*d,L-2*d,p.radius-d,z,cy)
 a=cq.Solid.makeLoft([wire(0,base_bevel),wire(base_bevel,0)],ruled=True);b=prismwire(wire(base_bevel,0),p.depth-1-base_bevel);c=cq.Solid.makeLoft([wire(p.depth-1,0),wire(p.depth,1)],ruled=True)
 return valid(a.fuse(b,c).clean())
def wedge(p):
 # Chamfer10 source rear cap edge y=29,z=0, 4mm equal offsets.
 ps=[(p.rear-4,0),(p.rear+1,0),(p.rear+1,5)]
 w=cq.Wire.makePolygon([V(-30,y,z) for y,z in ps],close=True)
 return cq.Solid.extrudeLinear(w,[],V(60,0,0))
def cone(x,y,z,r0,r1,h):return cq.Solid.makeCone(r0,r1,h,V(x,y,z))
def usb(p):
 # Source front notch 11x1.3 from z3; 1.5mm cap edge chamfer on two long walls.
 def wire(z,w):return cq.Workplane('XY',origin=(0,p.front-1+p.usb_y/2,z)).rect(w,p.usb_y+2).val()
 a=prismwire(wire(3,p.usb_w),2.5);b=cq.Solid.makeLoft([wire(5.5,p.usb_w),wire(7,p.usb_w+3)],ruled=True)
 return valid(a.fuse(b).clean())
def build2(p=Holder()):
 s=rounded_outer(p);s=valid(s.cut(wedge(p)).clean());print('native outer and source rear wedge',s.Volume(),flush=True)
 rows=[]
 def sub(n,*ts):
  nonlocal s
  before=s.Volume();s=valid(s.cut(*ts).clean());rows.append(dict(name=n,removed=before-s.Volume(),valid=True));print(rows[-1],flush=True)
 sub('Extrude2 source board pocket',box(p.board_cut_w,p.board_cut_length,p.depth+.1-p.board_cut_z,0,0,p.board_cut_z))
 sub('Extrude3 source rails',*[box(p.rail_slot_w,p.rail_slot_y,3,sg*p.rail_centers,0,0) for sg in [-1,1]])
 sub('Extrude4 source USB notch + native Chamfer2',usb(p))
 sub('Extrude5 source through holes',*[cq.Solid.makeCylinder(p.screw_r,p.depth+.1,V(sg*p.screw_x,p.screw_y,0)) for sg in [-1,1]])
 rows.append(dict(name='Extrude6 source explicitly suppressed; Chamfer5 no active referenced edge',suppressed=True))
 sub('Extrude7 source Ø.4 reliefs',*[cq.Solid.makeCylinder(.2,3,V(x,y,0)) for x in [-8.8,-6.2,6.2,8.8] for y in [-17.5,17.5]])
 sub('Extrude8 source Ø.6 reliefs',*[cq.Solid.makeCylinder(.3,p.depth-3+.1,V(x,y,3)) for x in [-9,9] for y in [-17,17]])
 # Chamfer6 source rail end top (z3) 0.2mm bevel; original faces show y end retreats inward by .2 at z2.8.
 # Actual slot remains through to end y±17.5; additional wedge cut at inner side z2.8..3.
 ts=[]
 for x in [-p.rail_centers,p.rail_centers]:
  for sg in [-1,1]:
   pts=[V(x-p.rail_slot_w/2,sg*17.5,2.8),V(x-p.rail_slot_w/2,sg*17.7,3),V(x-p.rail_slot_w/2,sg*17.5,3)]
   ts.append(cq.Solid.extrudeLinear(cq.Wire.makePolygon(pts,close=True),[],V(p.rail_slot_w,0,0)))
 sub('Chamfer6 native end wedge interpretation',*ts)
 # Sketch18 plane local origin offset +8 along source y; world analytic axis confirms source y23 (not sketch local31).
 ts=[]
 for sg in [-1,1]:
  x=sg*p.screw_x;y=p.screw_y
  # source countersink relief Ø8 from z4.5..7; 0.4 chamfers at both ends, source narrow screw bore chamfers.
  ts += [cq.Solid.makeCylinder(4,2.5,V(x,y,4.5)),cone(x,y,6.6,4,4.4,.4),cone(x,y,0,2.65,2.25,.4),cone(x,y,4.1,2.25,2.65,.4)]
  # Upper inner relief edge: source relief starts with 3.6 top land to full 4 at z4.9; replace cylinder below 4.9 by cone.
  ts[-4]=cq.Solid.makeCylinder(4,7-4.9,V(x,y,4.9));ts.append(cone(x,y,4.5,3.6,4,.4))
 sub('Extrude19 native source Ø8 and Chamfer21 source measured .4 transitions',*ts)
 return s,rows

if __name__=='__main__':
 O=Path('out-v4-fit');O.mkdir(exist_ok=True);s,rows=build2();w=placed(s);print('volume',s.Volume(),'reference7323.369268677544',flush=True)
 for name,t in [('nrf-holder-source-local',s),('nrf-holder-native-positioned',w)]:
  cq.exporters.export(t,str(O/(name+'.step')));cq.exporters.export(t,str(O/(name+'.stl')),tolerance=.025,angularTolerance=.1)
 tool=cq.importers.importStep('../out-v3/controller-positioned.step').val();case=cq.importers.importStep('../out-v3/right-controller-integrated.step').val();v=w.cut(tool).Volume();print('outside native pocket',v,flush=True);over=w.intersect(case).Volume();print('actual case overlap',over,flush=True)
 (O/'positive-holder-audit.json').write_text(json.dumps(dict(status='native holder v4 deliberate fit variant; source base 45-degree chamfer 1.00 to1.15mm, not source exact; no OEM PCB',source_reference_volume_mm3=7323.369268677544,volume_mm3=s.Volume(),rows=rows,outside_native_pocket_mm3=v,actual_right_case_overlap_mm3=over,limitations=['Chamfer6 end wedge interpretation provisional','native shape not yet exact full positive benchmark','no purchased PCB model or physical fit']),indent=2))
