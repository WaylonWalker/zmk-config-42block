import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CLI = ROOT / "cad/scripts/cad.py"


class AssemblyGate(unittest.TestCase):
    def test_incomplete_assembly_exits_without_writing_output(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "assembly.glb"
            result = subprocess.run(
                [sys.executable, str(CLI), "assembly", "--caps", "--output", str(output)],
                cwd=ROOT,
                text=True,
                capture_output=True,
                check=False,
            )
            output_was_created = output.exists()
        self.assertEqual(result.returncode, 4, result.stderr)
        self.assertFalse(output_was_created)
        self.assertIn("No generated files were written", result.stdout)
        self.assertIn("complete left housing and left palm rest", result.stdout)
        self.assertNotIn("native standard and saddle MX caps", result.stdout)
        self.assertIn("native left/right underside plates and battery door", result.stdout)
        self.assertIn("fit-verified hardware bodies and matching mounts", result.stdout)

    def test_assembly_json_lists_blocking_inputs(self):
        result = subprocess.run(
            [sys.executable, str(CLI), "assembly", "--uncapped", "--view", "exploded-underside", "--json"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 4, result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["status"], "BLOCKED")
        self.assertEqual(payload["view"], "exploded-underside")
        self.assertEqual(payload["outputs_written"], [])
        self.assertEqual(len(payload["blocking_inputs"]), 3)


if __name__ == "__main__":
    unittest.main()
