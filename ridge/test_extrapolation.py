""" Tests for the mutate-and-extrapolate check. """

import itertools
import unittest

from ridge import extrapolation, extrapolation_experiment


class TestCompare(unittest.TestCase):

    def test_independent_sites_are_estimated_exactly(self):
        # Functional iff every site is A or C: positions truly independent.
        values = {''.join(v): float(all(a in 'AC' for a in v))
                  for v in itertools.product(extrapolation.AMINO_ACIDS, repeat=4)}
        row = extrapolation.compare(values, 'AAAA', 1.0)
        self.assertAlmostEqual(0.1 ** 4, row['true'])
        self.assertAlmostEqual(row['true'], row['site_by_site'])
        self.assertAlmostEqual(row['true'], row['in_pairs'])

    def test_a_second_island_is_missed(self):
        # A second functional family far from the reference is invisible to it.
        values = {''.join(v): float(all(a in 'AC' for a in v) or all(a in 'WY' for a in v))
                  for v in itertools.product(extrapolation.AMINO_ACIDS, repeat=4)}
        row = extrapolation.compare(values, 'AAAA', 1.0)
        self.assertAlmostEqual(0.5, row['site_by_site'] / row['true'])


class TestRealLandscapes(unittest.TestCase):

    def test_method_undercounts_at_the_reference_bar_on_all_three(self):
        for _, bar_fraction, row in extrapolation_experiment.results():
            if bar_fraction == 1.0:
                self.assertLess(row['site_by_site'], 0.1 * row['true'])
                self.assertLess(row['in_pairs'], 0.6 * row['true'])

    def test_method_is_close_at_a_lenient_bar(self):
        for _, bar_fraction, row in extrapolation_experiment.results():
            if bar_fraction == 0.1:
                self.assertAlmostEqual(1.0, row['in_pairs'] / row['true'], delta=0.25)


if __name__ == '__main__':
    unittest.main()
