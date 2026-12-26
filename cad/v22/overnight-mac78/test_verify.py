"""Mutation checks using the owner-supplied layout as a private fixture."""

from copy import deepcopy
import json
from pathlib import Path
import sys
import unittest

from verify import verify_layout


class LayoutChecks(unittest.TestCase):
    snapshot = None

    def setUp(self):
        if self.snapshot is None:
            self.skipTest("run test_verify.py with the private extraction path")

    def test_archive_layout(self):
        verify_layout(self.snapshot)

    def test_missing_key(self):
        layout = deepcopy(self.snapshot)
        layout["keys"].pop()
        with self.assertRaisesRegex(ValueError, "row population"):
            verify_layout(layout)

    def test_shifted_center(self):
        layout = deepcopy(self.snapshot)
        layout["keys"][0]["center_mm"][0] += 0.1
        with self.assertRaisesRegex(ValueError, "incorrect center"):
            verify_layout(layout)

    def test_missing_stabilizer_flag(self):
        layout = deepcopy(self.snapshot)
        layout["keys"][27]["stabilizer_candidate"] = False
        with self.assertRaisesRegex(ValueError, "stabilizer flag"):
            verify_layout(layout)


if __name__ == "__main__":
    source = Path(sys.argv.pop(1))
    LayoutChecks.snapshot = json.loads((source / "swarm/mac-style-wife/layout.json").read_text())
    unittest.main()
