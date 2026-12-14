import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class PortaJohnLayout(unittest.TestCase):
    def test_matrix_order(self):
        overlay = (ROOT / "config/boards/shields/42block/42block.overlay").read_text()
        expected = [(int(r), int(c)) for r, c in re.findall(r"RC\\((\\d+),(\\d+)\\)", overlay)]
        layout = json.loads((ROOT / "config/portajohn.json").read_text())["layouts"]["default_layout"]["layout"]
        actual = [(k["row"], k["col"]) for k in layout]
        self.assertEqual(actual, expected)
        self.assertEqual(len(set(actual)), 42)
        self.assertEqual([c for r,c in actual if r == 3], list(range(3,9)))
        for k in layout:
            self.assertAlmostEqual(k["rx"], k["x"] + .5, places=6)
            self.assertAlmostEqual(k["ry"], k["y"] + .5, places=6)

if __name__ == "__main__":
    unittest.main()
