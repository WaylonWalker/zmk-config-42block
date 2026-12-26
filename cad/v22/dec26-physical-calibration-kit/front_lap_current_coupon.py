"""Current selected front integral vertical M4 stepped-lap feature coupon.
Same selected station local x−4.6089047, side reach9.0, .25 clearance. Generic
local stock, not final exact keyboard seam; source-native current mechanism.
"""
from pathlib import Path
import sys,json,cadquery as cq
R=Path(__file__).resolve().parent;S=R.parent
sys.path.insert(0,str(S/'joint-m4/direct-seam-study'))
from front_vertical_lap_coupon import Lap,build
sys.path.insert(0,str(S/'macro15'));from raw_mesh_audit_vector import audit
D=R/'output';D.mkdir(exist_ok=True);p=Lap(x=-4.6089047,side_reach=9.0)
a,b,plate,rep=build(p)
rep['scope']='current chosen front native vertical stepped lap nominal registration and same common M4 geometry, local generic coupon stock only; complete actual case seam/ownership/physical fit not asserted'
for n,q in [('front-lap-center',a),('front-lap-side',b),('front-lap-optional-cover',plate)]:
 cq.exporters.export(q,str(D/(n+'.step')));f=D/(n+'.stl');q.translate((0,0,-q.BoundingBox().zmin)).exportStl(str(f),.025,.1,relative=False);rep[n+'_raw']=audit(f);assert rep[n+'_raw']['topology_pass']
(D/'front-lap-native-audit.json').write_text(json.dumps(rep,indent=2));print(json.dumps(rep,indent=2),flush=True)
