"""Check 21 disjoint original 0.05mm marker midsections after neighboring cuts.
One exact native solid/compound Boolean, each retained cylinder associated
by centerline. No mesh interpretation, no marker enlargement.
"""
import json,argparse,math
import cadquery as cq
from lower_integration_v9 import load,marker,intersect,R,layout
def run(side):
 b=load(R/'lower-v9a-proof'/f'{side}-lower-21.step')
 markers=[marker(k,side) for k in layout()]
 g=intersect(b,cq.Compound.makeCompound(markers));ss=g.Solids()
 print('guard solids',side,len(ss),g.Volume(),flush=True)
 rows=[]
 for i,m in enumerate(markers):
  c=m.Center()
  nearby=[s for s in ss if (s.Center()-c).Length<.1]
  v=sum(s.Volume() for s in nearby)
  r=dict(key=i+1,expected_mm3=m.Volume(),retained_mm3=v,fraction=v/m.Volume(),guard_solids=len(nearby))
  rows.append(r);print(side,r,flush=True)
 (R/'lower-v9a-proof'/f'{side}-final-marker-guard.json').write_text(json.dumps(dict(side=side,solid_count=len(ss),rows=rows),indent=2))
 assert len(ss)==21 and all(abs(r['fraction']-1)<1e-6 and r['guard_solids']==1 for r in rows)
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('side',choices=['left','right']);run(a.parse_args().side)
