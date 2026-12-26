import unittest,json
from pathlib import Path
P=Path(__file__).resolve().parent/'reports'
class TestActualLeftThumb(unittest.TestCase):
 def test_recorded_native_and_raw(self):
  p=json.loads((P/'left-regular-thumb-stacked-miter-proof.json').read_text());r=json.loads((P/'left-regular-thumb-stacked-miter-topology.json').read_text());self.assertTrue(p['valid']);self.assertEqual(p['solids'],1);self.assertEqual(r['triangles'],776004);self.assertEqual(r['components'],1);self.assertTrue(all(r[k]==0 for k in ('boundary','degenerate','nonmanifold','winding_conflicts')))
