import sys,json,unittest
from pathlib import Path
P=Path(__file__).resolve().parent;sys.path[:0]=[str(P/'wiring-native'),str(P)]
from left_regular_miter_all import make_tool,tool_guard
from left_parallel_mouth_relief import tool as mouth
from left_adjacent_socket_floor_relief import tool as adjacent
from left_elbow_relief import tool as elbow
from row_route_native import fuse
class TestLeftSource(unittest.TestCase):
 def test_native_source_controls(self):
  for row in [2,1,0]:
   e,em=elbow(row);m,mm=mouth(row);self.assertTrue(e.isValid() and m.isValid());self.assertAlmostEqual(em['floor_corner_allowance'],.075);self.assertAlmostEqual(mm['source_entry_preserve_mm'],.25);self.assertAlmostEqual(mm['analytic_lower_intersection_z'],.10692964765021462);t,path,_=make_tool(row);self.assertEqual(path[0][0],-59.2);self.assertEqual(path[-1][0],-160);a=fuse(t,m)
   if row<2:
    x,xm=adjacent(row,include_socket_corner=True);self.assertAlmostEqual(xm['analytic_crossing_height_z'],.033974596215561426);self.assertAlmostEqual(xm['source_trunk_common_y'][0],12.08+19*row);a=fuse(a,x)
   self.assertTrue(a.isValid());self.assertEqual(len(a.Solids()),1);self.assertEqual(tool_guard(a)['exact_tool_overlap_above_z2_1_mm3'],0)
 def test_recorded_actual_proof(self):
  r=json.loads((P/'reports/left-all-regular-miter-all-source-floor-topology.json').read_text());self.assertEqual(r['triangles'],776418);self.assertEqual(r['components'],1);self.assertTrue(all(r[x]==0 for x in ['degenerate','boundary','nonmanifold','winding_conflicts']));g=json.loads((P/'reports/left-all-regular-miter-all-source-floor-proof.json').read_text());self.assertLess(abs(g['actual_upper_guard_delta_mm3']),1e-5)
if __name__=='__main__':unittest.main()
