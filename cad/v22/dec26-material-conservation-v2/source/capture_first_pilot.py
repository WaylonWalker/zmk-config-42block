"""Proposed capture successor, NOT executed here. One exact first pilot only.
Explicit approval and sole native CAD slot required. Does not issue trusted pin."""
import argparse,json
from pathlib import Path
import cadquery as cq
from capture_evidence import *
from raw_mesh_audit_vector import audit
from serial_ops import cut,intersect
from material_v2 import classify
P=argparse.ArgumentParser()
for n in ('before','reviewed-source','cutter','out'):P.add_argument('--'+n,type=Path,required=True)
P.add_argument('--execute-approved-single-capture',action='store_true',required=True)
def main():
    a=P.parse_args();O=a.out;O.mkdir(parents=True,exist_ok=False)
    require_hash(a.before,BASE_SHA);require_hash(a.reviewed_source,REVIEWED_SHA);require_hash(a.cutter,CUTTER_SHA)
    serial=Path(__file__).with_name('serial_ops.py');require_hash(serial,SERIAL_SHA)
    rt=runtime();must(rt['cadquery']=='2.7.0','wrong capture CAD kernel wrapper')
    U=cq.importers.importStep(str(a.before)).val();classify(U,single=True);check_bounds(bounds(U),WORLD_BOUNDS,'accepted native base')
    V=cq.Vector
    # Exact original reviewed source profile and clipping: original native serial
    # operation, no repair/clean/fuzzy change. Do not cut other three stations.
    pilot=cq.Workplane('XZ').polyline([tuple(x)for x in PROFILE]).close().revolve(360,(0,0),(0,1)).val()
    target=pilot.intersect(cq.Solid.makeBox(40,40,18,V(-20,-20,11))).translate((*POSE,0))
    tool=pilot.translate((*POSE,0))
    pre=intersect(U,target).Volume();before=U.Volume()
    C=cut(U,tool);classify(C,single=True);after=C.Volume();residual=intersect(C,target).Volume()
    d={'before_mm3':before,'expected_pre_mm3':pre,'after_mm3':after,'residual_mm3':residual,'removed_mm3':before-after,'delta_mm3':abs((before-after)-pre)}
    d['pass']=d['delta_mm3']<1e-5;validate_original_default(d)
    # Original failed default balance is recorded, not reclassified and not used
    # to authorize the candidate. This is diagnostic capture only, even if current
    # observed arithmetic differs. No remaining station, no trusted root pin.
    print('ORIGINAL IN-MEMORY DEFAULT',json.dumps(d),flush=True)
    BOUNDS=bounds(C);check_bounds(BOUNDS,WORLD_BOUNDS,'captured native world')
    step=O/'first-pilot-diagnostic.step';raw=O/'first-pilot-direct-PRINT-RAW-REVIEW.stl'
    cq.exporters.export(C,str(step));C.translate(tuple(PRINT_TRANSLATION)).exportStl(str(raw),.025,.1,relative=False)
    ar=audit(raw);identity=raw_identity(raw);check_bounds(identity['bounds_mm'],PRINT_BOUNDS,'original raw print')
    must(ar['topology_pass'],'original direct raw topology failed')
    record={'scope':'one first hidden M4 pilot diagnostic only','wrapper_version':WRAPPER_VERSION,'source_ref':SOURCE_REF,'runtime':rt,'producer_source_sha256':sha(Path(__file__)),'producer_dependency_sha256s':{n:sha(Path(__file__).with_name(n))for n in PRODUCER_DEPS},'before_step_sha256':sha(a.before),'reviewed_source_sha256':sha(a.reviewed_source),'serial_source_sha256':sha(serial),'generic_cutter_sha256':sha(a.cutter),'after_step_sha256':sha(step),'direct_raw_sha256':sha(raw),'units':UNITS,'fixed_source_pose':POSE,'source_pilot_profile':PROFILE,'print_translation_mm':PRINT_TRANSLATION,'original_native_default':d,'historical_default_failure':HISTORIC,'original_candidate_native_volume_mm3':after,'native_world_bounds_mm':BOUNDS,'raw_identity':identity,'original_direct_raw_topology':ar,'status':'diagnostic native capture only; no release or trusted pin'}
    log=O/'capture-log.json';log.write_text(json.dumps(record,indent=2)+'\n')
    manifest=dict(record,producer_log_sha256=sha(log));(O/'capture-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print('CAPTURE SAVED; root must independently pin source/artifacts/log',flush=True)
if __name__=='__main__':main()
