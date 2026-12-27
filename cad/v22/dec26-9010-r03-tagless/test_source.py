"""Pure Python + planned 2D polygon raster, NOT CAD or native glyph proof."""
from pathlib import Path
import ast,copy,hashlib,json,sys,unittest
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import binary_opening,binary_fill_holes,distance_transform_edt,label
from glyph_plan import plan,T,W,H,G,TEXT
from compact_policy import check_identity,canonical_sha,read_config,require_local_receipt
from nd_ops import report_checked
ROOT=Path(__file__).parent
repo=Path(sys.argv.pop(1))
cfg=read_config()
fit={k:None for k in ('clearance_unit','fit_display_profile','fit_family','fit_memberships','fit_profile','nominal_clearance_dimension','nominal_clearance_value','nominal_reference','signed_delta','signed_delta_unit')}
def design():
 return {'part_number':'TMK-9010','revision':'R03','geometry_key':'calibration-9010:coupon','historical_import':False,'release':False,'source':{'path':cfg['feature_source_path']},'parameters':copy.deepcopy(cfg),'parameters_sha256':canonical_sha(cfg),'fit':dict(fit)}
def measurement(ch,polys):
 pixel=.02;v=np.array([xy for p in polys for xy in p]);lo=v.min(axis=0)-.5;hi=v.max(axis=0)+.5
 im=Image.new('1',tuple((np.ceil((hi-lo)/pixel).astype(int)+1).tolist()));pen=ImageDraw.Draw(im)
 for p in polys:pen.polygon([tuple(x)for x in (np.array(p)-lo)/pixel],fill=1)
 mask=np.asarray(im)>0;before=int(label(mask)[1]);holes=binary_fill_holes(mask)&~mask;labs,n=label(holes)
 expected=1 if ch in '09R' else 0
 gates=[]
 for dia in [.4,.8]:
  r=dia/2;k=int(np.ceil(r/pixel));x,y=np.ogrid[-k:k+1,-k:k+1];disk=(x*x+y*y)*pixel*pixel<=r*r+1e-12
  opened=binary_opening(mask,structure=disk);after=int(label(opened)[1]);ret=100*opened.sum()/mask.sum()
  counters=[2*pixel*np.max(distance_transform_edt(labs==i))for i in range(1,n+1)]
  passed=bool(before==after==1 and ret>=65 and n==expected and all(q+pixel>=dia for q in counters))
  gates.append({'diameter_mm':dia,'before_components':before,'after_components':after,'retained_percent':float(ret),'counter_count':n,'counter_diameters_mm':list(map(float,counters)),'pass':passed})
 return {'glyph':ch,'gates':gates,'bbox_mm':[float(x)for x in np.concatenate([v.min(axis=0),v.max(axis=0)])]}
class Source(unittest.TestCase):
 def test_pins(self):
  for path,h in cfg['source_pins'].items():
   q=ROOT/'nd_ops.py' if path==cfg['feature_source_path'].rsplit('/',1)[0]+'/nd_ops.py' else repo/path
   self.assertEqual(hashlib.sha256(q.read_bytes()).hexdigest(),h)
 def test_exact_identity(self):
  self.assertFalse(check_identity(cfg,design())['native_admission'])
 def test_wrong_identity_fit_source_or_params(self):
  for key,value in [('revision','R02'),('part_number','TMK-9005'),('geometry_key','different'),('release',True),('historical_import',True),('source',{'path':'other.py'}),('parameters_sha256','bad')]:
   d=design();d[key]=value
   with self.assertRaises(ValueError):check_identity(cfg,d)
  d=design();d['fit']['nominal_clearance_value']=.25
  with self.assertRaises(ValueError):check_identity(cfg,d)
  c=copy.deepcopy(cfg);c['printed_text']='9010-R02'
  with self.assertRaises(ValueError):check_identity(c,design())
 def test_cannot_promote_local_receipt(self):
  rec={'identity':cfg['identity'],'scope':'local-native-diagnostic-no-export','design_sha256':'a'*64,'printed_text':TEXT,'status':'local_native_pass','glyph_count':8,'postlabel_material_verified':True,'side_wall_verified':True,'native_report_verified':True,'section_verified':True,'physical_release':False,'exported':False}
  self.assertFalse(require_local_receipt(rec,'a'*64))
  for k in ('postlabel_material_verified','side_wall_verified','native_report_verified','section_verified'):
   r=dict(rec);r[k]=False
   with self.assertRaises(ValueError):require_local_receipt(r,'a'*64)
 def test_glyph_paths_and_spacing(self):
  p=plan();self.assertEqual(''.join(k for k,v in p),TEXT);self.assertEqual(len(p),8)
  reports=[measurement(k,v)for k,v in p]
  self.assertTrue(all(g['pass']for r in reports for g in r['gates']),reports)
  for i,r in enumerate(reports[1:],1):self.assertGreaterEqual(r['bbox_mm'][0]-reports[i-1]['bbox_mm'][2],.89999)
 def test_candidate_native_ast_and_no_direct_export(self):
  t=ast.parse((ROOT/'coupon_r03.py').read_text())
  self.assertTrue(any(isinstance(n,ast.Import)and any(x.name=='cadquery'for x in n.names)for n in ast.walk(t)))
  self.assertFalse(any(isinstance(n,ast.Call)and isinstance(n.func,ast.Attribute)and n.func.attr in ('clean','exportStl','export','allocate')for n in ast.walk(t)))
  self.assertNotIn('cadquery',sys.modules);self.assertNotIn('OCP',sys.modules)
 def test_added_operations_only_dedicated_nd(self):
  t=ast.parse((ROOT/'coupon_r03.py').read_text());nd=ast.parse((ROOT/'nd_ops.py').read_text())
  calls=[n.func for n in ast.walk(t) if isinstance(n,ast.Call)]
  self.assertFalse(any(isinstance(n,ast.Attribute)and n.attr in ('Native','BOPAlgo_BOP','BRepAlgoAPI_Cut','BRepAlgoAPI_Fuse','BRepAlgoAPI_Common')for n in calls))
  self.assertEqual(sum(isinstance(n,ast.Name)and n.id=='NDNative'for n in calls),1)
  self.assertEqual(sum(isinstance(n,ast.Call)and isinstance(n.func,ast.Name)and n.func.id=='BOPAlgo_BOP'for n in ast.walk(nd)),1)
  self.assertEqual(sum(isinstance(n,ast.Call)and isinstance(n.func,ast.Attribute)and n.func.attr=='Perform'for n in ast.walk(nd)),1)
  self.assertFalse(any(isinstance(n,ast.Call)and isinstance(n.func,ast.Attribute)and n.func.attr in ('clean','SetFuzzyValue')for n in ast.walk(nd)))
 def test_tagless_bounds(self):
  s=cfg['stock'];l=cfg['label'];p=plan()
  x,y,z=l['origin'];self.assertEqual(x,s['origin'][0]);w=len(TEXT)*W+(len(TEXT)-1)*G
  self.assertLessEqual(w+2*l['edge_land_mm'],s['size'][1]);self.assertLessEqual(H+2*l['edge_land_mm'],s['size'][2])
  self.assertEqual(l['normal'],[-1,0,0]);self.assertEqual(l['x_dir'],[0,-1,0]);self.assertEqual(l['print_transform'][2],[0,0,1,0])
if __name__=='__main__':
 print('SOURCE polygon raster metrics only:',json.dumps([measurement(c,p)for c,p in plan()]),flush=True)
 unittest.main()
