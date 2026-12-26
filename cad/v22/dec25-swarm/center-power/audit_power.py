from power import *
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
from pathlib import Path
import json
def vol(s):
 gp=GProp_GProps();BRepGProp.VolumeProperties_s(s.wrapped,gp,1e-8);return gp.Mass()
def cmp(r,c,y0=None,y1=None):
 if y0 is not None:
   clip=cq.Solid.makeBox(40,y1-y0,30,V(-20,y0,-15));r=r.intersect(clip);c=c.intersect(clip)
 a=r.cut(c);b=c.cut(r)
 return dict(reference=vol(r),candidate=vol(c),missing_mm3=vol(a),extra_mm3=vol(b),boolean_valid=a.isValid() and b.isValid())
r=cq.importers.importStep('../center-hardware/private-audit/power-switch-tool.step').val()
results={}
for mode in [False,True]:
 path=Path(f'power-{mode}.step')
 if not path.exists():continue
 c=cq.importers.importStep(str(path)).val()
 row={}
 for name,y0,y1 in [('whole',None,None),('mouth',.02,.60),('shoulder',1.30,3.18),('chamber',4.72,14.60),('tip',15.60,16.90),('rear_tip',17.10,17.90)]:
    try:row[name]=cmp(r,c,y0,y1)
    except Exception as e:row[name]={'error':str(e)}
    print(mode,name,row[name],flush=True)
    results[str(mode)]=row
    Path('power-audit.json').write_text(json.dumps(results,indent=2))
