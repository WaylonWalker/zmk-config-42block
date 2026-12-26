import json,unittest
from pathlib import Path
class Guard(unittest.TestCase):
 def test_actual_native_loss(self):
  p=Path(__file__).resolve().parent/'reports'/'front-world-x-clearance-loss-guards.json';q=json.loads(p.read_text());self.assertTrue(q['net_valid']);self.assertEqual(len(q['rows']),42);self.assertAlmostEqual(q['actual_net_loss_volume_mm3'],144.05042142885839,places=6);self.assertEqual(sum(len(r['guards']) for r in q['rows']),378);self.assertTrue(all(v['positive_net_loss_overlap_mm3']==0 for r in q['rows'] for v in r['guards']))
