import pathlib,json,unittest
class TestActual(unittest.TestCase):
 def test_recorded(self):
  r=json.loads((pathlib.Path(__file__).resolve().parent/'reports/source-support-actual-functional-right-guard.json').read_text());self.assertEqual(len(r),2);self.assertTrue(all(x['actual_case_local_crop_valid'] and x['core_case_positive_overlap_mm3']==0 and x['continuous_above_bed_swept_guard_case_overlap_mm3']==0 and x['pin_actual_case_positive_overlap_mm3']==0 and x['pin_own_core_positive_overlap_mm3']>0 for x in r))
