"""Negative mutation tests against exact catalog/audit inputs, not fabricated positives."""
import argparse,copy,unittest,json
from pathlib import Path
import jsonschema
from compact_policy import *
class Tests(unittest.TestCase):
    def setUp(self):
        self.c=rows(read(REPO/PINS['canonical'][0]))
        self.s=rows(read(REPO/PINS['successor'][0]))
    def proof(self,part):
        rev=PAIR[part][0];return read(BUNDLE/'proof'/f'{part}-{rev}-audit.json')
    def attempt(self,part='TMK-9005',mutrow=None,muta=None,mutold=None):
        old=copy.deepcopy(self.c[part]);row=copy.deepcopy(self.s[part]);a=self.proof(part)
        if mutrow:mutrow(row)
        if muta:muta(a)
        if mutold:mutold(old)
        return compact_semantics(part,old,row,a)
    def test_exact_pair_context(self):
        self.assertEqual(self.attempt()['absolute_mm'],.25)
        self.assertEqual(self.attempt()['signed_delta_mm'],0.)
        self.assertIsNone(self.attempt('TMK-9006')['absolute_mm'])
    def test_other_revision_rejected(self):
        with self.assertRaises(ValueError):self.attempt(mutrow=lambda r:r.update(revision='R01'))
    def test_printed_text_substitution_rejected(self):
        with self.assertRaises(ValueError):self.attempt(muta=lambda r:r.update(lines=['9005','R02','N35']))
    def test_signed_delta_mutation_rejected_even_with_matching_baseline(self):
        mutate=lambda r:r['fit_memberships'][0].update(signed_delta=.1)
        with self.assertRaises(ValueError):self.attempt(mutrow=mutate,mutold=mutate)
    def test_missing_units_rejected_even_with_matching_baseline(self):
        mutate=lambda r:r['fit_memberships'][0].update(signed_delta_unit='in')
        with self.assertRaises(ValueError):self.attempt(mutrow=mutate,mutold=mutate)
    def test_shared_numeric_claim_rejected(self):
        with self.assertRaises(ValueError):self.attempt('TMK-9006',mutrow=lambda r:r.update(nominal_clearance_value=.25))
    def test_release_rejected(self):
        with self.assertRaises(ValueError):self.attempt(mutrow=lambda r:r.update(release=True))
    def test_producer_pin_fabrication_rejected(self):
        with self.assertRaises(ValueError):self.attempt(mutrow=lambda r:r['source_successor'].update(git_commit=BASE))
    def test_new_current_assets_rejected(self):
        with self.assertRaises(ValueError):self.attempt(mutrow=lambda r:r.update(current_native_assets={'pretend':True}))
    def test_guard_mutation_rejected(self):
        a=self.proof('TMK-9005');a['guard_overlap_mm3']['pilot']=.001
        with self.assertRaises(ValueError):audit_checks(a,10)
    def test_glyph_counter_mutation_rejected(self):
        a=self.proof('TMK-9005');a['actual_glyph_screen']['components'][0]['gates'][0]['raster_hole_count']+=1
        with self.assertRaises(ValueError):audit_checks(a,10)
    def test_bad_archive_hash_rejected(self):
        with self.assertRaises(ValueError):digest_check(BUNDLE/'compact.py','0'*64)
    def test_executed_report_schema_and_promotion_rejection(self):
        report=read(REPORT);schema=read(Path(__file__).with_name('report.schema.json'))
        jsonschema.validate(report,schema)
        for k in ['current_native_parts_added','current_fit_assemblies_added','released_parts_added']:
            m=copy.deepcopy(report);m[k]=1
            with self.assertRaises(jsonschema.ValidationError):jsonschema.validate(m,schema)
        m=copy.deepcopy(report);m['parts']['TMK-9006-R04']['producer_commit']=BASE
        with self.assertRaises(jsonschema.ValidationError):jsonschema.validate(m,schema)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,required=True);ap.add_argument('--bundle',type=Path,required=True);ap.add_argument('--report',type=Path,required=True);a=ap.parse_args()
    REPO,BUNDLE,REPORT=a.repo,a.bundle,a.report
    unittest.main(argv=[sys.argv[0],'-v'])
