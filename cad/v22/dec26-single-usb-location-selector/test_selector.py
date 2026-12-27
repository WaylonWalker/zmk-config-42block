import copy,hashlib,json,pathlib,tempfile,unittest,sys
from unittest.mock import patch
import selector as S
import native_preflight as N
P=pathlib.Path
BASE=S.read(S.BASE/'default.json')
def cfg(variant='joined42',location='source-default',**kw):return {**BASE,'variant':variant,'location':location,**kw}
class Tests(unittest.TestCase):
 def test_default_unchanged(self):
  a=S.resolve(BASE);self.assertEqual(a['status'],'preserve_original_case_no_cut');self.assertEqual(a['selected_location']['pose'],{'translation_mm':[180,-60,0],'rotation_z_deg':0});self.assertFalse(a['native_geometry_generated']);self.assertFalse(a['physical_release'])
 def test_alternate_screen(self):
  for k,xyz,yaw in [('left-outer',[-180,-60,0],180),('front-right',[135,-108,0],-90),('front-left',[-135,-108,0],-90)]:
   a=S.resolve(cfg(location=k));self.assertEqual(a['status'],'review_only_no_case_cut');self.assertEqual(a['selected_location']['pose'],dict(translation_mm=xyz,rotation_z_deg=yaw));self.assertFalse(a['selected_location']['full_case_hardware_integrated'])
 def test_blocked(self):
  rows=S.records('joined42')
  for k in ('rear-right','rear-left','rear-center','front-center'):
   self.assertFalse(rows[k]['selectable_review']);self.assertRaisesRegex(ValueError,'not admitted',S.resolve,cfg(location=k))
  self.assertEqual(len(rows['rear-right']['evidence']['row']['key_bbox_overlaps']),9)
  self.assertGreater(rows['rear-center']['evidence']['row']['center_hardware_overlaps_mm3'][0],4536)
 def test_compact_289_distinct(self):
  a=S.resolve(cfg('joined36-compact','front-right'));self.assertEqual(a['selected_location']['pose']['translation_mm'],[99.5,-108,0]);self.assertFalse(a['selected_location']['native_preflight_available'])
  with self.assertRaisesRegex(ValueError,'only covers exact joined42'):N.plan(cfg('joined36-compact','front-right'))
 def test_other_variant_unchanged(self):
  for v in S.VARIANTS:
   if v=='joined42':continue
   a=S.resolve(cfg(v));self.assertIsNone(a['selected_location']);self.assertEqual(a['status'],'preserve_existing_variant_source_no_new_location')
   if v.startswith('split'):self.assertIsNone(a['controller_count_requested'])
   with self.assertRaisesRegex(ValueError,'not admitted'):S.resolve(cfg(v,'left-outer'))
 def test_reject_dual_blank_z(self):
  for c in [cfg(usb_ports=['right','left']),cfg(controller='dual'),cfg(location=['right-outer','left-outer']),cfg(case_strategy='keyed_blank'),cfg(location='top'),cfg(location='bottom'),cfg(schema_version=True)]:
   with self.assertRaises(ValueError):S.resolve(c)
 def test_catalog_ids_pending(self):
  d=S.resolve(BASE)['catalog'];self.assertIsNone(d['new_cartridge_and_blank']['part_number']);self.assertFalse(d['release']);self.assertIn('TMK-3001',[r['part_number']for r in d['existing_controlled_references']])
 def test_exact_audit_hash(self):
  with tempfile.TemporaryDirectory()as td:
   b=P(td);(b/'evidence').mkdir();(b/'evidence/joined42-envelope-history.json').write_text('{}')
   with patch.object(S,'BASE',b),self.assertRaisesRegex(ValueError,'audit bytes changed'):S.history('joined42')
 def test_plan_no_native(self):
  self.assertNotIn('cadquery',sys.modules);d=N.plan(cfg(location='left-outer'));self.assertIsNone(d['native_result']);self.assertFalse(d['case_cut']);self.assertEqual(len(d['required_native_roles']),6);self.assertNotIn('cadquery',sys.modules)
 def test_invalid_native_manifest(self):
  with tempfile.TemporaryDirectory()as td:
   p=P(td)/'invalid.json';p.write_text('{}')
   with self.assertRaisesRegex(ValueError,'invalid native input manifest'):N.inputs(BASE,P(td),p)
 def test_schema(self):
  import jsonschema
  sc=S.read(S.BASE/'selection.schema.json');jsonschema.validate(BASE,sc)
  with self.assertRaises(jsonschema.ValidationError):jsonschema.validate(cfg(usb_ports=['right','left']),sc)
if __name__=='__main__':unittest.main(verbosity=2)
