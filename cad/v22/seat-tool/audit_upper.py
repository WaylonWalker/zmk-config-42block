"""Exact Boolean volume audit against original in explicit upper-seat scope."""
import cadquery as cq,json
from pathlib import Path
from OCP.BRepCheck import BRepCheck_Analyzer
ref=cq.importers.importStep('key-tool-hot-swap.step').solids().val()
a=cq.importers.importStep('seat-upper-v22.step').solids().val();b=cq.importers.importStep('seat-upper-wider.step').solids().val()
assert a.isValid() and b.isValid()
print('reference validity',ref.isValid(),flush=True)
# At z<=6 the original has a separate side rail and blended web. Clip to central
# seat envelope (x/y +/-7.30) which contains the 14.5 mm seat, but not that rail/web.
# Higher than 6 the side rail ends, so evaluate complete broad keycap clearance.
lo=cq.Solid.makeBox(14.6,14.6,6-3.35,cq.Vector(-7.3,-7.3,3.35))
hi=cq.Solid.makeBox(24,24,28.35-6,cq.Vector(-12,-12,6))
r=ref.intersect(lo).fuse(ref.intersect(hi)).clean()
assert r.isValid() and len(r.Solids())==1
print('scope ready',flush=True)
extra=a.cut(r).Volume();missing=r.cut(a).Volume()
def measure(s,z):
 # binary search positive X boundary at y=0 in straight planar side section
 lo,hi=0,12
 for _ in range(40):
  x=(lo+hi)/2
  if s.isInside(cq.Vector(x,0,z),1e-7):lo=x
  else:hi=x
 return lo+hi
res={'reference_valid':True,'scope':'Z 3.35..6, central ±7.30 mm XY; Z 6..28.35 full ±12mm XY; lower socket, rail/web excluded explicitly','reference_scoped_volume_mm3':r.Volume(),'candidate_volume_mm3':a.Volume(),'extra_mm3':extra,'missing_mm3':missing,'relative_symmetric_difference_pct':100*(extra+missing)/r.Volume(),'baseline_widths_mm':{'switch':measure(a,5),'clip':measure(a,8)},'variant_widths_mm':{'switch':measure(b,5),'clip':measure(b,8)},'geometry':'no imports inside generator; exact original reference used for audit only'}
print(json.dumps(res,indent=2));Path('upper-seat-audit.json').write_text(json.dumps(res,indent=2)+'\n')
