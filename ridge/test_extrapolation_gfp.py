""" Tests for extrapolation_gfp.py. """

import unittest

from ridge import extrapolation_gfp, fetch_restricted


def _variant(*mutations):
    return frozenset(mutations)


SMALL = {
    _variant(): (10, 3.7),
    _variant('SA1C'): (3, 3.6),
    _variant('SD2E'): (1, 3.5),
    _variant('SF3G'): (6, 1.3),
    _variant('SA1C', 'SD2E'): (1, 1.3),            # two tolerated, jointly dead
    _variant('SA1C', 'SF3G'): (1, 3.4),            # one untolerated, yet alive
    _variant('SD2E', 'SF3G'): (1, 1.3),
    _variant('SA1C', 'SH4K'): (1, 3.6),            # SH4K never measured alone
}


class TestByMutationCount(unittest.TestCase):

    def test_single_calls_use_the_threshold(self):
        calls = extrapolation_gfp.single_calls(SMALL, 3.0)
        self.assertEqual(calls, {'SA1C': True, 'SD2E': True, 'SF3G': False})

    def test_min_barcodes_drops_thinly_measured_singles(self):
        calls = extrapolation_gfp.single_calls(SMALL, 3.0, min_barcodes=3)
        self.assertEqual(set(calls), {'SA1C', 'SF3G'})

    def test_counts_only_variants_with_all_singles_measured(self):
        row = extrapolation_gfp.by_mutation_count(SMALL, 3.0)[2]
        self.assertEqual(row.count, 3)

    def test_observed_predicted_broken_and_rescued(self):
        row = extrapolation_gfp.by_mutation_count(SMALL, 3.0)[2]
        self.assertAlmostEqual(row.observed, 1 / 3)
        self.assertAlmostEqual(row.predicted, 1 / 3)
        self.assertAlmostEqual(row.broken, 1.0)
        self.assertAlmostEqual(row.rescued, 0.5)


class TestFromDoubles(unittest.TestCase):

    def test_four_mutant_predicted_from_its_two_halves(self):
        data = {
            _variant('SA1C', 'SD2E'): (1, 3.6),
            _variant('SF3G', 'SH4K'): (1, 3.6),
            _variant('SA1C', 'SD2E', 'SF3G', 'SH4K'): (1, 1.3),
            _variant('SA1C', 'SD2E', 'SF3G', 'SL9M'): (1, 3.6),  # halves unmeasured
        }
        self.assertEqual(extrapolation_gfp.from_doubles(data, 3.0), (1, 0.0, 1.0))


@unittest.skipUnless(fetch_restricted.present(fetch_restricted.SARKISYAN),
                     fetch_restricted.SKIP_REASON)
class TestRealData(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.rows = extrapolation_gfp.by_mutation_count(extrapolation_gfp.load(), 3.0)

    def test_double_mutant_count(self):
        self.assertEqual(self.rows[2].count, 11954)

    def test_independence_overcounts_more_with_each_added_mutation(self):
        over = [self.rows[k].predicted / self.rows[k].observed for k in range(2, 9)]
        self.assertEqual(over, sorted(over))
        self.assertLess(over[0], 1.05)
        self.assertGreater(over[-1], 5.0)


if __name__ == '__main__':
    unittest.main()
