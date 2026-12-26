import cadquery as cq,json
from pathlib import Path
r=cq.importers.importStep('key-tool-hot-swap.step').solids().val();a=cq.importers.importStep('native-negative-experiment.step').solids().val()
assert r.isValid() and a.isValid()
out={}
for name,box in [('entire',None),('lower',cq.Solid.makeBox(80,80,10.1,cq.Vector(-40,-40,-6.75))),('rail_and_core_region',cq.Solid.makeBox(80,80,6,cq.Vector(-40,-40,-3.3)))]:
 rr=r if box is None else r.intersect(box);aa=a if box is None else a.intersect(box)
 extra=aa.cut(rr);missing=rr.cut(aa);row={'volume_ref_mm3':rr.Volume(),'volume_candidate_mm3':aa.Volume(),'extra_mm3':extra.Volume(),'missing_mm3':missing.Volume()}
 row['symmetric_difference_pct']=100*(row['extra_mm3']+row['missing_mm3'])/row['volume_ref_mm3'];out[name]=row
 print(name,row,flush=True)
Path('native-negative-audit.json').write_text(json.dumps(out,indent=2)+'\n')
