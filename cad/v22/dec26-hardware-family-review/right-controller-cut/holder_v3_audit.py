"""Owner reference read-only audit of native holder geometry."""
from holder import *
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
from pathlib import Path
import json
def vol(s):
 gp=GProp_GProps();BRepGProp.VolumeProperties_s(s.wrapped,gp,1e-8);return gp.Mass()
def cmp(r,c,b=None):
 if b is not None:r=r.intersect(b);c=c.intersect(b)
 a=r.cut(c);d=c.cut(r)
 return dict(reference=vol(r),candidate=vol(c),missing=vol(a),extra=vol(d),valid=a.isValid() and d.isValid())
def box(x0,x1,y0,y1,z0,z1):return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0))
ref=cq.importers.importStep('../center-hardware/private-audit/nrf-micro-holder-v3.step').val()
scopes={'lower_z_minus3_to5p7':box(-65,1,-18,18,-3,5.7),'straight_lower_side':box(-46,-7,-18,18,0,6.7),'upper_core':box(-35,-5,-14.9,14.9,8.75,11.75),'tail':box(-62.1,-39,-8,8,8.9,14.1),'post_pair':box(-45.1,-39.1,-14,14,8.01,13.6),'usb':box(-.79,.1,-5,5,1.4,5.1)}
report={}
for mode in ['True']:
 path=Path(f'holder-v3-{mode}.step')
 if not path.exists():continue
 c=cq.importers.importStep(str(path)).val();res={}
 for k,b in scopes.items():
  try:res[k]=cmp(ref,c,b)
  except Exception as e:res[k]={'error':str(e)}
  print(mode,k,res[k],flush=True)
  report[mode]=res;Path('holder-v3-audit.json').write_text(json.dumps(report,indent=2))
