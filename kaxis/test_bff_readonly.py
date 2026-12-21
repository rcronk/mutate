""" Tests for the Computational Life read-only-partner control.

Every number is arithmetic on the counts recorded in bff_readonly.py.
"""

import io
import math
import unittest
from contextlib import redirect_stdout

from kaxis import bff_readonly as ro
from kaxis import bff_rerun as br


class TestConstants(unittest.TestCase):

    def test_pairs_per_epoch_matches_slice_16(self):
        self.assertEqual(br.PAIRS_PER_EPOCH, ro.PAIRS_PER_EPOCH)

    def test_normal_takeoff_epoch_matches_slice_16(self):
        self.assertEqual(max(t for _, t in br.TAKEOFF.values()), 5089)
        self.assertEqual(ro.NORMAL_LATEST_TAKEOFF_EPOCH, 5089)

    def test_normal_seed_without_takeoff_matches_slice_16(self):
        self.assertNotIn(br.NO_TAKEOFF_SEED, ro.NORMAL_1000)
        self.assertEqual(br.NO_TAKEOFF_SEED, 5)

    def test_five_control_seeds(self):
        self.assertEqual({1, 2, 3, 4, 5}, set(ro.CONTROL))

    def test_first_100_is_within_the_run(self):
        for seed, d in ro.CONTROL.items():
            if d['first_100'] is not None:
                self.assertLessEqual(d['first_100'], d['epochs'], seed)
                self.assertGreaterEqual(d['peak'], 100, seed)
            else:
                self.assertLess(d['peak'], 100, seed)


class TestComparison(unittest.TestCase):

    def test_normal_arm_four_of_five(self):
        self.assertEqual(4, ro.takeoffs_normal())

    def test_control_arm_none_reached_1000(self):
        self.assertEqual(0, ro.takeoffs_control(1000))

    def test_exactly_one_control_seed_reached_100(self):
        self.assertEqual(1, ro.takeoffs_control(100))

    def test_fisher_value(self):
        self.assertAlmostEqual(5 / 210, ro.fisher_one_sided(4, 5, 0, 5))

    def test_fisher_symmetry_of_certain_event(self):
        self.assertAlmostEqual(1.0, ro.fisher_one_sided(0, 5, 0, 5))

    def test_normal_peaks_exceed_control_peaks(self):
        control_max = max(d['peak'] for d in ro.CONTROL.values())
        for seed in ro.NORMAL_1000:
            self.assertGreater(ro.NORMAL_PEAK[seed], 10 * control_max, seed)


class TestSlowdown(unittest.TestCase):

    def test_horizon(self):
        self.assertEqual(10178, ro.slowdown_horizon(2))

    def test_seeds_2_to_5_ran_beyond_a_pure_2x_slowdown(self):
        for seed in (2, 3, 4, 5):
            self.assertGreater(ro.fraction_slowdown_covered(seed), 1.8, seed)

    def test_seed_1_ran_beyond_2x_but_not_4x(self):
        self.assertGreater(ro.fraction_slowdown_covered(1, 2), 1.0)
        self.assertLess(ro.fraction_slowdown_covered(1, 4), 1.0)

    def test_execution_bits(self):
        self.assertAlmostEqual(math.log2(19665 * 65536), ro.execution_bits(19665))


class TestPeriodic(unittest.TestCase):

    def test_control_exceeds_random_soup_by_more_than_30x(self):
        base = ro.PERIODIC['random initial soup'][0]
        for name, (n, _) in ro.PERIODIC.items():
            if name.startswith('control'):
                self.assertGreater(n, 30 * base, name)

    def test_distinct_heads_never_exceed_count(self):
        for name, (n, heads) in ro.PERIODIC.items():
            self.assertLessEqual(heads, n, name)


class TestMain(unittest.TestCase):

    def test_main_prints_key_lines(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            ro.main()
        text = buf.getvalue()
        self.assertIn('control 0 of 5', text)
        self.assertIn('p = 0.024', text)


if __name__ == '__main__':
    unittest.main()
