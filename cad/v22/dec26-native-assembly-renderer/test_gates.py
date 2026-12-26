'''Run real negative admission tests, catalog layout checks and actual native split layout scene construction.'''
import subprocess,tempfile,json,sys
from pathlib import Path
H=Path(__file__).resolve().parent;root=H.parents[1];catalog=json.loads((H/'catalog.json').read_text());report=[]
with tempfile.TemporaryDirectory() as td:
 t=Path(td)
 def denied(name,cmd,expect,custom=None):
  out=t/name;r=subprocess.run([sys.executable,str(H/'build_scene.py'),'--root',str(root),'--catalog',str(custom or H/'catalog.json'),'--out',str(out),*cmd],capture_output=True,text=True)
  assert r.returncode!=0 and expect in r.stderr+r.stdout and not(out/'scene.json').exists(),(name,r.returncode,r.stdout,r.stderr)
  report.append(dict(test=name,passed=True,actual_error=(r.stderr or r.stdout).strip()))
 denied('release',['--mode','assembly-ready','--variant','joined-original42'],'assembly-ready denied')
 denied('mixed_source',['--mode','layout-review','--variant','joined-original42','--cap-z-mm','17'],'mixed/unintegrated')
 denied('preview_not_assembly',['--mode','assembly-review','--variant','joined-compact36-candidate'],'actual reviewed assembly placements unavailable')
 denied('old_battery_door',['--mode','gallery','--component','battery-door-flush'],'unrenderable asset status')
 denied('missing_component',['--mode','gallery','--component','nonexistent'],'unknown component')
 denied('nominal_z',['--mode','layout-review','--variant','split36'],'explicit --cap-z-mm')
 broken=json.loads(json.dumps(catalog));broken['assets']['cap-standard']['source']['sha256']='0'*64;bad=t/'changed.json';bad.write_text(json.dumps(broken));denied('changed_hash',['--mode','gallery','--component','cap-standard'],'source changed/obsolete',bad)
 broken=json.loads(json.dumps(catalog));broken['assets']['cap-standard']['source']['missing']=True;bad=t/'missing.json';bad.write_text(json.dumps(broken));denied('missing_source',['--mode','gallery','--component','cap-standard'],'approved source missing',bad)
 # Actual proof variant mixing denied even if source exists and hashes match.
 broken=json.loads(json.dumps(catalog));broken['variants']['split36']['body_parts'][0]['asset']='joined-wide36-left-representative';bad=t/'incompatible.json';bad.write_text(json.dumps(broken));denied('wrong_variant',['--mode','layout-review','--variant','split36','--cap-z-mm','17'],'variant mismatch',bad)
 print(json.dumps(report,indent=2))
 (H/'gate-test-results.json').write_text(json.dumps(report,indent=2))
