import unittest,json
from pathlib import Path
P=Path(__file__).resolve().parent/'reports'
class TestActual(unittest.TestCase):
 def test_actual_native_raw(self):
  a=json.loads((P/'right-source-access-controller-functional-proof.json').read_text());r=json.loads((P/'right-source-access-controller-functional-topology.json').read_text());self.assertTrue(a['actual_valid']);self.assertEqual(a['actual_solids'],1);self.assertTrue(all(x['mm3']==0 for x in a['tool_common_with_thumb']));self.assertEqual(r['triangles'],1213604);self.assertEqual(r['components'],1);self.assertTrue(all(r[k]==0 for k in ['degenerate','boundary','nonmanifold','winding_conflicts']))
