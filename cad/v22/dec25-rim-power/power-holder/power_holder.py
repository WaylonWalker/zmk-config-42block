"""Source-native power switch holder and actuator, purchased switch envelope
placeholder (dimensions not verified). No original CAD imported in generation.
Holder local axis Z goes into case, front local z=0 => world (0,-48,6).
"""
from dataclasses import dataclass,asdict,replace
from pathlib import Path
import math,json
import cadquery as cq
from center_tools import valid
V=cq.Vector
@dataclass(frozen=True)
class Holder:
    body_w:float=12
    body_h:float=6
    body_r:float=1
    body_depth:float=12
    flange_w:float=16
    flange_h:float=10
    flange_r:float=3
    flange_thickness:float=1
    flange_chamfer:float=.5
    shoulder_depth:float=2
    shoulder_chamfer:float=1.5
    slot_w:float=5
    slot_h:float=2.5
    recess_w:float=12
    recess_h:float=7
    recess_depth:float=3
    recess_chamfer:float=.5
    capture_w:float=9.2
    capture_h:float=4.4
    capture_start:float=4
    capture_depth:float=3.5
    rear_w:float=8.8
    rear_h:float=4.1
    rear_start:float=5.5
    rear_draft:float=3
    pocket_r:float=.2
@dataclass(frozen=True)
class Switch:
    # Explicitly placeholder body envelope from source-compatible dimensions
    # and old review proxy; exact purchased model not confirmed.
    width:float=8.5
    height:float=4.2
    depth:float=3.5
    front_z:float=4.1
    stem_width:float=1.25
    stem_length:float=3
    pin_pitch:float=2.54
    pin_width:float=.6
    pin_length:float=3
    travel_half:float=1
@dataclass(frozen=True)
class Grip:
    width:float=8
    height:float=6
    blank_depth:float=5
    socket_nominal:float=1.25
    socket_allowance:float=.1
    socket_depth:float=2
    grip_base_local_z:float=2.9
    relief_offset:float=1.1
    relief_radius:float=.5
def rr(w,h,r,z):
    if abs(r-h/2)<1e-8 and w>h:
        return cq.Workplane('XY',origin=(0,0,z)).slot2D(w,h).val()
    return cq.Sketch().rect(w,h).vertices().fillet(r)._faces.Faces()[0].outerWire().translate((0,0,z))
def prism(w,h,r,z0,z1):
    return valid(cq.Solid.extrudeLinear(rr(w,h,r,z0),[],V(0,0,z1-z0)),'native rounded prism')
def ruled(spec):
    return valid(cq.Solid.makeLoft([rr(w,h,r,z) for z,w,h,r in spec],ruled=True),'native loft')
def holder(p=Holder()):
    # Source flange, chamfer and shoulder extension as genuine native stages.
    wf,hf,rf=p.flange_w,p.flange_h,p.flange_r
    s0=p.flange_thickness-p.flange_chamfer
    s1=p.flange_thickness
    s2=s1+p.shoulder_depth
    s3=s2+p.shoulder_chamfer
    f=p.flange_chamfer
    outer_specs=[(0,wf,hf,rf),(s0,wf,hf,rf),(s1,wf-2*f,hf-2*f,rf-f),
                 (s2,wf-2*f,hf-2*f,rf-f),(s3,p.body_w,p.body_h,p.body_r)]
    parts=[prism(wf,hf,rf,0,s0),
           ruled(outer_specs[1:3]),prism(wf-2*f,hf-2*f,rf-f,s1,s2),
           ruled(outer_specs[3:5]),prism(p.body_w,p.body_h,p.body_r,s3,p.body_depth)]
    s=parts[0]
    for i,t in enumerate(parts[1:]):s=valid(s.fuse(t).clean(),f'outer union {i+1}')
    # Sketch2 rear drafted pocket, Sketch3 source through-slot, Sketch4
    # capture pocket; all direct native features.
    tan=math.tan(math.radians(p.rear_draft))
    d=p.body_depth+.1-p.rear_start
    rear=ruled([(p.rear_start,p.rear_w,p.rear_h,p.pocket_r),
                (p.body_depth+.1,p.rear_w+2*d*tan,p.rear_h+2*d*tan,p.pocket_r+ d*tan)])
    slot=prism(p.slot_w,p.slot_h,p.slot_h/2,-.1,p.body_depth+.1)
    cap=prism(p.capture_w,p.capture_h,p.pocket_r,p.capture_start,p.capture_start+p.capture_depth)
    # Original Sketch6 front 12x7 stadium removal, 0.5mm entrance chamfer.
    c=p.recess_chamfer
    entry=ruled([(-.1,p.recess_w+2*(c+.1),p.recess_h+2*(c+.1),p.recess_h/2+c+.1),
                 (c,p.recess_w,p.recess_h,p.recess_h/2)])
    recess=entry.fuse(prism(p.recess_w,p.recess_h,p.recess_h/2,c,p.recess_depth)).clean()
    for n,t in [('rear draft',rear),('through slot',slot),('capture',cap),('front recess',recess)]:
      s=valid(s.cut(t).clean(),n)
    return s
def switch_parts(p=Switch(),travel=0):
    # Real native geometry envelope, not a claim of actual branded switch.
    body=prism(p.width,p.height,.15,p.front_z,p.front_z+p.depth)
    stem=cq.Solid.makeBox(p.stem_width,p.stem_width,p.stem_length,V(travel-p.stem_width/2,-p.stem_width/2,p.front_z-p.stem_length))
    pins=[cq.Solid.makeBox(p.pin_width,p.pin_width,p.pin_length,V(x-p.pin_width/2,-p.pin_width/2,p.front_z+p.depth)) for x in [-p.pin_pitch,0,p.pin_pitch]]
    return [body,stem,*pins]
def source_trim(w):
    # Actual source Sketch6 exact four analytic arcs from solved FeatureScript
    # center/radius/angle constraints (SI converted to mm), NOT sampled geometry.
    arcs=[(0,-5,8.35,-4.407734429275151,1.2661417756853577),
          (1.9047691897342118,1.0575865106360028,2,1.266141775685358,1.7072745554080824),
          (0,14.927404618089297,12,-1.7072745554080824,-1.4343180981817107),
          (-1.9047691897342118,1.0575865106360028,2,1.4343180981817107,1.8754508779044354)]
    def pt(c,z,r,a):return V(-w/2-1,c+r*math.cos(a),z+r*math.sin(a))
    edges=[cq.Edge.makeThreePointArc(pt(c,z,r,a),pt(c,z,r,(a+b)/2),pt(c,z,r,b)) for c,z,r,a,b in arcs]
    wire=cq.Wire.assembleEdges(edges);assert wire.IsClosed() and wire.isValid()
    return valid(cq.Solid.extrudeLinear(wire,[],V(w+2,0,0)),'source curved grip trim')
def grip(g=Grip(),grooved=True):
    s=prism(g.width,g.height,g.height/2,0,g.blank_depth)
    # True original source groove triangle and 20deg tilted axis, mirrored
    # 180-degree revolutions; pattern at 1mm pitch. Native CSG, no mesh texture.
    if grooved:
      a=(-2.2,5);b=(1.032,5);c=(0.0,2.2)
      # Exact solved-line intersection from source Sketch3.
      import numpy as np
      ls=[((-1.1695056320699042,4.225643174483032),(.5,-math.sqrt(3)/2)),
          ((.8467228056384011,3.6665669192929773),(.5,math.sqrt(3)/2)),
          ((.3952023680271437,5),(-1,0))]
      tri=[]
      for i,j in [(0,1),(1,2),(2,0)]:
        p,u=map(np.array,ls[i]);q,v=map(np.array,ls[j]);t=np.linalg.solve(np.column_stack([u,-v]),q-p)[0];tri.append(tuple(p+t*u))
      axis0=(7.6581459178165605,.9392363715473827);axis1=(axis0[0]-math.sin(math.radians(20)),axis0[1]+math.cos(math.radians(20)))
      # Source 180° revolve mirrored across XZ to give symmetric traction; total
      # width pattern centered, as original repeated Boolean tools.
      half=cq.Workplane('XZ').polyline(tri).close().revolve(180,axis0,axis1).val()
      t=valid(half.fuse(half.mirror('XZ')).clean(),'symmetrized native groove')
      try:t=valid(t.fillet(.1,t.Edges()),'source groove blend')
      except Exception:print('R.1 groove tool blend unavailable',flush=True)
      for i in range(-11,12):
        q=s.cut(t.translate((i,0,0))).clean()
        s=valid(q,'patterned groove')
    s=valid(s.intersect(source_trim(g.width)).clean(),'curved traction top')
    # Original source socket 1.25 square; add explicit .10mm total clearance
    # in this deliberate functional test variant. Independent Ø1 reliefs,
    # no invented connecting slots.
    d=g.socket_nominal+g.socket_allowance
    hole=cq.Solid.makeBox(d,d,g.socket_depth+.05,V(-d/2,-d/2,-.05))
    reliefs=[cq.Solid.makeCylinder(g.relief_radius,g.socket_depth,V(x,y,0)) for x in [-g.relief_offset,g.relief_offset] for y in [-g.relief_offset,g.relief_offset]]
    s=valid(s.cut(hole,*reliefs).clean(),'source socket and reliefs')
    return s
def installed(s):return s.rotate((0,0,0),(1,0,0),-90).translate((0,-48,6))
def grip_in_holder(s,g=Grip(),travel=0):return s.rotate((0,0,0),(1,0,0),180).translate((travel,0,g.grip_base_local_z))
if __name__=='__main__':
 h=holder();print('holder',h.Volume(),len(h.Faces()),flush=True);cq.exporters.export(h,'holder-native.step')
 try:g=grip();cq.exporters.export(g,'grip-native.step');print('grip',g.Volume(),len(g.Faces()),flush=True)
 except Exception as e:print('groove failed',repr(e),flush=True)
