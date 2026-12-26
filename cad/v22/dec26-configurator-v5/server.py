"""Local only CAD bench. All geometry/render jobs are native checked-in source
or explicit native review studies. No public deployment, no external services."""
from pathlib import Path
from http.server import ThreadingHTTPServer,BaseHTTPRequestHandler
from urllib.parse import urlparse
from concurrent.futures import ThreadPoolExecutor
import argparse,json,subprocess,sys,uuid,math,hashlib,mimetypes,threading,re
from native_assets import BASE,REPO,V22,OLD,RUNTIME,digest,stl_info,catalog_key,pin
MODELS={'original42','wide36','narrow36','extended54','split36','macro3','macro9','macro15'}
LOCK=threading.Lock();JOBS={};PREVIEW_POOL=ThreadPoolExecutor(max_workers=1);HEAVY_POOL=ThreadPoolExecutor(max_workers=1)
FILES={'/':'index.html','/index.html':'index.html','/style.css':'style.css','/viewer.js':'viewer.js','/app.js':'app.js'}
def validate(data):
 m=data.get('model','original42');a=data.get('assembly','joined');o=float(data.get('offset',9.5))
 if m not in MODELS or a not in ('joined','split') or o not in (6,9.5,12):raise ValueError('Invalid source model/assembly/offset')
 if m.startswith('macro'):a='joined'
 if a=='split' and m in ('wide36','narrow36'):m='split36'
 if m=='split36'and a!='split':raise ValueError('36 standalone is split only')
 return m,a,o
def setjob(job_id,**kw):
 with LOCK:JOBS[job_id]=dict(JOBS.get(job_id,{}),**kw)
def public_manifest(key):
 d=RUNTIME/key;r=json.loads((d/'registry.json').read_text());s=json.loads((d/'scene.json').read_text())
 # Pin every generated native artifact and source evidence before exposing.
 if digest(d/'registry.json')!=s['catalog_sha256']:raise ValueError('Changed native registry')
 if r.get('generator_sha256')!=digest(BASE/'native_assets.py'):raise ValueError('Native generator changed; regenerate preview')
 for p in r['source_evidence']:
  f=REPO/p['path']
  if not f.is_file()or digest(f)!=p['sha256']:raise ValueError('Source changed; regenerate preview')
 assets={}
 for k,p in r['assets'].items():
  f=REPO/p['stl'];step=REPO/p['step']
  if stl_info(f)!=p['mesh_info'] or digest(step)!=p['source']['sha256']:raise ValueError('Native asset changed')
  assets[k]=dict(stl=f'/asset/{key}/{k}.stl',step=f'/asset/{key}/{k}.step',sha256=p['mesh_info']['mesh_sha256'],triangles=p['mesh_info']['triangles'])
 inst=[{a:p[a]for a in ('id','label','role','hand','asset','translation_mm','rotation_xyz_deg','rgb')}for p in s['instances']]
 return dict(key=key,model=r['model'],assembly=r['assembly'],scope=r['scope'],keys=r['keys'],spec=r['spec'],assets=assets,instances=inst,native=True,source_evidence=[p['path']for p in r['source_evidence']])
def run_preview(key,m,a,o):
 try:
  setjob(key,state='generating',label='Generating actual native source geometry')
  d=RUNTIME/key;d.mkdir(exist_ok=True)
  with (d/'preview.log').open('w')as f:
   p=subprocess.run([sys.executable,str(BASE/'native_assets.py'),'--model',m,'--assembly',a,'--offset',str(o)],stdout=f,stderr=subprocess.STDOUT,timeout=600)
  if p.returncode:raise RuntimeError((d/'preview.log').read_text()[-1500:])
  public_manifest(key);setjob(key,state='ready',label='Actual native review geometry ready')
 except Exception as e:setjob(key,state='failed',error=str(e))
def start_preview(m,a,o):
 key=catalog_key(m,a,o)
 try:public_manifest(key);setjob(key,state='ready');return key
 except Exception:pass
 with LOCK:
  if JOBS.get(key,{}).get('state')in ('queued','generating'):return key
  JOBS[key]=dict(state='queued')
 PREVIEW_POOL.submit(run_preview,key,m,a,o);return key
def transform_scene(s,spacing,yaw,material):
 # Exact rigid pose for standalone desk arrangement; no underlying mesh change.
 for p in s['instances']:
  if p['role']=='case':p['rgb']={'graphite':[52,61,69],'ivory':[215,205,185],'teal':[38,82,90]}[material]
  if p['hand']not in ('left','right')or not (spacing or yaw):continue
  sign=1 if p['hand']=='right'else-1;theta=math.radians(sign*yaw);c=math.cos(theta);ss=math.sin(theta);anchor=sign*70
  x,y,z=p['translation_mm'];p['translation_mm']=[anchor+(x-anchor)*c-y*ss+sign*spacing/2,(x-anchor)*ss+y*c,z];p['rotation_xyz_deg'][2]+=sign*yaw
 return s
def built_scene(key,bid):
 d=RUNTIME/'build'/bid;r=json.loads((d/'result.json').read_text());src=json.loads((RUNTIME/key/'scene.json').read_text())
 j=JOBS.get(bid,{})
 if j.get('state')!='built' or j.get('key')!=key:raise ValueError('Native built proof is not for this preview')
 hand=j.get('hand','both');m=j.get('model');labels=[n for n in ('left','center','right')if (d/(n+'-stock.stl')).exists()]
 evidence=[pin(d/'result.json'),pin(OLD/('generate_solid.py'if m=='macro3'else'generate_rounded.py'))]
 instances=[]
 if not labels:labels=['whole']
 for n in labels:
  prefix='plate'if n=='whole'else n+'-stock';stl=d/(prefix+'.stl');step=d/(prefix+'.step')
  instances.append(dict(id='built-'+n,label='Actual built '+n,role='case',hand=n,asset='built-'+n,source=pin(step),evidence=evidence,mesh_file=str(stl),mesh_info=stl_info(stl),scope=r['scope'],status='source-native-review',frame='world',pose_class='actual_native_build',translation_mm=[0,0,0],rotation_xyz_deg=[0,0,0],explode_mm=[0,0,0],rgb=[52,61,69],material='plastic'))
 for x in src['instances']:
  if x['role']=='cap' and (m=='macro3' or hand=='both' or x['hand']==hand):instances.append(x)
 reg=d/'studio-registry.json';reg.write_text(json.dumps(dict(build=bid,key=key,report=pin(d/'result.json'),instances=[x['source']for x in instances]),indent=2))
 src.update(scope='Actual native built proof, not fast upper-well study. '+r['scope']+' Cap poses remain provisional.',registry=str(reg),catalog_sha256=digest(reg),instances=instances,instance_count=len(instances),triangles_instances=sum(x['mesh_info']['triangles']for x in instances))
 return src
def run_render(rid,key,quality,material,camera,gap,yaw,build_id=None):
 try:
  setjob(rid,state='rendering')
  d=RUNTIME/'render'/rid;d.mkdir(exist_ok=True,parents=True);public_manifest(key)
  s=built_scene(key,build_id)if build_id else json.loads((RUNTIME/key/'scene.json').read_text())
  if s['variant'].find('-split')<0:gap=yaw=0
  s=transform_scene(s,gap,yaw,material);sc=d/'scene.json';sc.write_text(json.dumps(s))
  script=BASE/'studio_native.py'
  w,h,n=(720,510,12)if quality=='draft'else (1440,1020,96)
  with (d/'render.log').open('w')as f:
   p=subprocess.run(['blender','-b','-t','4','--python-exit-code','1','--python',str(script),'--','--scene',str(sc),'--out',str(d/'studio.png'),'--mode','studio','--camera',camera,'--width',str(w),'--height',str(h),'--samples',str(n),'--threads','4'],stdout=f,stderr=subprocess.STDOUT,timeout=900)
  if p.returncode or not (d/'studio.png').is_file():raise RuntimeError((d/'render.log').read_text()[-1500:])
  meta=json.loads((d/'studio.render.json').read_text());assert meta['native_mesh_only'] and meta['instance_count']==len(s['instances'])
  setjob(rid,state='rendered',image=f'/render/{rid}/studio.png',meta={k:meta[k]for k in ('mode','scope','instance_count','triangles_instances','native_mesh_only','assembly_fit_certified')})
 except Exception as e:setjob(rid,state='failed',error=str(e))
def run_build(bid,key,model,hand):
 try:
  setjob(bid,state='building');d=RUNTIME/'build'/bid;d.mkdir(exist_ok=True,parents=True)
  source=OLD/('generate_solid.py'if model=='macro3'else'generate_rounded.py')
  data=dict(hand=hand,both_hands=hand=='both',seat_tolerance=0.,seam_gap=.1,vertical_radius=4,thumb_radius=80)
  if hand=='both':data['hand']='right'
  (d/'input.json').write_text(json.dumps(data))
  with (d/'build.log').open('w')as f:
   p=subprocess.run([sys.executable,str(source),str(d/'input.json'),str(d)],stdout=f,stderr=subprocess.STDOUT,timeout=1200)
  if p.returncode:raise RuntimeError((d/'build.log').read_text()[-1500:])
  r=json.loads((d/'result.json').read_text());assert r['valid']
  files=[n for n in ('plate.step','plate.stl','result.json','left-stock.step','right-stock.step','center-stock.step','left-stock.stl','right-stock.stl','center-stock.stl')if (d/n).is_file()]
  setjob(bid,state='built',report=r,files=[dict(name=n,url=f'/build/{bid}/{n}')for n in files])
 except Exception as e:setjob(bid,state='failed',error=str(e))
class H(BaseHTTPRequestHandler):
 def send_json(self,obj,code=200):
  b=json.dumps(obj).encode();self.send_response(code);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(b)));self.send_header('Cache-Control','no-store');self.end_headers();self.wfile.write(b)
 def send_file(self,p):
  p=Path(p).resolve()
  if REPO not in p.parents or not p.is_file():return self.send_error(404)
  self.send_response(200);self.send_header('Content-Type',mimetypes.guess_type(p.name)[0]or'application/octet-stream');self.send_header('Content-Length',str(p.stat().st_size));self.end_headers()
  with p.open('rb')as f:
   while b:=f.read(1<<20):self.wfile.write(b)
 def do_GET(self):
  path=urlparse(self.path).path
  try:
   if path in FILES:return self.send_file(BASE/FILES[path])
   if re.fullmatch(r'/api/status/[a-zA-Z0-9-]+',path):
    k=path.rsplit('/',1)[-1];j=JOBS.get(k)
    if j is None:return self.send_json(dict(state='missing'),404)
    if j['state']=='ready':return self.send_json(dict(j,manifest=public_manifest(k)))
    return self.send_json(j)
   match=re.fullmatch(r'/asset/([a-zA-Z0-9-]+)/([a-zA-Z0-9-]+)\.(stl|step)',path)
   if match:
    key,name,ext=match.groups();public_manifest(key);r=json.loads((RUNTIME/key/'registry.json').read_text());p=r['assets'].get(name)
    return self.send_file(REPO/p[ext])if p else self.send_error(404)
   match=re.fullmatch(r'/(render|build)/([a-f0-9]{32})/(studio\.png|plate\.(?:stl|step)|result\.json|(?:left|right|center)-stock\.(?:stl|step))',path)
   if match:return self.send_file(RUNTIME/match[1]/match[2]/match[3])
   return self.send_error(404)
  except (ValueError,KeyError,FileNotFoundError)as e:return self.send_json(dict(error=str(e)),404)
 def do_POST(self):
  try:
   origin=self.headers.get('Origin')
   if origin and origin!=f"http://{self.headers.get('Host')}":return self.send_json(dict(error='Cross-origin jobs denied'),403)
   n=int(self.headers.get('Content-Length','0'))
   if not 0<n<32000:raise ValueError('Invalid request size')
   d=json.loads(self.rfile.read(n))
   if self.path=='/api/preview':
    m,a,o=validate(d);return self.send_json(dict(job=start_preview(m,a,o)),202)
   if self.path=='/api/render':
    k=d.get('key','');assert re.fullmatch(r'[a-zA-Z0-9-]+',k);p=public_manifest(k)
    q=d.get('quality','studio');mat=d.get('material','graphite');cam=d.get('camera','iso');gap=float(d.get('spacing',0));yaw=float(d.get('yaw',0))
    if q not in('draft','studio')or mat not in('graphite','ivory','teal')or cam not in('iso','top','front')or not -20<=gap<=160 or not -15<=yaw<=30:raise ValueError('Invalid render settings')
    bid=d.get('build');
    if bid and (not re.fullmatch(r'[a-f0-9]{32}',bid)or JOBS.get(bid,{}).get('state')!='built'or JOBS[bid].get('key')!=k):raise ValueError('Native build belongs to another model or is incomplete')
    rid=uuid.uuid4().hex;setjob(rid,state='queued');HEAVY_POOL.submit(run_render,rid,k,q,mat,cam,gap,yaw,bid);return self.send_json(dict(job=rid),202)
   if self.path=='/api/build':
    k=d.get('key','');assert re.fullmatch(r'[a-zA-Z0-9-]+',k);p=public_manifest(k);m=p['model'];hand=d.get('hand','right')
    if m not in('original42','macro3')or p['assembly']!='joined'or hand not in('left','right','both'):raise ValueError('Full upper-seat build available only original42 joined or actual 1x3 sample; other presets have native stock/well proof exports.')
    bid=uuid.uuid4().hex;setjob(bid,state='queued',key=k,model=m,hand=hand);HEAVY_POOL.submit(run_build,bid,k,m,hand);return self.send_json(dict(job=bid),202)
   return self.send_json(dict(error='Not found'),404)
  except Exception as e:return self.send_json(dict(error=str(e)),400)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--port',type=int,default=8765);u=p.parse_args();print(f'Porta native bench http://127.0.0.1:{u.port}',flush=True)
 ThreadingHTTPServer(('127.0.0.1',u.port),H).serve_forever()
