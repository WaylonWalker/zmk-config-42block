"""Regression tests for separation and sampled-motion gates."""

import unittest

from check_front_joint import (
    WALL_MM,
    X_OFFSETS,
    Y_OFFSETS,
    common,
    common_volume,
    measure_wall,
    poses,
)
from source_replay import box


class FrontJointGateTests(unittest.TestCase):
    def setUp(self):
        self.cavity = box(0, 1, 0, 1, 0, 1)
        self.seam = box(2, 3, 0, 1, 0, 1)

    def test_tangent_loss_fails_even_with_zero_positive_common(self):
        loss = box(1, 2, 0, 1, 0, 1)
        result = measure_wall(self.cavity, self.seam, {"clearance": loss})
        self.assertEqual(result["sources_of_loss"]["clearance"]["common_mm3"], 0)
        self.assertEqual(result["minimum_mm"], 0)
        self.assertFalse(result["pass"])

    def test_subthreshold_gap_fails(self):
        loss = box(1 + WALL_MM - 0.00001, 2, 0, 1, 0, 1)
        result = measure_wall(self.cavity, self.seam, {"clearance": loss})
        self.assertGreater(result["minimum_mm"], 0)
        self.assertFalse(result["pass"])

    def test_retained_wall_passes(self):
        loss = box(1 + WALL_MM + 0.00001, 2, 0, 1, 0, 1)
        result = measure_wall(self.cavity, self.seam, {"clearance": loss})
        self.assertAlmostEqual(result["minimum_mm"], WALL_MM + 0.00001)
        self.assertTrue(result["pass"])

    def test_empty_loss_does_not_erase_baseline_wall(self):
        empty = common(self.cavity, self.seam)
        result = measure_wall(self.cavity, self.seam, {"clearance": empty})
        self.assertEqual(common_volume(self.cavity, empty), 0)
        self.assertEqual(result["minimum_mm"], 1)
        self.assertTrue(result["pass"])

    def test_positive_cavity_common_fails(self):
        result = measure_wall(self.cavity, self.seam, {"clearance": self.cavity})
        self.assertGreater(result["sources_of_loss"]["clearance"]["common_mm3"], 0)
        self.assertFalse(result["pass"])

    def test_y_endpoints_and_nominal_are_evaluated_independently(self):
        center = box(0, 1, 0, 1, 0, 1)
        side = box(0, 1, 1.1, 2, 0, 1)
        samples = poses(center, side)
        self.assertEqual(len(samples), len(X_OFFSETS) * len(Y_OFFSETS))
        seated = {row["side_y_offset_mm"]: row["part_common_mm3"] for row in samples
                  if row["outward_x_mm"] == 0}
        self.assertGreater(seated[-0.15], 0)
        self.assertEqual(seated[0], 0)
        self.assertEqual(seated[0.15], 0)


if __name__ == "__main__":
    unittest.main()
