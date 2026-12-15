""" Tests for the blind-jump threshold arithmetic. """

import math
import unittest

from bitrate import threshold


class TestThreshold(unittest.TestCase):

    def test_jump_limit_is_about_130_bits(self):
        self.assertAlmostEqual(129.6, threshold.jump_limit(1e39), delta=0.1)
        self.assertAlmostEqual(132.9, threshold.jump_limit(1e40), delta=0.1)

    def test_bits_and_rarity_are_inverse(self):
        self.assertAlmostEqual(46.0, threshold.bits(2.0 ** -46))

    def test_estimates_straddle_the_threshold(self):
        limit = threshold.jump_limit(threshold.CELLS_EVER[1])
        sizes = {name: threshold.bits(rarity)
                 for name, (rarity, _) in threshold.ESTIMATES.items()}
        self.assertLess(sizes['Keefe and Szostak 2001'], limit)
        self.assertLess(sizes['Taylor 2001'], limit)
        self.assertGreater(sizes['Axe 2004'], limit)
        self.assertGreater(sizes['Axe 2004, high end'], limit)

    def test_axe_figure_is_a_per_residue_tolerance_raised_to_the_length(self):
        self.assertAlmostEqual(0.38, threshold.per_residue_tolerance(1e-64, 153),
                               places=2)

    def test_axe_rarity_affords_no_find_in_all_of_history(self):
        finds = threshold.affordable_jumps(1e40, threshold.ESTIMATES['Axe 2004'][0])
        self.assertLess(finds, 1e-30)


class TestAxeArithmetic(unittest.TestCase):

    def test_published_per_position_mean(self):
        rates = (3e-4, 2e-5, 1e-5, 3e-4)
        self.assertAlmostEqual(0.38, math.prod(rates) ** (1 / 40), places=2)

    def test_published_whole_domain_figure(self):
        self.assertAlmostEqual(-64, 153 * math.log10(0.38), delta=0.5)

    def test_published_range_is_the_product_of_three_factors(self):
        self.assertAlmostEqual(threshold.ESTIMATES['Axe 2004'][0], 1e-64 * 1e-10 * 1e-3)
        self.assertAlmostEqual(threshold.ESTIMATES['Axe 2004, high end'][0],
                               1e-40 * 1e-10 * 1e-3)


if __name__ == '__main__':
    unittest.main()
