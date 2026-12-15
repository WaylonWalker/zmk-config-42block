import unittest,copy,json,tempfile
from pathlib import Path
from routing.router import solve, Field, certify, MeshField

ROOT=Path(__file__).resolve().parents[1]/'routing'
class RoutingTests(unittest.TestCase):
    def setUp(self):
        self.cfg={'host':{'lo':[0,0,0],'hi':[12,12,8]},'radius':1,'wall':.4,'grid':1,'margin':.05,'nets':[{'id':'a','start':[2,6,4],'goal':[10,6,4]}]}
    def test_direct(self):
        r=solve(self.cfg)['routes'][0]; self.assertEqual(len(r['points']),2); self.assertTrue(r['certificate']['passed'])
    def test_hole_detour(self):
        self.cfg['obstacles']=[{'id':'hole','kind':'cylinder','center':[6,6],'radius':1.5,'zmin':-1,'zmax':9}]
        f=Field(self.cfg,self.cfg['nets'][0],[])
        self.assertFalse(certify(f,[[2,6,4],[10,6,4]],1,.4)['passed'])
        self.assertTrue(solve(self.cfg)['routes'][0]['certificate']['passed'])
    def test_no_route(self):
        self.cfg['obstacles']=[{'id':'barrier','kind':'box','lo':[5,-1,-1],'hi':[7,13,9]}]
        with self.assertRaisesRegex(ValueError,'no route'): solve(self.cfg)
    def test_thin_wall_rejected(self):
        self.cfg['nets'][0]['start']=[2,6,1.3]
        with self.assertRaisesRegex(ValueError,'endpoint lacks clearance'): solve(self.cfg)
    def test_crossing_nets(self):
        self.cfg['host']['hi'][2]=10; self.cfg['nets'][0]['start'][2]=5; self.cfg['nets'][0]['goal'][2]=5
        self.cfg['nets'].append({'id':'b','start':[6,2,5],'goal':[6,10,5]})
        self.assertTrue(all(r['certificate']['passed'] for r in solve(self.cfg)['routes']))
    def test_port_exemption_is_net_specific(self):
        self.cfg['nets'][0]['ports']=[{'id':'a_port','kind':'cylinder','center':[2,6],'radius':1.2,'zmin':3.5,'zmax':9}]
        self.assertTrue(solve(self.cfg)['routes'][0]['certificate']['passed'])
        self.cfg['nets'].append({'id':'b','start':[2,6,4],'goal':[2,10,4]})
        with self.assertRaisesRegex(ValueError,'endpoint lacks clearance'): solve(self.cfg)
    def test_porta_coupon(self):
        cfg=json.loads((ROOT/'examples/porta-coupon.json').read_text()); r=solve(cfg)
        self.assertEqual(len(r['routes']),2); self.assertTrue(all(x['certificate']['passed'] for x in r['routes']))
    def test_mesh_field(self):
        try: import vtk,trimesh
        except ImportError: self.skipTest('optional mesh dependencies not installed')
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'box.stl'; trimesh.creation.box(extents=[12,12,8],transform=trimesh.transformations.translation_matrix([6,6,4])).export(path)
            m=MeshField(path); self.assertAlmostEqual(m([6,6,4]),4,places=5); self.assertLess(m([6,6,-1]),0)
            self.cfg['host']['mesh']='box.stl'; self.assertTrue(solve(self.cfg,Path(tmp))['routes'][0]['certificate']['passed'])
if __name__=='__main__': unittest.main()
