'''Test only ring-up electrical pin-aligned possible orientations, native/owner cutter read-only.'''
from pathlib import Path
import cadquery as cq,json,math
R=Path(__file__).resolve().parent;S=R.parent
P=R/'out/socket-detail-v2';V=cq.Vector
load=lambda f:cq.importers.importStep(str(f)).val()
v=lambda q:sum(s.Volume(1e-8) for s in q.Solids())
parts=[(p.stem,load(p)) for p in sorted(P.glob('*.step')) if '-material-' not in p.name]
neg={'original':load(S/'negative-refinement/key-tool-hot-swap.step'),'native':load(S/'negative-refinement/v9-final-checkpoint/negative-0.05.step')}
stock=cq.Solid.makeBox(30,32,23,V(-15,-16,0));m=V((-3.81+2.54)/2,(2.54+5.08)/2,0)
result=[]
for angle in (0,180):
 for ztop in (2.55,2.95,3.35):
  z=ztop-(3-1.57);row=dict(pin_pair_orientation_deg=angle,ring_top_mm=ztop,source_z_motion_mm=z,parts=[])
  for name,s in parts:
   t=s.rotate(m,m+V(0,0,1),angle).translate(V(0,0,z)).intersect(stock)
   overlaps={k:v(t.cut(n)) for k,n in neg.items()} if v(t)>0 else {k:0 for k in neg}
   row['parts'].append(dict(part=name,uncut_stock_mm3=overlaps))
  row['total']={k:sum(p['uncut_stock_mm3'][k] for p in row['parts']) for k in neg};result.append(row);print(row,flush=True)
  (P/'physical-oriented-fit.json').write_text(json.dumps(dict(rows=result,scope='Both ring-up physical pin-pair aligned orientations (identity and A/B swap), ring top at lower/mid/upper contact relief Z2.55..3.35; reference and native unaltered, no core assumption.'),indent=2))
