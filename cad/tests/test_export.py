import json,math,unittest
from pathlib import Path
from routing.router import solve
from routing.export import envelope, audit_sweeps, emit

class SweepTests(unittest.TestCase):
    def test_envelope_90(self):
        self.assertAlmostEqual(envelope({'id':'bend','radius':1,'points':[[0,0,0],[3,0,0],[3,3,0]]}),math.sqrt(2)+.001)
    def test_short_miter_rejected(self):
        with self.assertRaisesRegex(ValueError,'too short'):
            envelope({'id':'bend','radius':1,'points':[[0,0,0],[.5,0,0],[.5,3,0]]})
    def test_miter_wall_rejected(self):
        cfg={'host':{'lo':[0,0,0],'hi':[15,15,10]},'wall':.4,'nets':[{'id':'a'}]}
        result={'routes':[{'id':'a','radius':1,'points':[[1.6,3,5],[1.6,8,5],[7,8,5]]}]}
        with self.assertRaisesRegex(ValueError,'miter envelope violates wall'): audit_sweeps(cfg,result)
    def test_coupon_emit(self):
        cfg=json.loads((Path(__file__).resolve().parents[1]/'routing/examples/porta-coupon.json').read_text()); result=solve(cfg)
        self.assertGreater(audit_sweeps(cfg,result)['minimum_wall_mm'],.4)
        source=emit(cfg,result); self.assertEqual(source.count(' = tube('),2); self.assertEqual(source.count('| cut(_trace_'),2)
        self.assertEqual(emit(cfg,result,True).count(' = tube('),2)
