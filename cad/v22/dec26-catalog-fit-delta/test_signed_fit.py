import unittest,json,pathlib
from add_signed_fit import migration
class Fit(unittest.TestCase):
    def setUp(self):
        self.old=json.loads((pathlib.Path(__file__).resolve().parent.parent/'dec26-part-catalog-v1/catalog.json').read_text());self.new=migration(self.old)
    def test_ids_revisions_unchanged(self):
        self.assertEqual([(x['part_number'],x['revision']) for x in self.old['parts']],[(x['part_number'],x['revision']) for x in self.new['parts']])
    def test_exact_signs(self):
        groups={x['fit_family']:x for x in self.new['fit_groups']}
        self.assertEqual([p['signed_delta'] for p in groups['m4-taper-original']['profiles']],[-.1,0,.1])
        self.assertEqual([p['signed_delta'] for p in groups['support-roof-gap']['profiles']],[-.05,0,.05])
        tune=groups['m4-determinate-v3']['profiles'][1]
        self.assertEqual(tune['signed_delta'],0);self.assertEqual(tune['tuning_stock']['value'],.1)
    def test_unknowns_not_assumed(self):
        r=next(x for x in self.new['parts'] if x['part_number']=='TMK-9010')
        self.assertIsNone(r['nominal_reference']);self.assertIsNone(r['signed_delta'])
    def test_native_label_requires_signed_delta(self):
        from signed_fit_gate import require_signed_fit
        r=next(x for x in self.new['parts'] if x['part_number']=='TMK-9031')
        a={'placement':{'nominal_reference':.25,'signed_delta':-.1,'clearance_value':.15,'clearance_unit':'mm','fit_dimension':'receiving clearance'},'printed_lines':['TMK-9031','R01','-0.10 / ABS 0.15 mm']}
        require_signed_fit(r,a)
        a['printed_lines']=['TMK-9031','R01','0.15 mm']
        with self.assertRaises(ValueError):require_signed_fit(r,a)
if __name__=='__main__':unittest.main()
