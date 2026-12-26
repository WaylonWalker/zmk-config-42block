from http_smoke import *
log=(R/'runtime/app-interaction-server.log').open('w');srv=subprocess.Popen([sys.executable,str(R/'server.py'),'--port','8766'],stdout=log,stderr=subprocess.STDOUT,env=dict(os.environ,OPENBLAS_NUM_THREADS='1'))
try:
 for _ in range(100):
  try:get('/');break
  except Exception:time.sleep(.25)
 else:raise RuntimeError('server unavailable')
 x=subprocess.run(['node',str(R/'tests/app_interaction.cjs'),URL],capture_output=True,text=True,timeout=120);assert x.returncode==0,x.stderr
 a=json.loads(x.stdout);(R/'tests/app-interaction-observed.json').write_text(json.dumps(a,indent=2));print(json.dumps(a,indent=2))
finally:srv.terminate();srv.wait(timeout=15);log.close()
