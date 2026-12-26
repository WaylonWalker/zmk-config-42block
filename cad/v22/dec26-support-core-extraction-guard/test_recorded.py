import json,unittest,pathlib
class TestGuard(unittest.TestCase):
 def test_true_recorded(self):
  r=json.loads((pathlib.Path(__file__).resolve().parent/'reports/source-support-continuous-extraction-proof.json').read_text());self.assertEqual(len(r),2);self.assertTrue(all(x['core_subset_prism_mm3']==0 and x['actual_native_swept_guard_outside_source_cavity_mm3']==0 and x['outside_valid'] for x in r))
