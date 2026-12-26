"""Porta John original MX switch-seat and upper keycap clearance, native CAD.
No input STEP or mesh. Negative tool only, upper stage Z 3.35–28.35.
Dimensions traceable to original FeatureScript sketches 1,18 and STEP sections.
Lower hotswap housing and wire/rail cutters are a separate, unfinished module.
"""
from serial_ops import fuse,cut,intersect
from dataclasses import dataclass
import cadquery as cq
from pathlib import Path
import argparse,json
@dataclass(frozen=True)
class Seat:
    switch_width: float=14.5
    switch_radius: float=.75
    clip_width: float=14
    clip_radius: float=.5
    housing_width: float=16.5
    housing_radius: float=.5
    cap_width: float=20
    switch_bottom: float=3.35
    transition_bottom: float=7.35
    clip_bottom: float=7.85
    housing_bottom: float=8.35
    cap_bottom: float=10.1
    cap_top: float=28.35
def round_wire(w,r,z):
    return cq.Sketch().rect(w,w).vertices().fillet(r)._faces.Faces()[0].outerWire().translate((0,0,z))
def extrude(w,r,z0,z1):
    wire=round_wire(w,r,z0)
    return cq.Solid.extrudeLinear(wire,[],cq.Vector(0,0,z1-z0))
def valid(s,stage):
    assert s.isValid() and len(s.Solids())==1,stage
    return s
def build(p=Seat()):
    assert p.switch_bottom<p.transition_bottom<p.clip_bottom<p.housing_bottom<p.cap_bottom<p.cap_top
    # The shoulder has matched tangent centers: a 0.25 mm radial taper over 0.5 mm.
    switch=extrude(p.switch_width,p.switch_radius,p.switch_bottom,p.transition_bottom)
    shoulder=cq.Solid.makeLoft([round_wire(p.switch_width,p.switch_radius,p.transition_bottom),round_wire(p.clip_width,p.clip_radius,p.clip_bottom)],ruled=True)
    clip=extrude(p.clip_width,p.clip_radius,p.clip_bottom,p.housing_bottom)
    housing=extrude(p.housing_width,p.housing_radius,p.housing_bottom,p.cap_bottom)
    cap=cq.Solid.makeBox(p.cap_width,p.cap_width,p.cap_top-p.cap_bottom,cq.Vector(-p.cap_width/2,-p.cap_width/2,p.cap_bottom))
    body=valid(switch,'switch pocket')
    for name,part in [('tapered shoulder',shoulder),('clip capture',clip),('switch housing',housing),('keycap clearance',cap)]:
        body=valid(fuse(body,valid(part,name)).clean(),name)
    return body
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('out');ap.add_argument('--switch-width',type=float,default=14.5);ap.add_argument('--clip-width',type=float,default=14.);ap.add_argument('--housing-width',type=float,default=16.5);ap.add_argument('--cap-width',type=float,default=20.);args=ap.parse_args()
    p=Seat(switch_width=args.switch_width,clip_width=args.clip_width,housing_width=args.housing_width,cap_width=args.cap_width)
    s=build(p);cq.exporters.export(s,args.out)
    print(json.dumps({'params':p.__dict__,'valid':s.isValid(),'solids':len(s.Solids()),'volume_mm3':s.Volume(),'faces':len(s.Faces())},indent=2))
