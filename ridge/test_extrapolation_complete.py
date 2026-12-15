""" Tests for the preregistered complete-landscape check. """

import unittest

from ridge import extrapolation_complete as complete


def _landscape(sites, rule):
    return [rule(genotype) for genotype in range(1 << sites)]


class TestPrimitives(unittest.TestCase):

    def test_independent_sites_are_estimated_exactly(self):
        calls = _landscape(8, lambda g: (g & 3) == 3)
        sites = list(range(8))
        truth = complete.true_fraction(calls, sites, 255)
        self.assertAlmostEqual(0.25, truth)
        self.assertAlmostEqual(truth, complete.site_by_site(calls, sites, 255))
        self.assertAlmostEqual(truth, complete.clustered(calls, sites, 255))

    def test_interacting_sites_fool_site_by_site_but_not_a_joint_cluster(self):
        calls = _landscape(8, lambda g: (g & 3) != 0)
        self.assertAlmostEqual(0.75, complete.true_fraction(calls, [0, 1], 255))
        self.assertAlmostEqual(1.0, complete.site_by_site(calls, [0, 1], 255))
        self.assertAlmostEqual(0.75, complete.clustered(calls, [0, 1], 255))

    def test_reference_can_be_the_all_zeros_endpoint(self):
        calls = _landscape(4, lambda g: (g & 1) == 0)
        self.assertAlmostEqual(0.5, complete.true_fraction(calls, [0, 1, 2, 3], 0))
        self.assertAlmostEqual(0.5, complete.site_by_site(calls, [0, 1, 2, 3], 0))

    def test_unmeasured_variants_are_left_out_of_the_fraction(self):
        calls = [True, None, False, True]
        self.assertAlmostEqual(2 / 3, complete.true_fraction(calls, [0, 1], 3))

    def test_floor_needs_a_pile_of_variants_at_the_minimum(self):
        self.assertIsNone(complete.floor_of([float(v) for v in range(200)]))
        self.assertEqual(6.0, complete.floor_of([6.0] * 50 + [float(v) for v in range(7, 157)]))

    def test_binding_bars_are_tenfold_then_floor(self):
        values = [6.0, 6.0, 7.5, 9.0]
        labels = [label for label, _ in complete.bars(values, 'binding', 3)]
        self.assertEqual(['within tenfold of reference', 'any binding above the floor'], labels)
        self.assertEqual([False, False, False, True], complete.bars(values, 'binding', 3)[0][1])

    def test_brightness_bars_are_fractions_of_the_reference(self):
        primary, secondary = complete.bars([0.1, 0.3, 0.7, 1.0], 'brightness', 3)
        self.assertEqual([False, True, True, True], primary[1])
        self.assertEqual([False, False, True, True], secondary[1])

    def test_sizes_end_with_the_full_set(self):
        self.assertEqual([4, 8, 11], complete.sizes_for(11))
        self.assertEqual([4, 8, 12, 16], complete.sizes_for(16))

    def test_verdict_uses_the_preregistered_range(self):
        row = complete.Result(0.5, 2.0, 2.0, 2.0, 1.0, 1.0, 1.0)
        self.assertEqual('holds', complete.verdict(row))
        self.assertEqual('fails', complete.verdict(row._replace(site=12.0)))


class TestRealData(unittest.TestCase):

    def test_every_landscape_is_complete_in_size(self):
        expected = {'moulana2022_omicron.csv.gz': 15, 'poelwijk2019_fp.csv.gz': 13,
                    'phillips2021_cr6261.csv.gz': 11, 'phillips2021_cr9114.csv.gz': 16}
        for dataset in complete.DATASETS:
            values = complete.load(f'{complete.DATA_DIR}/{dataset.file}', dataset.column)
            self.assertEqual(expected[dataset.file], complete.site_count(values))

    def test_recorded_full_size_ratios(self):
        # Site by site at full size is deterministic, so these pin the result.
        recorded = {('Omicron spike, ACE2', 'ones'): 0.79,
                    ('Fluorescent protein, red', 'ones'): 0.58,
                    ('CR6261 antibody, H9', 'ones'): 2.05}
        for dataset in complete.DATASETS:
            key = (dataset.name, dataset.reference)
            if key in recorded:
                by_size = complete.analyse(dataset, samples=2)[0][1]
                self.assertAlmostEqual(recorded[key], by_size[max(by_size)].site, delta=0.01)


if __name__ == '__main__':
    unittest.main()
