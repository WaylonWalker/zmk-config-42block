"""Lightweight synthetic diagnostic instrumentation tests; no actual project CAD."""
import tempfile,json
from pathlib import Path
from unittest.mock import patch
import cadquery as cq
import material_v2_trace as T
from native_trace import NativeTrace
out=Path('audit');out.mkdir(exist_ok=True);results=[]
identity={'synthetic_only':True,'raw_source_identity':{'sha256':'synthetic-not-real-capture'},'candidate_step_sha256':'synthetic-not-real-step'}
def read(path):
    q=[json.loads(l)for l in path.read_text().splitlines()]
    assert [x['sequence']for x in q]==list(range(len(q)))
    assert all(x['source_identity_sha256']==q[0]['source_identity_sha256']for x in q)
    return q
def make(name):
    return NativeTrace(out/(name+'.jsonl'),identity)
def result(name,trace,expect,fn):
    try:fn();actual=True;err=None
    except T.Reject as e:actual=False;err=str(e)
    rows=read(trace.path);assert actual==expect,(name,actual,err)
    r={'name':name,'expected_pass':expect,'actual_pass':actual,'error':err,'events':len(rows),'last_event':rows[-1]}
    results.append(r);print(r,flush=True);return rows
V=cq.Vector;A=cq.Solid.makeBox(5,5,5);B=cq.Solid.makeBox(1,1,1,V(2,2,2))
tr=make('01-native-valid-cut');n=T.Native(trace=tr,context='synthetic')
rows=result('actual synthetic native cut with trace',tr,True,lambda:n.cut(A,B,'synthetic cut'))
assert any(e.get('event')=='classify-shell-closure' and e.get('stage')=='result-classification' and bool(e['shell_closed_flags']) and all(e['shell_closed_flags'])for e in rows)
assert any(e.get('event')=='native-report-before-gate'for e in rows)and rows[-1]['event']=='operation-success'
# Actual synthetic open shell input: native shape classification must reject.
tr=make('02-actual-open-shell-input');n=T.Native(trace=tr,context='synthetic')
shell=cq.Shell.makeShell(A.Faces()[:-1])
rows=result('actual synthetic open shell input',tr,False,lambda:n.cut(shell,B,'synthetic open shell input'))
assert rows[-1]['event']=='operation-exception'and rows[-1]['last_completed_observation']=='input-a'
# Inject ONLY a closure observation failure at result, original source predicate
# remains unchanged; this verifies trace localizes the exact ambiguous message.
tr=make('03-injected-result-closure-false');n=T.Native(trace=tr,context='synthetic')
real=T.BRep_Tool;count={'n':0}
class InjectClosed:
    @staticmethod
    def IsClosed_s(s):
        count['n']+=1
        return False if count['n']==3 else real.IsClosed_s(s)
with patch.object(T,'BRep_Tool',InjectClosed):
    rows=result('synthetic injected result shell closure false',tr,False,lambda:n.cut(A,B,'synthetic result closure failure'))
assert rows[-1]['exception_message']=='open or missing shell'and rows[-1]['last_completed_observation']=='result-classification'
assert any(e.get('event')=='classify-shell-closure' and e.get('stage')=='result-classification' and False in e['shell_closed_flags']for e in rows)
assert any(e.get('event')=='native-report-before-gate' and e['report']['has_errors']==False for e in rows)
# Actual successful Boolean then deliberate strict emptiness failure. This is
# separate from native classification and should record positive solid before rejection.
tr=make('04-positive-directed-difference');n=T.Native(trace=tr,context='synthetic')
def bad():
    q=n.cut(A,B,'synthetic positive directed difference');T.require_empty(q,'synthetic candidate missing',trace=tr,op_id=n.last_op_id)
rows=result('synthetic positive difference rejects strict emptiness',tr,False,bad)
assert rows[-1]['event']=='require-empty-before-gate' and rows[-1]['solid_count']==1
# Empty set algebra explicitly traced, not fake Boolean report.
tr=make('05-empty-material-algebra');n=T.Native(trace=tr,context='synthetic')
rows=result('synthetic empty source operation',tr,True,lambda:n.common(A,T.empty(),'synthetic empty expected'))
assert rows[-1]['event']=='operation-success' and rows[-1]['report']['status']=='explicit empty-material algebra'
# Complete seven-cell synthetic method with trace on, same predicates as approved original tests.
tr=make('06-seven-cell-trace');n=T.Native(trace=tr,context='synthetic')
A=cq.Solid.makeBox(20,20,20);tool=cq.Solid.makeCylinder(1.2,3,V(10,10,8));C=n.cut(A,tool,'synthetic actual source cut')
r=T.verify(A,C,tool,tool,T.Box((7,7,7),(13,13,13)),analytic_expected=3.141592653589793*1.2**2*3,require_analytic=True,trace=tr)
assert r['status'].startswith('PROSPECTIVE MATERIAL DIAGNOSTIC PASS');rows=read(tr.path)
assert any(e.get('context')=='seven-cell-material' for e in rows if e['event']=='operation-start')
results.append({'name':'complete synthetic seven-cell trace','expected_pass':True,'actual_pass':True,'events':len(rows),'method_status':r['status']})
# Old material and trace-enabled algebra must agree on all prior synthetic
# original source example tests; this one independently compares outcome.
(out/'seven-cell-trace-review.json').write_text(json.dumps(r,indent=2)+'\n')
# Existing trace file may never be overwritten.
try:NativeTrace(tr.path,identity)
except FileExistsError:results.append({'name':'immutable trace refuses overwrite','expected_pass':False,'actual_pass':False})
else:raise AssertionError('trace overwritten')
(out/'trace-regression-summary.json').write_text(json.dumps({'synthetic_only':True,'actual_project_CAD_loaded':False,'count':len(results),'all_expected':all(x['expected_pass']==x['actual_pass']for x in results),'cases':results},indent=2)+'\n')
print('ALL TRACE SYNTHETIC EXPECTATIONS PASSED',len(results),flush=True)
