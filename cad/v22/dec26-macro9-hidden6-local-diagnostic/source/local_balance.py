"""Diagnostic ONLY: exact same first source pilot on immutable accepted world-bay.
No remaining stations, no change to original 1e-5 balance threshold.
"""
import cadquery as cq
from pathlib import Path
import hashlib,json
from serial_ops import cut,intersect
V=cq.Vector;I=Path('input');O=Path('out');O.mkdir(exist_ok=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def valid(q,n):assert q.isValid() and len(q.Solids())==1,(n,q.isValid(),len(q.Solids()));return q
def vol(q,tol):return sum(s.Volume(tol) for s in q.Solids())
p=json.loads((I/'original-failure-audit.json').read_text())
f=I/'upper-world-bay.step'
assert sha(f)==p['source_hashes']['upper-world-bay.step']
assert sha(Path('source/hidden_station-reviewed.py'))==p['preflight']['reviewed_hidden_source_sha256']
old=p['hidden_cut']['stations'][0];assert old['xy']==[-38,34] and old['volume_balance_delta_mm3']>1e-5
r={'scope':'diagnostic first attempted hidden pilot only; no other stations or model release','threshold_mm3':1e-5,'input_sha256':sha(f),'reviewed_source_sha256':p['preflight']['reviewed_hidden_source_sha256'],'original_failure':old,'status':'diagnostic running'}
def save():(O/'local-balance-audit.json').write_text(json.dumps(r,indent=2)+'\n')
q=valid(cq.importers.importStep(str(f)).val(),'same world bay')
# EXACT reviewed profile r=2.8, z0=10.9, straight end=17.5, flat-tip .05, apex20.25.
pilot=valid(cq.Workplane('XZ').polyline([(0,10.9),(2.8,10.9),(2.8,17.5),(.05,17.5+2.8-.05),(0,17.5+2.8-.05)]).close().revolve(360,(0,0),(0,1)).val(),'same source pilot')
tool=pilot.translate((-38,34,0))
target=intersect(pilot,cq.Solid.makeBox(40,40,18,V(-20,-20,11))).translate((-38,34,0))
source_need=intersect(q,target)
res=valid(cut(q,tool),'same actual first native pilot')
r['replicated_default']={'pre':source_need.Volume(),'removed':q.Volume()-res.Volume(),'delta':abs(source_need.Volume()-(q.Volume()-res.Volume())),'pilot_residual':intersect(res,target).Volume()}
save();print('replicated original default',r['replicated_default'],flush=True)
# Crop contains entire tool bounds, plus >3 mm XY and >2 mm upper/lower margin.
crop=cq.Solid.makeBox(12,12,15,V(-44,28,9))
tb=tool.BoundingBox();cb=crop.BoundingBox();assert cb.xmin<tb.xmin and cb.xmax>tb.xmax and cb.ymin<tb.ymin and cb.ymax>tb.ymax and cb.zmin<tb.zmin and cb.zmax>tb.zmax
before=valid(intersect(q,crop),'actual localized before')
after=valid(intersect(res,crop),'actual localized after')
removed=cut(before,after);added=cut(after,before);expected=intersect(before,target)
excess=cut(removed,expected);missing=cut(expected,removed)
# All four localized actual signed BReps, integrated with tightening tolerance.
r['local_exact']={'crop_bounds':[cb.xmin,cb.xmax,cb.ymin,cb.ymax,cb.zmin,cb.zmax],'tool_bounds':[tb.xmin,tb.xmax,tb.ymin,tb.ymax,tb.zmin,tb.zmax],'removed_solids':len(removed.Solids()),'added_solids':len(added.Solids()),'excess_solids':len(excess.Solids()),'missing_solids':len(missing.Solids()),'integrations':[]}
for tol in [1e-7,1e-9,1e-11]:
    a,b,c,d=vol(removed,tol),vol(added,tol),vol(excess,tol),vol(missing,tol);ex=vol(expected,tol)
    item={'BRep_integration_relative_tolerance':tol,'actual_removed_mm3':a,'expected_mm3':ex,'volume_balance_delta_mm3':abs(a-ex),'added_mm3':b,'removed_outside_source_mm3':c,'missing_expected_mm3':d,'local_before_minus_after_mm3':vol(before,tol)-vol(after,tol)}
    r['local_exact']['integrations'].append(item);save();print('LOCAL SIGNED MATERIAL',item,flush=True)
# Whole-shape integration as separate diagnostic (not the source acceptance gate).
r['whole_adaptive']=[]
for tol in [1e-7,1e-9,1e-11]:
    a=vol(q,tol)-vol(res,tol);b=vol(source_need,tol);r['whole_adaptive'].append({'BRep_integration_relative_tolerance':tol,'whole_difference_mm3':a,'expected_mm3':b,'delta_mm3':abs(a-b)});save();print('WHOLE ADAPTIVE',r['whole_adaptive'][-1],flush=True)
assert all(max(v['volume_balance_delta_mm3'],v['added_mm3'],v['removed_outside_source_mm3'],v['missing_expected_mm3'])<1e-5 for v in r['local_exact']['integrations'])
# Export only localized signed diagnostic witnesses, NEVER source body with pilot.
for name,z in [('local-actual-removed',removed),('local-expected-removed',expected)]:
    if z.Solids():cq.exporters.export(z,str(O/(name+'.step')))
r['status']='localized signed material conservation diagnostic PASS with unchanged threshold; original whole default gate FAIL preserved; no candidate release'
save();print('LOCAL DIAGNOSTIC PASS',flush=True)
