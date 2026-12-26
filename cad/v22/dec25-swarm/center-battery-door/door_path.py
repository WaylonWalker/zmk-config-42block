"""Sample an explicit candidate insertion path with real Boolean clearance.
Does not certify continuous swept nonintersection or tolerance.
"""
import cadquery as cq,json
from pathlib import Path
p=Path('door-variant-v2')
case=cq.importers.importStep(str(p/'mating-case.step')).val()
door=cq.importers.importStep(str(p/'door.step')).val()
pivot_y,pivot_z=-27,1.5
def pose(angle,dy=0,dz=0):return door.rotate((0,pivot_y,pivot_z),(1,pivot_y,pivot_z),angle).translate((0,dy,dz))
rows=[]
for z in [-6,-5,-4,-3,-2,-1,-.5,0]:
 v=pose(-10,dz=z).intersect(case).Volume();rows.append(dict(angle=-10,dy=0,dz=z,overlap_mm3=v));print(rows[-1],flush=True)
# If direct lowering collides, search for an initial rearward shift and
# insertion into latch with door angled down. Then test final rotation.
if max(r['overlap_mm3'] for r in rows)>1e-6:
 rows2=[]
 for y in [1,2,3,4]:
    vals=[]
    for z in [-4,-3,-2,-1,0]:
      v=pose(-10,dy=y,dz=z).intersect(case).Volume();vals.append(dict(angle=-10,dy=y,dz=z,overlap_mm3=v));print(vals[-1],flush=True)
    if max(r['overlap_mm3'] for r in vals)<1e-6:
      for dy in [y*.75,y*.5,y*.25,0]:
       v=pose(-10,dy=dy).intersect(case).Volume();vals.append(dict(angle=-10,dy=dy,dz=0,overlap_mm3=v));print(vals[-1],flush=True)
    rows2.append(vals)
    if max(r['overlap_mm3'] for r in vals)<1e-6:break
else:rows2=[]
rotation=[]
for ang in [-10,-7.5,-5,-2.5,0]:
 v=pose(ang).intersect(case).Volume();rotation.append(dict(angle=ang,dy=0,dz=0,overlap_mm3=v));print(rotation[-1],flush=True)
(p/'insertion-samples.json').write_text(json.dumps(dict(pivot_yz=[pivot_y,pivot_z],direct_vertical=rows,offset_trials=rows2,closing_rotation=rotation),indent=2))
