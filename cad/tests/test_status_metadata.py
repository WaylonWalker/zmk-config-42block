"""Check that status metadata agrees with the executable pin files."""
import json
from pathlib import Path
import unittest

CAD = Path(__file__).resolve().parents[1]


class StatusMetadata(unittest.TestCase):
    def test_engine_pin_matches_build(self):
        status = json.loads((CAD / "STATUS.json").read_text())
        revision = (CAD / "SCULTA_REVISION").read_text().strip()
        version = (CAD / "SCULTA_VERSION").read_text().strip()
        self.assertRegex(revision, r"^[0-9a-f]{40}$")
        self.assertEqual(status["engine"]["revision"], revision)
        self.assertEqual(status["engine"]["version"], version)
        self.assertIs(status["engine"]["strict_required"], True)

    def test_quality_contract_exists(self):
        status = json.loads((CAD / "STATUS.json").read_text())
        self.assertTrue((CAD.parent / status["quality_contract"]).is_file())


if __name__ == "__main__":
    unittest.main()
