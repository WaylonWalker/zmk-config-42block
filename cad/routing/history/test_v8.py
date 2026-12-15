import json, unittest, math
from pathlib import Path
P=Path(__file__).resolve().parents[1]
class Model(unittest.TestCase):
 def setUp(self):
  self.m=json.loads((P/'layout/firmware-geometry.json').read_text());self.r=json.loads((P/'generated/trace-report.json').read_text())
 def test_matrix(self):
  self.assertEqual([k['position'] for k in self.m['keys']],list(range(42)))
  self.assertEqual([(k['row'],k['col']) for k in self.m['keys']],[(r,c) for r in range(3) for c in range(12)]+[(3,c) for c in range(3,9)])
  self.assertEqual(len({n['gpio'] for n in self.m['nets']}),16)
 def test_net_membership(self):
  for k in self.m['keys']:
   ids={n['id'] for n in self.m['nets'] if k['position'] in n['positions']}
   self.assertEqual(ids,{f'R{k["row"]}',f'C{k["col"]}'})
  self.assertEqual(sum(k['cap']=='saddle' for k in self.m['keys']),6)
 def test_pin_locations(self):
  pins=[p for k in self.m['keys'] for p in k['pin_reliefs']]
  self.assertEqual(len(pins),84);self.assertEqual(len({p['id'] for p in pins}),84)
  self.assertLess(max(p['match_error_mm'] for p in pins),.005)
  self.assertTrue(all(p['role'] is None for p in pins))
 def test_bridge(self):
  g=self.r['bridge_grooves'];self.assertEqual(len(g),4)
  for i,x in enumerate(g):
   self.assertAlmostEqual(x['guard_radius_mm']-x['diameter_mm']/2,.4);self.assertLess(x['guard_outside_host_mm3'],1e-5);self.assertTrue(x['valid']);self.assertIsNone(x['electrical_net'])
   for y in g[i+1:]:
    a=x['original_axis_endpoints_mm'][0];b=y['original_axis_endpoints_mm'][0];self.assertGreaterEqual(math.hypot(a[1]-b[1],a[2]-b[2])-2,.4)
  self.assertTrue(self.r['stl']['watertight']);self.assertEqual(self.r['stl']['components'],1)
if __name__=='__main__':unittest.main()
