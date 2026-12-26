"""Read private reference only for comparison, not for generator."""
from battery import *
from latch import battery_with_latch
import json
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
from pathlib import Path
def vol(s):
 gp=GProp_GProps();BRepGProp.VolumeProperties_s(s.wrapped,gp,1e-8);return gp.Mass()
def cmp(r,c,clip=None):
 if clip is not None:r=r.intersect(clip);c=c.intersect(clip)
 a=r.cut(c);b=c.cut(r)
 return dict(reference=vol(r),candidate=vol(c),missing_mm3=vol(a),extra_mm3=vol(b),valid=a.isValid() and b.isValid())
def box(x0,x1,y0,y1,z0,z1):return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0))
r=max(cq.importers.importStep('../center-hardware/private-audit/battery-tool.step').solids().vals(),key=lambda s:s.Volume())
c=battery_cutter()
scopes={'whole':None,
 'main_upper_core':box(-20,16,-21,25,1.8,11),
 'extension_upper':box(16,21,-21,14,1.8,11),
 'rim':box(-25,25,-31,41,-4,-.01),
 'original_insert':box(-8,8,26.5,40,.1,16),
}
report={}
for k,b in scopes.items():
 try:
  report[k]=cmp(r,c,b);print(k,report[k],flush=True)
 except Exception as e:report[k]=dict(error=str(e));print(k,e,flush=True)
 Path('battery-audit.json').write_text(json.dumps(report,indent=2))

report2=cmp(r,battery_with_latch());Path("latch-audit.json").write_text(json.dumps(report2,indent=2));print("improved latch",report2,flush=True)
