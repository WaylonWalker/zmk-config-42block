import json,unittest
from pathlib import Path
P=Path(__file__).resolve().parent/'audits'
def load(p):return json.loads((P/p).read_text())
class Proof(unittest.TestCase):
 def test_base(self):
  for h,n in [('left',473508),('right',463670),('center',50098)]:
   a=load(f'base/{h}/independent-raw.json');self.assertTrue(a['passed']);self.assertEqual(a['faces'],n);self.assertTrue(load(f'base/{h}/independent-step.json')['passed'])
  for h in ['left','right']:
   p=load(f'base/{h}/proof.json');rows=[r for r in p['rows'] if r['stage']=='native key cut'];self.assertEqual(len(rows),18);self.assertTrue(all(r['valid'] and abs(r['marker_after_mm3']-r['marker_expected_mm3'])<1e-8 for r in rows))
 def test_socket(self):
  for h,n,count in [('left',479140,2),('right',469302,2),('center',37710,1)]:
   a=load(f'integrated/{h}/independent-raw.json');self.assertTrue(a['passed']);self.assertEqual(a['faces'],n);q=load(f'integrated/{h}/fit.json');self.assertTrue(q['native_valid']);self.assertEqual(len(q['rows']),count);self.assertEqual(q['actual_abovefloor_plate_overlaps_mm3'],[0,0]);self.assertAlmostEqual(q['marker_before_mm3'],q['marker_after_mm3'],places=8)
   for r in load(f'integrated/{h}/actual-positive-wall-roof.json')['rows']:
    self.assertEqual(r['radial_wall_missing_mm3'],0);self.assertGreaterEqual(r['guaranteed_sampled_roof_thickness_mm'],2.)
 def test_plate(self):
  for i,n in [(0,38544),(1,58398)]:
   a=load(f'plates/plate-{i}-independent-raw.json');self.assertTrue(a['passed']);self.assertEqual(a['faces'],n)
  self.assertTrue(all(not x['key_conflicts'] for x in load('plates/actual-stock-key-preflight.json')['rows']))
