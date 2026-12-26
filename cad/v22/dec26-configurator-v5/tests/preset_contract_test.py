"""Lightweight source metadata/API tests only. Never generate CAD or placeholder meshes."""
from pathlib import Path
import json,sys,unittest,subprocess,os,threading,urllib.request
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
import preset_contract as c
import server
from native_assets import catalog_key
class Contract(unittest.TestCase):
 def test_public_joined_widths_and_alias(self):
  self.assertEqual([(c.JOINED[n].width_mm,c.JOINED[n].source_preset,c.JOINED[n].source_family)for n in ['wide36','narrow322','compact289']],[(360,'wide36','compact-family'),(322,'narrow36','joined-family'),(289,'narrow36','compact-family')]);self.assertEqual(server.validate(dict(model='narrow36',assembly='joined')),('compact289','joined',9.5));self.assertEqual(catalog_key('narrow36','joined',9.5),'compact289-joined');self.assertEqual(len({catalog_key(x,'joined',9.5)for x in ['wide36','narrow322','compact289']}),3)
 def test_split_canonicalization(self):
  self.assertEqual(set(c.SPLIT),{'split36','original42','extended54'})
  for n in ['wide36','narrow36','narrow322','compact289','split36']:
   self.assertEqual(server.validate(dict(model=n,assembly='split'))[0],'split36');self.assertEqual(catalog_key(n,'split',9.5),'split36-split')
  with self.assertRaises(ValueError):server.validate(dict(model='split36',assembly='joined'))
 def test_actual_committed_family_metadata(self):
  # One fresh subprocess per source family, matching actual preview process model.
  code="""import sys,json; from preset_contract import selection; from native_assets import family_source; c=selection(sys.argv[1],sys.argv[2]); f,p=family_source(c); x=f.family_spec(f.resolve(c.source_preset),electronics=f.Electronics(mode=sys.argv[2])); print(json.dumps(dict(width=x['split_contract']['half_width_mm'] if sys.argv[2]=='split' else x['stock_width_mm'],depth=x['stock_depth_mm'],keys=len(x['keys']),source=f.__file__)))"""
  for n,a,w,d,count in [('wide36','joined',360,185,36),('narrow322','joined',322,185,36),('compact289','joined',289,185,36),('split36','split',128.83655151374165,173.78,36),('original42','split',147.83655151374165,173.78,42),('extended54','split',147.83655151374165,192.78,54)]:
   q=subprocess.run([sys.executable,'-c',code,n,a],cwd=ROOT,check=True,capture_output=True,text=True,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'));r=json.loads(q.stdout);self.assertAlmostEqual(r['width'],w,places=6);self.assertAlmostEqual(r['depth'],d,places=6);self.assertEqual(r['keys'],count);self.assertIn('dec26-joined-family-full-source-ci' if n=='narrow322' else 'dec26-compact36',r['source'])
 def test_actual_metadata_http_endpoint(self):
  # Real HTTP GET, no POST /api/preview, no geometry/render job scheduled.
  h=server.ThreadingHTTPServer(('127.0.0.1',0),server.H);t=threading.Thread(target=h.serve_forever,daemon=True);t.start()
  try:
   with urllib.request.urlopen(f'http://127.0.0.1:{h.server_port}/api/preset-contract',timeout=5)as r:self.assertEqual(json.load(r),c.payload())
   self.assertFalse(server.JOBS)
  finally:h.shutdown();h.server_close();t.join(timeout=5)
 def test_ui_names(self):
  s=(ROOT/'app.js').read_text();self.assertIn("['wide36','36','Full width · 360',360,185]",s);self.assertIn("['narrow322','36','Narrow · 322',322,185]",s);self.assertIn("['compact289','36','Compact · 289',289,185]",s)
  split=s.split('const split=')[1].split(';')[0];self.assertNotIn('wide36',split);self.assertNotIn('compact289',split);self.assertNotIn('narrow322',split)
if __name__=='__main__':unittest.main()
