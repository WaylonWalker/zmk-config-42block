import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
AUDIT = ROOT / "cad/scripts/audit-layout-integrity.py"


class LayoutIntegrity(unittest.TestCase):
    def test_consolidated_layout_matches_caps_nets_and_zmk_visual_layout(self):
        with tempfile.TemporaryDirectory() as temporary:
            report_path = Path(temporary) / "layout-audit.json"
            result = subprocess.run(
                [sys.executable, str(AUDIT), "--report", str(report_path)],
                cwd=ROOT,
                text=True,
                capture_output=True,
                check=False,
            )
            report = json.loads(report_path.read_text()) if report_path.exists() else {}
        self.assertEqual(result.returncode, 0, result.stderr)
        checks = report["checks"]
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(checks["firmware_positions"]["count"], 42)
        self.assertEqual(checks["hands"], {"left": 21, "right": 21})
        self.assertEqual(checks["caps"]["profiles"], {"standard": 36, "saddle": 6})
        self.assertEqual(checks["terminals"]["unique_ids"], 84)
        self.assertEqual(checks["logical_nets"]["count"], 16)
        self.assertTrue(checks["zmk_visual_layout"]["matches_firmware_order"])
        self.assertEqual(checks["caps"]["z_datum_verified"], False)

    def test_json_mode_is_machine_readable_and_keeps_warnings_off_stdout(self):
        with tempfile.TemporaryDirectory() as temporary:
            report_path = Path(temporary) / "layout-audit.json"
            result = subprocess.run(
                [sys.executable, str(AUDIT), "--json", "--report", str(report_path)],
                cwd=ROOT,
                text=True,
                capture_output=True,
                check=False,
            )
            report = json.loads(result.stdout)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(report["status"], "PASS")
        self.assertNotIn("Warnings:", result.stdout)
        self.assertIn("84 terminal A/B roles are unresolved", result.stderr)


if __name__ == "__main__":
    unittest.main()
