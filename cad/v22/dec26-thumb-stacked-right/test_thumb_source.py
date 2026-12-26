"""Source controls, native reference-free small tools, recorded actual proof.
Full native source tool regeneration and case integration via portable build.
"""
import unittest,sys,json
from pathlib import Path
P=Path(__file__).resolve().parent;sys.path[:0]=[str(P/'wiring-native'),str(P)]
from thumb_stacked_native import SourceStacks,stack
from thumb_column_native import pts,tool
from center_thumb_return_native import pts as upr,tool as ut
from thumb_wire_height_guards import WirePacking
class TestThumbSource(unittest.TestCase):
 def test_hand_specific_source_paths(self):
  p=SourceStacks();self.assertEqual(p.row_levels,(-.1,.4,.9));self.assertEqual(p.right_column_levels,(-.1,.4,.9,1.4,1.9));self.assertEqual(p.left_column_levels,(-.1,.4,.9,1.9));self.assertEqual(pts(2,'left')[1][1],5);self.assertEqual(pts(2,'right')[1][1],-4);self.assertAlmostEqual(pts(2,'right')[0][1],8.8);self.assertAlmostEqual(pts(2,'right')[-1][0],88.23255399556099);self.assertAlmostEqual(upr()[1][1],59.81959221949668);self.assertTrue(ut().isValid())
 def test_native_small_stack(self):
  for s,levels in [('left',SourceStacks().left_column_levels),('right',SourceStacks().right_column_levels)]:
   a=stack(tool(0,s),levels);self.assertTrue(a.isValid());self.assertEqual(len(a.Solids()),1);self.assertAlmostEqual(a.BoundingBox().zmax,2.9,places=6)
 def test_recorded_actual_proofs(self):
  r=json.loads((P/'reports/right-regular-thumb-stacked-miter-topology.json').read_text());self.assertEqual(r['triangles'],757654);self.assertEqual(r['components'],1);self.assertTrue(all(r[x]==0 for x in ['degenerate','boundary','nonmanifold','winding_conflicts']));g=json.loads((P/'reports/right-regular-thumb-stacked-miter-proof.json').read_text());self.assertLess(abs(g['actual_seat_delta_mm3']),1e-5)
  w=json.loads((P/'reports/thumb-proposed-wire-height-guard-audit.json').read_text());self.assertEqual(len(w['rows']),2);self.assertTrue(all(all(v['guard_outside_source_stacked_cavity_mm3']==0 for v in s['guards']) and all(v['overlap_mm3']==0 for v in s['distinct_guard_overlap']) for s in w['rows']));b=json.loads((P/'reports/thumb-actual-wire-bend-guard-audit.json').read_text());self.assertEqual(len(b['rows']),6);self.assertTrue(all(any(v['pass_static'] and v['centerline_bend_radius_mm']==1.5 for v in row['results']) for row in b['rows']));self.assertFalse(all(any(v['pass_static'] and v['centerline_bend_radius_mm']==4 for v in row['results']) for row in b['rows']));self.assertAlmostEqual(WirePacking().diameter,1.3)
if __name__=='__main__':unittest.main()
