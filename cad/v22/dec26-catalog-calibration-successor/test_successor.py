import unittest,json,pathlib,hashlib,copy
from update_catalog import migration
P=pathlib.Path
class Successor(unittest.TestCase):
    def setUp(self):
        self.h=P(__file__).resolve().parent;self.d=json.loads((self.h/'catalog.json').read_text())
        self.r={x['part_number']:x for x in self.d['parts']}
    def test_current_pair(self):
        self.assertEqual(self.r['TMK-9005']['revision'],'R02')
        self.assertEqual(self.r['TMK-9006']['revision'],'R04')
        for n in ('TMK-9005','TMK-9006'):
            r=self.r[n];self.assertFalse(r['release']);self.assertEqual(r['physical_status'],'pending');self.assertIsNone(r['current_native_assets'])
            self.assertEqual(r['revision_history'][0]['revision'],'R01')
            self.assertEqual(r['source'],r['revision_history'][0]['source'])
            self.assertIsNone(r['source_successor']['git_commit'])
    def test_edge_never_promoted(self):
        r=self.r['TMK-9006'];self.assertEqual(r['revision_history'][1]['revision'],'R03')
        c=r['revision_candidates'][0];self.assertEqual(c['revision'],'R05');self.assertFalse(c['active']);self.assertFalse(c['release'])
        self.assertEqual(c['edge_trial']['radius_mm'],.8)
        self.assertEqual(c['edge_trial']['bed_chamfer_mm'],.35)
    def test_provisional_connector(self):
        self.assertEqual([r['part_number'] for r in self.d['reserved_provisional_ids']],['TMK-9061','TMK-9062'])
        self.assertTrue(all(not r['active'] and not r['release'] for r in self.d['reserved_provisional_ids']))
    def test_counts_and_physical(self):
        self.assertEqual(len(self.r),155);self.assertEqual(sum(r['active'] for r in self.r.values()),149)
        self.assertFalse(any(r['release'] for r in self.r.values()))
    def test_actual_proof_hashes(self):
        base=self.h.parent.parent.parent
        for n in ('TMK-9005','TMK-9006'):
            r=self.r[n];q=r['historical_native_proof'];p=base/q['audit']['path'];self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),q['audit']['sha256'])
            self.assertTrue(q['raw']['pass']);self.assertEqual(q['raw']['components'],1)
if __name__=='__main__':unittest.main()
