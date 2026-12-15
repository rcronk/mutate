""" Tests for the extrapolation scale check on the 16-site antibody landscape. """

import unittest

from ridge import extrapolation_scaling as scaling

FULL = (1 << scaling.SITES) - 1


class TestPrimitives(unittest.TestCase):

    def test_independent_sites_are_estimated_exactly(self):
        # Functional iff sites 0 and 1 are both at the reference state.
        functional = [(g & 3) == 3 for g in range(1 << scaling.SITES)]
        sites = [0, 1, 2, 3, 4, 5, 6, 7]
        truth = scaling.true_fraction(functional, sites)
        self.assertAlmostEqual(0.25, truth)
        self.assertAlmostEqual(truth, scaling.site_by_site(functional, sites))
        self.assertAlmostEqual(truth, scaling.clustered(functional, sites))

    def test_interacting_sites_fool_the_site_by_site_estimate(self):
        # Functional unless BOTH site 0 and site 1 are reverted: each single
        # reversion is tolerated, so site-by-site says 1, the truth is 3/4.
        functional = [(g & 3) != 0 for g in range(1 << scaling.SITES)]
        self.assertAlmostEqual(0.75, scaling.true_fraction(functional, [0, 1]))
        self.assertAlmostEqual(1.0, scaling.site_by_site(functional, [0, 1]))
        self.assertAlmostEqual(0.75, scaling.clustered(functional, [0, 1]))


class TestRealData(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.conditions = dict(scaling.conditions(scaling.load()))

    def test_landscape_is_complete_and_the_mature_antibody_binds_everything(self):
        tables = scaling.load()
        self.assertEqual(65536, len(tables['h3']))
        for functional in self.conditions.values():
            self.assertTrue(functional[FULL])

    def test_error_at_sixteen_sites_stays_within_a_factor_of_five(self):
        for functional in self.conditions.values():
            _, site_ratio, cluster_ratio = scaling.error_by_size(functional, samples=5)[16]
            for ratio in (site_ratio, cluster_ratio):
                self.assertGreater(ratio, 0.2)
                self.assertLess(ratio, 5.0)

    def test_direction_of_error_differs_between_antigens(self):
        # Site by site is deterministic at full size, so it is the stable figure.
        h3 = scaling.error_by_size(self.conditions['h3, any detectable binding'], samples=5)
        flu_b = scaling.error_by_size(self.conditions['fluB, any detectable binding'], samples=5)
        self.assertAlmostEqual(4.6, h3[16][1], delta=0.1)
        self.assertAlmostEqual(0.65, flu_b[16][1], delta=0.02)


if __name__ == '__main__':
    unittest.main()
