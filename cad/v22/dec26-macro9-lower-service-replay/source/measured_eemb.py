"""Native measured EEMB LP653042 pouch envelope, non-production component representation.
Owner caliper: W29.92 L43.50 (tape included) T6.46, lead reach78.04 incl plug.
Tape band approx 5mm by image; 8.58mm terminal thickness possible, separate guard.
Connector identity/axis readings/contact ambiguous; conservative guard not OEM model.
No owner photos or CAD operative. Source battery chamber datum preserved.
"""
from pathlib import Path
import cadquery as cq,json,math
from dataclasses import dataclass,asdict
V=cq.Vector
O=Path('out-measured-battery');O.mkdir(exist_ok=True)
@dataclass(frozen=True)
class Pack:
 width:float=29.92;length:float=43.50;thickness:float=6.46
 tape_band:float=5.;planar_radius:float=1.2;edge_radius:float=.35
 floor_z:float=.35;terminal_y:float=-1.;wire_reach:float=78.04
 terminal_guard_thickness:float=8.58;clearance_xy:float=.4;clearance_top:float=.6
 plug_guard_length:float=11.73;plug_guard_width:float=9.52;plug_guard_thick:float=9.01
 wire_exit_x:float=12.
def roundbox(w,l,h,r,z=0,cy=0,edge=0):
 s=cq.Sketch().rect(w,l).vertices().fillet(r)._faces.Faces()[0]
 s=cq.Solid.extrudeLinear(s.outerWire(),[],V(0,0,h)).translate((0,cy,z))
 if edge:
  es=[e for e in s.Edges() if abs(e.BoundingBox().zlen)<1e-7];s=s.fillet(edge,es)
 assert s.isValid() and len(s.Solids())==1
 return s
def position(s):return s.rotate((0,0,0),(0,0,1),-90).translate((0,25,1))
def build(p=Pack()):
 full=roundbox(p.width,p.length,p.thickness,p.planar_radius,p.floor_z,edge=p.edge_radius)
 cuty=-p.length/2+p.tape_band
 foil=full.intersect(cq.Solid.makeBox(p.width+2,p.length+2,p.thickness+2,V(-p.width/2-1,cuty,p.floor_z-1)))
 tape=full.intersect(cq.Solid.makeBox(p.width+2,p.tape_band,p.thickness+2,V(-p.width/2-1,-p.length/2,p.floor_z-1)))
 clearance=roundbox(p.width+2*p.clearance_xy,p.length+2*p.clearance_xy,p.thickness+p.clearance_top,p.planar_radius+p.clearance_xy,p.floor_z,edge=p.edge_radius)
 # Ambiguous outer-jaw reading used as separate worst-case full tape band envelope.
 terminal_guard=roundbox(p.width+2*p.clearance_xy,p.tape_band+2*p.clearance_xy,p.terminal_guard_thickness,p.planar_radius,p.floor_z,-p.length/2+p.tape_band/2,edge=.2)
 # Plug guard is intentionally in local detached service pose, not installed or claimed to fit.
 plug=roundbox(p.plug_guard_width,p.plug_guard_length,p.plug_guard_thick,.5,p.floor_z,-p.length/2-12,edge=.2).translate((p.wire_exit_x,0,0))
 return dict(pack=full,foil=foil,tape=tape,clearance=clearance,terminal_guard=terminal_guard,plug_guard_service=plug)
def main():
 p=Pack();parts=build(p);rep={'dimensions':asdict(p),'terminal_orientation':'local -Y taped end; lead exits near +X corner toward source +X side extension; not validated connection','placement':'local cavity axes; world rotate -90 Z translate (0,25,1)','wire_and_plug':'plug detached conservative envelope; 78.04 reach measured, no connection path established; no assumed pin pitch'}
 for n,s in parts.items():
  assert s.isValid() and len(s.Solids())==1,n
  for suffix,t in [('local',s),('world',position(s))]: cq.exporters.export(t,str(O/f'{n}-{suffix}.step'))
  rep[n]={'valid':True,'volume_mm3':s.Volume(),'bounds':[s.BoundingBox().xlen,s.BoundingBox().ylen,s.BoundingBox().zlen]}
 (O/'measured-eemb.json').write_text(json.dumps(rep,indent=2));print(json.dumps(rep,indent=2))
if __name__=='__main__':main()
