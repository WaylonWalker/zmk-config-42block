import unittest,json
from pathlib import Path
P=Path(__file__).resolve().parent/'reports'
class TestActual(unittest.TestCase):
 def test_actual_native_raw(self):
  a=json.loads((P/'left-source-access-actual-cut-proof.json').read_text());r=json.loads((P/'left-source-front-access-actual-topology.json').read_text());self.assertTrue(a['native_valid']);self.assertEqual(a['solids'],1);self.assertEqual(r['triangles'],1199260);self.assertEqual(r['components'],1);self.assertTrue(all(r[k]==0 for k in ['degenerate','boundary','nonmanifold','winding_conflicts']))
