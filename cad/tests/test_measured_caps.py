import importlib.util
import json
import sys
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1] / "keycaps/tools"
sys.path.insert(0,str(TOOLS))
spec = importlib.util.spec_from_file_location("measured_caps", TOOLS/"build-measured-caps.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

class MeasuredCapTests(unittest.TestCase):
    def setUp(self):
        self.evidence=json.loads(mod.EVIDENCE.read_text())
    def test_distinct_base_profiles(self):
        standard=mod.parameters("standard",self.evidence)
        saddle=mod.parameters("saddle",self.evidence)
        self.assertEqual(saddle["outer_sections"][0]["half_width_mm"],9)
        self.assertEqual(saddle["inner_sections"][1]["half_width_mm"],7)
        self.assertAlmostEqual(standard["outer_sections"][0]["half_width_mm"]-standard["inner_sections"][1]["half_width_mm"],.02)
        self.assertLess(standard["outer_sections"][0]["corner_radius_mm"],4)
    def test_stem_roof_and_fillet(self):
        for kind in ("standard","saddle"):
            source=mod.candidate(kind,self.evidence)
            self.assertIn("_stem_boss = loft(",source)
            cross=next(l for l in source.splitlines() if l.startswith("_stem_cross = "))
            self.assertTrue(cross.endswith(" | cut(_inner_spherical_tool)"))
            self.assertIn("EXPERIMENTAL",source)
            self.assertEqual(source.count("extrude2d("),1)
    def test_source_is_deterministic(self):
        self.assertEqual(mod.candidate("standard",self.evidence),mod.candidate("standard",self.evidence))
