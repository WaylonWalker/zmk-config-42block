import sys,unittest,json
from pathlib import Path
P=Path(__file__).resolve().parent;sys.path[:0]=[str(P/'wiring-native'),str(P)]
from source_right_outboard_tray import Bus,spine,profile
from source_front_access import Access,points,controls,tool
class TestSource(unittest.TestCase):
 def test_source_controls(self):
  p=Bus();self.assertAlmostEqual(p.middle_parameter,.4327584408876935);self.assertTrue(spine(p).isValid());s=controls();self.assertAlmostEqual(points(s[-1])[-1].x,178.);self.assertAlmostEqual(points(s[-1])[-1].y,-36.06609935);self.assertEqual([q.depth for q in s],[8,8,8,10]);self.assertTrue(tool(s[0]).isValid())
 def test_recorded_raw(self):
  for x in (P/'reports').glob('*topology.json'):
   j=json.loads(x.read_text());self.assertEqual(j['components'],1);self.assertTrue(all(j[k]==0 for k in ['degenerate','boundary','nonmanifold','winding_conflicts']),x.name)
