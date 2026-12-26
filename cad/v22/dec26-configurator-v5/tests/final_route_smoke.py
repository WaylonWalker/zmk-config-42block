"""Final V5 route: real updated Studio, completed native build scene, and rigid split scene."""
from http_smoke import *
srv=subprocess.Popen([sys.executable,str(R/'server.py'),'--port','8766'],stdout=(R/'runtime/final-route-server.log').open('w'),stderr=subprocess.STDOUT,env=dict(os.environ,OPENBLAS_NUM_THREADS='1'));rows=[]
try:
 for _ in range(100):
  try:get('/');break
  except Exception:time.sleep(.25)
 else:raise RuntimeError('server unavailable')
 p=preview('original42');j=post('/api/render',dict(key=p['key'],quality='draft',material='graphite',camera='iso'))['job'];s=wait(j,{'rendered'});assert s['meta']['instance_count']==45 and s['meta']['native_mesh_only'];(R/'runtime/final-original42-http-studio.png').write_bytes(get(s['image']));rows.append(dict(route='native preview studio',meta=s['meta'],job=j))
 p=preview('macro3');bid=post('/api/build',dict(key=p['key'],hand='right'))['job'];b=wait(bid,{'built'});assert b['report']['valid'] and b['report']['keys']==3
 jid=post('/api/render',dict(key=p['key'],quality='draft',material='ivory',camera='iso',build=bid))['job'];s=wait(jid,{'rendered'});assert s['meta']['instance_count']==4 and 'Actual native built proof' in s['meta']['scope'];(R/'runtime/final-macro3-built-studio.png').write_bytes(get(s['image']));rows.append(dict(route='actual built native studio',build_keys=b['report']['keys'],meta=s['meta'],job=jid))
 p=preview('split36','split');jid=post('/api/render',dict(key=p['key'],quality='draft',material='teal',camera='top',spacing=25,yaw=12))['job'];s=wait(jid,{'rendered'});assert s['meta']['instance_count']==38 and s['meta']['native_mesh_only'];(R/'runtime/final-split36-native-studio.png').write_bytes(get(s['image']));rows.append(dict(route='native rigid arranged split studio',meta=s['meta'],job=jid,spacing=25,yaw=12))
 (R/'tests/final-route-observed.json').write_text(json.dumps(rows,indent=2));print('Final actual preview/build/split source render routes PASS',flush=True)
finally:srv.terminate();srv.wait(timeout=15)
