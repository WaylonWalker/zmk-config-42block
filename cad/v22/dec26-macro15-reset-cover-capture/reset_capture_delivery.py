from pathlib import Path
import json,cadquery as cq,sys
from raw_mesh_audit_vector import audit
R=Path(__file__).resolve().parent;D=R/'mechanical-assembly-review';P=D/'internal-m4-native-candidate';r={}
for n in ['reset-cover-positive-capture','reset-indexing-ear-screwless-holder']:
 a=cq.importers.importStep(str(P/(n+'.step'))).val();assert a.isValid()and len(a.Solids())==1
 f=P/(n+'-PRINT-REVIEW.stl');a.translate((0,0,2 if n=='reset-cover-positive-capture' else 0)).exportStl(str(f),.025,.1,relative=False);r[n]=audit(f);assert r[n]['topology_pass']
a=cq.importers.importStep(str(R/'narrow-merged/complete/reset_stem_placeholder-positive-REVIEW.step')).val();a.exportStl(str(P/'reset-stem-representative-REVIEW.stl'),.025,.1,relative=False)
(P/'print-audit.json').write_text(json.dumps(r,indent=2))
