import hashlib
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent
REPORT = ROOT / "audits" / "underside-harness-service.json"


class UndersideHarnessServiceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not REPORT.exists():
            raise RuntimeError("run source/build_candidate.py before this report test")
        cls.report = json.loads(REPORT.read_text())

    def test_exact_source_and_input_scope(self):
        self.assertEqual(self.report["source_commit"], "e97e3485e274074e3a7dd338a504ae193193461f")
        self.assertEqual(self.report["source_run_id"], 52038115222)
        self.assertEqual(len(self.report["verified_inputs"]), 5)
        self.assertTrue(all(row["source_commit"] == self.report["source_commit"] for row in self.report["verified_inputs"]))
        self.assertTrue(all(row["raw_topology_pass"] for row in self.report["verified_inputs"]))

    def test_both_native_packaging_candidates_pass_bounded_geometry(self):
        self.assertTrue(self.report["overall_geometric_pass"])
        self.assertEqual({row["hand"] for row in self.report["candidates"]}, {"left", "right"})
        for row in self.report["candidates"]:
            with self.subTest(hand=row["hand"]):
                self.assertTrue(all(row["checks"].values()))
                self.assertTrue(row["native_mesh_screen"]["all_clear"])
                self.assertEqual(row["exact_brep_screen"]["portal_bundle_envelope_common_volume_with_center_mm3"], 0.0)
                self.assertGreater(row["exact_brep_screen"]["portal_bundle_envelope_distance_to_center_mm"], 0.0)
                self.assertEqual(row["exact_brep_screen"]["keeper_carrier_common_volume_mm3"], 0.0)
                self.assertEqual(row["exact_brep_screen"]["minimum_designed_wall_or_ligament_mm"], 1.0)
                self.assertEqual(len(row["per_net_paths"]), 10 if row["hand"] == "left" else 13)
                self.assertTrue(all(net["minimum_centerline_bend_radius_mm"] == 3.0 for net in row["per_net_paths"]))
                self.assertEqual(row["source_coordinates_mm"]["portal_x"], -24.0 if row["hand"] == "left" else 24.0)
                self.assertEqual(row["source_coordinates_mm"]["carrier_center_y"], 25.0)
                self.assertAlmostEqual(row["per_net_paths"][0]["bounded_stub_length_mm"], 15.6874)
                battery = row["exact_brep_screen"]["owner_measured_battery_exact_brep_screen"]
                self.assertTrue(battery["all_fixtures_clear"])
                self.assertTrue(battery["all_per_net_sweeps_clear_of_fixture_and_battery"])
                self.assertEqual(battery["minimum_adjacent_wire_distance_mm"], 0.25)
                self.assertEqual(len(battery["continuous_per_net_jacket_sweeps"]), 10 if row["hand"] == "left" else 13)
                self.assertEqual(row["checks"]["owner_measured_battery_guards_clear"], True)
                self.assertEqual(row["checks"]["complete_bounded_per_net_wire_sweeps_clear"], True)

    def test_exported_carrier_and_keeper_hashes_match(self):
        for row in self.report["candidates"]:
            for model in row["geometry_files"].values():
                path = ROOT / model["path"]
                self.assertTrue(model["valid"])
                self.assertEqual(model["solids"], 1)
                self.assertTrue(path.is_file())
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), model["sha256"])

    def test_native_material_change_is_zero_and_limitations_are_explicit(self):
        self.assertEqual(self.report["source_change"]["native_case_material_removed_mm3"], 0.0)
        self.assertEqual(self.report["source_change"]["native_case_material_added_mm3"], 0.0)
        self.assertGreaterEqual(len(self.report["limitations"]), 5)
        text = " ".join(self.report["limitations"])
        for required in ("vendor STEP", "switches", "retention", "M4"):
            self.assertIn(required.lower(), text.lower())

    def test_keeper_failure_is_preserved_with_fixed_overlap(self):
        failed = json.loads((ROOT / "audits" / "rejected-keeper-fit.json").read_text())
        self.assertEqual(failed["failed_iteration"]["native_shape_common_volume_mm3"]["left_carrier_keeper"], 4.14)
        self.assertAlmostEqual(failed["failed_iteration"]["native_shape_common_volume_mm3"]["right_carrier_keeper"], 3.2324375579534745)
        self.assertEqual(failed["correction"]["current_carrier_keeper_common_volume_mm3"], 0.0)

    def test_disconnected_keeper_revision_is_preserved_and_corrected(self):
        failed = json.loads((ROOT / "audits" / "rejected-keeper-segmented-v2.json").read_text())
        self.assertIn("three disconnected solids", failed["status"])
        for row in self.report["candidates"]:
            self.assertEqual(row["geometry_files"]["carrier_step"]["solids"], 1)
            self.assertEqual(row["geometry_files"]["keeper_step"]["solids"], 1)
            self.assertTrue(row["checks"]["carrier_keeper_valid"])

    def test_rejected_battery_portal_and_independent_relocated_portal_evidence_are_preserved(self):
        evidence = self.report["preserved_independent_battery_portal_evidence"]
        rejected = evidence["rejected_x18_5_candidate"]["hands"]
        self.assertEqual(rejected["left"]["pack_collision_count"], 10)
        self.assertEqual(rejected["right"]["pack_collision_count"], 13)
        self.assertEqual(rejected["left"]["per_wire_pack_overlap_mm3"], [2.866703])
        self.assertEqual(rejected["right"]["per_wire_clearance_overlap_mm3"], [2.866703])
        portal = evidence["independent_x24_y25_portal_only_check"]["hands"]
        for hand in ("left", "right"):
            self.assertEqual(portal[hand]["checks"]["clearance"]["overlap_mm3"], 0)
            self.assertEqual(portal[hand]["checks"]["terminal_guard"]["overlap_mm3"], 0)
            self.assertEqual(portal[hand]["checks"]["plug_guard_service"]["overlap_mm3"], 0)
            self.assertEqual(portal[hand]["checks"]["pack"]["overlap_mm3"], 0)

    def test_v9a_and_dot_source_boundaries_are_explicit(self):
        protected = self.report["protected_source_state"]
        self.assertEqual(protected["v9a_source_base_git_tree"], protected["v9a_current_checkout_git_tree"])
        self.assertTrue(protected["v9a_byte_tree_unchanged_from_e97"])
        self.assertFalse(protected["dot_canonical_is_ancestor_of_e97"])


if __name__ == "__main__":
    unittest.main()
