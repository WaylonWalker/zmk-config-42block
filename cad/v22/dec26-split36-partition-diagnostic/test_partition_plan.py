import unittest,copy,json,tempfile,pathlib
from partition_tool import check_cover,aggregate
P=pathlib.Path
class Coverage(unittest.TestCase):
    def setUp(self):self.p=json.loads(P(__file__).with_name('partition-plan.json').read_text())
    def test_exact_complete_cover(self):
        x=check_cover(self.p);self.assertEqual(x['cell_count'],80);self.assertEqual(x['cover_volume_mm3'],x['sum_cell_box_volume_mm3'])
    def test_missing_cell(self):
        p=copy.deepcopy(self.p);p['cells'].pop()
        with self.assertRaises(ValueError):check_cover(p)
    def test_gap_or_overlap(self):
        p=copy.deepcopy(self.p);p['cells'][0]['bounds_mm'][3]+=0.01
        with self.assertRaises(ValueError):check_cover(p)
    def test_native_outside(self):
        p=copy.deepcopy(self.p);p['observed_native_bounds']['after'][0]-=100
        with self.assertRaises(ValueError):check_cover(p)
    def test_no_false_aggregate(self):
        with tempfile.TemporaryDirectory() as d:
            p=P(d);c=self.p['cells'][0];(p/(c['id']+'.json')).write_text(json.dumps({'status':'partition_pass','cell':c['id'],'bounds_mm':c['bounds_mm'],'source_pair_sha256':self.p['pair_archive_sha256']}))
            r=aggregate(self.p,p);self.assertEqual(r['passed_cells'],0);self.assertFalse(r['whole_material_accepted']);self.assertFalse(r['full_cover_native_partition_and_conservation_pass'])
if __name__=='__main__':unittest.main()
