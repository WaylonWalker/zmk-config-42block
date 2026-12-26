"""Lightweight isolated guard classification on the already verified actual nine-key slab.
No modifications or print outputs. Check exact geometric normal-distance guard,
not reduced required 1.6mm shell target.
"""
import cadquery as cq,json,math,hashlib,sys
from pathlib import Path
V=cq.Vector
O=Path('out');U=Path(sys.argv[1]);assert hashlib.sha256(U.read_bytes()).hexdigest()=='924839abf056e446236886acac15f00c20e86fd527732b1796d3866daea073ea'
def solid(r,shoulder,start=11,tip=.1):
 return cq.Workplane('XZ').polyline([(0,start),(r,start),(r,shoulder),(tip,shoulder+r-tip),(0,shoulder+r-tip)]).close().revolve(360,(0,0),(0,1)).val().translate((9,33.5,0))
def vol(q):return sum(s.Volume(1e-7)for s in q.Solids())
def bb(q):b=q.BoundingBox();return [b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]
upper=cq.importers.importStep(str(U)).val().translate((0,0,11))
# original guard used cone-normal addition 2.3 even on cylinder. True 1.60 normal
# envelope uses r+1.6 on cylinder; choose upper cone normal 2.30 addition (>=1.6),
# let cone intercept cylinder at Z13.90. Conservative square junction at that
# intercept, NOT a reduction in minimum required normal thickness.
guards={'original_conservative':solid(7.7,13.2),'normal_guard':solid(7.0,13.9),'pocket':solid(5.4,13.2)}
r={'minimum_cylinder_wall_mm':1.6,'plane_normal_roof_wall_mm':2.3/math.sqrt(2),'current_key_slab_sha256':hashlib.sha256(U.read_bytes()).hexdigest(),'scope':'exact local missing stock diagnostic, no modified case or print approval'}
for name,q in guards.items():
 missing=q.cut(upper);r[name]={'missing_mm3':vol(missing),'components':[dict(volume_mm3=s.Volume(),bounds_mm=bb(s))for s in missing.Solids() if s.Volume()>1e-9]};print(name,r[name],flush=True)
(O/'missing-region-diagnostic.json').write_text(json.dumps(r,indent=2))
