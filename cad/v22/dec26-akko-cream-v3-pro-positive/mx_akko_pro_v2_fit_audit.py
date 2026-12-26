'''Measured-photo positive only, compare both original and accepted native cutters. No edits to negative. Internal positive overlap reviewed separately, not proof of physical assembly.'''
from pathlib import Path
import cadquery as cq,json,itertools,sys
R=Path(__file__).resolve().parent;S=R.parent;P=R/'out/mx-akko-pro-v2';V=cq.Vector
load=lambda p:cq.importers.importStep(str(p)).val();vol=lambda q:sum(s.Volume(1e-8) for s in q.Solids())
parts=[(p.stem,load(p)) for p in sorted(P.glob('*.step')) if '-material-' not in p.name and p.stem!='mx-measured-assembly']
neg={'original':load(S/'negative-refinement/key-tool-hot-swap.step'),'native':load(S/'negative-refinement/v9-final-checkpoint/negative-0.05.step')}
stock=cq.Solid.makeBox(26,26,23,V(-13,-13,0));rows=[]
for k,p in parts:
 assert p.isValid();q=p.intersect(stock);r=dict(part=k,stock_overlap_mm3=vol(q),uncut_stock_mm3={n:vol(q.cut(s)) for n,s in neg.items()});rows.append(r);print(r,flush=True)
 (P/'fit-audit.json').write_text(json.dumps(dict(scope='provisional +5mm caliper zero, actual source datum, native positive vs unchanged actual original and V9a cutter; no physical fit claim',rows=rows),indent=2))
# The switch is a physical assembly, so genuine internal component collision matters. No hidden design claim.
internal=[]
for (a,p),(b,q) in itertools.combinations(parts,2):
 z=p.intersect(q);v=vol(z)
 if v>1e-7:row=dict(a=a,b=b,overlap_mm3=v,valid=z.isValid());internal.append(row);print('INTERNAL',row,flush=True)
(P/'positive-component-interference.json').write_text(json.dumps(dict(scope='review candidate, native component overlaps retained and disclosed',intersections=internal),indent=2))
sys.path.insert(0,str(S/'center-hardware'));from mesh_audit import mesh_audit
raw=[]
for p in sorted(P.glob('*.stl')):
 a=mesh_audit(p);a['file']=p.name;a['raw_closed_topology_no_faults']=not any(a[k] for k in ('degenerate','boundary_edges','nonmanifold_edges','winding_conflict_edges'));raw.append(a);print(a,flush=True)
(P/'raw-topology.json').write_text(json.dumps(raw,indent=2))
# Actual manufacturer-declared rigid housing travel screen, no spring model validity asserted.
stem=load(P/'box-cross-stem.step');housing={'lower':load(P/'yellow-bottom-molding.step'),'upper':load(P/'clear-amber-shell.step')};motion=[]
for travel in (0,.4125,.825,1.2375,1.65,2.0625,2.475,2.8875,3.3):
 q=stem.translate((0,0,-travel));row=dict(travel_mm=travel,hard_housing_overlap_mm3={n:vol(q.intersect(a)) for n,a in housing.items()});motion.append(row);print('TRAVEL',row,flush=True)
(P/'stem-travel-housing-audit.json').write_text(json.dumps(dict(scope='manufacturer 3.3mm stroke sampled every .4125mm in rigid housing; hidden spring and contact deflection not certified, physical fit unresolved',rows=motion),indent=2))
