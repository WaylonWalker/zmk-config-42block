"""Fast source parameter and native tool guard regression, no reference binaries."""
import sys,unittest,json,math
from pathlib import Path
from dataclasses import replace
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P/'wiring-native'));sys.path.insert(0,str(P))
from right_regular_miter_all import make_tool,tool_guard,Ends
from row_route_native import layout,Trace,Layout,pts
class TestRightRows(unittest.TestCase):
 def test_source_endpoints_guard(self):
  for row,end in [(0,173.2),(1,175.489492811491),(2,179.72)]:
   tool,path,parts,meta=make_tool(row);self.assertTrue(tool.isValid());self.assertEqual(len(tool.Solids()),1);self.assertAlmostEqual(path[-1][0],end,places=9);self.assertEqual(len(parts),8);self.assertAlmostEqual(meta['analytic_lower_intersection_z'],.09394600255085317,places=10);g=tool_guard(tool);self.assertLess(g['tool_zmax'],2);self.assertEqual(g['exact_tool_overlap_above_z2_1_mm3'],0);self.assertTrue(all(r['intrusion_mm3']==0 for r in g['marker_tool_overlap_mm3']))
 def test_recorded_raw_pass(self):
  p=P/'reports/right-all-regular-miter-topology.json';r=json.loads(p.read_text());self.assertEqual(r['triangles'],758810);self.assertEqual(r['components'],1);self.assertTrue(all(r[k]==0 for k in ['degenerate','boundary','nonmanifold','winding_conflicts']));g=json.loads((P/'reports/right-all-regular-miter-proof.json').read_text());self.assertLess(abs(g['actual_upper_guard_delta_mm3']),1e-5)
if __name__=='__main__':unittest.main()
