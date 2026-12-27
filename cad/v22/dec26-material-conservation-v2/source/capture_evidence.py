"""Prospective wrapper rev2: independent capture binding and default guard semantics."""
import hashlib,json,math,platform,re,struct,importlib.metadata as md
from pathlib import Path
import numpy as np
import OCP,cadquery as cq
from material_v2 import Reject,must,finite
WRAPPER_VERSION='material-conservation-v2-prospective-wrapper-2'
SOURCE_REF='a81859721aafe54ada5b6a251cc27f06bfeef9bd'
BASE_SHA='1e9abc9ec270aabad1375e8ab9274793933b4318d446fe6ecc1d2d18b3650fa6'
CUTTER_SHA='e831de56b74287bd972920415a01c3029bfac42a610eae381ce4b158ed915319'
REVIEWED_SHA='878285c498f45c6c805a1fe62d980e96ceddab52af1edfcaac42b753942260a7'
SERIAL_SHA='ca666ec170d5e9cf5f619aa5e8c80ae183258ae00ed352fb914afe6955327a79'
PRODUCER_DEPS=('capture_evidence.py','material_v2.py','raw_mesh_audit_vector.py','serial_ops.py')
POSE=[-38,34];PROFILE=[[0,10.9],[2.8,10.9],[2.8,17.5],[.05,20.25],[0,20.25]]
UNITS='mm';PRINT_TRANSLATION=[0,0,-11];WORLD_BOUNDS=[-46,46,-42,42,11,29];PRINT_BOUNDS=[-46,46,-42,42,0,18]
BOUNDS_TOL=1e-4 # auxiliary pose diagnostic only, not material acceptance tolerance
HISTORIC={'before_pre_mm3':183.08351137110955,'removed_mm3':183.0835006654379,'delta_mm3':1.0705671655841797e-5,'residual_mm3':0.0,'pass':False}
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def require_hash(p,h):
    must(isinstance(h,str) and bool(re.fullmatch(r'[0-9a-f]{64}',h)) and sha(p)==h,'independent SHA mismatch: '+Path(p).name)
def runtime():
    # Actual loaded OCCT TKernel; OCP binding version alone is insufficient.
    maps=Path('/proc/self/maps').read_text().splitlines()
    lib={x.split()[-1] for x in maps if '/libTKernel' in x and '.so.' in x}
    must(len(lib)==1,'cannot uniquely identify actual loaded OCCT TKernel')
    p=Path(next(iter(lib)));m=re.search(r'\.so\.(\d+\.\d+\.\d+)$',p.name)
    must(p.is_file() and m is not None,'unrecognized actual loaded OCCT TKernel')
    return {'cadquery':cq.__version__,'OCP_binding':OCP.__version__,'OCP_distribution':md.version('cadquery-ocp'),'OCCT_linked_TKernel_version':m.group(1),'OCCT_linked_TKernel_filename':p.name,'OCCT_linked_TKernel_sha256':sha(p),'python':platform.python_version()}
def bounds(q):
    z=q.BoundingBox();return [z.xmin,z.xmax,z.ymin,z.ymax,z.zmin,z.zmax]
def check_bounds(actual,expected,label):
    must(len(actual)==len(expected)==6 and finite(*actual,*expected),'invalid bounds: '+label)
    must(max(abs(float(a)-float(b))for a,b in zip(actual,expected))<=BOUNDS_TOL,'print/world bounds mismatch: '+label)
def raw_identity(path):
    """Canonical vertex multiset: no triangle order/winding/normals, multiplicity
    retained. Not material equivalence, raw topology, or self-intersection proof."""
    p=Path(path)
    with p.open('rb') as f:
        f.seek(80);b=f.read(4);must(len(b)==4,'invalid STL header');n=struct.unpack('<I',b)[0]
    must(n>0 and p.stat().st_size==84+50*n,'invalid binary STL length/count')
    dt=np.dtype([('normal','<f4',3),('pts','<f4',(3,3)),('attr','<u2')])
    xyz=np.array(np.memmap(p,mode='r',offset=84,dtype=dt,shape=(n,))['pts'],dtype='<f4')
    must(bool(np.isfinite(xyz).all()),'nonfinite raw triangles');xyz[xyz==0]=0
    low=xyz.min(axis=(0,1));high=xyz.max(axis=(0,1))
    order=np.lexsort((xyz[:,:,2],xyz[:,:,1],xyz[:,:,0]),axis=1)
    xyz=np.take_along_axis(xyz,order[:,:,None],axis=1).reshape(n,9)
    idx=np.lexsort(tuple(xyz[:,j] for j in reversed(range(9))))
    canonical=np.ascontiguousarray(xyz[idx],dtype='<f4')
    h=hashlib.sha256(b'TMK-RAW-TRIANGLE-VERTEX-MULTISET-f32le-v1\0'+struct.pack('<Q',n));h.update(canonical.tobytes())
    return {'sha256':sha(p),'canonical_triangle_vertex_multiset_sha256':h.hexdigest(),'canonical_version':'f32le numeric lex vertices/triangles,+0,multiplicity retained; winding/normals excluded','triangles':int(n),'bounds_mm':[float(v)for pair in zip(low,high)for v in pair]}
def validate_original_default(d):
    v=[d[k]for k in ('before_mm3','expected_pre_mm3','after_mm3','residual_mm3','removed_mm3','delta_mm3')]
    must(finite(*v) and all(x>=0 for x in v),'invalid original native default evidence')
    must(abs((d['before_mm3']-d['after_mm3'])-d['removed_mm3'])<1e-12,'default removed inconsistent')
    must(abs(abs(d['removed_mm3']-d['expected_pre_mm3'])-d['delta_mm3'])<1e-12,'default balance inconsistent')
    must(d['pass']==(d['delta_mm3']<1e-5),'default balance pass flag mismatch')
    must(d['expected_pre_mm3']>0 and d['residual_mm3']<1e-6,'original pilot residual gate fail')
def guard_evidence(default,adaptive,kind,expected=None):
    limit=1e-10 if kind=='marker' else 1e-5 if kind=='cavity' else 1e-6
    ok=finite(default,adaptive) and default>=0 and adaptive>=0
    return {'original_default_mm3':default,'adaptive_mm3':adaptive,'kind':kind,'expected_mm3':expected,'unchanged_threshold_mm3':limit,'original_default_pass':bool(ok and (abs(default-expected)<limit if kind=='marker' and expected is not None else default<limit)),'adaptive_pass':bool(ok and (abs(adaptive-expected)<limit if kind=='marker' and expected is not None else adaptive<limit))}
def both_guard(default,adaptive,kind,expected=None):
    must(finite(default,adaptive) and default>=0 and adaptive>=0,'nonfinite/negative original or adaptive guard')
    if kind=='marker':
        must(expected is not None and finite(expected),'missing expected marker')
        must(abs(default-expected)<1e-10,'original default marker mismatch')
        must(abs(adaptive-expected)<1e-10,'adaptive marker mismatch')
    elif kind in ('cavity','pilot'):
        limit=1e-5 if kind=='cavity' else 1e-6
        must(default<limit,'original default '+kind+' residual exceeds unchanged gate')
        must(adaptive<limit,'adaptive '+kind+' residual exceeds unchanged gate')
    else:raise Reject('unknown guard kind')
    return guard_evidence(default,adaptive,kind,expected)
def verify_trust(*,trusted_path,trusted_sha,manifest_path,producer_source,producer_log,before,after,direct_raw,reviewed_source,serial_source,cutter,runtime_actual):
    """Expected trust SHA is out-of-band independently root-issued; no manifest self-trust.
    Integrity not authorization of a caller. The root must independently issue pin."""
    require_hash(trusted_path,trusted_sha);t=json.loads(Path(trusted_path).read_text())
    must(t['scope']=='root-independent-first-pilot-diagnostic-capture-pin','wrong trust scope')
    must(t['wrapper_version']==WRAPPER_VERSION,'wrong pinned wrapper version')
    require_hash(manifest_path,t['capture_manifest_sha256']);m=json.loads(Path(manifest_path).read_text())
    must(m['scope']=='one first hidden M4 pilot diagnostic only' and m['wrapper_version']==WRAPPER_VERSION,'wrong capture scope/version')
    for key,path in [('producer_source_sha256',producer_source),('producer_log_sha256',producer_log),('before_step_sha256',before),('after_step_sha256',after),('direct_raw_sha256',direct_raw),('reviewed_source_sha256',reviewed_source),('serial_source_sha256',serial_source),('generic_cutter_sha256',cutter)]:
        must(m[key]==t[key],'manifest differs from independent pin: '+key);require_hash(path,t[key])
    must(set(t['producer_dependency_sha256s'])==set(PRODUCER_DEPS) and t['producer_dependency_sha256s']==m['producer_dependency_sha256s'],'producer dependency pin mismatch')
    for name,h in t['producer_dependency_sha256s'].items():
        require_hash(Path(producer_source).parent/name,h)
        require_hash(Path(__file__).with_name(name),h)
    must(t['source_ref']==m['source_ref']==SOURCE_REF and t['before_step_sha256']==BASE_SHA and t['reviewed_source_sha256']==REVIEWED_SHA and t['serial_source_sha256']==SERIAL_SHA and t['generic_cutter_sha256']==CUTTER_SHA,'pinned source identity mismatch')
    must(t['runtime']==m['runtime']==runtime_actual,'actual capture/runtime identity mismatch')
    must(t['units']==m['units']==UNITS and t['fixed_source_pose']==m['fixed_source_pose']==POSE and t['source_pilot_profile']==m['source_pilot_profile']==PROFILE and t['print_translation_mm']==m['print_translation_mm']==PRINT_TRANSLATION,'units/pose/profile mismatch')
    L=json.loads(Path(producer_log).read_text())
    must(L['scope']==m['scope'] and L['wrapper_version']==m['wrapper_version'] and L['runtime']==m['runtime'] and L['source_ref']==m['source_ref'],'capture log scope/runtime mismatch')
    for key in ('producer_source_sha256','producer_dependency_sha256s','before_step_sha256','reviewed_source_sha256','serial_source_sha256','generic_cutter_sha256','after_step_sha256','direct_raw_sha256','units','fixed_source_pose','source_pilot_profile','print_translation_mm','original_native_default','original_candidate_native_volume_mm3','native_world_bounds_mm','raw_identity','original_direct_raw_topology'):
        must(L[key]==m[key],'capture log vs manifest mismatch: '+key)
    d=m['original_native_default'];validate_original_default(d)
    must(finite(m['original_candidate_native_volume_mm3']) and m['original_candidate_native_volume_mm3']==d['after_mm3'],'native capture mass mismatch')
    identity=raw_identity(direct_raw);must(identity==m['raw_identity'],'original raw canonical triangle evidence mismatch')
    must(t['raw_canonical_triangle_vertex_multiset_sha256']==identity['canonical_triangle_vertex_multiset_sha256'],'independent canonical raw pin mismatch')
    check_bounds(m['native_world_bounds_mm'],WORLD_BOUNDS,'original capture native world')
    check_bounds(identity['bounds_mm'],PRINT_BOUNDS,'original raw print pose')
    must(m['historical_default_failure']==HISTORIC and L['historical_default_failure']==HISTORIC,'historical red failure altered')
    return m,{'trusted_pin_sha256':trusted_sha,'capture_manifest_sha256':sha(manifest_path),'capture_log_sha256':sha(producer_log),'producer_source_sha256':sha(producer_source),'original_in_memory_default':d,'historical_default_failure':HISTORIC,'runtime':runtime_actual,'original_direct_raw_identity':identity}
