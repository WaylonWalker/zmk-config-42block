"""Synthetic provenance and guard fixtures only. No actual Macro9 geometry loaded."""
from pathlib import Path
from unittest.mock import patch
import tempfile,json,math,struct,copy,shutil
import capture_evidence as E
from capture_evidence import *
out=Path('audit');out.mkdir(exist_ok=True);results=[]
def passcase(name,fn):
    v=fn();results.append({'name':name,'expected_pass':True,'actual_pass':True});print(results[-1],flush=True);return v
def reject(name,fn):
    try:fn()
    except Reject as e:results.append({'name':name,'expected_pass':False,'actual_pass':False,'failure':str(e)});print(results[-1],flush=True);return
    raise AssertionError('accepted '+name)
def write_json(p,x):p.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
def stl(p,tris):
    p.write_bytes(b'\0'*80+struct.pack('<I',len(tris))+b''.join(struct.pack('<12fH',0,0,1,*[v for vertex in tri for v in vertex],0)for tri in tris))
rt=passcase('actual-runtime-linked-occt-identity',runtime)
assert rt['cadquery']=='2.7.0' and rt['OCCT_linked_TKernel_version']=='7.8.1'
(out/'runtime-identity.json').write_text(json.dumps(rt,indent=2)+'\n')
with tempfile.TemporaryDirectory() as tmp:
    D=Path(tmp)
    tris=[[[-46,-42,0],[46,-42,0],[46,42,0]],[[-46,-42,18],[46,42,18],[-46,42,18]]]
    f=D/'a.stl';g=D/'g.stl';h=D/'h.stl';stl(f,tris);stl(g,[list(reversed(t))for t in reversed(tris)]);stl(h,tris+[tris[0]])
    a,b,c=map(raw_identity,(f,g,h))
    passcase('raw-canonical-order-winding-invariance',lambda:must(a['canonical_triangle_vertex_multiset_sha256']==b['canonical_triangle_vertex_multiset_sha256'] and a['sha256']!=b['sha256'],'canonical order invariance'))
    passcase('raw-canonical-multiplicity',lambda:must(a['canonical_triangle_vertex_multiset_sha256']!=c['canonical_triangle_vertex_multiset_sha256'],'multiplicity lost'))
    passcase('raw-pose-bounds',lambda:check_bounds(a['bounds_mm'],PRINT_BOUNDS,'synthetic print'))
    reject('bad-raw-pose',lambda:check_bounds([v+1 for v in a['bounds_mm']],PRINT_BOUNDS,'bad pose'))
    bad=D/'bad.stl';bad.write_bytes(f.read_bytes()[:-1]);reject('truncated-binary-raw',lambda:raw_identity(bad))
    nan=D/'nan.stl';badtri=copy.deepcopy(tris);badtri[0][0][0]=float('nan');stl(nan,badtri);reject('nonfinite-binary-raw',lambda:raw_identity(nan))
    # Mock hard-coded source SHA anchors ONLY for synthetic files, never actual.
    names=['before','after','producer_source','reviewed_source','serial_source','cutter']
    files={n:D/(n+'.fixture')for n in names}
    for n,p in files.items():p.write_text('SYNTHETIC '+n)
    log=D/'log.json';manifest=D/'manifest.json';trust=D/'trust.json'
    hashes={n:sha(p)for n,p in files.items()}
    for n in PRODUCER_DEPS:shutil.copy2(Path(E.__file__).with_name(n),D/n)
    deps={n:sha(D/n)for n in PRODUCER_DEPS}
    default={'before_mm3':200.,'expected_pre_mm3':4.,'after_mm3':196.00002,'removed_mm3':200.-196.00002,'residual_mm3':0.}
    default['delta_mm3']=abs(default['removed_mm3']-default['expected_pre_mm3']);default['pass']=False
    rec={'scope':'one first hidden M4 pilot diagnostic only','wrapper_version':WRAPPER_VERSION,'source_ref':SOURCE_REF,'runtime':rt,'producer_source_sha256':hashes['producer_source'],'producer_dependency_sha256s':deps,'before_step_sha256':hashes['before'],'reviewed_source_sha256':hashes['reviewed_source'],'serial_source_sha256':hashes['serial_source'],'generic_cutter_sha256':hashes['cutter'],'after_step_sha256':hashes['after'],'direct_raw_sha256':sha(f),'units':UNITS,'fixed_source_pose':POSE,'source_pilot_profile':PROFILE,'print_translation_mm':PRINT_TRANSLATION,'original_native_default':default,'historical_default_failure':HISTORIC,'original_candidate_native_volume_mm3':default['after_mm3'],'native_world_bounds_mm':WORLD_BOUNDS,'raw_identity':a,'original_direct_raw_topology':{'synthetic_evidence_placeholder_not_geometry_audit':True}}
    def mk(record=rec,trust_edit=None):
        write_json(log,record);m=dict(record,producer_log_sha256=sha(log));write_json(manifest,m)
        t={k:m[k]for k in ('wrapper_version','source_ref','runtime','producer_source_sha256','producer_dependency_sha256s','before_step_sha256','reviewed_source_sha256','serial_source_sha256','generic_cutter_sha256','after_step_sha256','direct_raw_sha256','producer_log_sha256','units','fixed_source_pose','source_pilot_profile','print_translation_mm')}
        t.update(scope='root-independent-first-pilot-diagnostic-capture-pin',capture_manifest_sha256=sha(manifest),raw_canonical_triangle_vertex_multiset_sha256=a['canonical_triangle_vertex_multiset_sha256'])
        if trust_edit:trust_edit(t)
        write_json(trust,t);return sha(trust)
    def verify(pin):
        return verify_trust(trusted_path=trust,trusted_sha=pin,manifest_path=manifest,producer_source=files['producer_source'],producer_log=log,before=files['before'],after=files['after'],direct_raw=f,reviewed_source=files['reviewed_source'],serial_source=files['serial_source'],cutter=files['cutter'],runtime_actual=rt)
    with patch.multiple(E,BASE_SHA=hashes['before'],CUTTER_SHA=hashes['cutter'],REVIEWED_SHA=hashes['reviewed_source'],SERIAL_SHA=hashes['serial_source']):
        pin=mk();_,bnd=passcase('synthetic-independently-pinned-capture',lambda:verify(pin))
        assert not bnd['original_in_memory_default']['pass'] and bnd['historical_default_failure']==HISTORIC
        reject('wrong-out-of-band-pin',lambda:verify('0'*64))
        # Self-reissued manifest/trust cannot change independent pin.
        rec2=copy.deepcopy(rec);rec2['units']='in';mk(rec2);reject('self-reissued-trust-wrong-external-pin',lambda:verify(pin))
        pin=mk();old=files['producer_source'].read_bytes();files['producer_source'].write_bytes(old+b'tamper');reject('tampered-actual-producer-source',lambda:verify(pin));files['producer_source'].write_bytes(old)
        pin=mk();dep=D/'capture_evidence.py';old=dep.read_bytes();dep.write_bytes(old+b'tamper');reject('tampered-producer-dependency',lambda:verify(pin));dep.write_bytes(old)
        pin=mk();old=manifest.read_bytes();manifest.write_bytes(old+b' ');reject('tampered-manifest',lambda:verify(pin));manifest.write_bytes(old)
        pin=mk();old=log.read_bytes();log.write_bytes(old+b' ');reject('tampered-original-capture-log',lambda:verify(pin));log.write_bytes(old)
        pin=mk();old=f.read_bytes();f.write_bytes(g.read_bytes());reject('substituted-direct-raw-even-canonical-same',lambda:verify(pin));f.write_bytes(old)
        pin=mk(trust_edit=lambda t:t.update(raw_canonical_triangle_vertex_multiset_sha256='0'*64));reject('bad-pinned-canonical-raw',lambda:verify(pin))
        for nm,k,value in [('wrong-units','units','in'),('wrong-pose','fixed_source_pose',[38,34]),('wrong-runtime','runtime',dict(rt,OCCT_linked_TKernel_version='0.0.0')),('wrong-print-translation','print_translation_mm',[0,0,0]),('historic-red-erased','historical_default_failure',dict(HISTORIC,pass_=True)),('wrong-native-mass','original_candidate_native_volume_mm3',197.)]:
            r2=copy.deepcopy(rec);r2[k]=value;pin=mk(r2);reject(nm,lambda:verify(pin))
        pin=mk(trust_edit=lambda t:t.update(producer_source_sha256='0'*64));reject('wrong-independent-producer-source-pin',lambda:verify(pin))
        badd=copy.deepcopy(rec);badd['original_native_default']['pass']=True;pin=mk(badd);reject('old-default-failure-mislabeled',lambda:verify(pin))
e=math.pi*.025**2*.5
passcase('dual-marker-valid',lambda:both_guard(e,e,'marker',e))
reject('default-marker-fails-adaptive-passes',lambda:both_guard(e+2e-10,e,'marker',e))
reject('adaptive-marker-fails-default-passes',lambda:both_guard(e,e+2e-10,'marker',e))
reject('default-cavity-fails-adaptive-passes',lambda:both_guard(1e-5,0,'cavity'))
reject('adaptive-cavity-fails-default-passes',lambda:both_guard(0,1e-5,'cavity'))
reject('default-pilot-fails-adaptive-passes',lambda:both_guard(1e-6,0,'pilot'))
reject('adaptive-pilot-fails-default-passes',lambda:both_guard(0,1e-6,'pilot'))
reject('nonfinite-default',lambda:both_guard(float('nan'),0,'cavity'))
(out/'wrapper-regression-summary.json').write_text(json.dumps({'wrapper_version':WRAPPER_VERSION,'synthetic_only':True,'count':len(results),'all_expected':all(x['actual_pass']==x['expected_pass']for x in results),'cases':results},indent=2)+'\n')
print('ALL WRAPPER EXPECTATIONS PASSED',len(results),flush=True)
