"""Native bridge gap calibration samples, exact feature from common support source."""
from pathlib import Path
import sys,json,cadquery as cq
R=Path(__file__).resolve().parent;S=R.parent;sys.path.insert(0,str(S/'macro15'))
from native_sacrificial_supports import gap_coupon
from raw_mesh_audit_vector import audit
D=R/'output';D.mkdir(exist_ok=True);rows=[]
for gap in [.15,.20,.25]:
 b,s=gap_coupon(gap);tag=str(gap).replace('.','p');r={'gap_mm':gap,'actual_native_distance_mm':b.distance(s),'overlap_mm3':sum(q.Volume()for q in b.intersect(s).Solids())}
 for n,q in [('body',b),('support',s)]:
  f=D/('gap-'+tag+'-'+n);cq.exporters.export(q,str(f)+'.step');q.exportStl(str(f)+'.stl',.025,.1,relative=False);r[n+'_raw']=audit(Path(str(f)+'.stl'));assert r[n+'_raw']['topology_pass']
 c=cq.Compound.makeCompound([b,s]);f=D/('gap-'+tag+'-coprint.stl');c.exportStl(str(f),.025,.1,relative=False);r['coprint_raw']=audit(f)
 assert r['coprint_raw']['connected_components']==2 and not any(r['coprint_raw'][k] for k in ['degenerate','boundary_edges','nonmanifold_edges','winding_conflict_edges'])
 assert r['overlap_mm3']==0 and abs(r['actual_native_distance_mm']-gap)<1e-7
 rows.append(r)
(D/'native-gap-coupons-audit.json').write_text(json.dumps(rows,indent=2));print(rows,flush=True)
