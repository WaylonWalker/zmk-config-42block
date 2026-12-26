import json,pathlib,tempfile,unittest
from render_catalog import require_file,fit_gate,check
class Contract(unittest.TestCase):
    def test_reject_parent_escape(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):require_file(pathlib.Path(d),{'path':'../x','sha256':'0'})
    def test_wrong_fit_value(self):
        with self.assertRaises(ValueError):fit_gate({'nominal_clearance_value':.15},{'nominal_clearance_value':.25},set(),{},pathlib.Path('.'))
    def test_missing_fit_member(self):
        with self.assertRaises(ValueError):fit_gate({'nominal_clearance_value':.15},{'nominal_clearance_value':.15,'members':{}},{'TMK-1000 R01'},{},pathlib.Path('.'))
    def test_same_hash_wrong_identity(self):
        with tempfile.TemporaryDirectory() as d:
            root=pathlib.Path(d)
            from render_catalog import digest
            m={'TMK-1000 R01':{'stl_sha256':'a','step_sha256':'b','translation_mm':[0,0,0],'rotation_xyz_deg':[0,0,0]}}
            q={'scope':'actual native fit placement','fit_key':'fit:tight','nominal_clearance_value':.15,'native_placement_verified':True,'members':m}
            p=root/'pose.json';p.write_text(json.dumps(q))
            r={'fit_key':'fit:tight','nominal_clearance_value':.15,'members':m,'placement_evidence':{'path':'pose.json','sha256':digest(p)}}
            with self.assertRaises(ValueError):fit_gate({'nominal_clearance_value':.15},r,set(m),{'TMK-1000 R01':{'stl':{'sha256':'different'},'step':{'sha256':'b'}}},root)
if __name__=='__main__':unittest.main()
