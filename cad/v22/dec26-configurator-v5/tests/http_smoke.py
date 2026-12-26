"""Real HTTP entry point + real native STL hash checks + optional actual Cycles.
Starts isolated server subprocess, no remote writes or mock CAD.
"""
from pathlib import Path
import json,sys,subprocess,time,urllib.request,hashlib,struct,argparse,os
R=Path(__file__).resolve().parents[1];URL='http://127.0.0.1:8766'
def get(path):
 with urllib.request.urlopen(URL+path,timeout=30)as f:return f.read()
def post(path,d):
 req=urllib.request.Request(URL+path,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'},method='POST')
 try:
  with urllib.request.urlopen(req,timeout=30)as f:return json.load(f)
 except urllib.error.HTTPError as e:raise RuntimeError(e.read().decode())from e
def wait(j,term):
 for _ in range(1000):
  s=json.loads(get('/api/status/'+j))
  if s['state']=='failed':raise RuntimeError(s)
  if s['state']in term:return s
  time.sleep(.8)
 raise TimeoutError(j)
def preview(m,a='joined',o=9.5):
 j=post('/api/preview',dict(model=m,assembly=a,offset=o))['job'];p=wait(j,{'ready'})['manifest']
 assert p['native'] and p['instances'] and p['keys'] and len([x for x in p['instances']if x['role']=='cap'])==len(p['keys'])
 total=0
 for k,v in p['assets'].items():
  b=get(v['stl']);assert hashlib.sha256(b).hexdigest()==v['sha256'];n=struct.unpack_from('<I',b,80)[0];assert n==v['triangles'] and len(b)==84+n*50
  total+=n
  st=get(v['step']);assert st.startswith(b'ISO-10303-21;')
 print('HTTP native preview',m,a,len(p['keys']),len(p['instances']),len(p['assets']),total,flush=True)
 return p
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--all',action='store_true');a.add_argument('--studio',action='store_true');a.add_argument('--build',action='store_true');u=a.parse_args();log=(R/'runtime/http-smoke-server.log').open('w')
 srv=subprocess.Popen([sys.executable,str(R/'server.py'),'--port','8766'],stdout=log,stderr=subprocess.STDOUT,env=dict(os.environ,OPENBLAS_NUM_THREADS='1'))
 report=[]
 try:
  for _ in range(100):
   try:
    assert b'Native CAD' in get('/') or b'Porta John' in get('/');break
   except Exception:time.sleep(.25)
  else:raise RuntimeError('actual server entrypoint failed')
  for f in ('/style.css','/viewer.js','/app.js'):assert len(get(f))>500
  p=preview('original42');assert len(p['keys'])==42
  report.append(dict(model='original42',keys=42,instances=len(p['instances']),asset_count=len(p['assets']),source=p['source_evidence']))
  if u.all:
   for m,aa,n in [('narrow322','joined',36),('compact289','joined',36),('wide36','joined',36),('extended54','joined',54),('split36','split',36),('original42','split',42),('extended54','split',54),('macro3','joined',3),('macro9','joined',9),('macro15','joined',15)]:
    q=preview(m,aa);assert len(q['keys'])==n;assert m not in ('narrow322','compact289') or abs(q['spec']['stock_width_mm']-{'narrow322':322,'compact289':289}[m])<1e-6;report.append(dict(model=m,assembly=aa,keys=n,instances=len(q['instances']),asset_count=len(q['assets']),stock_width_mm=q['spec'].get('stock_width_mm'),scope=q['scope']))
  if u.studio:
   j=post('/api/render',dict(key=p['key'],quality='draft',material='graphite',camera='iso',spacing=0,yaw=0))['job'];s=wait(j,{'rendered'});img=get(s['image']);assert img.startswith(b'\x89PNG\r\n\x1a\n') and s['meta']['native_mesh_only'];report.append(dict(studio=s['meta'],png_bytes=len(img),job=j));(R/'runtime/native-studio-proof.png').write_bytes(img);print('Actual native Cycles PNG',len(img),flush=True)
  if u.build:
   q=preview('macro3');j=post('/api/build',dict(key=q['key'],hand='right'))['job'];s=wait(j,{'built'});assert s['report']['valid'] and s['report']['keys']==3;report.append(dict(build_scope=s['report']['scope'],build_keys=3,files=s['files']));print('Actual native build 3 key sample ready',flush=True)
  (R/'tests/http-smoke-observed.json').write_text(json.dumps(report,indent=2))
 finally:srv.terminate();srv.wait(timeout=15);log.close()
