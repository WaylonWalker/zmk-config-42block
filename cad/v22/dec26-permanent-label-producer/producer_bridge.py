"""Opt-in, one-coupon permanent ID producer, using actual committed native gates.

Plan/reserve is metadata only. Execute is intentionally separate and requires
an exact reviewed source commit, already-persisted revision and trusted head.
No automatic release, permanent history admission, push or CI edits.
"""
from pathlib import Path
import argparse,copy,hashlib,importlib.util,json,shutil,subprocess,sys,uuid
P=Path; V='cad/v22/'
BASE='662f07b268cddf7e11bd4f5f2e73e7d470870c97'
HERE=V+'dec26-permanent-label-producer/'
REG=V+'dec26-permanent-part-registry/registry.py';GEN=V+'dec26-permanent-part-registry/genesis-lock.json'
COUPON=HERE+'coupon_9010.py';PARAMS=HERE+'coupon-9010-r02-parameters.json'
HELPER=V+'dec26-native-part-labels/part_label.py'
ADAPTER=V+'dec26-catalog-producer-adapter/producer_adapter.py'
RUNNER=V+'dec26-catalog-render-runner/render_catalog.py'
SIGN=V+'dec26-catalog-render-runner/signed_fit_gate.py'
VALID=V+'swarm-validation/validate.py'
CAT=V+'dec26-catalog-calibration-successor/catalog.json'
TOOLS=V+'dec26-part-catalog-v1/catalog_tools.py'
IDENTITY='TMK-9010 R02'
RUNTIME=HERE+'runtime-reviewed-candidate.json'
RECOVERY=HERE+'r01-source-recovery.json'
GUARD=HERE+'runtime_guard.py'
def need(x,m):
 if not x:raise ValueError(m)
def sha(p):return hashlib.sha256(P(p).read_bytes()).hexdigest()
def read(p):return json.loads(P(p).read_bytes())
def write(p,d):P(p).write_text(json.dumps(d,indent=2,sort_keys=True,allow_nan=False)+'\n')
def module(p,name):
 spec=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(spec);sys.modules[name]=m;spec.loader.exec_module(m);return m
def git(repo,*a):return subprocess.check_output(['git','-C',str(repo),*a],text=True).strip()
def load_registry(source_root):return module(P(source_root)/REG,'reviewed_permanent_registry')
def params_file():return read(P(__file__).with_name('coupon-9010-r02-parameters.json'))
def propose(state,params):
 current=state['revisions']['TMK-9010 R01'];need(state['next_revision']['TMK-9010']=='R02','pilot revision no longer next; stop, do not reuse')
 need(current['geometry_key']=='calibration-9010:coupon' and current['fit']['fit_profile']is None,'wrong actual source catalog coupon')
 return {k:current[k]for k in ('part_number','geometry_key','variant','category','fit')}|{'revision':'R02','source_path':COUPON,'parameters':params}
def checked_reservation(R,state,params,source):
 need(IDENTITY in state['revisions'],'reserve reviewed exact R02 before any CAD')
 d=state['revisions'][IDENTITY];need(d['historical_import']is False and d['release']is False,'historical/release build not allowed')
 need(state['current_reservations']['TMK-9010']==IDENTITY,'stale/superseded reservation')
 need(d['source']['path']==COUPON and d['source']['commit']==source.ref,'reserved source differs from requested exact commit')
 source.attest(d['source'],feature=True)
 need(d['parameters']==params and d['parameters_sha256']==R.digest(params),'reserved parameters differ')
 return d
def stage_catalog(doc,d):
 """Private ephemeral engineering snapshot; never overwrite catalog source."""
 result=copy.deepcopy(doc);rows=[x for x in result['parts']if x['part_number']==d['part_number']]
 need(len(rows)==1 and rows[0]['revision']=='R01','unexpected source catalog state')
 row=rows[0];need(row['active']is True and row['release']is False and row['geometry_key']==d['geometry_key'],'wrong catalog row')
 old=copy.deepcopy(row)
 row.update(revision=d['revision'],source={**d['source'],'output':'coupon'},current_native_assets=None,status='source_defined',physical_status='pending',release=False)
 row['label']=dict(text=IDENTITY,status='required_unimplemented',placement=None)
 row['revision_history']=row.get('revision_history',[])+[old]
 return result,row
def canonicalize(raw,out,stem):
 """Copy exact STEP/STL bytes, change only audit basename fields and file-map
 keys; retain original exporter audit separately. Identity-pose pilot only."""
 raw=P(raw);out=P(out);out.mkdir(exist_ok=False)
 need(not (raw/'label-audit.json').is_symlink(),'symlink source audit');a=read(raw/'label-audit.json')
 expected={'labeled-part.step','labeled-part.stl'}
 need(a.get('status')=='native_verified'and set(a.get('files_sha256',{}))==expected and a.get('print_stl')=='labeled-part.stl','pilot requires actual identity print export, no alternate print fixture')
 need(a['placement']['print_transform']==params_file()['label']['print_transform'],'wrong actual print pose')
 names={'labeled-part.step':stem+'.step','labeled-part.stl':stem+'.stl'}
 for old,new in names.items():
  p=raw/old;need(not p.is_symlink()and p.is_file()and sha(p)==a['files_sha256'][old],'source export hash mismatch')
  q=out/new;shutil.copy2(p,q);need(sha(q)==sha(p),'copy altered native bytes')
 b=copy.deepcopy(a);b['files_sha256']={names[k]:h for k,h in a['files_sha256'].items()}
 for k in ('raw','print_raw'):
  need(b[k].get('input')=='labeled-part.stl'and b[k].get('sha256')==a['files_sha256']['labeled-part.stl'],'raw audit source name/hash mismatch')
  b[k]['input']=names['labeled-part.stl']
 b['print_stl']=names['labeled-part.stl']
 # Enforce exact reversible transform of metadata, not source geometry or proof.
 rev=copy.deepcopy(b);rev['files_sha256']={k:rev['files_sha256'][v]for k,v in names.items()};rev['print_stl']='labeled-part.stl'
 for k in ('raw','print_raw'):rev[k]['input']='labeled-part.stl'
 need(rev==a,'audit normalization changed proof fields')
 ap=out/(stem+'-label-audit.json');write(ap,b)
 return out/names['labeled-part.step'],out/names['labeled-part.stl'],ap,{'original_audit_sha256':sha(raw/'label-audit.json'),'renamed_audit_sha256':sha(ap),'name_map':names}
def run_json(cmd,path,*,outside=None,env=None,cwd=None):
 """Actual canonical independent validator, fail closed on nonzero or unverified."""
 proc=subprocess.run(cmd,capture_output=True,text=True,env=env,cwd=cwd)
 P(path).write_text(proc.stdout)
 if outside: P(outside).write_text(proc.stderr)
 need(proc.returncode==0,'existing independent validator failed; inspect actual output')
 d=read(path);need(d.get('passed')is True,'independent validator did not pass');return d
def copy_receipt(root,relative,target,expected):
 root=P(root).resolve();rel=P(relative);need(not rel.is_absolute()and '..'not in rel.parts,'unsafe render path')
 p=root
 for part in rel.parts:p=p/part;need(not p.is_symlink(),'symlink render path')
 need(p.resolve().is_relative_to(root)and p.is_file()and sha(p)==expected,'render receipt SHA mismatch')
 shutil.copy2(p,target);need(sha(target)==expected,'copy changed render')
def render_record(build,row,build_id,stl_hash,source_commit,catalog_sha):
 need(build.get('build_id')==build_id and build.get('source_checkout')==source_commit and build.get('source_catalog_sha256')==catalog_sha,'stale complete render manifest')
 k=row['part_number']+' '+row['revision'];need(set(build['parts'])=={k},'expected exactly one currently admitted engineering render')
 m=build['parts'][k]
 need(m['build_id']==build_id and m['part_number']==row['part_number']and m['revision']==row['revision'] and m['source']==row['source'],'stale render identity/source')
 need(m['label_native_verified']is True and m['raw_topology_pass']is True and m['rendered_this_build']is True and m['render_input_sha256']==stl_hash and m['stl']['sha256']==stl_hash,'render does not bind exact actual labeled mesh')
 return m
def execute(repo,R,state,params,d,font,out,ledger,source_root,accepted):
 """Only entered after registry/CAS and exact clean checkout checks.
 Still engineering evidence; does not append native build admission event.
 """
 guard=module(repo/GUARD,'reviewed_runtime_guard');guard.runtime_gate(read(repo/RUNTIME));guard.checkout_guard(repo,d['source']['commit']);baseline=guard.engineering_baseline_gate(repo,repo,d['source']['commit'],read(repo/RECOVERY),params,accepted)
 source=R.Source(repo,repo,d['source']['commit']);need(checked_reservation(R,state,params,source)==d,'actual reserved design mismatch')
 out=guard.disjoint_output(out,repo,source_root,ledger,font);out.mkdir(exist_ok=False);env=guard.clean_env(out)
 font=P(font);need(sha(font)==params['font_sha256'],'explicit selected static font SHA mismatch')
 # Pin all actual producer/validator inputs from reviewed immutable source.
 negative_dir=params['negative_source'];negative_modules=('assemble_negative_v9.py','pin_tools.py','rail_web_v9.py','seat_upper.py','serial_ops.py','socket_base.py','socket_junctions_v5.py','socket_profile.py','wire_exit.py')
 native_paths=tuple(negative_dir+'/'+n for n in negative_modules)
 gates={p:source.read(p)[1]for p in (COUPON,PARAMS,HERE+'producer_bridge.py',HELPER,ADAPTER,RUNNER,SIGN,VALID,REG,GEN,TOOLS,CAT,GUARD,RUNTIME,RECOVERY,*native_paths,V+'overnight-mesh-qa/audit_stl.py',V+'swarm-validation/step_check.py',V+'swarm-validation/raw_check.py',V+'swarm-validation/closure_check.py',V+'native-proof-ci/raw_audit.py',V+'native-gallery-ci/raster.cpp',V+'dec26-catalog-render-runner/render_catalog.cpp')}
 before=guard.input_snapshot(repo,source,ledger,font,source.ref,gates)
 build_id=R.digest({'identity':IDENTITY,'design':R.digest(d),'nonce':uuid.uuid4().hex})
 write(out/'pre-cad-receipt.json',{'identity':IDENTITY,'design_sha256':R.digest(d),'build_id':build_id,'source_commit':source.ref,'gates':gates,'font_sha256':sha(font),'trusted_input_snapshot':before,'current_engineering_baseline':baseline,'release':False})
 # First CAD import here, never during plan/reserve.
 helper=module(repo/HELPER,'native_part_label');coupon=module(repo/COUPON,'native_coupon')
 body,face,safe,guards,witness=coupon.build(repo,params,helper)
 spec=helper.LabelSpec(**params['label']);labeled,audit=helper.apply_label(body,spec,face,safe,guards,font)
 audit=helper.export_verified(labeled,body,audit,out/'raw-helper',repo/(V+'swarm-validation'))
 write(out/'native-coupon-guard.json',witness)
 stem=R.mark_and_filename(d)['file_stem'];payload=out/'payload';payload.mkdir()
 step,stl,ap,normalization=canonicalize(out/'raw-helper',payload/'native',stem)
 write(payload/'basename-normalization.json',normalization)
 # Actual separate independent validators on canonical byte copies.
 for kind,artifact,count,flag in [('step',step,params['expected_solids'],'--expected-solids'),('stl',stl,params['expected_raw_components'],'--expected-components')]:
  raw_report=out/(kind+'-independent-original.json')
  result=run_json(guard.iso_python(repo/VALID,kind,artifact,flag,str(count),'--sha256',sha(artifact)),raw_report,outside=out/(kind+'-validator-stderr.log'),env=env,cwd=out)
  need(result['sha256']==sha(artifact),'independent validator report did not bind exact bytes')
  # only normalize the CLI input path (same file hash), not any result scalar.
  result['input']=artifact.name;write(payload/(kind+'-independent.json'),result)
  write(payload/(kind+'-independent-origin.json'),{'original_report_sha256':sha(raw_report),'normalized_report_sha256':sha(payload/(kind+'-independent.json')),'normalization':'input path basename only'})
 # Private staged catalog snapshot, only proposed R02 active; no promotion.
 cat,row=stage_catalog(read(repo/CAT),d);cd=out/'staged-catalog';cd.mkdir();write(cd/'catalog.json',cat);shutil.copy2(repo/TOOLS,cd/'catalog_tools.py')
 sourceplan={'schema_version':1,'producer_commit':source.ref,'source_only':True,'catalog_sha256':sha(cd/'catalog.json'),'fit_profiles':{},'parts':{IDENTITY:{
 'source':row['source'],'label_source':gates[HELPER],'build_source':gates[HERE+'producer_bridge.py'],
 'step':step.relative_to(payload).as_posix(),'stl':stl.relative_to(payload).as_posix(),'audit':ap.relative_to(payload).as_posix()}}}
 write(out/'producer-plan.json',sourceplan)
 cmd=guard.iso_python(repo/ADAPTER,'--repo',str(repo),'--runner-dir',str((repo/RUNNER).parent),'--signed-gate',str(repo/SIGN),'--native-root',str(payload),'--out',str(out/'adapter'),'--catalog',str(cd/'catalog.json'),'--plan',str(out/'producer-plan.json'))
 subprocess.run(cmd,check=True,env=env,cwd=out)
 adapter_report=read(out/'adapter/producer-report.json');need(adapter_report['approved_parts']==[IDENTITY]and not adapter_report['part_errors'],'actual label/producer admission did not pass')
 cmd=guard.iso_python(repo/RUNNER,'--repo',str(repo),'--catalog',str(cd/'catalog.json'),'--input',str(out/'adapter/native-input.json'),'--artifact-root',str(out/'adapter'),'--out',str(out/'render'),'--build-id',build_id)
 subprocess.run(cmd,check=True,env=env,cwd=out)
 build=read(out/'render/catalog-native-assets.json');m=render_record(build,row,build_id,sha(stl),source.ref,sha(cd/'catalog.json'));image=payload/'native'/(stem+'.png')
 copy_receipt(out/'render',m['render']['path'],image,m['render']['sha256'])
 def pin(p):return {'path':p.relative_to(payload).as_posix(),'sha256':sha(p)}
 manifest={'identity':IDENTITY,'design_sha256':R.digest(d),'build_id':build_id,'disposition':'engineering_marked_only','release':False,
 'source':d['source'],'parameters_sha256':d['parameters_sha256'],'artifacts':{'step':pin(step),'stl':pin(stl),'render':pin(image)},'label_audit':pin(ap),
 'render_receipt':{'identity':IDENTITY,'build_id':build_id,'rendered_this_build':True,'render_input_sha256':m['render_input_sha256'],'render_sha256':sha(image)}}
 R.artifact_contract(state,IDENTITY,manifest,payload);write(payload/'artifact-manifest.json',manifest)
 # Provenance receipts, actual independent evidence and source originals retained.
 for src,name in [('pre-cad-receipt.json','pre-cad-receipt.json'),('native-coupon-guard.json','native-coupon-guard.json'),('raw-helper/label-audit.json','original-label-audit.json'),('adapter/native-input.json','producer-input.json'),('adapter/producer-report.json','producer-report.json'),('render/catalog-native-assets.json','catalog-native-assets.json'),('render/build-completeness.json','build-completeness.json')]:
  shutil.copy2(out/src,payload/name)
 sums=payload/'SHA256SUMS';sums.write_text(''.join(f'{sha(p)}  {p.relative_to(payload).as_posix()}\n'for p in sorted(payload.rglob('*'))if p.is_file()))
 run_json(guard.iso_python(repo/VALID,'closure',payload,sums),out/'package-closure.json',env=env,cwd=out)
 guard.final_integrity(before,repo,source,ledger,font,source.ref)
 # No permanent native-build event yet: requires separate independent review.
 write(out/'engineering-summary.json',{'identity':IDENTITY,'build_id':build_id,'label_geometry_verified':True,'independent_STEP_raw_closure_verified':True,'actual_catalog_render_verified':True,'registry_native_build_event_admitted':False,'physical_release':False})
def main():
 a=argparse.ArgumentParser(description=__doc__);a.add_argument('--repo',type=P,required=True);a.add_argument('--source-root',type=P,required=True);a.add_argument('--ledger',type=P,required=True);a.add_argument('--expected-head',required=True);a.add_argument('--reviewed-source-ref');a.add_argument('--accept-new-engineering-revision',action='store_true');a.add_argument('--font',type=P);a.add_argument('--out',type=P);g=a.add_mutually_exclusive_group(required=True);g.add_argument('--plan',action='store_true');g.add_argument('--reserve',action='store_true');g.add_argument('--execute',action='store_true');u=a.parse_args()
 repo=u.repo.resolve()
 if not u.plan:
  guard=module(P(__file__).with_name('runtime_guard.py'),'reviewed_runtime_guard');guard.runtime_gate(read(P(__file__).with_name('runtime-reviewed-candidate.json')))
  guard.checkout_guard(repo,u.reviewed_source_ref)
  need(u.accept_new_engineering_revision,'explicit new-engineering-revision acceptance required')
  guard.engineering_baseline_gate(repo,repo,u.reviewed_source_ref,read(P(__file__).with_name('r01-source-recovery.json')),params_file(),u.accept_new_engineering_revision)
 registry_file=u.source_root/REG;b=registry_file.read_bytes();blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
 ref=BASE if u.plan else u.reviewed_source_ref
 need(isinstance(ref,str)and blob==git(repo,'rev-parse',ref+':'+REG),'registry implementation not exact pinned source')
 R=load_registry(u.source_root);old=R.Source(repo,u.source_root);rows,state=R.check_chain_file(u.ledger,old,u.expected_head);params=params_file()
 if u.plan:print(json.dumps({'status':'proposed_new_engineering_revision_not_reserved','allocation':propose(state,params),'historical_comparison':'optional_unverified','reviewed_source_commit_and_explicit_acceptance_required':True,'reservation_performed':False,'native_generated':False,'release':False},indent=2));return
 guard.checkout_guard(repo,u.reviewed_source_ref)
 source=R.Source(repo,repo,u.reviewed_source_ref);source.read(PARAMS);need(read(repo/PARAMS)==params,'parameter implementation mismatch')
 # Exact script and registry must be the committed sources, not local edits.
 source.read(HERE+'producer_bridge.py');source.read(COUPON);source.read(REG)
 need(P(__file__).resolve()==(repo/HERE/'producer_bridge.py').resolve()and P(R.__file__).resolve()==(repo/REG).resolve(),'execute only from committed bridge and registry checkout')
 if u.reserve:
  event=R.allocate(u.ledger,R.bootstrap(old),u.expected_head,propose(state,params),source)
  print(json.dumps({'status':'reserved_not_built','identity':IDENTITY,'new_reviewed_head_required':event['event_sha256'],'release':False},indent=2));return
 need(u.font and u.out,'explicit font and new output root required')
 execute(repo,R,state,params,checked_reservation(R,state,params,source),u.font,u.out,u.ledger,u.source_root,u.accept_new_engineering_revision)
if __name__=='__main__':main()
