import json,unittest
from pathlib import Path
class Supplemental(unittest.TestCase):
 def test_material(self):
  p=Path(__file__).resolve().parent/'audits'
  for h,n in [('right',2),('center',1)]:
   a=json.loads((p/f'{h}-socket-conservation-exact.json').read_text());self.assertEqual(len(a['rows']),n);self.assertLess(abs(a['adaptive_global_minus_local_mm3']),1e-5)
   for r in a['rows']:
    self.assertTrue(all(r[k]==0 for k in ['residual_tool_positive_mm3','exact_added_material_mm3','exact_actual_loss_outside_intended_tool_mm3','exact_intended_loss_not_removed_mm3']))
