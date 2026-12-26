"""Fail-closed, historical engineering proof for EXACT compact R02/R04 only.
Not a branch of current native label/fit release admission. Do not synthesize a
producer manifest or convert these records to catalog-current evidence.
"""
import argparse,hashlib,importlib.util,json,re,sys,math
from pathlib import Path
from compact_section import prove
BASE='88043f6b2a4048cebbdfbab2e7b7a0cf70fe7db2'
V='cad/v22/'
STAGE=V+'dec26-tmk9005-r02-9006-r04-tagless/'
PINS={
 'canonical':(V+'dec26-part-catalog-v1/catalog.json','edd01a49ed586dd423878432e376801df55f85874f758d49f5d71e15aff768b2'),
 'successor':(V+'dec26-catalog-calibration-successor/catalog.json','32319849cc1bec2329a9ecea808109dded0477d104438f60a07766960aeca927'),
 'catalog_tools':(V+'dec26-part-catalog-v1/catalog_tools.py','d14057ce317fb0cdbcfab2c51125f26e0df15e6a75990f242f6ff5043c62ca76'),
 'runner':(V+'dec26-catalog-render-runner/render_catalog.py','a66f028874e7200d12ebd4279cde4a10d6aa1f6aacbf40460c5b0ef40fd49a98'),
 'signed':(V+'dec26-catalog-fit-delta/signed_fit_gate.py','78561d5f788365bc808edc21ff4e6c6c084d4db6be106d5703063a1bfb6bc284'),
 'raw':(V+'native-proof-ci/raw_audit.py','621551d7ecfb20bfc4d2b5018d2a327e981104227518b99d544e6e80d8133c75'),
 'traceability':(V+'dec26-catalog-traceability/traceability_report.py','8c132d34dde7cd2f39060dfd176c3337d66a3d408125eff7c4768b44f7228297'),
 'source':(STAGE+'compact.py','ae9ef34220f6d83127cfd931d540ec26a11960abbdc6ffe400eb30ea5ca02dd9'),
 'archive_provenance':(STAGE+'SOURCE-ARCHIVE-PROVENANCE.json','a701dd7141e2d644f3d229e9847c7f26dfffca2f3903299ae97c2bb98011c229')}
PAIR={
 'TMK-9005':('R02',['9005','R02','N25'],'5fd8e4ab00ecf6db9ee1f311f3c449447185e034852c79ae17054532dd8b7b87'),
 'TMK-9006':('R04',['9006','R04'],'411346d0bb27d3a6463bdb329b84aa7c91af0bde94ba0486349afb7578abfd99')}
GUARDS={'mate','driver','heater','screw','pilot','insert_wall','roof_shell','head_access','shaft','bearing'}
def check(ok,msg):
    if not ok:raise ValueError(msg)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def zero(v):return type(v) in (int,float) and math.isfinite(v) and abs(v)<1e-7
def pairs(xs):
    out={}
    for k,v in xs:
        check(k not in out,'duplicate JSON key')
        out[k]=v
    return out
def read(p):return json.loads(p.read_text(),object_pairs_hook=pairs)
def mod(name,p):
    s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def digest_check(p,d):
    check(p.is_file() and sha(p)==d,'source/artifact hash mismatch: '+p.name);return p
def rows(doc):return {r['part_number']:r for r in doc['parts']}
def compact_semantics(part,old,row,a):
    check(part in PAIR,'compact exception not authorized for this part')
    rev,lines,_=PAIR[part]
    check(old['revision']=='R01' and row['revision']==rev and row['part_number']==part,'wrong revision or catalog baseline')
    check(row['active'] is True and row['release'] is False and row['current_native_assets'] is None and row['physical_status']=='pending','historical proposal lifecycle changed')
    check(row['label']['status']=='native_verified_engineering' and row['label']['text']==part+' '+rev,'bad catalog label identity')
    check(row['historical_native_proof']['current_catalog_build'] is False and row['source_successor']['git_commit'] is None,'cannot assert a producer/current build')
    check(a['part_number']==part+'-'+rev and a['lines']==lines==row['label']['actual_printed_lines']==row['historical_native_proof']['actual_printed_lines'],'actual label differs from narrow allowlist')
    check(a['tag'] is False and a['fit_nominal_mm']==.25 and a['fit_basis']=='matched receiver clearance; not pilot size','wrong compact geometry/fit basis')
    check(row['fit_memberships']==old['fit_memberships'],'fit membership changed from signed baseline')
    check(row.get('source')==old.get('source'),'proposal silently rebases old source')
    if part=='TMK-9005':
        f=row['fit_memberships'];check(len(f)==1,'center must have one nominal profile')
        m=f[0]
        check(m['fit_profile']=='standard' and m['fit_display_profile']=='NOM' and m['nominal_reference']['value']==.25 and m['nominal_reference']['unit']=='mm' and m['nominal_clearance_value']==.25 and m['signed_delta']==0 and m['signed_delta_unit']=='mm' and m['nominal_clearance_dimension']=='nominal receiving clearance' and m['calibration_coupon_ids']==['TMK-9005','TMK-9006'],'N25 exact nominal contract failed')
        return dict(printed_token='N25',decoded='NOM / ABS 0.25 mm',absolute_mm=.25,signed_delta_mm=0.,dimension='nominal receiving clearance',unit_on_part=False,scope='only the exact catalog-pinned calibration pair; not broad signed format')
    check(row['fit_profile']=='shared' and row['fit_display_profile']=='COMMON' and row['nominal_clearance_value'] is None and row['signed_delta'] is None,'shared side assigned a false numeric clearance')
    check({m['fit_profile']for m in row['fit_memberships']}=={'standard','tuning'},'shared membership changed')
    return dict(printed_token=None,decoded='COMMON SIDE by signed catalog context only',absolute_mm=None,signed_delta_mm=None,unit_on_part=False,scope='no COMMON text actually engraved; exact R02/R04 nominal pair only, tuning pair not proven')
def audit_checks(a,n):
    check(a['glyph_mm']==[2.8,4.4,.86] and a['text_gap_mm']==.9 and a['engraving_depth_mm']==.5,'wrong compact stroke/depth')
    check(set(a['guard_overlap_mm3'])==GUARDS and all(zero(x)for x in a['guard_overlap_mm3'].values()) and zero(a['outside_safe_removed_mm3']),'historical source guard audit failed')
    check(type(a['removed_mm3']) in (float,int) and a['removed_mm3']>0,'no actual historical label removal')
    g=a['actual_glyph_screen'];check(g['passed'] is True and g['pixel_mm']==.02 and len(g['components'])==n,'bad documented projected glyph screen')
    for c in g['components']:
        check({x['diameter_mm']for x in c['gates']}=={.4,.8},'missing glyph screen widths')
        for x in c['gates']:
            check(x['pass_screen'] is True and x['before_components']==x['after_components'] and x['retained_percent']>=65 and not x['raster_extra_holes_pixels'] and x['native_counter_count']==x['raster_hole_count'],'glyph connectivity/counter gate failed')
def rejected(fn):
    try:fn()
    except ValueError as ex:return str(ex)
    return None
def run(repo,bundle,archive,validator):
    files={k:digest_check(validator if k=='traceability' else repo/p,h)for k,(p,h)in PINS.items()}
    provenance=read(files['archive_provenance'])
    digest_check(archive,provenance['archive_sha256'])
    # Check every proof/archive input and source text, not just submitted booleans.
    for rel,d in provenance['source_text_sha256'].items():
        digest_check(bundle/rel,d);digest_check(repo/STAGE/rel,d)
    for rel,desc in provenance['excluded_binary_hashes'].items():
        check(digest_check(bundle/rel,desc['sha256']).stat().st_size==desc['bytes'],'archive byte count mismatch')
    c=read(files['canonical']);s=read(files['successor']);ct=mod('catalog_tools',files['catalog_tools'])
    ct.validate(c);ct.validate(s)
    t=mod('traceability',files['traceability'])
    for doc in [c,s]:
        _,row_errors,fit_errors=t.fit_contract(doc)
        check(not row_errors and not fit_errors,'existing signed-fit membership contract failed')
    runner=mod('runner',files['runner']);signed=mod('signed',files['signed']);raw=mod('raw',files['raw'])
    r={}
    for part,(rev,lines,auditsha) in PAIR.items():
        name=part+'-'+rev
        p=digest_check(bundle/'proof'/(name+'-audit.json'),auditsha);a=read(p)
        row=rows(s)[part];old=rows(c)[part]
        semantics=compact_semantics(part,old,row,a);audit_checks(a,sum(map(len,lines)))
        native={}
        for ext in ['step','stl']:
            f=bundle/'proof'/(name+'-compact.'+ext);h=a['file_sha256'][f.name]
            digest_check(f,h)
            check(row['historical_native_proof']['native_file_sha256'].get(f.name)==h,'different catalog historical artifact')
            native[ext]={'path':'proof/'+f.name,'sha256':h,'bytes':f.stat().st_size}
        step=bundle/native['step']['path'];stl=bundle/native['stl']['path']
        obs=raw.audit(stl);check(obs['topology_pass'] is True,'original native raw gate failed')
        prior=a['raw'];check(prior['pass'] is True and obs['triangles']==prior['triangles'] and obs['components']==prior['components'] and all(obs[k]==prior[k]==0 for k in ['degenerate','boundary','nonmanifold']) and obs['winding_conflicts']==prior['winding']==0,'independent raw differs from archive proof')
        section=prove(step,lines,part=='TMK-9006')
        check(abs(section['layers'][1]['actual_void_mm2']*.5-a['removed_mm3'])<1e-6,'historical removed-volume vs exact constant-section engraving depth mismatch')
        general=rejected(lambda:runner.label_gate(row,a,step,stl));check(general is not None,'general gate unexpectedly admitted legacy compact evidence')
        sr=rejected(lambda:signed.require_signed_fit(row,a))
        r[name]=dict(part_number=part,revision=rev,actual_printed_lines=lines,fit_semantics=semantics,native_artifacts=native,original_label_audit_sha256=auditsha,archive_source_sha256=PINS['source'][1],independent_raw=obs,native_section=section,original_guard_audit={'overlap_mm3':a['guard_overlap_mm3'],'outside_safe_removed_mm3':a['outside_safe_removed_mm3'],'scope':'hash-bound historical producer audit; not rerun as full native guard differential'},historical_compact_mark_verified=True,current_catalog_build=False,producer_commit=None,release=False,general_label_gate_rejection=general,general_signed_gate_rejection=sr,scope='strictly exact historical compact engineering mark only; no same-build render, no full differential or physical qualification')
    return dict(schema_version=1,scope='historical_compact_engineering_diagnostic_only',inspection_snapshot=BASE,source_hashes={k:v[1]for k,v in PINS.items()},archive_sha256=provenance['archive_sha256'],parts=r,current_native_parts_added=0,current_fit_assemblies_added=0,released_parts_added=0,unresolved=['actual producer commit was not recorded; no fabricated pin','general label native differential and STEP roundtrip contract not replayed','new same-build iso/label/underside render and fit placement missing','shared side does not physically say COMMON; contextual paired use only','N25 conveys nominal 0.25 mm by narrow pinned policy; no generic compact signed label admission','physical author approval and qualification pending'])
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,required=True);ap.add_argument('--bundle',type=Path,required=True);ap.add_argument('--archive',type=Path,required=True);ap.add_argument('--validator',type=Path);ap.add_argument('--report',type=Path,required=True);a=ap.parse_args()
    report=run(a.repo,a.bundle,a.archive,a.validator or a.repo/PINS['traceability'][0])
    import jsonschema
    jsonschema.validate(report,read(Path(__file__).with_name('report.schema.json')))
    a.report.write_text(json.dumps(report,indent=2)+'\n')
    print('Verified two historical compact native marks; zero catalog-current assets, assemblies, or releases.')
