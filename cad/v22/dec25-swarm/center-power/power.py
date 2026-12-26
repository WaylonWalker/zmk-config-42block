"""Native power-switch cutter from original FeatureScript Pasted text (5).txt.
Analytic rounded cross sections at original authored feature dimensions;
transition positions from measured analytic tangent endpoints and R0.2 rounds.
No imported original geometry in build.
"""
from dataclasses import dataclass,asdict,replace
import math
import cadquery as cq
from center_tools import valid
V=cq.Vector
@dataclass(frozen=True)
class Power:
    mouth_width:float=16.2
    mouth_height:float=10.2
    mouth_radius:float=3.1
    shoulder_width:float=15.2
    shoulder_height:float=9.2
    shoulder_radius:float=2.5
    chamber_width:float=12.5
    chamber_height:float=6.5
    chamber_radius:float=1
    tip_width:float=12
    tip_height:float=6
    tip_radius:float=2
    mouth_end:float=.7
    shoulder_start:float=1.2
    shoulder_end:float=3.275
    chamber_start:float=4.625
    chamber_end:float=15.25
    tip_start:float=15.5
    tip_end:float=17
    total_length:float=18
    end_chamfer:float=1
    transition_round:float=.2
    pos_y:float=-48
    pos_z:float=6
def rounded(w,h,r,y):
    w0=cq.Sketch().rect(w,h).vertices().fillet(r)._faces.Faces()[0].outerWire()
    return w0.rotate((0,0,0),(1,0,0),90).translate((0,y,0))
def power(p=Power(),rounds=True):
    dims=[(p.mouth_width,p.mouth_height,p.mouth_radius),
          (p.shoulder_width,p.shoulder_height,p.shoulder_radius),
          (p.chamber_width,p.chamber_height,p.chamber_radius),
          (p.tip_width,p.tip_height,p.tip_radius),
          (p.tip_width-2*p.end_chamfer,p.tip_height-2*p.end_chamfer,p.tip_radius-p.end_chamfer)]
    ys=[0,p.mouth_end,p.shoulder_start,p.shoulder_end,p.chamber_start,p.chamber_end,p.tip_start,p.tip_end,p.total_length]
    ids=[0,0,1,1,2,2,3,3,4]
    wires=[rounded(*dims[i],y) for i,y in zip(ids,ys)]
    parts=[]
    # The rear shoulder is a true offset-cone intersection with the main
    # chamber. The small tip's R2 corners are wider than the main R1 corners;
    # its tapered offset starts clipping the main corner BEFORE the straight
    # walls. This is the source 45° transition, not interpolation of unlike
    # corner centers. Chamfer mask expands uniformly moving toward the mouth.
    for i,(a,b) in enumerate(zip(wires,wires[1:])):
      if i==4:
          main=valid(cq.Solid.extrudeLinear(a,[],V(0,p.tip_start-p.chamber_start,0)),'main prism')
          d=p.tip_start-p.chamber_start
          aa=rounded(p.tip_width+2*d,p.tip_height+2*d,p.tip_radius+d,p.chamber_start)
          bb=rounded(p.tip_width,p.tip_height,p.tip_radius,p.tip_start)
          mask=valid(cq.Solid.makeLoft([aa,bb],ruled=True),'native conical tip chamfer')
          t=valid(main.intersect(mask).clean(),'tip chamfer intersection');parts.append(t);continue
      if i==5:continue
      s=cq.Solid.extrudeLinear(a,[],V(0,ys[i+1]-ys[i],0)) if ids[i]==ids[i+1] else cq.Solid.makeLoft([a,b],ruled=True)
      parts.append(valid(s,f'native feature segment {i+1}'))
    s=parts[0]
    for i,part in enumerate(parts[1:]):s=valid(s.fuse(part).clean(),f'union {i+2}')
    success=[];failed=[]
    if rounds:
       # Actual BRep edge-radius features, not smoothed mesh vertices.
       # Try each stage separately: OCC/Parasolid transition corner behavior
       # may differ, and failed groups remain sharp and are recorded.
       for y in ys[1:]:
          if y==p.chamber_end:
             edges=[e for e in s.Edges() if e.BoundingBox().ymin>p.chamber_end-1.5 and e.BoundingBox().ymax<p.tip_start-1e-6]
             try:
                s=valid(s.fillet(p.transition_round,edges),'native curved chamfer seam round');success.append(y)
             except Exception as e:failed.append((y,str(e)))
             continue
          edges=[e for e in s.Edges() if abs(e.BoundingBox().ymin-y)<1e-6 and abs(e.BoundingBox().ymax-y)<1e-6]
          if not edges:failed.append((y,'no edges'));continue
          try:
             t=valid(s.fillet(p.transition_round,edges),f'round station {y}')
             s=t;success.append(y)
          except Exception as e:failed.append((y,str(e)))
    return s,dict(successful_round_stations_mm=success,failed_round_stations=failed,transition_type='native ruled loft and offset-cone intersection then native R0.2 fillets; complex transition residual audited')
def positioned(s,p=Power()):
    return s.translate((0,p.pos_y,p.pos_z))
if __name__=='__main__':
 for rounds in [False,True]:
  try:
   s,r=power(rounds=rounds); print('power',rounds,s.Volume(),len(s.Faces()),r,flush=True)
   cq.exporters.export(s,f'power-v2-{rounds}.step')
  except Exception as e:print('failed',rounds,repr(e),flush=True)
