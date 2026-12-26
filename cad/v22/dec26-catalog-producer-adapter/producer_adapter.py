"""Adapt actual native label helper file outputs into catalog render input.
No CAD generation, no source invention, no display substitution.
"""
import argparse, hashlib, importlib.util, json, pathlib, re, shutil, subprocess, sys
P=pathlib.Path
def need(v,msg):
    if not v:raise ValueError(msg)
def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(2**20),b''):h.update(b)
    return h.hexdigest()
def read(p):return json.loads(p.read_text())
def write(p,v):p.write_text(json.dumps(v,indent=2,sort_keys=True)+'\n')
def load_module(n,p):
    spec=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
def git(repo,*args):return subprocess.check_output(['git','-C',str(repo),*args],text=True).strip()
def key(r):return r['part_number']+' '+r['revision']
def local_path(root,s,ext):
    p=P(s);need(not p.is_absolute() and '..' not in p.parts,'expected safe relative actual source file path')
    need(not any(x.lower() in ('reference','donor','private','superseded') for x in p.parts),'prohibited reference/private operand')
    p=(root/p).resolve();need(p.is_relative_to(root) and p.is_file() and p.suffix==ext,'missing/invalid native output')
    return p
def pin(p,root):return dict(path=p.relative_to(root).as_posix(),sha256=digest(p),bytes=p.stat().st_size)
def source_check(repo,s,head,check_current=True):
    need(isinstance(s,dict) and re.fullmatch('[0-9a-f]{40}',s.get('commit','')),'source must be exact committed Git object identity')
    path=P(s.get('path',''));need(path.parts and path.parts[0]=='cad' and not path.is_absolute() and '..' not in path.parts,'source path must be repo-relative CAD source')
    need(not any(x.lower() in ('reference','donor','private','superseded') for x in path.parts),'prohibited source')
    need(git(repo,'rev-parse',s['commit']+':'+str(path))==s.get('object_sha'),'source object mismatch')
    if check_current:
        need(git(repo,'rev-parse',head+':'+str(path))==s['object_sha'],'current source differs from catalog pin')
        need(not git(repo,'status','--porcelain','--',str(path)),'source checkout dirty')
def scrub_audit(a,stl):
    b=json.loads(json.dumps(a));raw=b.get('raw',{})
    original=raw.get('input')
    if original is not None:
        need(isinstance(original,str) and P(original).name==stl.name,'raw audit input does not match actual exported STL basename')
        raw['input']=stl.name
    # Refuse any other local absolute paths; never silently redact functional evidence.
    def walk(v):
        if isinstance(v,dict):
            for x in v.values():walk(x)
        elif isinstance(v,list):
            for x in v:walk(x)
        elif isinstance(v,str):
            need(not re.search(r'(?:/workspace/|/home/|/tmp/|/Users/|[A-Za-z]:\\)',v),'unexpected machine-local path in native audit; producer must sanitize explicitly')
    walk(b);return b
def actual_proof(row,step,stl,audit,runner,signed,raw_module):
    a=read(audit);normal,up=runner.label_gate(row,a,step,stl)
    if row.get('fit_memberships'):signed.require_signed_fit(row,a)
    raw=raw_module.audit(stl);need(raw.get('topology_pass') is True,'independent actual raw topology failed')
    need(raw.get('triangles')==a['raw'].get('faces',a['raw'].get('triangles')),'label audit actual triangle count mismatch')
    return a,raw,normal,up
def stage(row,step,stl,audit,out,runner,signed,raw_module):
    a,r,n,u=actual_proof(row,step,stl,audit,runner,signed,raw_module)
    sanitized=scrub_audit(a,stl)
    stem=key(row).replace(' ','-');dest=out/'parts'/stem
    need(not dest.exists(),'duplicate part or stale directory')
    dest.mkdir(parents=True)
    need(step.name!=stl.name and audit.name not in (step.name,stl.name),'ambiguous export basenames')
    for f in (step,stl):
        shutil.copy2(f,dest/f.name);need(digest(f)==digest(dest/f.name),'native copy hash changed')
    dst=dest/'label-audit.json';write(dst,sanitized)
    rawp=dest/'adapter-independent-raw.json';write(rawp,r)
    need(sanitized['files_sha256']==a['files_sha256'],'sanitization changed native hashes')
    # Re-admit exact staged files and sanitized audit; no loss of proof-bearing fields.
    runner.label_gate(row,read(dst),dest/step.name,dest/stl.name)
    if row.get('fit_memberships'):signed.require_signed_fit(row,read(dst))
    return dict(step=pin(dest/step.name,out),stl=pin(dest/stl.name,out),audit=pin(dst,out),independent_raw=pin(rawp,out),audit_original_sha256=digest(audit),audit_sanitization={'scope':'only raw.input basename normalization plus canonical JSON serialization','native_hashes_preserved':True},label_normal=n,label_up=u)
def main(argv=None):
    ap=argparse.ArgumentParser();ap.add_argument('--repo',type=P,required=True);ap.add_argument('--runner-dir',type=P,required=True);ap.add_argument('--signed-gate',type=P,required=True);ap.add_argument('--native-root',type=P,required=True);ap.add_argument('--out',type=P,required=True);ap.add_argument('--catalog',type=P);ap.add_argument('--plan',type=P);ap.add_argument('--fixture-local-source',type=P);a=ap.parse_args(argv)
    a.repo=a.repo.resolve();root=a.native_root.resolve();out=a.out.resolve()
    need(not out.exists(),'fresh adapter output directory required')
    runner=load_module('runner',a.runner_dir/'render_catalog.py');signed=load_module('signed',a.signed_gate);raw_path=a.repo/'cad/v22/native-proof-ci/raw_audit.py';raw=load_module('native_raw',raw_path)
    head=git(a.repo,'rev-parse','HEAD');out.mkdir(parents=True)
    if a.fixture_local_source:
        need(not a.plan and not a.catalog,'fixture mode must be isolated from product catalog')
        row={'part_number':'TMK-9090','revision':'R01','fit_memberships':[]}
        local=a.fixture_local_source.resolve();need(local.is_file(),'missing actual local fixture source')
        # Explicit engineering-only actual local fixture, no fake committed source.
        proof=stage(row,root/'labeled-part.step',root/'labeled-part.stl',root/'label-audit.json',out,runner,signed,raw)
        proof.update(scope='actual local native fixture outside active catalog; not producer manifest or release',part_number='TMK-9090',revision='R01',local_source_sha256=digest(local),source_git_commit=None,ci_eligible=False)
        write(out/'fixture-proof.json',proof);print('Actual fixture adapter passed; intentionally no native-input.json');return 0
    need(a.catalog is not None and a.plan is not None,'active catalog/plan mandatory')
    cat=read(a.catalog);plan=read(a.plan);need(plan.get('schema_version')==1 and plan.get('producer_commit')==head,'producer must identify actual checked-out source revision')
    need(plan.get('source_only') is True and plan.get('catalog_sha256')==digest(a.catalog),'exact source-only catalog provenance absent')
    tools=load_module('catalog',a.catalog.parent/'catalog_tools.py');tools.validate(cat)
    rows={key(r):r for r in cat['parts'] if r['active']};approved={};errors={}
    for k,m in plan.get('parts',{}).items():
        try:
            need(k in rows,'unknown/nonactive catalog ID or revision');row=rows[k]
            need(m.get('source')==row['source'],'base part source not exact catalog pin');source_check(a.repo,row['source'],head)
            for f in ('label_source','build_source'):source_check(a.repo,m.get(f),head)
            step=local_path(root,m['step'],'.step');stl=local_path(root,m['stl'],'.stl');audit=local_path(root,m['audit'],'.json')
            record=stage(row,step,stl,audit,out,runner,signed,raw)
            record.update(source=row['source'],label_source=m['label_source'],build_source=m['build_source'],source_only=True,producer_commit=head)
            approved[k]=record
        except Exception as e:errors[k]=str(e).replace(str(root),'[native-root]').replace(str(a.repo),'[repo]').replace(str(out),'[output]')
    # Fit placement is a separately source-native proof, never generated from part bounds.
    fits={f"{g['fit_family']}:{p['fit_profile']}":p for g in cat['fit_groups'] for p in g['profiles']};fitapproved={};fiterrors={}
    for k,m in plan.get('fit_profiles',{}).items():
        try:
            need(k in fits,'unknown fit profile');p=fits[k]
            expected={key(r) for r in rows.values() if r['part_number'] in p['calibration_coupon_ids']}
            need(expected<=set(approved),'actual native labeled fit parts missing')
            pose=local_path(root,m['placement_evidence'],'.json');r=read(pose)
            need(r.get('fit_key')==k and r.get('nominal_clearance_value')==p['nominal_clearance_value'] and r.get('native_placement_verified') is True and r.get('scope')=='actual native fit placement','exact native pose evidence missing')
            need(set(r.get('members',{}))==expected and m.get('members')==r['members'],'fit member/transform mismatch')
            for i,x in r['members'].items():
                need(x.get('step_sha256')==approved[i]['step']['sha256'] and x.get('stl_sha256')==approved[i]['stl']['sha256'] and runner.vec(x.get('translation_mm')) and runner.vec(x.get('rotation_xyz_deg')),'fit member hash/pose mismatch')
            # reject machine-local paths in serialized pose proof rather than rewrite it
            need(not re.search(r'(?:/workspace/|/home/|/tmp/|/Users/|[A-Za-z]:\\)',pose.read_text()),'fit proof contains local path')
            dest=out/'fit'/k.replace(':','--');dest.mkdir(parents=True)
            shutil.copy2(pose,dest/'placement.json')
            fitapproved[k]=dict(fit_key=k,nominal_clearance_value=p['nominal_clearance_value'],members=r['members'],placement_evidence=pin(dest/'placement.json',out))
        except Exception as e:fiterrors[k]=str(e).replace(str(root),'[native-root]').replace(str(a.repo),'[repo]').replace(str(out),'[output]')
    result=dict(schema_version=1,producer_commit=head,catalog_sha256=digest(a.catalog),source_only=True,scope='native engineering artifact input; no release',adapter_sha256=digest(P(__file__)),runner_source_sha256=digest(a.runner_dir/'render_catalog.py'),signed_gate_source_sha256=digest(a.signed_gate),raw_audit_source_sha256=digest(raw_path),parts=approved,fit_profiles=fitapproved)
    write(out/'native-input.json',result)
    write(out/'producer-report.json',dict(approved_parts=sorted(approved),part_errors=errors,missing_parts=sorted(set(rows)-set(approved)),approved_fits=sorted(fitapproved),fit_errors=fiterrors,missing_fits=sorted(set(fits)-set(fitapproved)),complete=set(approved)==set(rows) and set(fitapproved)==set(fits) and not(errors or fiterrors)))
    print(f'Approved {len(approved)}/{len(rows)} actual native parts, {len(fitapproved)}/{len(fits)} actual fit placements. No release.')
    # Partial engineering artifacts are valid input, but bad submitted records fail this producer.
    return 1 if errors or fiterrors else 0
if __name__=='__main__':sys.exit(main())
