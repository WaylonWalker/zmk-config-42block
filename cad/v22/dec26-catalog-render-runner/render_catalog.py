"""Separate engineering catalog build. No mesh synthesis, repair, deployment or release."""
import argparse,hashlib,json,math,pathlib,re,shutil,subprocess,sys,tempfile,importlib.util
P=pathlib.Path
def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(2**20),b''):h.update(b)
    return h.hexdigest()
def read(p):return json.loads(p.read_text())
def write(p,x):p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def check(ok,msg):
    if not ok:raise ValueError(msg)
def require_file(root,x,ext=None):
    check(isinstance(x,dict) and isinstance(x.get('path'),str),'missing artifact descriptor')
    rel=P(x['path']);check(not rel.is_absolute() and '..' not in rel.parts,'unsafe artifact relative path')
    check(not any(y.lower() in ('private','donor','reference','superseded') for y in rel.parts),'prohibited artifact path')
    p=(root/rel).resolve();check(p.is_relative_to(root.resolve()) and p.is_file(),'artifact missing/outside')
    check((not ext or p.suffix==ext) and digest(p)==x.get('sha256'),'artifact format/hash mismatch')
    if 'bytes' in x:check(p.stat().st_size==x['bytes'],'artifact size mismatch')
    return p
def pin(p,root):return dict(path=p.relative_to(root).as_posix(),sha256=digest(p),bytes=p.stat().st_size)
def key(r):return r['part_number']+' '+r['revision']
def zero(v):return isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v) and abs(v)<1e-7
def vec(a):return isinstance(a,list) and len(a)==3 and all(isinstance(v,(float,int)) and not isinstance(v,bool) and math.isfinite(v) for v in a)
def label_gate(row,a,step,stl):
    check(a.get('status')=='native_verified' and a.get('part_number')==row['part_number'] and a.get('revision')==row['revision'] and a.get('canonical_text')==key(row),'not exact native verified label audit')
    check(isinstance(a.get('printed_lines'),list) and row['part_number'] in ' '.join(a['printed_lines']) and row['revision'] in ' '.join(a['printed_lines']),'readable ID/revision audit absent')
    # Strict native helper contract: exact per-file digest, pre/post material checks, guarded features and raw.
    check(a.get('files_sha256',{}).get(step.name)==digest(step) and a.get('files_sha256',{}).get(stl.name)==digest(stl),'label audit does not bind actual native STEP and raw STL')
    check(all(zero(v) for k in ('directed_change_difference_mm3','step_roundtrip_directed_difference_mm3') for v in a.get(k,[])) and all(len(a.get(k,[]))==2 for k in ('directed_change_difference_mm3','step_roundtrip_directed_difference_mm3')) and zero(a.get('changed_outside_safe_region_mm3')),'native label differential/STEP guard failed')
    check(a.get('removed_mm3',0)>0 or a.get('added_mm3',0)>0,'no actual label geometry')
    check(re.fullmatch(r'[0-9a-f]{64}',a.get('font',{}).get('source_sha256','')) is not None,'font hash absent')
    guards=a.get('guards',{});check(set(guards)=={'marker','seat','mate','fastener','wire','route'},'guard coverage incomplete')
    for g in guards.values():
        if 'not_applicable_reason' in g:check(isinstance(g['not_applicable_reason'],str) and bool(g['not_applicable_reason'].strip()),'missing guard disposition')
        else:check(zero(g.get('changed_overlap_mm3')) and len(g.get('directed_guard_material_difference_mm3',[]))==2 and all(zero(v) for v in g['directed_guard_material_difference_mm3']),'label guard overlaps')
    raw=a.get('raw',{});check(raw.get('passed') is True and raw.get('sha256')==digest(stl),'label audit independent raw failed/hash mismatch')
    p=a.get('placement',{});normal=p.get('normal');baseline=p.get('x_dir');check(vec(normal) and vec(baseline),'native label camera axes absent')
    check(abs(sum(n*n for n in normal)-1)<1e-6 and abs(sum(n*n for n in baseline)-1)<1e-6 and abs(sum(x*y for x,y in zip(normal,baseline)))<1e-6,'invalid label frame')
    fit=row.get('fit_memberships',[])
    if len(fit)==1:
        f=fit[0]
        check(p.get('fit_profile')==f['fit_profile'] and p.get('clearance_value')==f['nominal_clearance_value'] and p.get('clearance_unit')=='mm' and p.get('fit_dimension')==f['nominal_clearance_dimension'] and bool(p.get('print_calibration')),'missing native fit calibration label')
        check(re.search(r'(?<![\d.])'+re.escape(f"{f['nominal_clearance_value']:.2f}")+r'(?!\d)', ' '.join(a['printed_lines'])) is not None,'numeric fit clearance absent from actual printed label')
    elif fit:
        check('COMMON' in ' '.join(a['printed_lines']).upper(),'shared side label must explicitly mark common geometry')
    return normal, [normal[1]*baseline[2]-normal[2]*baseline[1],normal[2]*baseline[0]-normal[0]*baseline[2],normal[0]*baseline[1]-normal[1]*baseline[0]]
def load_module(name,path):
    spec=importlib.util.spec_from_file_location(name,path);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod
def source_gate(repo,src):
    check(re.fullmatch('[0-9a-f]{40}',src['commit']) is not None and P(src['path']).parts[0]=='cad','untrusted source path/commit')
    object_id=subprocess.check_output(['git','-C',str(repo),'rev-parse',src['commit']+':'+src['path']],text=True).strip()
    check(object_id==src['object_sha'],'catalog source object SHA mismatch')
def display(binary,prefix,items,normal,up):
    from PIL import Image
    cmd=[str(binary),str(prefix),*map(str,normal),*map(str,up)]
    for p,t,r in items:cmd.extend([str(p),*map(str,t),*map(str,r)])
    subprocess.run(cmd,check=True,capture_output=True,text=True)
    out={}
    for v in ('iso','label','underside'):
        ppm=prefix.with_name(prefix.name+'-'+v+'.ppm');png=ppm.with_suffix('.png')
        with Image.open(ppm) as im:
            check(im.size==(1600,950),'wrong render dimensions');im.save(png)
        ppm.unlink();out[v]=png
    return out
def fit_gate(p,record,expected,approved,root):
    check(record.get('nominal_clearance_value')==p['nominal_clearance_value'],'wrong fit value')
    check(set(record.get('members',{}))==expected,'fit members incomplete/substituted')
    report=read(require_file(root,record.get('placement_evidence'),'.json'))
    check(report.get('scope')=='actual native fit placement' and report.get('fit_key')==record.get('fit_key') and report.get('nominal_clearance_value')==p['nominal_clearance_value'] and report.get('native_placement_verified') is True,'no exact fit pose evidence')
    check(report.get('members')==record['members'],'pose evidence differs from supplied native fit placement')
    items=[]
    for k,m in sorted(record['members'].items()):
        check(m.get('stl_sha256')==approved[k]['stl']['sha256'] and m.get('step_sha256')==approved[k]['step']['sha256'],'wrong fit member native hashes')
        t,r=m.get('translation_mm'),m.get('rotation_xyz_deg');check(vec(t) and vec(r),'invalid fit rigid pose')
        items.append((root/approved[k]['stl']['path'],t,r))
    return items
def main(argv=None):
    ap=argparse.ArgumentParser();ap.add_argument('--repo',type=P,required=True);ap.add_argument('--catalog',type=P,required=True);ap.add_argument('--input',type=P,required=True);ap.add_argument('--artifact-root',type=P,required=True);ap.add_argument('--out',type=P,required=True);ap.add_argument('--build-id',required=True);ap.add_argument('--require-complete',action='store_true');a=ap.parse_args(argv)
    check(re.fullmatch('[A-Za-z0-9_.-]+',a.build_id) is not None,'invalid build id')
    a.repo=a.repo.resolve();a.artifact_root=a.artifact_root.resolve();a.out=a.out.resolve()
    check(not a.out.exists(),'fresh output directory required; no stale image reuse');a.out.mkdir(parents=True)
    cat=read(a.catalog);sup=read(a.input);check(sup.get('schema_version')==1,'wrong native manifest schema')
    tools=load_module('catalog_tools',a.catalog.parent/'catalog_tools.py');tools.validate(cat)
    rows={key(r):r for r in cat['parts'] if r['active']};fits={f"{g['fit_family']}:{p['fit_profile']}":p for g in cat['fit_groups'] for p in g['profiles']}
    # Unknown/missing are explicit; do not stop rendering all other admitted native assets.
    unknown=sorted(set(sup.get('parts',{}))-set(rows));unknownf=sorted(set(sup.get('fit_profiles',{}))-set(fits));fail={};fitfail={};approved={};fitapproved={}
    renderer=a.repo/'cad/v22/native-gallery-ci/raster.cpp';rawpath=a.repo/'cad/v22/native-proof-ci/raw_audit.py'
    raw=load_module('real_raw_audit',rawpath)
    rev=subprocess.check_output(['git','-C',str(a.repo),'rev-parse','HEAD'],text=True).strip()
    check(sup.get('producer_commit')==rev and sup.get('catalog_sha256')==digest(a.catalog) and sup.get('source_only') is True,'producer manifest does not bind same checkout and exact catalog snapshot')
    with tempfile.TemporaryDirectory() as td:
        binary=P(td)/'render';driver=P(__file__).with_name('render_catalog.cpp')
        subprocess.run(['g++','-O3','-std=c++17','-I',str(renderer.parent),str(driver),'-o',str(binary)],check=True)
        for k,row in rows.items():
            m=sup.get('parts',{}).get(k)
            if m is None:fail[k]='missing current labeled native source assets';continue
            try:
                check(m.get('source')==row['source'],'input source does not match exact catalog record');source_gate(a.repo,row['source'])
                check(m.get('source_only') is True and isinstance(m.get('label_source'),dict) and isinstance(m.get('build_source'),dict) and m.get('producer_commit')==rev,'missing source-only label builder/producer provenance');source_gate(a.repo,m['label_source']);source_gate(a.repo,m['build_source'])
                for source in (m['source'],m['label_source'],m['build_source']):
                    actual_object=subprocess.check_output(['git','-C',str(a.repo),'rev-parse',rev+':'+source['path']],text=True).strip()
                    check(actual_object==source['object_sha'],'exact producer source no longer matches current checkout')
                step=require_file(a.artifact_root,m.get('step'),'.step');stl=require_file(a.artifact_root,m.get('stl'),'.stl');audit=require_file(a.artifact_root,m.get('audit'),'.json')
                report=read(audit);normal,up=label_gate(row,report,step,stl)
                from signed_fit_gate import require_signed_fit
                require_signed_fit(row,report)
                actual=raw.audit(stl);check(actual.get('topology_pass') is True,'independent actual raw gate failed')
                stem=k.replace(' ','-');dest=a.out/'parts'/stem;dest.mkdir(parents=True)
                # Copy exact artifacts; output has self-contained relative paths for completeness validator.
                for f in (step,stl,audit):shutil.copy2(f,dest/f.name)
                images=display(binary,dest/'native',[(stl,[0,0,0],[0,0,0])],normal,up)
                check(digest(stl)==m['stl']['sha256'],'native STL changed during display')
                independent=dest/'independent-raw.json';write(independent,actual)
                approved[k]=dict(build_id=a.build_id,part_number=row['part_number'],revision=row['revision'],source=row['source'],label_source=m['label_source'],build_source=m['build_source'],producer_commit=m['producer_commit'],audit_original_sha256=m.get('audit_original_sha256'),label_text=key(row),fit_text=row['label'].get('fit_text'),label_native_verified=True,raw_topology_pass=True,step=pin(dest/step.name,a.out),stl=pin(dest/stl.name,a.out),audit=pin(dest/audit.name,a.out),independent_raw=pin(independent,a.out),render=pin(images['iso'],a.out),renders={v:pin(x,a.out) for v,x in images.items()},render_input_sha256=m['stl']['sha256'],rendered_this_build=True)
            except Exception as e:fail[k]=str(e)
        for k,p in fits.items():
            m=sup.get('fit_profiles',{}).get(k);expected={key(r) for r in rows.values() if r['part_number'] in p['calibration_coupon_ids']}
            if m is None:fitfail[k]='missing exact native fit placement manifest';continue
            try:
                check(m.get('fit_key')==k and expected<=set(approved),'fit native labeled parts missing')
                # Source placement binds exact admitted STEP/STL hashes, then visualize rigid pose of copied actual files.
                # fit_gate resolves placement evidence in original input root, while native copied artifacts reside in out.
                approved_input={i:{**approved[i],'stl':sup['parts'][i]['stl'],'step':sup['parts'][i]['step']} for i in expected}
                items=fit_gate(p,m,expected,approved_input,a.artifact_root)
                dest=a.out/'fit'/k.replace(':','--');dest.mkdir(parents=True)
                images=display(binary,dest/'native',items,[0,0,1],[0,1,0]);check(all(digest(a.artifact_root/sup['parts'][i]['stl']['path'])==approved[i]['stl']['sha256'] for i in expected),'fit STL changed during render');pose=require_file(a.artifact_root,m['placement_evidence'],'.json');shutil.copy2(pose,dest/'placement.json')
                fitapproved[k]=dict(build_id=a.build_id,fit_key=k,nominal_clearance_value=p['nominal_clearance_value'],rendered_this_build=True,members={i:approved[i]['stl']['sha256'] for i in sorted(expected)},render=pin(images['iso'],a.out),renders={v:pin(x,a.out) for v,x in images.items()},placement_evidence=pin(dest/'placement.json',a.out))
            except Exception as e:fitfail[k]=str(e)
    build=dict(build_id=a.build_id,source_checkout=rev,source_catalog_sha256=digest(a.catalog),renderer_source_sha256=digest(renderer),driver_sha256=digest(driver),raw_audit_source_sha256=digest(rawpath),parts=approved,fit_profiles=fitapproved)
    write(a.out/'catalog-native-assets.json',build)
    completeness=tools.build_report(cat,build,a.out);completeness.update(part_errors=fail,fit_errors=fitfail,unknown_input_parts=unknown,unknown_input_fit_profiles=unknownf)
    completeness['complete']=completeness['complete'] and not(fail or fitfail or unknown or unknownf)
    write(a.out/'build-completeness.json',completeness)
    print(f"verified parts {len(approved)}/{len(rows)}, fit assemblies {len(fitapproved)}/{len(fits)}, complete={completeness['complete']}")
    return 1 if a.require_complete and not completeness['complete'] else 0
if __name__=='__main__':sys.exit(main())
