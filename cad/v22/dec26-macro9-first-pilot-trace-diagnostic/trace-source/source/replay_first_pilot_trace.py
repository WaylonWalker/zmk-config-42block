"""Explicit future actual first-pilot diagnostic ONLY, after independent approval.
Never produces or releases a candidate. Requires separately captured original native
producer STEP/direct raw and exact source/artifact manifest. No default execution.
"""
import argparse,json,math
from pathlib import Path
import cadquery as cq
from material_v2_trace import *
from native_trace import NativeTrace,VERSION as TRACE_VERSION
from raw_mesh_audit_vector import audit
from capture_evidence import *
from serial_ops import intersect as original_common
BASE_SHA='1e9abc9ec270aabad1375e8ab9274793933b4318d446fe6ecc1d2d18b3650fa6'
Cutter_SHA='e831de56b74287bd972920415a01c3029bfac42a610eae381ce4b158ed915319'
Reviewed_SHA='878285c498f45c6c805a1fe62d980e96ceddab52af1edfcaac42b753942260a7'
P=argparse.ArgumentParser()
for n in ('before','after','direct-raw','cutter','reviewed-source','producer-manifest','producer-source','producer-log','trusted-capture','out'):
    P.add_argument('--'+n,type=Path,required=True)
P.add_argument('--trusted-capture-sha',required=True)
P.add_argument('--execute-reviewed-diagnostic',action='store_true',required=True)
args=P.parse_args();O=args.out;O.mkdir(parents=True,exist_ok=True)
trace=None;N=None
r={'method_version':VERSION,'trace_version':TRACE_VERSION,'scope':'future first hidden pilot diagnostic only; no geometry candidate production, no release','status':'INCOMPLETE','wrapper_version':WRAPPER_VERSION,'original_default_failure_must_remain':True}
def save():(O/'actual-first-pilot-prospective-review.json').write_text(json.dumps(r,indent=2)+'\n')
try:
    rt=runtime();must(rt['cadquery']=='2.7.0','unexpected kernel wrapper')
    m,binding=verify_trust(trusted_path=args.trusted_capture,trusted_sha=args.trusted_capture_sha,manifest_path=args.producer_manifest,producer_source=args.producer_source,producer_log=args.producer_log,before=args.before,after=args.after,direct_raw=args.direct_raw,reviewed_source=args.reviewed_source,serial_source=Path(__file__).with_name('serial_ops.py'),cutter=args.cutter,runtime_actual=rt)
    r['original_in_memory_capture_evidence']=binding;save()
    trace=NativeTrace(O/'native-op-trace.jsonl',{'source_ref':m['source_ref'],'trusted_pin_sha256':binding['trusted_pin_sha256'],'capture_manifest_sha256':binding['capture_manifest_sha256'],'producer_source_sha256':binding['producer_source_sha256'],'before_step_sha256':m['before_step_sha256'],'after_step_sha256':m['after_step_sha256'],'generic_cutter_sha256':m['generic_cutter_sha256'],'original_direct_raw_identity':binding['original_direct_raw_identity'],'runtime':binding['runtime'],'diagnostic_wrapper_sha256':digest(Path(__file__)),'trace_material_source_sha256':digest(Path(__file__).with_name('material_v2_trace.py')),'trace_sink_source_sha256':digest(Path(__file__).with_name('native_trace.py'))})
    direct=audit(args.direct_raw);must(direct['topology_pass'] and direct==m['original_direct_raw_topology'],'original direct raw topology mismatch')
    B=cq.importers.importStep(str(args.before)).val();C=cq.importers.importStep(str(args.after)).val();classify(B,single=True,trace=trace,stage='artifact-before-STEP');classify(C,single=True,trace=trace,stage='artifact-after-STEP')
    check_bounds(bounds(B),WORLD_BOUNDS,'accepted before STEP world');check_bounds(bounds(C),WORLD_BOUNDS,'candidate after STEP world')
    must(abs(C.Volume()-m['original_candidate_native_volume_mm3'])<ABS_LIMIT,'candidate original native STEP roundtrip volume mismatch')
    rstl=O/'candidate-reload-PRINT-RAW-REVIEW.stl';C.translate(tuple(PRINT_TRANSLATION)).exportStl(str(rstl),.025,.1,relative=False);rr=audit(rstl);must(rr['topology_pass'],'candidate STEP reload raw failure')
    reload_identity=raw_identity(rstl);check_bounds(reload_identity['bounds_mm'],PRINT_BOUNDS,'STEP reload raw print pose')
    check_bounds(reload_identity['bounds_mm'],binding['original_direct_raw_identity']['bounds_mm'],'direct vs reload print bounds')
    r['artifact_gate']={'original_direct_raw':direct,'candidate_STEP_reload_raw':rr,'candidate_STEP_reload_identity':reload_identity,'step_reload_volume_delta_mm3':abs(C.Volume()-m['original_candidate_native_volume_mm3']),'distinction':'original in-memory source candidate direct STL captured and pinned independently; candidate STEP reimport and fresh raw triangulation are separate. Canonical raw hash may differ across tessellation; neither topology nor canonical equality proves material or self-intersection free.'}
    save();trace.emit('artifact-gate-complete',stage='before-source-replay',artifact_gate=r['artifact_gate'])
    # Source exact reviewed first station profile, unchanged geometry and clipping.
    V=cq.Vector;N=Native(trace=trace,context='source-directed-replay')
    pilot=cq.Workplane('XZ').polyline([(0,10.9),(2.8,10.9),(2.8,17.5),(.05,20.25),(0,20.25)]).close().revolve(360,(0,0),(0,1)).val()
    tool=pilot.translate((-38,34,0))
    target=N.common(pilot,cq.Solid.makeBox(40,40,18,V(-20,-20,11)),'original source target clip').translate((-38,34,0))
    # Independently report-aware direct native replay, compare signed AFTER sets.
    replay=N.cut(B,tool,'same original first pilot direct report-aware replay')
    missing=N.cut(replay,C,'candidate missing direct replay');require_empty(missing,'candidate missing direct replay',trace=trace,op_id=N.last_op_id)
    excess=N.cut(C,replay,'candidate excess over direct replay');require_empty(excess,'candidate excess over direct replay',trace=trace,op_id=N.last_op_id)
    r['source_boolean_replay']={'scope':'direct report-aware replay from imported accepted before STEP; directed comparison to captured after STEP reload, NOT original in-memory capture','operations':N.reports}
    default_pilot=original_common(C,target).Volume();adaptive_pilot=measure(N.common(C,target,'candidate adaptive pilot residual'),EPS[-1],True)['mass_mm3']
    r['pilot_original_and_adaptive']=guard_evidence(default_pilot,adaptive_pilot,'pilot');save();both_guard(default_pilot,adaptive_pilot,'pilot')
    # Exact analytic expected provided only if actual target fully contained, as verified by method.
    analytic=math.pi*2.8**2*6.5+math.pi*2.75*(2.8**2+2.8*.05+.05**2)/3
    r['material']=verify(B,C,tool,target,Box((-44,28,9),(-32,40,24)),D=domain(B,C,margin=5),analytic_expected=analytic,require_analytic=True,trace=trace)
    save();must(r['material']['status'].startswith('PROSPECTIVE MATERIAL DIAGNOSTIC PASS'),'prospective material gate did not pass')
    # Independently recompute all source key gates on final actual reloaded shape.
    neg=cq.importers.importStep(str(args.cutter)).val();classify(neg,single=True)
    must(abs(neg.Volume()-9998.614783565328)<ABS_LIMIT,'source cutter nominal volume mismatch')
    marks=[];res=[];e=math.pi*.025**2*.5
    r['source_key_guards']={'markers_expected_mm3':e,'markers':marks,'residuals':res,'original_default_semantics':'serial_ops.intersect(...).Volume() unchanged; supplemented by direct report-aware adaptive measure'}
    for x in [-10,9,28]:
        for y in [-19,0,19]:
            mark=cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,13.2))
            for name,q in [('before',B),('after',C)]:
                v0=original_common(q,mark).Volume();v=measure(N.common(q,mark,f'{name} adaptive source marker {(x,y)}'),EPS[-1],True)['mass_mm3']
                marks.append({'shape':name,'xy':[x,y],**guard_evidence(v0,v,'marker',e)});save();both_guard(v0,v,'marker',e)
                tool_k=neg.translate((x,y,11));z0=original_common(q,tool_k).Volume();z=measure(N.common(q,tool_k,f'{name} adaptive source cavity {(x,y)}'),EPS[-1],True)['mass_mm3']
                res.append({'shape':name,'xy':[x,y],**guard_evidence(z0,z,'cavity')});save();both_guard(z0,z,'cavity')
    r['source_key_guards']={'markers_expected_mm3':e,'markers':marks,'residuals':res,'original_default_semantics':'serial_ops.intersect(...).Volume() unchanged; supplemented by direct report-aware adaptive measure'}
    # Station-specific exact native hardware/wall/support guards remain independent
    # and must be run by reviewed hidden_world source on the actual candidate.
    r['status']='PROSPECTIVE FIRST-PILOT MATERIAL/KEY/RAW DIAGNOSTIC PASS; ORIGINAL DEFAULT REPORTED SEPARATELY; HARDWARE/STATION/PHYSICAL/RELEASE GATES PENDING'
except Exception as e:
    r['status']='FAIL CLOSED';r['failure']=f'{type(e).__name__}: {e}'
    if N is not None:r['source_boolean_replay_partial_reports']=N.reports
    if trace is not None:trace.emit('replay-failed-closed',N.last_op_id if N is not None else None,'wrapper-exception',exception_type=type(e).__name__,exception_message=str(e))
finally:save()
print(r['status'],flush=True)
if r['status']=='FAIL CLOSED':raise SystemExit(1)
