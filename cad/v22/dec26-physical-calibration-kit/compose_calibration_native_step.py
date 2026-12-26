"""Optional real native multi-solid arranged STEP (five separate test bodies).
Individual actual source-generated STEP files are the precise editable shape
outputs; this assembly only rigidly locates print parts."""
from pathlib import Path
import cadquery as cq,json,itertools
R=Path(__file__).resolve().parent;S=R.parent;D=R/'output';P=D
def ld(path,shift):
 q=cq.importers.importStep(str(path)).val();assert q.isValid() and len(q.Solids())==1
 return q.translate(shift)
def save(name,items):
 a=[ld(p,s)for p,s in items];ov=[sum(x.Volume()for x in x.intersect(y).Solids())for x,y in itertools.combinations(a,2)];assert max(ov,default=0)<1e-6
 c=cq.Compound.makeCompound(a);assert c.isValid() and len(c.Solids())==len(a);cq.exporters.export(c,str(D/(name+'.step')))
 return dict(expected_solid_count=len(a),native_valid=c.isValid(),pairwise_overlap_mm3=ov,parts=[dict(name=p.name,translation_mm=s)for p,s in items])
r={}
r['primary']=save('START-HERE-native-fit-plate',[(D/'mx-native-V9a-production-coupon.step',(13,21,0)),(D/'m4-native-case-pilot.step',(41,9,0)),(D/'m4-native-plate-seat.step',(64,9,2)),(P/'gap-0p2-body.step',(48,31.5,0)),(P/'gap-0p2-support.step',(48,31.5,0))])
r['secondary']=save('SECOND-front-lap-fit-plate',[(D/'front-lap-center.step',(15,10,0)),(D/'front-lap-side.step',(43,10,0))])
(D/'native-print-plate-arrangements.json').write_text(json.dumps(r,indent=2));print(r,flush=True)
