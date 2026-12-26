import unittest,copy,pathlib,json
from catalog_tools import load,validate,build_report,render
class Catalog(unittest.TestCase):
    def setUp(self):self.d=validate(load(pathlib.Path(__file__).with_name('catalog.json')))
    def test_unique_and_initial_gap(self):
        r=build_report(self.d)
        self.assertEqual(r['verified_parts'],0); self.assertFalse(r['complete'])
        self.assertEqual(r['expected_fit_profiles'],10)
    def test_duplicate(self):
        d=copy.deepcopy(self.d);d['parts'].append(d['parts'][0])
        with self.assertRaises(AssertionError):validate(d)
    def test_unmarked_cannot_release(self):
        d=copy.deepcopy(self.d);d['parts'][0]['release']=True
        with self.assertRaises(AssertionError):validate(d)
    def test_stale_and_fake(self):
        row=self.d['parts'][0];k=row['label']['text']
        self.assertEqual(build_report(self.d,{'build_id':'x','parts':{k:{'label_native_verified':True,'rendered_this_build':True}}})['verified_parts'],0)
    def test_render_deterministic(self):self.assertEqual(render(self.d),render(self.d))
    def test_shared_original_taper(self):
        g=next(g for g in self.d['fit_groups'] if g['fit_family']=='m4-taper-original')
        self.assertEqual([p['nominal_clearance_value'] for p in g['profiles']],[.15,.25,.35])
        self.assertTrue(all('TMK-9034' in p['calibration_coupon_ids'] for p in g['profiles']))
if __name__=='__main__':unittest.main()
