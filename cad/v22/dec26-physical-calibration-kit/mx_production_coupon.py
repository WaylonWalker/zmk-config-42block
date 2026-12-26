"""Small production-datum MX coupon: native original-profile V9a, exact .05
topology marker only, no modified retainer/pin/socket dimensions. Z-up.
"""
from pathlib import Path
import sys,json,math,cadquery as cq
R=Path(__file__).resolve().parent;S=R.parent
sys.path.insert(0,str(S/'negative-refinement/v9-final-checkpoint'))
from assemble_negative_v9 import build
from serial_ops import cut,intersect
sys.path.append(str(S/'macro15'))
from raw_mesh_audit_vector import audit
V=cq.Vector
# Production bottom at Z0; original V9a negative relative seat floor10.1.
# Actual max Y-negative socket extent−17.71, choose −20.5..12.5 below;
# width26 retains >=2.5mm side material from source bbox near ±10.
s=build(marker_diameter=.05);print('source native cutter built',flush=True)
b=cq.Solid.makeBox(26,34,10.1,V(-13,-21,0))
q=cut(b,s);assert q.isValid() and len(q.Solids())==1
m=cq.Solid.makeCylinder(.025,.5,V(-.635,3.81,2.2));mv=intersect(q,m).Volume()
assert abs(mv-math.pi*.025**2*.5)<1e-10
D=R/'output';D.mkdir(exist_ok=True)
cq.exporters.export(q,str(D/'mx-native-V9a-production-coupon.step'));q.exportStl(str(D/'mx-native-V9a-production-coupon.stl'),.025,.1,relative=False)
check=audit(D/'mx-native-V9a-production-coupon.stl')
assert check['topology_pass']
bb=s.BoundingBox();r=dict(scope='native source V9a full production-depth seat coupon, real switch/hotswap physical fit not certified. No donor imported; original marker unchanged.',footprint_mm=[26,34,10.1],cut_volume_mm3=b.Volume()-q.Volume(),material_volume_mm3=q.Volume(),native_one_valid=True,marker_volume_mm3=mv,source_cutter_bbox=[bb.xmin,bb.xmax,bb.ymin,bb.ymax,bb.zmin,bb.zmax],raw=check)
(D/'mx-native-V9a-production-audit.json').write_text(json.dumps(r,indent=2));print(json.dumps(r,indent=2),flush=True)
