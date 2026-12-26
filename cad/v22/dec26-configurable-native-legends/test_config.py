"""Actual font coverage/normalization + synthetic plan fixtures only; no fake CAD cap."""
import copy,json,os,tempfile,unittest
from pathlib import Path
from config_plan import plan
JOST=Path(os.environ.get('TEST_JOST_FONT','/usr/share/fonts/truetype/artifacts/jost/Jost_700Bold.ttf'))
SYMBOLS=Path(os.environ.get('TEST_FALLBACK_FONT','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
@unittest.skipUnless(JOST.is_file() and SYMBOLS.is_file(),'requires explicit actual test font paths')
class ConfigTest(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.r=Path(self.tmp.name)
        # These opaque test bytes are only planning identities, not valid
        # STEP or geometry and never enter native build.
        (self.r/'std.step').write_text('test-only plan fixture A')
        (self.r/'sad.step').write_text('test-only plan fixture B')
        self.map={'entries':[{'position':0,'profile':'standard','layers':['U','&','7']},{'position':1,'profile':'saddle','layers':['⌘',None,None]}]}
        (self.r/'map.json').write_text(json.dumps(self.map))
        self.config=json.loads(Path(__file__).with_name('example-portajohn.json').read_text())
        self.config['map']={'kind':'custom','path':'map.json'};self.config['fonts']['jost']['path']=str(JOST)
        self.config['fonts']['symbols']['path']=str(SYMBOLS)
        self.config['caps']['standard']['path']='std.step';self.config['caps']['saddle']['path']='sad.step'
        self.config['overrides']={}
    def tearDown(self):self.tmp.cleanup()
    def run_plan(self,p=None):
        f=self.r/'config.json';f.write_text(json.dumps(self.config));return plan(f,p)
    def test_explicit_fallback_and_blank(self):
        p,*_=self.run_plan();self.assertEqual(p['entries'][0]['legends'][0]['font'],'jost')
        self.assertEqual(p['entries'][1]['legends'][0]['font'],'symbols')
        self.assertEqual(p['entries'][1]['legends'][0]['explicit_fallback'],'symbols')
        self.assertEqual(len(p['entries'][1]['legends']),1)
    def test_unknown_missing_glyph_fails_closed(self):
        self.config['fallback_fonts']=[]
        with self.assertRaisesRegex(ValueError,'No configured font'): self.run_plan()
    def test_font_mismatch(self):
        self.config['fonts']['jost']['family']='Not A Real Family'
        with self.assertRaisesRegex(ValueError,'family mismatch'):self.run_plan()
    def test_unsupported_formats(self):
        p=self.r/'font.woff';p.write_bytes(JOST.read_bytes());self.config['fonts']['jost']['path']=str(p)
        with self.assertRaisesRegex(ValueError,'Only explicit static TrueType'):self.run_plan()
    def test_explicit_icon_and_layer_override(self):
        self.config['overrides']={'1':{'profile':'standard','font':'symbols','fallback_fonts':[],'layers':{'0':{'text':'Return','icon':'enter','x':1,'size':4}}}}
        p,*_=self.run_plan();k=p['entries'][1];self.assertEqual(k['profile'],'standard');self.assertEqual(k['legends'][0]['icon'],'enter')
        self.assertIsNone(k['legends'][0]['font']);self.assertEqual(k['legends'][0]['x'],1)
    def test_unknown_icon(self):
        self.config['overrides']={'1':{'layers':{'0':{'icon':'not-real'}}}}
        with self.assertRaisesRegex(ValueError,'invalid explicit icon'):self.run_plan()
    def test_per_key_font_override(self):
        self.config['overrides']={'0':{'font':'symbols','fallback_fonts':[],'layers':{'1':{'font':'jost','fallback_fonts':[]}}}}
        p,*_=self.run_plan();self.assertEqual([x['font']for x in p['entries'][0]['legends']],['symbols','jost','symbols'])
    def test_null_lower_and_location(self):
        self.config['overrides']={'0':{'layers':{'2':{'text':None}}}}
        p,*_=self.run_plan();self.assertEqual(p['entries'][0]['legends'][1]['x'],-1.96)
    def test_unknown_field(self):
        self.config['layers']['0']['y_typo']=2
        with self.assertRaisesRegex(ValueError,'unknown fields'):self.run_plan()
    def test_content_hash_changes(self):
        p,*_=self.run_plan();(self.r/'std.step').write_text('test-only plan fixture source changed')
        q,*_=self.run_plan();self.assertNotEqual(p['plan_sha256'],q['plan_sha256'])
        self.config['depth_mm']=.31;r,*_=self.run_plan();self.assertNotEqual(q['plan_sha256'],r['plan_sha256'])
    def test_map_position_must_exist(self):
        with self.assertRaisesRegex(ValueError,'unknown requested position'):self.run_plan([99])
    def test_duplicate_map_position(self):
        self.map['entries'].append(copy.deepcopy(self.map['entries'][0]));(self.r/'map.json').write_text(json.dumps(self.map))
        with self.assertRaisesRegex(ValueError,'positions must be unique'):self.run_plan()
    def test_no_implicit_map_zmk(self):
        self.config['map']['kind']='zmk'
        with self.assertRaises(ValueError):self.run_plan()
    def test_actual_font_path_glyph_extrusion(self):
        # Tiny real glyph BRep only; synthetic bounding envelope, not a cap.
        try:import pathops
        except ImportError:self.skipTest('Skia PathOps unavailable')
        import cadquery as cq
        from native_config_build import normalize,text_native
        from types import SimpleNamespace
        p,fonts,_=self.run_plan();n=normalize(p,fonts,self.r/'font-cache')
        self.assertEqual(set(n),{'jost','symbols'})
        cap=cq.Solid.makeBox(18,18,6,cq.Vector(-9,-9,0))
        for label,font in [('U','jost'),('⌘','symbols')]:
            glyph,size=text_native(SimpleNamespace(text=label,x=0,y=0,max_width=12,size=5),cap,SimpleNamespace(floor_z=3),n[font]['path'])
            self.assertTrue(glyph.isValid());self.assertGreater(glyph.Volume(),0);self.assertGreater(len(glyph.Solids()),0);self.assertAlmostEqual(glyph.BoundingBox().zmin,3,delta=1e-6) # OCCT bbox tolerance
        again=normalize(p,fonts,self.r/'font-cache');self.assertEqual(n['jost']['record']['derived_sha256'],again['jost']['record']['derived_sha256'])
if __name__=='__main__':unittest.main()
