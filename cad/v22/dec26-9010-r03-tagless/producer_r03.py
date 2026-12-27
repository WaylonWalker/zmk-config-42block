"""Dedicated compact R03 marked-engineering producer, no reserve/admission.

The metadata plan is real. Native execute requires exact later reviewed
committed bridge, external authoritative ledger head/SHA, and explicit opt-in.
"""
from pathlib import Path
import argparse,hashlib,importlib.metadata,importlib.util,json,math,os,re,shutil,subprocess,sys,tempfile,uuid
P=Path;V='cad/v22/';HERE=V+'dec26-9010-r03-tagless/';RT=V+'dec26-permanent-label-producer/';REG=V+'dec26-permanent-part-registry/registry.py';VALID=V+'swarm-validation/validate.py'
IDENTITY='TMK-9010 R03';PRINTED='9010-R03';STEM='TMK-9010-R03'
def need(ok,msg):
    if not ok:raise ValueError(msg)
def sha_bytes(b):return hashlib.sha256(b).hexdigest()
def sha(p):
    with P(p).open('rb')as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(p):return json.loads(P(p).read_bytes())
def write(p,x):P(p).write_text(json.dumps(x,indent=2,sort_keys=True,allow_nan=False)+'\n')
def load(p,name):
    s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);sys.modules[name]=m;s.loader.exec_module(m);return m
def git(repo,*a):return subprocess.check_output(['/usr/bin/git','-C',str(repo),*a],text=True).strip()
def hash64(x):return isinstance(x,str)and re.fullmatch('[0-9a-f]{64}',x)is not None
def settings():return read(P(__file__).with_name('bridge-pins.json'))
def checked_source(repo,ref,pins,*,execute=False):
    need(git(repo,'rev-parse','HEAD')==ref and not git(repo,'status','--porcelain=v1','--untracked-files=all','--ignored=matching'),'dedicated pristine reviewed source')
    allpins=dict(pins['exact_source_pins'])
    for path,h in read(repo/HERE/'parameters.json')['source_pins'].items():
        if path in allpins:need(allpins[path]==h,'conflicting reviewed source pin '+path)
        allpins[path]=h
    if execute:
        for name in ('producer_r03.py','bridge-pins.json','coupon_r03.py'):
            p=P(__file__).with_name(name).resolve();need(p==repo/HERE/name,'execute only from committed bridge')
            allpins[HERE+name]=sha(p)
        need(allpins[HERE+'coupon_r03.py']==pins['feature_source_after_interface_only_sha256'],'feature source differs from reviewed exact version')
    else:
        need(ref==pins['reviewed_base']and git(repo,'rev-parse','HEAD^{tree}')==pins['reviewed_base_tree'],'metadata-only plan must use exact canonical base')
        allpins[HERE+'coupon_r03.py']=pins['old_feature_source_sha256']
    for q,h in allpins.items():
        p=repo/q;need(p.resolve().is_relative_to(repo)and p.is_file()and not p.is_symlink()and sha(p)==h,'source bytes mismatch '+q)
        b=p.read_bytes();need(git(repo,'rev-parse',ref+':'+q)==hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest(),'Git source pin mismatch '+q)
    return allpins
def plan(R,state,cfg):
    old=state['revisions']['TMK-9010 R02'];need(state['next_revision']['TMK-9010']=='R03' and state['current_reservations']['TMK-9010']=='TMK-9010 R02','not next R03; refuse reallocation')
    need(cfg['identity']==IDENTITY and cfg['printed_text']==PRINTED and cfg['fit_profile']is None,'incorrect compact identity')
    spec={k:old[k]for k in ('part_number','geometry_key','variant','category','fit')}
    spec.update(revision='R03',source_path=cfg['feature_source_path'],parameters=cfg)
    return {'status':'proposed_not_reserved','allocation':spec,'parameters_sha256':R.digest(cfg),'printed_text':PRINTED,'registry_native_event':False,'release':False}
def confirm_reserved(R,state,cfg,repo,ref):
    d=state['revisions'].get(IDENTITY)
    need(d and state['current_reservations'].get('TMK-9010')==IDENTITY and d['source']['commit']==ref,'no current exact R03 reservation')
    R.Source(repo,repo,ref).attest(d['source'],feature=True)
    policy=load(repo/HERE/'compact_policy.py','r03_bridge_policy')
    meaning=policy.check_identity(cfg,d)
    return d,meaning,policy
LOCAL_IMPORTS={'glyph_plan':'glyph_plan.py','compact_policy':'compact_policy.py','nd_ops':'nd_ops.py','r03_actual_coupon':'coupon_r03.py'}
def verify_coupon_imports(repo,pins):
    for name,rel in LOCAL_IMPORTS.items():
        m=sys.modules.get(name);p=repo/HERE/rel
        need(m is not None and getattr(m,'__file__',None) and getattr(m,'__spec__',None) and m.__spec__.origin,'actual imported module missing '+name)
        need(P(m.__file__).resolve()==p and P(m.__spec__.origin).resolve()==p and not p.is_symlink() and sha(p)==pins[HERE+rel],'actual imported source identity/hash mismatch '+name)
def load_coupon(repo,pins):
    need(not any(name in sys.modules for name in LOCAL_IMPORTS),'preloaded compact native source module rejected')
    sys.path.insert(0,str(repo/HERE))
    coupon=load(repo/HERE/'coupon_r03.py','r03_actual_coupon')
    verify_coupon_imports(repo,pins)
    return coupon
def mapped_gate(pins):
    """First native import in same process; validate actual mapped kernel before shape operations."""
    need('cadquery'not in sys.modules and 'OCP'not in sys.modules,'premature native import')
    dist=importlib.metadata.distribution('cadquery-ocp')
    ext=next(P(dist.locate_file(p)).resolve()for p in dist.files if p.name.startswith('OCP.')and p.suffix=='.so')
    need(sha(ext)==pins['runtime_ocp_extension_sha256'],'extension SHA mismatch')
    ld=subprocess.check_output(['/usr/bin/ldd',str(ext)],text=True)
    need('not found'not in ld,'unresolved actual native library')
    kernel=P(re.search(r'libTKernel[^\s]+\s+=>\s+(\S+)',ld).group(1)).resolve()
    need(sha(kernel)==pins['runtime_tkernel_sha256'],'linked native kernel SHA mismatch')
    import cadquery as cq
    mapped=set()
    for line in P('/proc/self/maps').read_text().splitlines():
        x=line.split(maxsplit=5)
        if len(x)==6 and '/libTKernel' in x[5]:
            need(not x[5].endswith(' (deleted)'),'deleted native mapping');mapped.add(P(x[5]).resolve())
    need(mapped=={kernel}and sha(kernel)==pins['runtime_tkernel_sha256'],'actual mapped kernel differs')
    return cq,{'mapped_tkernel_sha256':sha(kernel),'extension_sha256':sha(ext),'mapped_single':True,'explicit_shape_operation_started':False}
def read_trace(path,receipt):
    rows=[json.loads(x)for x in P(path).read_text().splitlines()]
    need([x['seq']for x in rows]==list(range(len(rows)))and rows[0]['kind']=='start'and rows[-1]['kind']=='finish','incomplete local native journal')
    need(all(rows[-1].get(k)==v for k,v in receipt.items()),'actual diagnostic receipt differs from journal')
    active=[];native_count=0
    for x in rows:
        k=x['kind']
        need(k!='failure','native failure in journal')
        if k=='metric' and 'strict_limit'in x:need(type(x.get('value'))in (int,float) and math.isfinite(x['value']) and 0<=x['value']<x['strict_limit'],'failed journal metric')
        if k=='operation-start':active.append(x['label'])
        if k=='operation-end':
            need(bool(active)and active.pop()==x['label']and x['status']=='pass'and x['valid_result']is True,'local operation failed/unpaired')
            n=x['native_report']
            need(isinstance(n,list)and len(n)==1,'missing explicit native/empty report')
            q=n[0]
            if q.get('native_operation_performed')is False:need(q['status']=='explicit empty-material algebra','wrong empty disposition')
            else:
                need(q.get('native_operation_performed')is True and q.get('non_destructive_before')is True and q.get('non_destructive_after')is True and q.get('status')=='native_nd_pass'and q.get('valid_result')is True and q.get('completed')is True and q.get('null_result')is False and q.get('has_errors')is False and q.get('has_warnings')is False and type(q.get('native_default_fuzzy'))in (int,float)and math.isfinite(q['native_default_fuzzy'])and q['native_default_fuzzy']>=0 and q.get('native_default_fuzzy')==q.get('native_final_fuzzy')and all(q.get(k)==0 for k in ('warning_count','alarms','failures')),'missing actual ND/report proof')
                native_count+=1
    need(not active and native_count>0,'no completed actual native operations')
    need([x['char']for x in rows if x['kind']=='glyph-screen']==list(PRINTED),'actual literal glyph inventory wrong')
    need(all(x['actual_screen']['passed']is True for x in rows if x['kind']=='glyph-screen'),'actual glyph screen failed')
    need([x['phase']for x in rows if x['kind']=='phase-pass']==['isolated-flat-witness','source-native-pre-cut'],'native phase evidence missing')
    return {'sha256':sha(path),'rows':len(rows),'actual_nd_operations':native_count,'printed_text':PRINTED}
def compact_asset_gate(a,d,stem,design_sha):
    """Separate compact engineering evidence contract, not standard full-font gate."""
    need(stem==STEM and a.get('canonical_text')==IDENTITY and a.get('actual_printed_text')==PRINTED and a.get('printed_lines')==[PRINTED],'actual compact text mismatch')
    need(a.get('policy')=='part_specific_monoline_no_fit_v1' and a.get('glyph_method')=='native_monoline_authored_polygons'and a.get('font')is None,'false font or compact namespace')
    need(d['part_number']=='TMK-9010'and d['revision']=='R03'and a.get('design_sha256')==design_sha==a.get('diagnostic',{}).get('design_sha256'),'wrong design')
    need(a.get('status')=='compact_native_engineering_verified'and a.get('raw_verified')is True and a.get('step_exact_material_verified')is True and a.get('support_physical_verified')is False and a.get('release')is False,'compact engineering evidence incomplete')
    return True
def validate_manifest(m,root,design,bid,d):
    need(m['identity']==IDENTITY and m['actual_printed_text']==PRINTED and m['design_sha256']==design and m['source']==d['source']and m['parameters_sha256']==d['parameters_sha256']and m['build_id']==bid and hash64(bid),'manifest identity/design/source mismatch')
    need(set(m['artifacts'])=={'step','stl','render'},'exact artifact roles required')
    need(m['release']is False and m['current_catalog_admission']is False and m['native_build_event']is False and m['disposition']=='engineering_marked_only_compact_not_catalog_admitted','manifest scope invalid')
    seen=set()
    for role,desc in {**m['artifacts'],'audit':m['label_audit']}.items():
        suffix={'step':'.step','stl':'.stl','render':'.png','audit':'-label-audit.json'}[role]
        need(desc['path']==STEM+suffix and hash64(desc['sha256']),'canonical filename/SHA mismatch')
        p=root/desc['path'];need(p.is_file()and not p.is_symlink()and sha(p)==desc['sha256'],'artifact bytes mismatch')
        st=p.stat();inode=(st.st_dev,st.st_ino);need(st.st_nlink==1 and inode not in seen,'aliased artifact');seen.add(inode)
        if role=='render':
            need(p.read_bytes()[:8]==bytes.fromhex('89504e470d0a1a0a'),'invalid PNG signature')
    rr=m['render_receipt'];need(rr['identity']==IDENTITY and rr['actual_printed_text']==PRINTED and rr['build_id']==bid and rr['rendered_this_build']is True and rr['render_input_sha256']==m['artifacts']['stl']['sha256']and rr['render_sha256']==m['artifacts']['render']['sha256'],'stale native render receipt')
    return True
def run_validator(g,repo,env,out,kind,path,*args):
    cmd=g.iso_python(repo/VALID,kind,path,*args)
    p=subprocess.run(cmd,capture_output=True,text=True,env=env,cwd=out)
    (out/(kind+'-validator.json')).write_text(p.stdout);(out/(kind+'-validator-stderr.log')).write_text(p.stderr)
    need(p.returncode==0,'independent '+kind+' gate failed')
    v=read(out/(kind+'-validator.json'));need(v.get('passed')is True,'independent '+kind+' unverified');return v
def execute(u,repo,pins,R,state,cfg,g,source_pins):
    ref=u.reviewed_source_ref;d,meaning,policy=confirm_reserved(R,state,cfg,repo,ref)
    need(u.ledger_sha256 and hash64(u.ledger_sha256)and sha(u.ledger)==u.ledger_sha256,'external full authoritative ledger SHA mismatch')
    out=g.disjoint_output(u.out,repo,u.ledger);out.mkdir(exist_ok=False);env=g.clean_env(out)
    design=R.digest(d);build_id=R.digest({'identity':IDENTITY,'design':design,'nonce':uuid.uuid4().hex})
    write(out/'preflight.json',{'identity':IDENTITY,'build_id':build_id,'design_sha256':design,'source_commit':ref,'source_pins':source_pins,'ledger_head':u.expected_head,'ledger_sha256':u.ledger_sha256,'release':False})
    # Reject preloaded local names and verify actual paths/bytes before first native import.
    coupon=load_coupon(repo,source_pins)
    cq,kernel=mapped_gate(pins);write(out/'mapped-kernel.json',kernel)
    verify_coupon_imports(repo,source_pins)
    # Single actual local/body replay, capture already-validated shapes without regeneration.
    receipt,before,after,removed=coupon.build_local_native(repo,u.ledger,u.expected_head,ref,out/'native-journal.jsonl',return_native=True)
    policy.require_local_receipt(receipt,design);trace=read_trace(out/'native-journal.jsonl',receipt)
    need(receipt['status']=='local_native_pass','local native gate failed')
    # Native support screening is not equivalent to physical slicer qualification;
    # keep output engineering review only. No current catalog/native admission.
    work=out/'unadmitted-native-review';work.mkdir();step=work/(STEM+'.step');stl=work/(STEM+'.stl')
    # All signed native/STEP material comparisons use the still-unmeshed
    # operative shape. STL tessellation is last; never reuse it for signed Booleans.
    cq.exporters.export(after,str(step))
    reload=cq.importers.importStep(str(step)).val()
    M=load(repo/(V+'dec26-material-conservation-v2/source/material_v2.py'),'r03_export_material')
    M.classify(reload,single=True)
    J=coupon.Journal(out/'export-material-journal.jsonl');E=coupon.Engine(M,J)
    try:
        fwd=coupon.total(E.cut(after,reload,'native-minus-reloaded'));rev=coupon.total(E.cut(reload,after,'reloaded-minus-native'))
        J.add('roundtrip',directed_difference_mm3=[fwd,rev]);need(max(fwd,rev)<cfg['native_material_tolerance_mm3'],'actual STEP changed native material')
    finally:J.close()
    after.exportStl(str(stl),.025,.12,relative=False)
    st=run_validator(g,repo,env,out,'step',step,'--expected-solids','1','--sha256',sha(step))
    raw=run_validator(g,repo,env,out,'stl',stl,'--expected-components','1','--sha256',sha(stl))
    need(st['sha256']==sha(step)and raw['sha256']==sha(stl),'independent gate not bound')
    raw2=load(repo/(V+'native-proof-ci/raw_audit.py'),'r03_independent_raw').audit(stl)
    need(raw2['topology_pass']is True and raw2['components']==1 and raw2['triangles']==raw.get('faces',raw.get('triangles')),'independent actual render raw gate failed')
    a={'status':'compact_native_engineering_verified','part_number':'TMK-9010','revision':'R03','canonical_text':IDENTITY,'actual_printed_text':PRINTED,'printed_lines':[PRINTED],'policy':cfg['compact_policy'],'glyph_method':'native_monoline_authored_polygons','font':None,'placement':cfg['label'],'fit_profile':None,'design_sha256':design,'source':d['source'],'diagnostic':receipt,'trace':trace,'step_exact_material_verified':True,'step_roundtrip_directed_difference_mm3':[fwd,rev],'raw_verified':True,'raw':raw,'files_sha256':{step.name:sha(step),stl.name:sha(stl)},'independent_render_raw':raw2,'support_physical_verified':False,'release':False,'current_catalog_admission':False}
    compact_asset_gate(a,d,R.mark_and_filename(d)['file_stem'],design)
    ap=work/(STEM+'-label-audit.json');write(ap,a)
    # Reuse exact existing native catalog renderer, not full-label catalog admission.
    runner=load(repo/(V+'dec26-catalog-render-runner/render_catalog.py'),'r03_real_renderer')
    with tempfile.TemporaryDirectory(dir=out)as td:
        binary=P(td)/'render';driver=repo/(V+'dec26-catalog-render-runner/render_catalog.cpp')
        subprocess.run(['/usr/bin/g++','-O3','-std=c++17','-I',str(repo/(V+'native-gallery-ci')),str(driver),'-o',str(binary)],check=True,env=env,cwd=out)
        ims=runner.display(binary,work/'native',[(stl,[0,0,0],[0,0,0])],[-1,0,0],[0,0,1])
    need(sha(stl)==raw['sha256'],'render changed raw input')
    png=work/(STEM+'.png');shutil.copy2(ims['iso'],png)
    payload=out/'unadmitted-engineering-payload';payload.mkdir()
    for q in (step,stl,png,ap):shutil.copy2(q,payload/q.name)
    for kind in ('label','underside'):shutil.copy2(ims[kind],payload/(STEM+'-'+kind+'.png'))
    for name in ('preflight.json','mapped-kernel.json','native-journal.jsonl','export-material-journal.jsonl','step-validator.json','stl-validator.json'):shutil.copy2(out/name,payload/name)
    def pin(name):return {'path':name,'sha256':sha(payload/name)}
    manifest={'identity':IDENTITY,'actual_printed_text':PRINTED,'design_sha256':design,'source':d['source'],'parameters_sha256':d['parameters_sha256'],'build_id':build_id,'disposition':'engineering_marked_only_compact_not_catalog_admitted','release':False,'current_catalog_admission':False,'native_build_event':False,'artifacts':{'step':pin(step.name),'stl':pin(stl.name),'render':pin(png.name)},'label_audit':pin(ap.name),'render_receipt':{'identity':IDENTITY,'actual_printed_text':PRINTED,'build_id':build_id,'rendered_this_build':True,'render_input_sha256':sha(stl),'render_sha256':sha(png),'renderer':'existing native catalog raster driver; dedicated compact engineering only'}}
    validate_manifest(manifest,payload,design,build_id,d)
    write(payload/'artifact-manifest.json',manifest)
    sums=payload/'SHA256SUMS';sums.write_text(''.join(f'{sha(p)}  {p.name}\n'for p in sorted(payload.iterdir())if p.is_file()))
    run_validator(g,repo,env,out,'closure',payload,sums)
    need(sha(u.ledger)==u.ledger_sha256 and checked_source(repo,ref,pins,execute=True)==source_pins,'final source/registry changed')
    payload.rename(out/'engineering-payload')
    write(out/'engineering-summary.json',{'identity':IDENTITY,'actual_printed_text':PRINTED,'build_id':build_id,'native_local_label_passed':True,'STEP_raw_render_closure_verified':True,'physical_support_verified':False,'native_registry_event':False,'catalog_current_admission':False,'release':False})
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--repo',type=P,required=True);p.add_argument('--ledger',type=P,required=True);p.add_argument('--expected-head',required=True);p.add_argument('--ledger-sha256');p.add_argument('--reviewed-source-ref',required=True);p.add_argument('--out',type=P)
    a=p.add_mutually_exclusive_group(required=True);a.add_argument('--plan',action='store_true');a.add_argument('--execute-reviewed-native-once',action='store_true');u=p.parse_args()
    need(not u.repo.is_symlink()and not u.ledger.is_symlink(),'symlink source/ledger root')
    repo=u.repo.resolve();u.ledger=u.ledger.resolve();pins=settings()
    need(sys.flags.isolated and sys.flags.dont_write_bytecode and not sys.flags.optimize,'require -I -B nonoptimized')
    sp=checked_source(repo,u.reviewed_source_ref,pins,execute=not u.plan)
    g=load(repo/RT/'runtime_guard.py','r03_bridge_runtime');g.runtime_gate(read(repo/RT/'runtime-reviewed-candidate.json'))
    R=load(repo/REG,'r03_bridge_registry');cfg=read(repo/HERE/'parameters.json')
    need(sha(u.ledger)==(pins['prior_ledger_sha256']if u.plan else u.ledger_sha256),'wrong external ledger bytes')
    rows,state=R.check_chain_file(u.ledger,R.Source(repo,repo),u.expected_head)
    need(rows[168]['event_sha256']==pins['prior_head'],'missing R02 reservation')
    if u.plan:
        need(u.expected_head==pins['prior_head'] and len(rows)==169,'wrong planning head')
        print(json.dumps(plan(R,state,cfg),indent=2));return
    raw_ledger=u.ledger.read_bytes().splitlines(keepends=True)
    need(len(rows)==170 and len(raw_ledger)==170 and sha_bytes(b''.join(raw_ledger[:169]))==pins['prior_ledger_sha256'] and rows[169]['event_sha256']==u.expected_head,'exact single appended R03 event and prior bytes required')
    need(u.out is not None and not u.out.exists()and not u.out.is_symlink()and u.out.resolve()!=u.ledger,'fresh output required')
    try:execute(u,repo,pins,R,state,cfg,g,sp)
    except Exception as e:
        if u.out.is_dir() and (u.out/'preflight.json').is_file():
            # A failed run remains diagnostic, never a printable admission.
            write(u.out/'failed-attempt.json',{'identity':IDENTITY,'error':f'{type(e).__name__}: {e}','failed_closed':True,'release':False,'native_registry_event':False,'current_catalog_admission':False})
        raise
if __name__=='__main__':main()
