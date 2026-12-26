import unittest,json
from pathlib import Path
P=Path(__file__).resolve().parent/'reports'
class TestActual(unittest.TestCase):
 def test_recorded_native_and_raw_crossing(self):
  a=json.loads((P/'left-source-front-groove-cropped-cutter-proof.json').read_text());r=json.loads((P/'left-source-front-absolute-retess-topology.json').read_text());c=json.loads((P/'left-source-front-absolute-retess-local-crossings.json').read_text());self.assertTrue(a['valid']);self.assertEqual(a['solids'],1);self.assertEqual(r['triangles'],1193982);self.assertEqual(r['components'],1);self.assertTrue(all(r[k]==0 for k in ['degenerate','boundary','nonmanifold','winding_conflicts']));self.assertEqual(c['directed_strict_intersections'],0)
