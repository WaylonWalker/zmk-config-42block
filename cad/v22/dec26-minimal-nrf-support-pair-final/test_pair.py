import json,pathlib,unittest
P=pathlib.Path(__file__).resolve().parent/'reports'
class TestPair(unittest.TestCase):
 def test_final_actual_pair(self):
  m=json.loads((P/'76-main-minimal-no-hole-support-proof.json').read_text());l=json.loads((P/'79-lower-actual-roof-minimal-support-contact.json').read_text());g=json.loads((P/'final-minimal-pair-combined-guard.json').read_text());self.assertEqual(m['outside_prior_actual_case_zero_continuous_prism_mm3'],0);self.assertEqual(m['new_gap_band_minus_old_actual_zero_gap_band_mm3'],0);self.assertEqual(m['old_gap_band_minus_new_mm3'],0);self.assertAlmostEqual(l['roof_fraction_over_trimmed_pad'],1);self.assertEqual(l['new_gap_spacer_outside_old_exact_actual_zero_overlap_gap_spacer_mm3'],0);self.assertEqual(l['new_body_outside_prior_actual_zero_case_overlap_continuous_prism_mm3'],0);self.assertEqual(g['pair_positive_overlap_mm3'],0)
  for x in P.glob('*topology.json'):
   y=json.loads(x.read_text());self.assertEqual(y['components'],1);self.assertTrue(all(y[k]==0 for k in ['degenerate','boundary','nonmanifold','winding_conflicts']))
