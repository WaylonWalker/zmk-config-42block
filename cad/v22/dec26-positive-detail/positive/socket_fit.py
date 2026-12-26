"""Exact kernel overlap audit, intact V9a vs hypothetical removal of native retained core.
No cutter or release body modification. User has not approved core removal; physical intention unresolved.
"""
from pathlib import Path
import cadquery as cq,sys,json
R=Path(__file__).resolve().parent;S=R.parent
native=S/'negative-refinement/v9-final-checkpoint';sys.path.insert(0,str(native))
from socket_junctions_v5 import build_inner_blend
def load(p):s=cq.importers.importStep(str(p)).val();assert s.isValid();return s
def volume(s):return sum(x.Volume() for x in s.Solids())
coupon=load(native/'coupon-0.05.step')
core=build_inner_blend()
# Hypothetical removal of native retained core only, diagnostic geometry never becomes generated body.
remaining=coupon.cut(core).clean();assert remaining.isValid()
print('hypothetic core material removed',volume(coupon)-volume(remaining),flush=True)
rows=[]
old=sorted(p for p in (R/'out').glob('durock-socket-*.step') if '-material-' not in p.name)
new=sorted(p for p in (R/'out/socket-refined').glob('*.step') if '-material-' not in p.name)
for partpaths,version in [(old,'archive-v17'),(new,'refined-positive')]:
 for p in partpaths:
  s=load(p).translate((0,0,1.8))
  a=volume(coupon.intersect(s));b=volume(remaining.intersect(s))
  row=dict(version=version,part=p.stem,as_printed_overlap_mm3=a,hypothetical_post_core_removal_overlap_mm3=b)
  rows.append(row);print(row,flush=True)
  (R/'out/socket-fit-comparison.json').write_text(json.dumps(dict(core_removal_diagnostic_mm3=volume(coupon)-volume(remaining),rows=rows,warning='hypothetical core removal only; no owner approval, no modifying canonical V9a cutter, no physical fit claim'),indent=2))
