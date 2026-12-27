"""Source/runtime rehearsal gates. No native CAD imported or operation run."""
from pathlib import Path
import hashlib,importlib.metadata,json,os,platform,re,subprocess,sys
P=Path
def need(x,m):
 if not x:raise ValueError(m)
def sha(p):
 with P(p).open('rb')as f:return hashlib.file_digest(f,'sha256').hexdigest()
def observed_runtime():
 d={re.sub(r'[-_.]+','-',x.metadata['Name']).lower():x.version for x in importlib.metadata.distributions()}
 need(len(d)==len(list(importlib.metadata.distributions())),'duplicate installed distribution')
 return {'python':platform.python_version(),'platform':platform.system(),'machine':platform.machine(),
 'python_executable_sha256':sha(P(sys.executable).resolve()),'compiler_sha256':sha(P('/usr/bin/g++').resolve()),
 'compiler_version':subprocess.check_output(['/usr/bin/g++','--version'],text=True,env={'PATH':'/usr/bin:/bin','LANG':'C.UTF-8'}).splitlines()[0],
 'distributions':d,'required_flags':{k:getattr(sys.flags,k)for k in ('isolated','dont_write_bytecode','optimize','ignore_environment','no_user_site')}}
def runtime_gate(expected):
 """Observed version/launcher identity, trusted managed runtime not a wheel
 content or sandbox certification. Fail on different version/toolchain/flags."""
 actual=observed_runtime()
 need(all(actual[k]==expected[k]for k in actual),'runtime/toolchain/flags differ from exact reviewed candidate')
 need(__debug__ and actual['required_flags']=={'isolated':1,'dont_write_bytecode':1,'optimize':0,'ignore_environment':1,'no_user_site':1},'launch only python -I -B nonoptimized')
 hazardous=[k for k in os.environ if (k.startswith('GIT_')and k!='GIT_PAGER')or k in ('PYTHONPATH','PYTHONHOME','PYTHONOPTIMIZE','LD_PRELOAD','LD_LIBRARY_PATH','LD_AUDIT')]
 need(not hazardous,'unsafe inherited source/runtime environment variables')
 return actual
def clean_env(run_root):
 root=P(run_root).resolve();home=root/'runtime-home';temp=root/'runtime-tmp';home.mkdir(exist_ok=False);temp.mkdir(exist_ok=False)
 return {'PATH':'/usr/bin:/bin','HOME':str(home),'TMPDIR':str(temp),'LANG':'C.UTF-8','LC_ALL':'C.UTF-8','OMP_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1','MKL_NUM_THREADS':'1','GIT_OPTIONAL_LOCKS':'0'}
def iso_python(script,*args):
 """Isolated interpreter excludes script folder; explicitly admit only the
 verified committed script directory (required for local validator imports)."""
 p=P(script).resolve();need(p.is_file(),'missing exact trusted script')
 bootstrap="import runpy,sys; p=sys.argv[1]; sys.path.insert(0,p.rsplit('/',1)[0]); sys.argv=sys.argv[1:]; runpy.run_path(p,run_name='__main__')"
 return [sys.executable,'-I','-B','-c',bootstrap,str(p),*map(str,args)]
def checkout_guard(repo,expected_commit):
 repo=P(repo).resolve();env={'PATH':'/usr/bin:/bin','LANG':'C.UTF-8','GIT_OPTIONAL_LOCKS':'0','GIT_CONFIG_NOSYSTEM':'1','GIT_CONFIG_GLOBAL':'/dev/null'}
 def git(*a):return subprocess.check_output(['/usr/bin/git','-C',str(repo),*a],text=True,env=env)
 need(git('rev-parse','--is-inside-work-tree').strip()=='true','dedicated source checkout required')
 need(git('rev-parse','HEAD').strip()==expected_commit,'wrong reviewed source commit')
 # Include ordinary AND ignored/untracked bytes; no .pyc/.venv or other
 # runnable extras can shadow reviewed imports. No worktree mutation.
 need(not git('status','--porcelain=v1','--untracked-files=all','--ignored=matching').strip(),'checkout is not pristine (tracked/untracked/ignored bytes)')
 return True
def disjoint_output(out,*protected):
 out=P(out);need(not out.is_symlink(),'symlink output root');p=out.resolve()
 need(not p.exists(),'fresh output required')
 for q in protected:
  q=P(q).resolve()
  need(not (p==q or p.is_relative_to(q)or q.is_relative_to(p)),'output overlaps trusted source/ledger/font input')
 return p
def input_snapshot(repo,source,ledger,font,expected_commit,gates):
 checkout_guard(repo,expected_commit)
 return {'ledger_sha256':sha(ledger),'font_sha256':sha(font),'source_objects':{p:source.read(p)[1]for p in gates}}
def final_integrity(before,repo,source,ledger,font,expected_commit):
 after=input_snapshot(repo,source,ledger,font,expected_commit,before['source_objects'])
 need(before==after,'trusted source/font/registry changed during build')
 return after
def engineering_baseline_gate(repo,source_root,ref,recovery,params,accepted):
 """Current canonical named V9a is the engineering baseline, not old STEP.
 Require explicit reviewed scope, exact nine source blobs and bytes.
 Historical R01 SHA preserved as optional immutable comparison provenance.
 """
 need(accepted is True,'explicit acceptance of new current-source engineering revision required')
 b=params.get('baseline_policy',{})
 need(set(b)=={'basis','historical_comparison','historical_r01_step_sha256','protected_interface','changes'}and b['basis']=='current_canonical_named_v9a'and b['historical_comparison']=='optional_unverified','baseline policy must explicitly identify current-source, unverified historical comparison')
 old=recovery['original_members']['output/mx-native-V9a-production-coupon.step']['sha256']
 need(b['historical_r01_step_sha256']==old and re.fullmatch('[0-9a-f]{64}',old),'original optional reference SHA changed')
 need(recovery['native_equivalence_status']=='blocked_pending_independent_actual_R01_directed_native_comparison' and recovery['reservation_allowed']is False,'do not rewrite historical recovery report')
 pins=recovery['nine_matching_source_modules'];need(len(pins)==9,'nine frozen source modules required')
 source_root=P(source_root).resolve();repo=P(repo).resolve()
 env={'PATH':'/usr/bin:/bin','LANG':'C.UTF-8','GIT_OPTIONAL_LOCKS':'0','GIT_CONFIG_NOSYSTEM':'1','GIT_CONFIG_GLOBAL':'/dev/null'}
 def git(*a):return subprocess.check_output(['/usr/bin/git','-C',str(repo),*a],text=True,env=env).strip()
 need(git('rev-parse',ref+'^{commit}')==ref,'exact reviewed source commit required')
 for name,rec in pins.items():
  path=P(rec['current_source_path']);need(path.as_posix()==params['negative_source']+'/'+name,'unexpected native source path')
  q=(source_root/path).resolve();need(q.is_relative_to(source_root)and q.is_file()and not (source_root/path).is_symlink(),'missing or untrusted frozen native source')
  need(sha(q)==rec['sha256'] and git('rev-parse',ref+':'+path.as_posix())==rec['git_blob_sha'],'frozen current native source changed '+name)
 return {'basis':b['basis'],'historical_comparison':b['historical_comparison'],'optional_original_sha256':old,'nine_frozen_modules_verified':True,'native_geometry_generated':False,'physical_release':False}
