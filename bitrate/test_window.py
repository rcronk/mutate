""" Tests for window.py. """

import unittest

from bitrate import machine, threshold, window


class TestWindow(unittest.TestCase):

    def test_cells_scale_with_time_and_rate(self):
        base = window.cells_before(3.51, 100.0)
        self.assertAlmostEqual(base / 2, window.cells_before(4.01, 100.0), delta=base * 1e-9)
        self.assertAlmostEqual(base / 10, window.cells_before(3.51, 1000.0), delta=base * 1e-9)

    def test_a_billion_years_at_the_modern_rate_matches_the_conversion(self):
        self.assertAlmostEqual(2.5e39, window.cells_before(3.51, 1.0), delta=1e30)

    def test_an_ancestor_before_the_start_is_refused(self):
        with self.assertRaises(ValueError):
            window.cells_before(4.6, 100.0)

    def test_every_case_is_below_the_whole_history_limit(self):
        whole = threshold.jump_limit(threshold.CELLS_EVER[0])
        for case in window.CASES:
            limit = threshold.jump_limit(window.cells_before(case.ancestor, case.reduction))
            self.assertLess(limit, whole)
            self.assertGreater(limit, 115)
            later = threshold.jump_limit(window.cells_before(
                case.ancestor, case.reduction, window.UNIVERSAL_ANCESTOR))
            self.assertLess(later, limit)
            self.assertLess(limit - later, 2)

    def test_the_window_does_not_change_parts_per_step(self):
        whole = threshold.jump_limit(threshold.CELLS_EVER[1])
        for case in window.CASES:
            limit = threshold.jump_limit(window.cells_before(case.ancestor, case.reduction))
            for _, bits in machine.PART_BITS:
                self.assertEqual(machine.simultaneous_parts(whole, bits),
                                 machine.simultaneous_parts(limit, bits))


if __name__ == '__main__':
    unittest.main()
