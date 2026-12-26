"""Small synthetic deterministic native controls only; no actual project geometry edits."""
import unittest
import cadquery as cq
from ray_diagnostic import Intersector,compare
class RayControls(unittest.TestCase):
 def zray(self,s,x=5.,y=5.):return Intersector(s).ray(2,[x,y,0],-1,6,[0,5])
 def test_identical_solid(self):
  s=cq.Solid.makeBox(10,10,5);a=self.zray(s);b=self.zray(s)
  self.assertEqual(a['status'],'clear');self.assertEqual(a['cell_intervals'],[[0.,5.]])
  self.assertEqual(compare(a,b,[0,5])['status'],'witness_agrees')
 def test_tiny_cavity_detected(self):
  s=cq.Solid.makeBox(10,10,5);q=s.cut(cq.Solid.makeCylinder(.025,.25,cq.Vector(5,5,1)))
  a=self.zray(s);b=self.zray(q);self.assertEqual(b['status'],'clear')
  self.assertEqual(compare(a,b,[0,5])['status'],'interval_count_mismatch')
 def test_marker_endpoint_change(self):
  s=cq.Solid.makeBox(10,10,5).cut(cq.Solid.makeCylinder(1,4,cq.Vector(5,5,1)))
  q=s.fuse(cq.Solid.makeCylinder(.025,.25,cq.Vector(5,5,1)))
  a=self.zray(s);b=self.zray(q);self.assertEqual(b['status'],'clear')
  r=compare(a,b,[0,5]);self.assertEqual(r['status'],'witness_mismatch');self.assertAlmostEqual(r['max_interval_endpoint_delta_mm'],.25)
 def test_tangent_ambiguous(self):
  s=cq.Solid.makeCylinder(2,5);a=Intersector(s).ray(0,[0,2,2],-3,3,[-3,3])
  self.assertEqual(a['status'],'ambiguous');self.assertIn('tangent/unknown transition',a['reasons'])
  self.assertEqual(compare(a,a,[-3,3])['status'],'ambiguous')
 def test_trim_edge_ray_ambiguous(self):
  s=cq.Solid.makeBox(10,10,5);a=self.zray(s,0,5)
  self.assertEqual(a['status'],'ambiguous');self.assertIn('face boundary/unknown hit',a['reasons'])
if __name__=='__main__':unittest.main()
