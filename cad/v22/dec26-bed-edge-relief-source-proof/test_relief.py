import json,unittest
from pathlib import Path
P=Path(__file__).resolve().parent/'audits'
def read(n):return json.loads((P/n).read_text())
class Proof(unittest.TestCase):
 def test_actual_relief(self):
  s=read('native-bottom-relief-stock-proof.json');self.assertEqual(s['selected_outer_bottom_edges'],16);self.assertAlmostEqual(s['chamfer_mm'],.3);self.assertEqual(s['exact_added_mm3'],0);self.assertEqual(s['plate_seating_witness_overlap_with_relief_mm3'],[0,0]);self.assertEqual(s['source_36_marker_overlaps_mm3'],[0]*36)
  q=read('marked-local-proof.json');self.assertEqual(q['added_material_mm3'],0);self.assertEqual(q['removed_outside_source_tool_mm3'],0);self.assertAlmostEqual(max(q['contact_witness_before_after_delta_mm3']),0,places=10);self.assertAlmostEqual(q['removed_bounds_mm'][-1],.3,places=8)
  r=read('marked-edge-analytic-section.json');self.assertLess(r['max_chamfer_inset_error_mm'],1e-8)
  self.assertTrue(all(read(x.name)['passed'] for x in P.glob('*independent-raw.json')))
