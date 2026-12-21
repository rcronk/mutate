""" Tests for the partial-write variant: arithmetic on the recorded run lengths. """

import io
import math
import unittest
from contextlib import redirect_stdout

from kaxis import bff_partial as bp


class TestBffPartial(unittest.TestCase):

    def test_five_runs_per_arm(self):
        for n_bytes, runs in bp.RUNS.items():
            self.assertEqual(5, len(runs), n_bytes)

    def test_takeoff_counts(self):
        self.assertEqual([0, 0, 2, 5, 4], [bp.takeoffs(n) for n in sorted(bp.RUNS)])

    def test_exposure(self):
        self.assertEqual(38149, bp.exposure(32))

    def test_zero_takeoff_upper_bound_is_minus_log_of_tail(self):
        low, high = bp.rate_interval(16)
        self.assertEqual(0.0, low)
        self.assertAlmostEqual(-math.log(0.025) / 50005, high, places=9)

    def test_interval_contains_estimate(self):
        for n_bytes in bp.RUNS:
            low, high = bp.rate_interval(n_bytes)
            self.assertTrue(low <= bp.rate(n_bytes) <= high, n_bytes)

    def test_trend_p_value_against_hand_count(self):
        # 11 takeoffs among 25 runs; enumerated exactly
        self.assertAlmostEqual(7.6e-05, bp.trend_p_value(), places=6)

    def test_main(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            bp.main()
        self.assertIn('Trend with N', buf.getvalue())


if __name__ == '__main__':
    unittest.main()
