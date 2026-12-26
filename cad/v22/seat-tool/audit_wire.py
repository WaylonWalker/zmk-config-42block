import cadquery as cq,math,json
from pathlib import Path
r=cq.importers.importStep('key-tool-hot-swap.step').solids().val();a=cq.importers.importStep('wire-exit.step').solids().val();b=cq.importers.importStep('wire-exit-variant.step').solids().val();assert all(s.isValid() for s in [r,a,b])
# Generated local wire exit is compared against original full tool. Overlap in other tool
# features is intentional; this is containment and isolated exposed region fidelity.
exposed=cq.Solid.makeBox(5,6,9,cq.Vector(-2.5,8.6,-6.8));ref=r.intersect(exposed);can=a.intersect(exposed)
out={'generated_volume_mm3':a.Volume(),'analytic_volume_mm3':math.pi*1.5**2*(6+math.pi*2/2+3.5),'outside_original_tool_mm3':a.cut(r).Volume(),'exposed_region':'Y >=8.6, X ±2.5, Z -6.8..2.2; no base or side rail in this scope','exposed_generated_missing_mm3':ref.cut(can).Volume(),'exposed_generated_extra_mm3':can.cut(ref).Volume(),'parametric_radius_change':{'baseline':1.5,'variant':1.6,'variant_volume_mm3':b.Volume()},'physical_routing_status':'NOT_ROUTED'}
print(json.dumps(out,indent=2));Path('wire-exit-audit.json').write_text(json.dumps(out,indent=2)+'\n')
