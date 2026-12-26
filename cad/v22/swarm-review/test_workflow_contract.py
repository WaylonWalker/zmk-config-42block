"""Static contract checks for the actual workflow; no hosted runner claim."""
from pathlib import Path
import unittest
import yaml
ROOT=Path(__file__).resolve().parents[3]
class WorkflowTest(unittest.TestCase):
    def test_independent_tests_and_exact_index_gate(self):
        w=yaml.safe_load((ROOT/".github/workflows/ticklemykeys-swarm-review.yml").read_text())["jobs"]
        self.assertIn("validation_tests",w["product"]["needs"])
        unit="\n".join(s.get("run","") for s in w["validation_tests"]["steps"])
        self.assertIn("pip install",unit)
        self.assertIn("unittest discover -s cad/v22/swarm-validation",unit)
        self.assertIn("unittest discover -s cad/v22/swarm-review",unit)
        product="\n".join(s.get("run","")for s in w["product"]["steps"])
        self.assertIn("swarm-validation/validate.py closure",product)
        idx="\n".join(s.get("run","")for s in w["index"]["steps"])
        self.assertIn('--expected "$EXPECTED_TARGETS"',idx)
        self.assertIn("swarm-validation/validate.py closure consolidated",idx)
        gate="\n".join(s.get("run","")for s in w["review_gate"]["steps"])
        self.assertIn('"$COMPLETE" != true',gate)
        self.assertIn('"$EXPECTED" != "$VERIFIED"',gate)
        self.assertIn("refs/heads/feat/ticklemykeys-swarm-integration",w["gallery"]["if"])
        self.assertIn("gallery_count",w["gallery"]["if"])
        self.assertNotIn("review_gate",w["gallery"]["needs"])
if __name__=="__main__":unittest.main()
