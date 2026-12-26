"""Read-only benchmark against original STEP solids 10/3; never production operand."""
import cadquery as cq,json,sys
from pathlib import Path
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut
from plate_boss import build,Plate,Boss,positive,original_hole
r=cq.importers.importStep(sys.argv[1]).solids().vals()
def diff(a,b):return a._bool_op((a,),(b,),BRepAlgoAPI_Cut(),parallel=False)
out=[]
for i,idx in [(0,10),(1,3)]:
 s=cq.importers.importStep('out-clips/plate-%s.step'%i).solids().val();a=r[idx];missing=diff(a,s);extra=diff(s,a);q=dict(plate=i,source_idx=idx,native_volume=s.Volume(),source_volume=a.Volume(),missing_mm3=missing.Volume(),extra_mm3=extra.Volume(),unsigned_pct=100*(missing.Volume()+extra.Volume())/a.Volume(),native_valid=s.isValid(),missing_valid=missing.isValid(),extra_valid=extra.isValid());out.append(q);print(q,flush=True)
Path('plate-clips-audit.json').write_text(json.dumps(out,indent=2))
