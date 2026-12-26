"""Native analytic reconstruction of original positive holder, measured BRep face dimensions only.
No original STEP input; original positive source association unknown. Purchased reset switch generic envelope.
"""
from dataclasses import dataclass,asdict
from pathlib import Path
import cadquery as cq, math,json
V=cq.Vector
@dataclass(frozen=True)
class ResetPositive:
 flange_r:float=6
 collar_r:float=5
 collar_top:float=8
 top_bevel:float=.4
 shoulder_r:float=.5
 shoulder_z:float=.5
 aux_offset:float=7.5
 aux_r:float=4
 aux_top:float=2.5
 aux_bevel:float=1.6678932188
 screw_access_r:float=2.75
 screw_pass_r:float=2
 screw_access_z:float=1
 pocket:float=6.5
 pocket_corner:float=.5
 pocket_floor:float=1
 button_r:float=2
 button_chamfer:float=.5
 catch_depth:float=.4
 catch_width:float=3.5
 catch_z:float=4.4
 catch_top:float=5.5422
 world_y:float=-24
 # realistic review only, not a specified purchased part
 switch_width:float=6.0
 switch_height:float=3.3
 stem_r:float=1.8
 stem_extension:float=1.4

def valid(s,label):
 assert s.isValid() and len(s.Solids())==1,label
 return s

def rev(points):
 return valid(cq.Workplane('XZ').polyline(points).close().revolve(360,(0,0),(0,1)).val(),'revolve')

def holder(p=ResetPositive()):
 r=p.shoulder_r;r0=p.flange_r;r1=p.collar_r
 z0=p.shoulder_z-r*math.tan(math.pi/8);z1=p.shoulder_z+(r0-r1)+r*math.tan(math.pi/8)
 c0=r0-r,z0;c1=r1+r,z1
 arc=lambda c,a:(c[0]+r*math.cos(a),c[1]+r*math.sin(a))
 w=(cq.Workplane('XZ').moveTo(0,0).lineTo(r0,0).lineTo(r0,z0)
    .threePointArc(arc(c0,math.pi/8),arc(c0,math.pi/4)).lineTo(*arc(c1,5*math.pi/4))
    .threePointArc(arc(c1,9*math.pi/8),(r1,z1)).lineTo(r1,p.collar_top-p.top_bevel)
    .lineTo(r1-p.top_bevel,p.collar_top).lineTo(0,p.collar_top).close())
 main=valid(w.revolve(360,(0,0),(0,1)).val(),'primary exact lathe')
 aux=rev([(0,0),(p.aux_r,0),(p.aux_r,p.aux_top-p.aux_bevel),(p.aux_r-p.aux_bevel,p.aux_top),(0,p.aux_top)]).translate((0,-p.aux_offset,0))
 s=valid(main.fuse(aux).clean(),'primary and fastener ear; no unknown fillet')
 pocket=cq.Workplane('XY').box(p.pocket,p.pocket,p.collar_top+1-p.pocket_floor,centered=(True,True,False)).edges('|Z').fillet(p.pocket_corner).val().translate((0,0,p.pocket_floor))
 access=rev([(0,-.5),(p.button_r,-.5),(p.button_r,p.pocket_floor-p.button_chamfer),(p.button_r+p.button_chamfer,p.pocket_floor),(0,p.pocket_floor)])
 screw=rev([(0,-.5),(p.screw_access_r,-.5),(p.screw_access_r,p.screw_access_z),(p.screw_pass_r,p.screw_access_z+(p.screw_access_r-p.screw_pass_r)),(p.screw_pass_r,p.aux_top+1),(0,p.aux_top+1)]).translate((0,-p.aux_offset,0))
 s=valid(s.cut(pocket,access,screw).clean(),'pocket and two bores')
 # Native retention reliefs, measured side flats and 65-degree ramp; original tiny junction blend not reconstructed.
 for sign in (-1,1):
  x0=sign*(p.pocket/2-p.catch_depth);x1=sign*(p.pocket/2)
  y=-p.catch_width/2
  wire=cq.Wire.makePolygon([V(x0,y,p.catch_z),V(x1,y,p.catch_z),V(x1,y,p.catch_top),V(x0,y,p.catch_top-p.catch_depth*math.tan(math.radians(65)))],close=True)
  catch=cq.Solid.extrudeLinear(wire,[],V(0,p.catch_width,0))
  s=valid(s.fuse(catch).clean(),'retention relief')
 return s

def installed(s,p):
 return s.rotate((0,0,0),(0,0,1),180).translate((0,p.world_y,0))

def switch_envelopes(p):
 bottom=p.pocket_floor+.10
 body=cq.Solid.makeBox(p.switch_width,p.switch_width,p.switch_height,V(-p.switch_width/2,-p.switch_width/2,bottom))
 stem=cq.Solid.makeCylinder(p.stem_r,p.stem_extension,V(0,0,bottom-p.stem_extension))
 return body,stem

def export(out=Path('out'),p=ResetPositive(),center=None):
 out.mkdir(parents=True,exist_ok=True)
 local=holder(p);h=installed(local,p);b,stem=map(lambda s:installed(s,p),switch_envelopes(p))
 report=dict(status='candidate positive holder from measured analytic source; two-lobe blend missing. Button is review-only envelope, not verified purchased component',parameters=asdict(p),valid_holder=h.isValid(),holder_volume_mm3=h.Volume(),body_overlap_mm3=b.intersect(h).Volume(),stem_overlap_mm3=stem.intersect(h).Volume())
 if center:
  c=cq.importers.importStep(str(center)).val()
  report['center_holder_overlap_mm3']=c.intersect(h).Volume()
  report['center_body_overlap_mm3']=c.intersect(b).Volume()
  report['center_stem_overlap_mm3']=c.intersect(stem).Volume()
 for name,s in [('reset-holder-local',local),('reset-holder-installed',h),('reset-button-body-envelope',b),('reset-button-stem-envelope',stem)]:
  cq.exporters.export(s,str(out/(name+'.step')))
  cq.exporters.export(s,str(out/(name+'.stl')),tolerance=.02,angularTolerance=.12)
 (out/'reset-positive-audit.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2),flush=True)
if __name__=='__main__':
 import argparse
 a=argparse.ArgumentParser();a.add_argument('--out',type=Path,default=Path('out'));a.add_argument('--center',type=Path);args=a.parse_args();export(args.out,center=args.center)

