import json,pathlib,unittest
class TestActual(unittest.TestCase):
 def test_recorded_local_directed_crossings(self):
  p=pathlib.Path(__file__).resolve().parent/'reports'
  for n in ['left-source-front-access-actual-local-crossings','right-functional-front-cavity-crossings','right-functional-outboard-bus-crossings','right-source-front-before-fresh-thumb-local-crossings']:
   j=json.loads((p/(n+'.json')).read_text());self.assertEqual(j['directed_strict_intersections'],0);self.assertTrue(all(j[x]==0 for x in ['zero_area_triangles','duplicate_triangles','nonmanifold_edges','inconsistent_winding_edges']))
