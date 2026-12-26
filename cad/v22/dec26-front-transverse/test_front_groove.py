import sys,json,unittest
from pathlib import Path
P=Path(__file__).resolve().parent;sys.path[:0]=[str(P/'wiring-native'),str(P)]
from source_front_transverse_groove import spine,profile,FrontGroove
class TestSource(unittest.TestCase):
 def test_spline_and_section(self):
  p=FrontGroove();e=spine(p);w=profile(e,p);self.assertTrue(e.isValid());self.assertTrue(w.isValid());self.assertAlmostEqual(p.middle_parameter,.5675028009346587);self.assertAlmostEqual(w.BoundingBox().zmin,2);self.assertAlmostEqual(w.BoundingBox().zmax,11)
 def test_exact_native_recorded_tool(self):
  j=json.loads((P/'reports/source-front-transverse-groove-native-tool-proof.json').read_text());r=json.loads((P/'reports/source-front-transverse-groove-topology.json').read_text());self.assertEqual(j['method']['fillet_edges'],6);self.assertEqual(j['method']['chamfer_edges'],2);self.assertEqual(j['solids'],1);self.assertTrue(all(q['mm3']==0 for q in j['marker_overlaps']));self.assertFalse(j['nominal_14mm_switch_seat_overlaps']);self.assertFalse(j['source_cap_pocket_overlaps']);self.assertEqual(r['triangles'],62376);self.assertTrue(all(r[k]==0 for k in ("degenerate","boundary","nonmanifold","winding_conflicts")));self.assertEqual(r['components'],1)
