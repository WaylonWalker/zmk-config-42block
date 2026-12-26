"""Read-only catalog consumer audit and label-work queue.
Reuses existing metadata, native runner, signed-fit, and raw checkers.
No CAD rebuild, renderer, mutation of catalog, or release promotion.
"""
from pathlib import Path
from collections import Counter,defaultdict
from decimal import Decimal,InvalidOperation
import argparse,csv,hashlib,importlib.util,json,math,re,subprocess,sys,itertools
P=Path
PIN=re.compile(r'^[0-9a-f]{40}$');HASH=re.compile(r'^[0-9a-f]{64}$')
def sha(p):
    h=hashlib.sha256()
    with P(p).open('rb')as f:
        for b in iter(lambda:f.read(1<<20),b''):h.update(b)
    return h.hexdigest()
def pairs(rows):
    out={}
    for k,v in rows:
        if k in out:raise ValueError(f'duplicate JSON key {k}')
        out[k]=v
    return out
def read(p):return json.loads(P(p).read_text(),object_pairs_hook=pairs)
def check(ok,msg):
    if not ok:raise ValueError(msg)
def key(r):return r['part_number']+' '+r['revision']
def git(repo,*args):
    return subprocess.check_output(['git','-C',str(repo),*args],text=True,stderr=subprocess.DEVNULL).strip()
def load_module(name,path):
    s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def valid_num(x):return type(x) in (int,float) and math.isfinite(x)
def dec(x):
    check(valid_num(x),'non-numeric fit value')
    return Decimal(str(x))
def equal_num(a,b):return abs(dec(a)-dec(b))<Decimal('0.000000001')
def safe_path(repo,path):
    p=P(path);check(not p.is_absolute() and p.parts and p.parts[0]=='cad' and '..' not in p.parts,'unsafe CAD source path')
    q=(repo/p).resolve();check(q.is_relative_to(repo.resolve()),'source path escapes checkout');return q
def tracked_exact(repo,head,path):
    p=safe_path(repo,str(P(path).relative_to(repo))) if P(path).is_absolute() else safe_path(repo,str(path))
    rel=p.relative_to(repo).as_posix()
    check(p.is_file(),'tracked source evidence missing')
    actual=git(repo,'hash-object',str(p));expected=git(repo,'rev-parse',head+':'+rel)
    check(actual==expected,'working file differs from exact pinned source object')
    return dict(path=rel,commit=head,object_sha=expected,sha256=sha(p))
def source_status(repo,head,src):
    result={'state':'source_not_verified'}
    try:
        check(PIN.fullmatch(src.get('commit','')) and PIN.fullmatch(src.get('object_sha','')),'untrusted source commit/object SHA')
        safe_path(repo,src['path'])
        exact=git(repo,'rev-parse',src['commit']+':'+src['path'])
        check(exact==src['object_sha'],'pinned source object mismatch')
        current=git(repo,'rev-parse',head+':'+src['path'])
        result={'state':'exact_pinned_source_current' if current==exact else 'pinned_source_differs_from_checkout','source_object_sha':exact,'checkout_object_sha':current}
    except (ValueError,KeyError,TypeError,subprocess.CalledProcessError)as e:result['reason']=str(e)[:180]
    return result
def fit_contract(doc):
    """Cross-check row memberships and group profiles, including shared sides."""
    rows={r['part_number']:r for r in doc['parts']};expected=defaultdict(dict);groups={};errors=[]
    for g in doc['fit_groups']:
        fam=g['fit_family']
        for p in g['profiles']:
            k=fam+':'+p['fit_profile']
            try:
                check(k not in groups,'duplicate fit profile');groups[k]=(g,p)
                ids=p['calibration_coupon_ids'];check(isinstance(ids,list) and ids and len(ids)==len(set(ids)),'duplicate/missing fit member')
                for i in ids:
                    check(i in rows and rows[i]['active'],'fit member inactive or unknown')
                    expected[i][k]=p
                n=p.get('nominal_reference');check(isinstance(n,dict) and p.get('signed_delta_unit')=='mm' and n.get('unit')=='mm','missing signed dimension/reference unit')
                check(n.get('dimension')==g.get('nominal_clearance_dimension') and n==g.get('nominal_reference'),'nominal reference does not bind exact fit family dimension')
            except (ValueError,TypeError,KeyError,InvalidOperation)as e:
                errors.append({'fit':k,'reason':str(e)})
            # Decimal objects produced by dec are allowed for intermediate
            # arithmetic, not for JSON booleans or incoming field values.
            try:
                n=p['nominal_reference'];v=dec(p['nominal_clearance_value']);delta=dec(p['signed_delta'])
                check(abs(v-(dec(n['value'])+delta))<Decimal('1e-9'),'actual absolute clearance not nominal + signed delta')
                mode=p['fit_profile']
                check((mode=='tight' and delta<0)or(mode=='loose' and delta>0)or(mode in('standard','tuning')and delta==0),'fit profile disagrees with signed delta')
                disp='NOM' if delta==0 else format(delta,'+.2f')
                check(p['fit_display_profile']==disp,'fit display profile differs from signed delta')
                if mode=='tuning':check(isinstance(p.get('tuning_stock'),dict) and p['tuning_stock'].get('dimension')!=n.get('dimension') and p['tuning_stock'].get('unit')=='mm','tuning stock is not receiving clearance')
            except (ValueError,TypeError,KeyError,InvalidOperation)as e:errors.append({'fit':k,'reason':str(e)})
    row_errors=defaultdict(list)
    for i,r in rows.items():
        got={}
        try:
            for m in r.get('fit_memberships',[]):
                k=m['fit_family']+':'+m['fit_profile'];check(k not in got,'duplicate row fit membership');got[k]=m
            check(set(got)==set(expected[i]),'row fit membership set differs from current fit groups')
            if not got:continue
            union=set()
            for k,m in got.items():
                g,p=groups[k];union.update(p['calibration_coupon_ids'])
                for field in ('fit_profile','fit_display_profile','fit_label_text','nominal_reference','nominal_clearance_value','signed_delta','signed_delta_unit','calibration_coupon_ids','tuning_stock','physical_status'):
                    check(m.get(field)==p.get(field),f'row fit membership differs: {k} {field}')
                check(m.get('fit_family')==g['fit_family'] and m.get('matched_interface')==g['matched_interface'] and m.get('nominal_clearance_dimension')==g['nominal_clearance_dimension'],'wrong row fit family/interface/dimension')
            check(set(r['calibration_coupon_ids'])==union,'row calibration coupon references differ')
            if len(got)==1:
                m=next(iter(got.values()))
                for f in ('fit_family','fit_profile','fit_display_profile','nominal_reference','nominal_clearance_value','signed_delta','signed_delta_unit','nominal_clearance_dimension'):
                    check(r.get(f)==m.get(f),f'top-level fit record differs: {f}')
                check(r.get('clearance_unit')=='mm','fit clearance unit missing')
            else:
                check(r.get('fit_profile')=='shared' and r.get('fit_display_profile')=='COMMON' and r.get('nominal_clearance_value') is None and r.get('signed_delta') is None,'shared side mislabeled as distinct numeric geometry')
        except (ValueError,TypeError,KeyError)as e:row_errors[i].append(str(e))
    return groups,dict(row_errors),errors

def gallery_evidence(doc,row,history_root=None,repo=None):
    """Historical only. Exact manifest linkage + PNG bytes, never a current labeled asset."""
    out=[]
    for e in row.get('evidence',[]):
        if e.get('kind')!='validated_gallery_render':continue
        record=dict(scope=e.get('scope'),source_commit=e.get('source_commit'),gallery_commit=e.get('commit'),manifest_path=e.get('manifest_path'),state='historical_manifest_not_available')
        if history_root is None:out.append(record);continue
        try:
            check(e.get('commit')==doc['gallery_commit'] and e.get('label_bearing') is False,'gallery evidence not exact historical unmarked scope')
            rel=P(e['manifest_path']);check(not rel.is_absolute() and '..' not in rel.parts,'unsafe gallery path')
            p=(history_root/rel).resolve();check(p.is_relative_to(history_root.resolve()) and p.is_file(),'missing pinned historical manifest')
            if repo is not None:check(git(repo,'hash-object',str(p))==git(repo,'rev-parse',e['commit']+':'+str(rel)),'historical manifest differs from pinned Git object')
            m=read(p)
            check(m.get('variant')==row['variant'] and m.get('source_sha')==e['source_commit'] and str(m.get('run_id'))==str(e['run_id']) and m.get('artifact_name')==e['artifact_name'],'stale variant/source/run gallery metadata')
            check(m.get('source_only') is True and m.get('engineering_preview_only') is True and m.get('raw_topology_pass') is True,'historical engineering scope absent')
            mesh=m.get('meshes',{}).get(row.get('hand'),{}).get('mesh')
            check(mesh==e['mesh'] and mesh in m['render_inputs'],'wrong historical mesh hand/hash or render input')
            img=next((x for x in m['images'].values()if str(rel.parent/x['name'])==e['path']),None)
            check(img is not None and img['sha256']==e['sha256'],'gallery render descriptor mismatch')
            png=history_root/e['path'];check(png.resolve().is_relative_to(history_root.resolve()) and png.is_file() and png.stat().st_size==img['bytes'] and sha(png)==img['sha256'],'gallery PNG bytes/hash mismatch')
            if repo is not None:check(git(repo,'hash-object',str(png))==git(repo,'rev-parse',e['commit']+':'+e['path']),'historical PNG differs from pinned Git object')
            record.update(state='historical_manifest_and_png_match',manifest_sha256=sha(p),png_sha256=sha(png),mesh_sha256=mesh['sha256'],historical_scope=m['scope'],scope='historical engineering manifest and actual PNG bytes match; native mesh not downloaded, not labeled current build')
        except (ValueError,TypeError,KeyError,OSError,subprocess.CalledProcessError)as ex:record.update(state='historical_evidence_mismatch',reason=str(ex))
        out.append(record)
    return out

def artifact_bytes(root,descriptor,runner,ext=None):
    p=runner.require_file(root,descriptor,ext)
    check(type(descriptor.get('bytes'))is int and p.stat().st_size==descriptor['bytes'],'artifact descriptor missing/wrong exact bytes')
    check(HASH.fullmatch(descriptor['sha256'])is not None,'invalid artifact digest')
    return p
def raw_evidence_check(a,stl_p,raw):
    # Read actual independent raw evidence, then rerun existing lightweight
    # raw validator if bytes present. No OCC/build/render.
    check(a.get('topology_pass') is True,'independent raw report failed or absent')
    check(all(a.get(k)==0 for k in ('boundary','duplicate','degenerate','nonmanifold','winding_conflicts')) and a.get('components')==1,'independent raw topology counters not valid')
    obs=raw.audit(stl_p)
    check(obs.get('topology_pass') is True and all(obs.get(k)==a.get(k)for k in ('triangles','vertices','boundary','duplicate','degenerate','nonmanifold','winding_conflicts','components')),'actual independent raw rerun differs/fails')
    return obs

def verify_part(repo,head,row,item,root,bid,runner,signed,raw):
    check(item.get('build_id')==bid and item.get('part_number')==row['part_number'] and item.get('revision')==row['revision'],'stale/wrong build or part revision')
    check(item.get('source')==row['source'] and item.get('producer_commit')==head,'native manifest source/producer mismatch')
    for field in ('source','label_source','build_source'):
        src=item.get(field)
        check(isinstance(src,dict),'missing native source provenance: '+field)
        check(source_status(repo,head,src)['state']=='exact_pinned_source_current','stale/unverified native source pin: '+field)
    check(item.get('label_text')==row['label']['text'] and item.get('fit_text')==row['label'].get('fit_text'),'manifest label/fit text mismatch')
    check(item.get('rendered_this_build') is True and item.get('label_native_verified') is True and item.get('raw_topology_pass') is True,'missing claimed native per-build evidence')
    step=artifact_bytes(root,item.get('step'),runner,'.step');stl=artifact_bytes(root,item.get('stl'),runner,'.stl')
    audit_path=artifact_bytes(root,item.get('audit'),runner,'.json')
    actual_raw=artifact_bytes(root,item.get('independent_raw'),runner,'.json')
    png=artifact_bytes(root,item.get('render'),runner,'.png')
    check(item.get('render_input_sha256')==sha(stl),'stale render input SHA')
    renders=item.get('renders',{});check(set(renders)=={'iso','label','underside'},'missing exact native render views')
    check(renders['iso']==item['render'],'render/iso bytes differ')
    for d in renders.values():artifact_bytes(root,d,runner,'.png')
    # Existing actual producer admission gate, not a duplicated/loosened
    # schema. It may refuse compact historical labels; report that blocker.
    a=read(audit_path);runner.label_gate(row,a,step,stl);signed.require_signed_fit(row,a)
    # Artwork must have a real independent audit result, not booleans only.
    raw_evidence_check(read(actual_raw),stl,raw)
    return dict(verified=True,label_audit_sha256=sha(audit_path),stl_sha256=sha(stl),render_sha256=sha(png),step_sha256=sha(step),
                scope='current manifest and exact file/audit hashes checked; existing native gate + independent raw rerun; no CAD rebuild/physical tests')

def verify_fit(k,p,record,expected,part_records,verified,root,bid,runner):
    check(record.get('build_id')==bid and record.get('fit_key')==k and record.get('rendered_this_build') is True,'stale fit rendering')
    check(record.get('nominal_clearance_value')==p['nominal_clearance_value'],'wrong absolute fit clearance')
    check(set(record.get('members',{}))==expected and expected<=set(verified),'fit membership missing, wrong revision, or unverified native parts')
    for i,h in record['members'].items():check(h==verified[i]['stl_sha256'],'wrong fit member STL hash')
    pic=artifact_bytes(root,record.get('render'),runner,'.png')
    check(set(record.get('renders',{}))=={'iso','label','underside'} and record['renders']['iso']==record['render'],'fit render set missing or mismatched')
    for d in record['renders'].values():artifact_bytes(root,d,runner,'.png')
    placement=artifact_bytes(root,record.get('placement_evidence'),runner,'.json')
    evidence=read(placement)
    # Reconstruct the producer-style request from actual immutable source
    # placement audit. Existing fit_gate checks exact member STEP/STL and pose.
    request=dict(fit_key=k,nominal_clearance_value=p['nominal_clearance_value'],members=evidence.get('members',{}),placement_evidence=record['placement_evidence'])
    runner.fit_gate(p,request,expected,{i:part_records[i]for i in expected},root)
    return dict(verified=True,render_sha256=sha(pic),placement_sha256=sha(placement))

def compare_successor(repo,head,canonical,successor):
    """Separate proposed registry; inspect committed source/audits, no promotion."""
    by={p['part_number']:p for p in canonical['parts']};out=[]
    for r in successor['parts']:
        old=by.get(r['part_number'])
        if old==r:continue
        changes=sorted(k for k in set(r)|set(old or {}) if r.get(k)!=(old or {}).get(k))
        x=dict(part_number=r['part_number'],canonical_revision=(old or {}).get('revision'),proposed_revision=r['revision'],changed_fields=changes,
               status='proposal_only',release=r['release'],label_status=r['label']['status'],current_catalog_build=False,reason=r.get('catalog_native_admission','separate successor proposal'))
        for field,desc in [('source_successor',r.get('source_successor')),('historical_audit',r.get('historical_native_proof',{}).get('audit'))]:
            if not desc:continue
            try:
                pin=tracked_exact(repo,head,desc['path']);check(pin['sha256']==desc['sha256'],'tracked bytes differ from proposed proof/source')
                x[field]={**pin,'proposed_git_commit':desc.get('git_commit'),'state':'tracked_at_checkout_but_proposal_pin_unset' if desc.get('git_commit') is None else 'tracked_exact'}
                if field=='historical_audit':
                    a=read(repo/desc['path']);actual_identity=a.get('part_number')
                    check(actual_identity in (r['part_number']+'-'+r['revision'],r['part_number']),'historical audit ID differs')
                    if actual_identity==r['part_number']:check(a.get('revision')==r['revision'],'historical audit revision differs')
                    lines=a.get('lines',a.get('printed_lines'));check(lines==r['historical_native_proof']['actual_printed_lines'],'historical audit text differs')
                    check(a.get('file_sha256',a.get('files_sha256'))==r['historical_native_proof']['native_file_sha256'],'historical native file hashes differ')
                    x[field]['actual_printed_lines']=lines;x[field]['raw_claim']=a.get('raw',a.get('direct_raw'))
                    x[field]['scope']='committed audit metadata matched; native STEP/STL bytes not supplied to current manifest, not current label certification'
            except (ValueError,KeyError,TypeError,OSError,subprocess.CalledProcessError)as ex:x[field]={'state':'mismatch_or_missing','reason':str(ex)}
        x['revision_history']=[v.get('revision')for v in r.get('revision_history',[])]
        x['revision_candidates']=[v.get('revision')for v in r.get('revision_candidates',[])]
        out.append(x)
    return dict(changed_rows=out,reserved_provisional_ids=successor.get('reserved_provisional_ids',[]))

def manifest_header(build,repo,head,catalog_sha):
    check(isinstance(build,dict) and isinstance(build.get('parts'),dict) and isinstance(build.get('fit_profiles'),dict),'invalid current native asset manifest structure')
    check(re.fullmatch(r'[A-Za-z0-9_.-]+',build.get('build_id','')) is not None,'missing native build identity')
    check(build.get('source_checkout')==head,'stale native manifest checkout')
    check(build.get('source_catalog_sha256')==catalog_sha,'stale signed catalog digest')
    for key_name,path in [('renderer_source_sha256','cad/v22/native-gallery-ci/raster.cpp'),('driver_sha256','cad/v22/dec26-catalog-render-runner/render_catalog.cpp'),('raw_audit_source_sha256','cad/v22/native-proof-ci/raw_audit.py')]:
        check(build.get(key_name)==sha(repo/path),'stale native proof tool source: '+key_name)

def release_check(row,current,build,manifest_sha):
    if row.get('release') is not True:return False,'registry not released'
    if not current:return False,'declared release missing exact current native evidence'
    check(row.get('label',{}).get('status')=='native_verified' and row.get('physical_status')=='qualified','declared release lacks verified label/physical qualification')
    # Current catalog intentionally has null current_native_assets. Do not
    # invent a lifecycle URL or authorize release with only a renderer report.
    a=row.get('current_native_assets')
    check(isinstance(a,dict),'declared release missing explicit current artifact lifecycle reference')
    check(a.get('build_id')==build['build_id'] and a.get('manifest_sha256')==manifest_sha and a.get('stl_sha256')==current['stl_sha256'] and a.get('step_sha256')==current['step_sha256'],'released asset reference differs from current native hash/build')
    return True,'catalog release and matching actual evidence'

def report(repo,catalog,manifest=None,artifact_root=None,history_root=None,successor=None,expected_checkout=None):
    repo=P(repo).resolve();head=git(repo,'rev-parse','HEAD')
    if expected_checkout:check(head==expected_checkout,'wrong source checkout')
    cat_path=P(catalog).resolve();pin=tracked_exact(repo,head,cat_path);cat_sha=pin['sha256'];doc=read(cat_path)
    tools=load_module('existing_catalog_tools',repo/'cad/v22/dec26-part-catalog-v1/catalog_tools.py')
    runner=load_module('existing_render_catalog',repo/'cad/v22/dec26-catalog-render-runner/render_catalog.py')
    signed=load_module('existing_signed_fit',repo/'cad/v22/dec26-catalog-render-runner/signed_fit_gate.py')
    # Existing registry validation remains a prerequisite, but explicit
    # fail-closed checks below supplement assert-based historical validator.
    tools.validate(doc)
    check(doc['schema_version']==1 and isinstance(doc['parts'],list),'invalid catalog schema')
    check(len({r['part_number']for r in doc['parts']})==len(doc['parts']),'duplicate controlled part ID')
    check(len({r['geometry_key']for r in doc['parts']})==len(doc['parts']),'duplicate geometry identity')
    for r in doc['parts']:
        check(re.fullmatch(r'TMK-\d{4}',r['part_number']) and re.fullmatch(r'R\d{2}',r['revision']) and r['label']['text']==key(r),'bad controlled identity')
        check(type(r['active']) is bool and type(r['release']) is bool,'invalid active/release flags')
    groups,row_fit_errors,fit_errors=fit_contract(doc)
    rows={key(r):r for r in doc['parts'] if r['active']};by_id={r['part_number']:r for r in doc['parts']}
    source_cache={}
    def src(r):
        s=r['source'];k=(s['commit'],s['path'],s.get('object_sha'))
        if k not in source_cache:source_cache[k]=source_status(repo,head,s)
        return source_cache[k]
    if successor:tracked_exact(repo,head,P(successor).resolve())
    proposal=compare_successor(repo,head,doc,read(successor)) if successor else {'changed_rows':[],'reserved_provisional_ids':[]}
    proposal_by={x['part_number']:x for x in proposal['changed_rows'] if x['proposed_revision']!=x['canonical_revision']}
    manifest_state='not_supplied';manifest_errors=[];build={};manifest_sha=None;artefacts=None
    if manifest is not None:
        try:
            check(artifact_root is not None,'manifest requires explicit artifact root')
            artefacts=P(artifact_root).resolve();mp=P(manifest).resolve()
            check(mp.is_relative_to(artefacts) and mp.is_file(),'manifest missing/outside explicit artifact root')
            build=read(mp);manifest_sha=sha(mp);manifest_header(build,repo,head,cat_sha)
            manifest_state='exact_header_admitted'
        except (ValueError,KeyError,TypeError,OSError)as e:manifest_state='rejected';manifest_errors.append(str(e))
    actual_parts=build.get('parts',{}) if isinstance(build,dict) and isinstance(build.get('parts',{}),dict) else {}
    actual_fits=build.get('fit_profiles',{}) if isinstance(build,dict) and isinstance(build.get('fit_profiles',{}),dict) else {}
    unknown_parts=[]
    for k in sorted(set(actual_parts)-set(rows)):
        m=re.fullmatch(r'(TMK-\d{4}) (R\d{2})',k)
        known=by_id.get(m.group(1)) if m else None
        unknown_parts.append(dict(key=k,reason='retired ID' if known and not known['active'] else 'stale revision' if known else 'unknown/malformed registry ID',
                                  current_revision=known['revision']if known else None))
    unknown_fits=sorted(set(actual_fits)-set(groups))
    # Keep the existing completeness report visible but never elevate it
    # when its manifest header or actual audit contents fail stronger checks.
    try:baseline=tools.build_report(doc,build if actual_parts or actual_fits else None,artefacts)
    except Exception as e:baseline={'complete':False,'error':'existing metadata report could not parse: '+str(e)}
    verified={};invalid={}
    if manifest_state=='exact_header_admitted':
        raw=load_module('existing_raw_audit',repo/'cad/v22/native-proof-ci/raw_audit.py')
        for k,r in rows.items():
            item=actual_parts.get(k)
            if item is None:continue
            try:
                check(not row_fit_errors.get(r['part_number']),'invalid signed catalog fit row')
                check(src(r)['state']=='exact_pinned_source_current','catalog source pin not current')
                verified[k]=verify_part(repo,head,r,item,artefacts,build['build_id'],runner,signed,raw)
            except Exception as e:invalid[k]=str(e)
    part_rows=[];release_errors=[]
    for r in doc['parts']:
        i=r['part_number'];k=key(r);status=src(r)
        history=gallery_evidence(doc,r,P(history_root).resolve() if history_root else None,repo)
        actions=[];priority=9;current=verified.get(k)
        if not r['active']:
            disposition='retired';current_status='not_expected_retired'
            if r['release']:release_errors.append({'part':k,'reason':'retired part declared released'})
        else:
            if i in proposal_by:priority=0;actions.append('Resolve separate proposed '+proposal_by[i]['proposed_revision']+' source/audit pin and compact label admission; do not relabel current revision.')
            if row_fit_errors.get(i):actions.append('Correct signed fit membership mismatch.');priority=min(priority,0)
            if status['state']!='exact_pinned_source_current':actions.append('Resolve pinned source object/current checkout mismatch before label modeling.');priority=min(priority,0)
            if r['status']=='representative_only':
                actions.append('Complete exact full native geometry before labeling representative stock.');priority=min(priority,3)
            elif r['status']=='prototype_verified':
                actions.append('Resolve actual native output role and select verified nonfunctional label face/guards.');priority=min(priority,1)
            else:
                actions.append('Regenerate exact source geometry and resolve output role before native label modeling.');priority=min(priority,2)
            if current:
                actions.append('Run actual physical print, readability and matched-interface qualification.');priority=min(priority,4)
                try:released,why=release_check(r,current,build,manifest_sha)
                except ValueError as e:released=False;why=str(e);release_errors.append({'part':k,'reason':why})
                disposition='released' if released else 'provisional'
                current_status='current_native_evidence_verified'
            else:
                disposition='missing'
                if r['release']:release_errors.append({'part':k,'reason':'declared release missing exact current native evidence'})
                if manifest_state=='rejected':current_status='invalid_manifest_header'
                elif k in invalid:current_status='invalid_current_native_evidence'
                elif r['label']['status']=='required_unimplemented':current_status='missing_current_native_label'
                else:current_status='missing_current_native_asset'
                actions.append('Generate actual native label STEP/STL and complete independent raw + STEP/guard/fit audit, then same-build renderer.')
            if r.get('physical_status')!='qualified':actions.append('Physical qualification remains pending; no released print.')
        part_rows.append(dict(part_number=i,revision=r['revision'],key=k,name=r['name'],category=r['category'],variant=r['variant'],hand=r.get('hand'),
            geometry_key=r['geometry_key'],source=r['source'],source_status=status,catalog_engineering_status=r['status'],catalog_label_status=r['label']['status'],
            physical_status=r['physical_status'],declared_release=r['release'],disposition=disposition,current_status=current_status,current_native_evidence=current,
            current_native_error=invalid.get(k),historical_evidence=history,fit_errors=row_fit_errors.get(i,[]),fit_memberships=[m['fit_family']+':'+m['fit_profile']for m in r.get('fit_memberships',[])],
            priority=priority,next_actions=actions,proposed_revision=proposal_by[i]['proposed_revision']if i in proposal_by else None))
    fit_rows=[]
    for k,(g,p) in sorted(groups.items()):
        expected={key(by_id[i])for i in p['calibration_coupon_ids']if i in by_id and by_id[i]['active']}
        missing=sorted(expected-set(verified));error=None;fit_verified=None
        if manifest_state=='exact_header_admitted' and k in actual_fits:
            try:
                check(not any(e['fit']==k for e in fit_errors),'signed fit catalog profile invalid')
                fit_verified=verify_fit(k,p,actual_fits[k],expected,actual_parts,verified,artefacts,build['build_id'],runner)
            except Exception as e:error=str(e)
        fit_rows.append(dict(fit_key=k,dimension=g['nominal_clearance_dimension'],nominal_reference=p.get('nominal_reference'),actual_clearance_mm=p['nominal_clearance_value'],signed_delta_mm=p.get('signed_delta'),fit_display_profile=p.get('fit_display_profile'),tuning_stock=p.get('tuning_stock'),member_revisions=sorted(expected),missing_current_members=missing,
            current_fit_evidence=fit_verified,current_fit_error=error,status='provisional_exact_fit_render' if fit_verified else 'missing_or_invalid_fit_render',physical_status=p['physical_status'],
            next_action='Generate exact source-specific member labels first; same-build independent fit placement and physical calibration required.' if missing or not fit_verified else 'Physical fit/print qualification required.'))
    summary=dict(total_parts=len(part_rows),active_parts=len(rows),retired_parts=len(part_rows)-len(rows),declared_release_parts=sum(x['declared_release'] for x in part_rows),released_parts=sum(x['disposition']=='released' for x in part_rows),provisional_current_parts=sum(x['disposition']=='provisional' for x in part_rows),missing_current_parts=sum(x['disposition']=='missing' for x in part_rows),
         historical_verified_linkage_parts=sum(any(e['state']=='historical_manifest_and_png_match' for e in x['historical_evidence'])for x in part_rows),
         historical_verified_linkage_records=sum(e['state']=='historical_manifest_and_png_match' for x in part_rows for e in x['historical_evidence']),
         expected_fit_profiles=len(groups),verified_current_fit_profiles=sum(bool(x['current_fit_evidence']) for x in fit_rows),source_status_counts=dict(Counter(x['source_status']['state']for x in part_rows)),proposed_revision_changes=len(proposal_by))
    # Catalog completeness is engineering-only and stricter than historical
    # metadata completeness. Never equated to physical release.
    complete=(manifest_state=='exact_header_admitted' and len(verified)==len(rows) and all(x['current_fit_evidence']for x in fit_rows) and not(unknown_parts or unknown_fits or release_errors or fit_errors or row_fit_errors) and all(src(r)['state']=='exact_pinned_source_current'for r in rows.values()))
    return dict(schema=1,scope='read-only manufacturing traceability evidence audit; no CAD regeneration, no publication/release promotion, no physical qualification',
      checkout=head,catalog=pin,manifest=dict(state=manifest_state,sha256=manifest_sha,errors=manifest_errors,unknown_part_records=unknown_parts,unknown_fit_records=unknown_fits),
      summary=summary,complete_current_engineering_evidence=complete,existing_metadata_completeness=baseline,release_errors=release_errors,catalog_fit_errors=fit_errors,catalog_row_fit_errors=row_fit_errors,
      successor_proposal=proposal,parts=part_rows,fit_profiles=fit_rows)

def write_worklist(path,result):
    fields=['priority','part_number','revision','variant','category','current_status','engineering_status','label_status','physical_status','source_commit','source_path','source_output','source_pin_state','proposed_revision','next_actions']
    active=[r for r in result['parts']if r['disposition']!='retired']
    with P(path).open('w',newline='')as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
        for p in sorted(active,key=lambda x:(x['priority'],x['category'],x['part_number'])):
            w.writerow(dict(priority=p['priority'],part_number=p['part_number'],revision=p['revision'],variant=p['variant'],category=p['category'],current_status=p['current_status'],engineering_status=p['catalog_engineering_status'],label_status=p['catalog_label_status'],physical_status=p['physical_status'],
               source_commit=p['source']['commit'],source_path=p['source']['path'],source_output=p['source'].get('output'),source_pin_state=p['source_status']['state'],proposed_revision=p['proposed_revision'],next_actions=' | '.join(p['next_actions'])))
def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=P,required=True);p.add_argument('--expected-checkout')
    p.add_argument('--catalog',type=P);p.add_argument('--manifest',type=P);p.add_argument('--artifact-root',type=P);p.add_argument('--history-root',type=P);p.add_argument('--successor',type=P)
    p.add_argument('--report',type=P,required=True);p.add_argument('--worklist',type=P,required=True);p.add_argument('--require-complete',action='store_true')
    u=p.parse_args(argv)
    cat=u.catalog or u.repo/'cad/v22/dec26-part-catalog-v1/catalog.json'
    d=report(u.repo,cat,u.manifest,u.artifact_root,u.history_root,u.successor,u.expected_checkout)
    u.report.write_text(json.dumps(d,indent=2,sort_keys=True)+'\n');write_worklist(u.worklist,d)
    print(json.dumps(d['summary'],sort_keys=True))
    if d['manifest']['state']=='rejected' or d['release_errors'] or d['catalog_fit_errors'] or d['catalog_row_fit_errors'] or d['manifest']['unknown_part_records'] or d['manifest']['unknown_fit_records']:return 2
    if any(x['current_native_error'] or x['source_status']['state']!='exact_pinned_source_current' or any(e['state']=='historical_evidence_mismatch' for e in x['historical_evidence']) for x in d['parts']) or any(x['current_fit_error'] for x in d['fit_profiles']):return 2
    return 1 if u.require_complete and not d['complete_current_engineering_evidence'] else 0
if __name__=='__main__':raise SystemExit(main())
