"""Separate prospective R01 archived/native source material comparison.
Reference STEP is comparison-only, never used to generate the new coupon.
No execution has been performed. Native --execute needs independent approval.
"""
from pathlib import Path
import argparse,hashlib,json,math,sys,subprocess,importlib.util
guard_file=Path(__file__).resolve().with_name('runtime_guard.py');sp=importlib.util.spec_from_file_location('reviewed_runtime_guard',guard_file);guard=importlib.util.module_from_spec(sp);sp.loader.exec_module(guard)
checkout_guard=guard.checkout_guard;runtime_gate=guard.runtime_gate;disjoint_output=guard.disjoint_output;need=guard.need;sha=guard.sha
P=Path;HERE=P(__file__).resolve().parent
SOURCE='cad/v22/dec25-swarm/case-full-42/lower-v9a'
MATERIAL='cad/v22/dec26-material-conservation-v2/source/material_v2.py'
def read(p):return json.loads(P(p).read_bytes())
def git(repo,*a):return subprocess.check_output(['git','-C',str(repo),*a],text=True).strip()
def plan(repo,ref,original):
 r=read(HERE/'r01-source-recovery.json');pin=r['original_members']['output/mx-native-V9a-production-coupon.step']['sha256']
 need(sha(original)==pin,'archive R01 STEP SHA mismatch')
 need(git(repo,'rev-parse',ref+'^{commit}')==ref,'exact source commit required')
 for n,d in r['nine_matching_source_modules'].items():
  need(git(repo,'rev-parse',ref+':'+d['current_source_path'])==d['git_blob_sha'],'current named source differs '+n)
 return {'status':'not_executed','actual_original_sha256':pin,'source_ref':ref,'nine_source_blobs':r['nine_matching_source_modules'],'scope':'actual archive original comparison only; no donor construction; no label, no reservation; expected both directed native differences zero'}
def execute(repo,ref,original,out):
 runtime_gate(read(HERE/'runtime-reviewed-candidate.json'));checkout_guard(repo,ref)
 need(HERE==(P(repo)/'cad/v22/dec26-permanent-label-producer').resolve(),'execute only reviewed committed comparator checkout')
 for name in ('reference_compare.py','runtime_guard.py','runtime-reviewed-candidate.json','r01-source-recovery.json'):
  b=(HERE/name).read_bytes();h=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest();need(git(repo,'rev-parse',ref+':cad/v22/dec26-permanent-label-producer/'+name)==h,'comparator source changed')
 original=P(original).resolve();out=disjoint_output(out,repo,original);out.mkdir(exist_ok=False)
 report=plan(repo,ref,original);rows=[]
 try:
  # Only load exact pinned native generator helpers from a pristine checkout.
  folder=P(repo)/SOURCE;sys.path.insert(0,str(folder))
  import cadquery as cq
  from assemble_negative_v9 import build
  from serial_ops import cut
  for n,d in report['nine_source_blobs'].items():
   need(sha(P(repo)/d['current_source_path'])==d['sha256'],'native source bytes changed')
   need(n.removesuffix('.py')in sys.modules and P(sys.modules[n.removesuffix('.py')].__file__).resolve()==(folder/n).resolve(),'unexpected imported dependency')
  p=P(repo)/MATERIAL;expected=git(repo,'rev-parse',ref+':'+MATERIAL)
  b=p.read_bytes();need(hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==expected,'material validation source bytes changed')
  sp=importlib.util.spec_from_file_location('reference_native_validation',p);m=importlib.util.module_from_spec(sp);sys.modules[sp.name]=m;sp.loader.exec_module(m)
  native=m.Native();rows=native.reports;report['material_validation_source_sha256']=sha(p)
  cutter=build(marker_diameter=.05);V=cq.Vector
  regenerated=cut(cq.Solid.makeBox(26,34,10.1,V(-13,-21,0)),cutter)
  historical=cq.importers.importStep(str(original)).val()
  m.classify(regenerated,single=True);m.classify(historical,single=True)
  d0=native.cut(historical,regenerated,'historical-minus-regenerated')
  d1=native.cut(regenerated,historical,'regenerated-minus-historical')
  a=m.measure(d0,1e-9);b=m.measure(d1,1e-9)
  marker=cq.Solid.makeCylinder(.025,.5,V(-.635,3.81,2.2))
  old=m.measure(native.common(historical,marker,'historical-marker'),1e-9)
  new=m.measure(native.common(regenerated,marker,'regenerated-marker'),1e-9)
  expect=math.pi*.025**2*.5
  report.update(directed_difference=[a,b],marker_expected_mm3=expect,marker_historical=old,marker_regenerated=new)
  need(a['mass_mm3']==b['mass_mm3']==0 and a['solid_count']==b['solid_count']==0,'actual directed native differences nonzero')
  need(abs(old['mass_mm3']-expect)<1e-10 and abs(new['mass_mm3']-expect)<1e-10,'original topology marker mismatch')
  need(sha(original)==report['actual_original_sha256'],'original comparison operand changed')
  checkout_guard(repo,ref)
  report['status']='bounded_equivalence_candidate_requires_independent_review'
 except Exception as e:
  report.update(status='failed_closed',error=f'{type(e).__name__}: {e}')
 report.update(native_operation_reports=rows,reservation_allowed=False,physical_release=False)
 (out/'r01-equivalence-report.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
 print(json.dumps(report,indent=2,allow_nan=False))
 return 0 if report['status'].startswith('bounded_equivalence')else 1
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--repo',required=True,type=P);ap.add_argument('--ref',required=True);ap.add_argument('--original-step',required=True,type=P);ap.add_argument('--out',type=P);ap.add_argument('--execute',action='store_true');a=ap.parse_args()
 if not a.execute:print(json.dumps(plan(a.repo,a.ref,a.original_step),indent=2));return 0
 need(a.out,'explicit fresh output required')
 return execute(a.repo.resolve(),a.ref,a.original_step,a.out)
if __name__=='__main__':raise SystemExit(main())
