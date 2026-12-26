import json,unittest
from pathlib import Path
class TestActualPlateGuard(unittest.TestCase):
 def test_actual_recorded_native_plate_guard(self):
  p=Path(__file__).parent/'reports/actual-service-plate-source-wire-guard-audit.json';d=json.loads(p.read_text());self.assertEqual(d['guard_count'],66);self.assertEqual(d['colliding_guards'],0);self.assertTrue(all(all(v['volume_mm3']==0 for v in r['plate_overlap_mm3']) for r in d['guards']))
if __name__=='__main__':unittest.main()
