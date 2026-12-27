"""Synthetic only: no actual Macro9 geometry is opened."""
from pathlib import Path
import json,math,tempfile
import cadquery as cq
from material_v2_trace import *
V=cq.Vector
out=Path('audit');out.mkdir(exist_ok=True)
results=[]
def case(name,before,after,tool,target,K,expected_pass,**kw):
    r=verify(before,after,tool,target,K,**kw)
    ok=r['status'].startswith('PROSPECTIVE MATERIAL DIAGNOSTIC PASS')
    item={'name':name,'expected_pass':expected_pass,'actual_pass':ok,'status':r['status'],'failure':r.get('failure'),'operations':len(r['operations'])}
    results.append(item);print(item,flush=True)
    (out/(name+'.json')).write_text(json.dumps(r,indent=2)+'\n')
    assert ok==expected_pass,item
def rejection(name,func):
    try:func()
    except Reject as e:results.append({'name':name,'expected_pass':False,'actual_pass':False,'failure':str(e)});print(results[-1],flush=True);return
    raise AssertionError(name+' unexpectedly accepted')
N=Native();B=cq.Solid.makeBox(20,20,20);K=Box((7,7,7),(13,13,13));D=domain(B,B)
# Fully-contained native cylinder + true tapered frustum with an explicit analytic volume.
tool=cq.Workplane('XZ').polyline([(0,8),(1.2,8),(1.2,10),(.1,11.1),(0,11.1)]).close().revolve(360,(0,0),(0,1)).val().translate((10,10,0))
anal=math.pi*1.2**2*2+math.pi*1.1*(1.2**2+1.2*.1+.1**2)/3
C=N.cut(B,tool,'synthetic intended')
case('01-intended-native-frustum',B,C,tool,tool,K,True,analytic_expected=anal,require_analytic=True)
# Positives in shifted coordinates and a genuinely source-trimmed curved target.
off=(100,-44,11)
Bs=B.translate(off);Cs=C.translate(off);Ts=tool.translate(off)
Ks=Box(tuple(a+b for a,b in zip(K.lo,off)),tuple(a+b for a,b in zip(K.hi,off)))
case('01b-shifted-native-frustum',Bs,Cs,Ts,Ts,Ks,True,analytic_expected=anal,require_analytic=True)
# Native half-cylinder crossing stock exterior x=0. Explicit source target is
# trimmed half-cylinder, independently known half of circular area * height.
cross=cq.Solid.makeCylinder(1.2,3,V(0,10,8))
half=N.common(cross,cq.Solid.makeBox(2,4,5,V(0,8,7)),'synthetic source half trim')
Ccross=N.cut(B,cross,'synthetic curved exterior notch')
Kcross=Box((-1.8,7,7),(3,13,12))
case('01c-trimmed-curved-half-cylinder',B,Ccross,cross,half,Kcross,True,analytic_expected=.5*math.pi*1.2**2*3,require_analytic=True)
case('01d-wrong-analytic-witness',B,Ccross,cross,half,Kcross,False,analytic_expected=math.pi*1.2**2*3,require_analytic=True)
# Identical solid with target completely in an already existing void (empty E).
case('02-identical-empty-target',C,C,tool,tool,K,True)
# Marker-shaped retained source material omitted by wrong cutter.
# Marker is attached to original base below z8; expected cutter excludes it.
keep=cq.Solid.makeCylinder(.025,.5,V(10,10,8))
marked_tool=N.cut(tool,keep,'synthetic marker-preserving source')
case('02b-omitted-source-marker',B,C,marked_tool,marked_tool,K,False)
# Tiny omitted cutter material below pilot residual threshold still rejected
# by actual positive missing signed solid, not masked by scalar pilot tolerance.
tiny=cq.Solid.makeBox(.008,.008,.008,V(10,10,8))
under_tool=N.cut(tool,tiny,'synthetic tiny missed cutter tip')
under=N.cut(B,under_tool,'synthetic tiny missed material')
classify(under,single=True)
case('02c-tiny-missed-material-below-residual-limit',B,under,tool,tool,K,False)
# Missing tool cut; wrong translated equal-volume cut; offsetting addition/removal.
case('03-missed-material',B,B,tool,tool,K,False)
wrong=tool.translate((.55,0,0));wrongC=N.cut(B,wrong,'synthetic shifted')
case('04-shifted-same-volume',B,wrongC,tool,tool,K,False)
# Tiny extra/subtracted material in EACH of six mutually exclusive exterior slabs.
# 0.015^3=3.375e-6 < absolute gate yet an unintended positive solid must be rejected.
rem=[(2,10,10),(17,10,10),(10,2,10),(10,17,10),(10,10,2),(10,10,17)]
plus=[(-.0075,10,10),(19.9925,10,10),(10,-.0075,10),(10,19.9925,10),(10,10,-.0075),(10,10,19.9925)]
slabs=['x-low','x-high','y-low','y-high','z-low','z-high']
for i,(name,xyz) in enumerate(zip(slabs,rem)):
    a=cq.Solid.makeBox(.015,.015,.015,V(*xyz));bad=N.cut(C,a,'synthetic exterior remove')
    classify(bad,single=True);case(f'05{i}-outside-remove-{name}',B,bad,tool,tool,K,False)
for i,(name,xyz) in enumerate(zip(slabs,plus)):
    a=cq.Solid.makeBox(.015,.015,.015,V(*xyz));bad=N.fuse(C,a,'synthetic exterior add')
    classify(bad,single=True);case(f'06{i}-outside-add-{name}',B,bad,tool,tool,K,False)
# Explicit equal-volume material swap, in separate exterior cells.
a=cq.Solid.makeBox(.02,.02,.02,V(2,10,10));b=cq.Solid.makeBox(.04,.02,.02,V(-.02,10,10))
swap=N.fuse(N.cut(C,a,'swap remove'),b,'swap add');classify(swap,single=True)
case('07-offsetting-add-remove',B,swap,tool,tool,K,False)
# Within crop but outside expected target.
outside= cq.Solid.makeBox(.02,.02,.02,V(12,12,12))
bad=N.cut(C,outside,'local outside remove');case('08-local-excess',B,bad,tool,tool,K,False)
# Explicit target mismatch beyond source, reject instead of rationalizing.
target=tool.translate((.2,0,0));case('09-target-outside-source',B,C,tool,target,K,False)
# Geometry/partition/errors fail closed, no CAD source needed.
case('10-invalid-open-face',B.Faces()[0],C,tool,tool,K,False)
multi=cq.Compound.makeCompound([B,cq.Solid.makeBox(1,1,1,V(30,30,30))]);case('11-multisolid',multi,C,tool,tool,K,False)
case('12-crop-omits-tool',B,C,tool,tool,Box((9.5,9.5,9.5),(13,13,13)),False)
rejection('13-partition-gap',lambda:check_partition(D,K,[(n,Box((c.lo[0]+.1,c.lo[1],c.lo[2]),c.hi) if n=='x-low' else c) for n,c in seven(D,K)]))
rejection('14-partition-overlap',lambda:check_partition(D,K,[(n,Box(c.lo,(c.hi[0]+.1,c.hi[1],c.hi[2])) if n=='x-low' else c) for n,c in seven(D,K)]))
rejection('15-nonfinite-mass',lambda:validate_mass(float('nan'),0,1e-9,True))
rejection('16-negative-estimate',lambda:validate_mass(1,-1e-10,1e-9,True))
rejection('17-unreasonable-estimate',lambda:validate_mass(1,1.,1e-9,True))
rejection('18-nonfinite-estimate',lambda:validate_mass(1,float('inf'),1e-9,True))
rejection('19-error-report',lambda:validate_report({'completed':True,'has_errors':True,'has_warnings':False,'alarms':0,'failures':1,'warning_count':0}))
rejection('20-warning-report',lambda:validate_report({'completed':True,'has_errors':False,'has_warnings':True,'alarms':0,'failures':0,'warning_count':1}))
# Actual direct OCCT report from invalid operation, distinct from unit injected report.
from OCP.BOPAlgo import BOPAlgo_BOP,BOPAlgo_Operation
from OCP.Message import Message_Gravity
bad=BOPAlgo_BOP();bad.SetOperation(BOPAlgo_Operation.BOPAlgo_CUT);bad.Perform();br=bad.GetReport()
actual_bad={'completed':True,'has_errors':bad.HasErrors(),'has_warnings':bad.HasWarnings(),'alarms':br.GetAlerts(Message_Gravity.Message_Alarm).Extent(),'failures':br.GetAlerts(Message_Gravity.Message_Fail).Extent(),'warning_count':br.GetAlerts(Message_Gravity.Message_Warning).Extent()}
(out/'actual-invalid-occt-report.json').write_text(json.dumps(actual_bad,indent=2)+'\n')
assert actual_bad['has_errors']
rejection('20b-actual-invalid-occt-report',lambda:validate_report(actual_bad))
rejection('21-incomplete-report',lambda:validate_report({'completed':False,'has_errors':False,'has_warnings':False,'alarms':0,'failures':0,'warning_count':0}))
rejection('22-aggregate-budget',lambda:aggregate_deviations([4e-6,4e-6,4e-6]))
rows=[{'eps':e,'delta_mm3':1e-6,'signed_delta_mm3':1e-6,'abs_estimate_sum_mm3':1} for e in EPS]
rejection('23-error-budget',lambda:convergence(rows))
rows=[{'eps':e,'delta_mm3':9e-6,'signed_delta_mm3':(-1 if i==1 else 1)*9e-6,'abs_estimate_sum_mm3':0}for i,e in enumerate(EPS)]
rejection('24-convergence-instability',lambda:convergence(rows))
rows=[{'eps':e,'delta_mm3':(2e-5 if i==1 else 1e-8),'signed_delta_mm3':(2e-5 if i==1 else 1e-8),'abs_estimate_sum_mm3':0}for i,e in enumerate(EPS)]
rejection('25-not-cherry-pick-tight-precision',lambda:convergence(rows))
with tempfile.TemporaryDirectory() as d:
    f=Path(d)/'synthetic';f.write_text('sample')
    rejection('26-wrong-hash',lambda:require_hash(f,'0'*64))
(out/'synthetic-regression-summary.json').write_text(json.dumps({'version':VERSION,'synthetic_only':True,'cases':results,'count':len(results),'all_expected':all(x['actual_pass']==x['expected_pass']for x in results)},indent=2)+'\n')
print('ALL SYNTHETIC EXPECTATIONS PASSED',len(results),flush=True)
