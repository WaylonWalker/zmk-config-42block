import unittest,json
from pathlib import Path
P=Path(__file__).resolve().parent/'reports'
class TestActual(unittest.TestCase):
 def test_recorded_native_and_raw(self):
  a=json.loads((P/'right-source-front-before-fresh-thumb-proof.json').read_text());r=json.loads((P/'right-source-front-before-fresh-thumb-topology.json').read_text());self.assertTrue(a['valid']);self.assertEqual(a['solids'],1);self.assertEqual(a['source_tool_overlap_mm3'],0);self.assertEqual(r['triangles'],1166206);self.assertEqual(r['components'],1);self.assertTrue(all(r[k]==0 for k in ['degenerate','boundary','nonmanifold','winding_conflicts']))
