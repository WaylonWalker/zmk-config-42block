from pathlib import Path
import sys,json,os
import cadquery as cq
from OCP.OSD import OSD_ThreadPool
OSD_ThreadPool.DefaultPool_s().SetNbDefaultThreadsToLaunch(1)
D=Path(os.environ['MATRIX_PROOF_OUTPUT']).resolve();A=D/'actual'
def ld(p):return cq.importers.importStep(str(p)).val()
def v(s):return sum(q.Volume()for q in s.Solids())
f=ld(D/'proof/field-crop.step')
for n in (sys.argv[1:] or [x+'-'+str(i) for x,k in [('row',3),('column',5)] for i in range(1,k+1)]):
 pieces=[ld(A/(n+'-guard.step')),ld(A/(n+'-splice-guard.step'))]
 if n.startswith('row'):pieces.append(ld(A/(n+'-diode-branch-access-guard.step')))
 t=cq.Compound.makeCompound(pieces);r=v(f.intersect(t));print(n,r,flush=True)
 (A/(n+'-field-audit.json')).write_text(json.dumps(dict(native_key_field_material_overlap_mm3=r,includes_source_row_diode_access_guards=n.startswith('row'),scope='Actual cold native key field y≥−44, guard+splice; no physical socket fitting'),indent=2))
