import sys,json,unittest
from pathlib import Path
P=Path(__file__).resolve().parent;sys.path[:0]=[str(P/'wiring-native'),str(P)]
from source_front_access import controls
from source_access_parallel_offset import parallel_tool
from source_right_retained_core import Core
from source_support_sketch84 import Support84
class TestSource(unittest.TestCase):
 def test_native_source_controls(self):
  self.assertAlmostEqual(Core().actual_outer_inset,2.917157287525381);self.assertAlmostEqual(Support84().height,13.8);q,ss=parallel_tool(controls()[0],mouth=True);self.assertTrue(q.isValid());self.assertEqual(len(q.Solids()),1);self.assertAlmostEqual(ss[1][0],.2)
 def test_actual_original_positive_comparison_and_raw(self):
  j=json.loads((P/'reports/source-retained-plug-exact-original-qc.json').read_text());self.assertEqual(len(j),4);self.assertTrue(all(q['valid_diffs'] and q['native_minus_original_mm3']==0 and q['original_minus_native_mm3']==0 for q in j))
  for x in (P/'reports').glob('*topology.json'):
   y=json.loads(x.read_text());self.assertEqual(y['components'],1);self.assertTrue(all(y[k]==0 for k in ['degenerate','boundary','nonmanifold','winding_conflicts']),x.name)
  q=json.loads((P/'reports/source-sketch84-90-support-exact-proof.json').read_text());self.assertEqual(q['core_outside_final_source_negative_mm3'],0);self.assertEqual(q['core90_outside_final_source_negative_mm3'],0);self.assertEqual(q['core_pair_positive_overlap'],0)
