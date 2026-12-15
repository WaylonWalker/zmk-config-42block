"""Parameter contract and deterministic generation without a CAD runtime."""
import copy
import subprocess
import sys
from pathlib import Path
import unittest

CAD = Path(__file__).resolve().parents[1]
TOOLS = CAD / "keycaps/tools"
sys.path.insert(0, str(TOOLS))
from cap_parameters import load, validate
from build_smooth_caps import common_source


class CapParameters(unittest.TestCase):
    def test_default_reproduces_committed_sources(self):
        for kind in ("standard", "saddle"):
            with self.subTest(kind=kind):
                expected = (CAD / "keycaps/native" / f"mx-cap-{kind}.sculta").read_text()
                self.assertEqual(common_source(kind), expected)

    def test_parameter_changes_actual_cad_source(self):
        parameters = load()
        parameters["sculpt"]["sphere_radius_mm"] = 31
        parameters["sculpt"]["sphere_center_z_mm"] = 35.8
        source = common_source("standard", parameters)
        self.assertIn("sphere(31,segs=96,rings=48)", source)
        self.assertIn("sphere(33,segs=96,rings=48)", source)
        self.assertIn("move(0,0,35.8)", source)
        self.assertNotEqual(source, common_source("standard"))

    def test_invalid_inputs_are_rejected(self):
        original = load()
        for edit in (
            lambda p: p.update(unknown=1),
            lambda p: p.update(schema_version=2),
            lambda p: p["sculpt"].update(sphere_radius_mm=True),
            lambda p: p["sculpt"].update(sphere_radius_mm=float("nan")),
            lambda p: p["outer_sections"][0].update(corner_radius_mm=20),
            lambda p: p["outer_sections"][1].update(z_mm=p["outer_sections"][0]["z_mm"]),
            lambda p: p["stem"].update(socket_corner_radius_mm=2),
        ):
            candidate = copy.deepcopy(original)
            edit(candidate)
            with self.assertRaises(ValueError):
                validate(candidate)

    def test_cli_check(self):
        result = subprocess.run(
            [sys.executable, str(TOOLS / "build_smooth_caps.py"), "--check"],
            capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
