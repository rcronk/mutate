""" Tests for the preregistered whole-protein multi-mutant check. """

import unittest

from ridge import extrapolation_multimutant as multi
from ridge import fetch_restricted


def _variant(*mutations):
    return frozenset(mutations)


SMALL = {
    _variant(): (10, 100.0),
    _variant('A1C'): (3, 90.0),
    _variant('D2E'): (1, 80.0),
    _variant('F3G'): (6, 1.0),
    _variant('A1C', 'D2E'): (1, 1.0),      # both tolerated alone, jointly dead
    _variant('A1C', 'F3G'): (1, 1.0),
    _variant('A1C', 'H4K'): (1, 90.0),     # H4K never measured alone: not counted
}


class TestBootstrap(unittest.TestCase):

    def test_exact_ratio_is_predicted_over_observed(self):
        data = dict(SMALL)
        data[_variant('D2E', 'A1C', 'F3G')] = (1, 1.0)
        data[_variant('A1C', 'D2E', 'L9M')] = (1, 90.0)
        intervals = multi.bootstrap(data, 20.0, resamples=10)
        self.assertEqual({2, 3}, set(intervals))
        self.assertIsNone(intervals[2].over)   # one predicted, none observed

    @unittest.skipUnless(fetch_restricted.all_present(), fetch_restricted.SKIP_REASON)
    def test_interval_brackets_the_estimate_on_real_data(self):
        data = multi.load_all()['cgreGFP']
        interval = multi.bootstrap(data, 0.2 * data[frozenset()][1], resamples=50)[4]
        self.assertLess(interval.low, interval.over)
        self.assertGreater(interval.high, interval.over)

    def test_verdict_needs_twofold_at_six_and_a_rise_from_three(self):
        three = multi.Interval(1.1, 1.0, 1.2)
        self.assertEqual('replicates',
                         multi.verdict({3: three, 6: multi.Interval(2.5, 2.0, 3.0)}))
        self.assertEqual('does not replicate',
                         multi.verdict({3: three, 6: multi.Interval(1.5, 1.3, 1.7)}))
        self.assertEqual('does not replicate',
                         multi.verdict({3: three, 6: multi.Interval(2.5, 0.9, 5.0)}))


@unittest.skipUnless(fetch_restricted.all_present(), fetch_restricted.SKIP_REASON)
class TestRealData(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.proteins = multi.load_all()

    def test_four_proteins_each_with_a_wild_type(self):
        self.assertEqual({'amacGFP', 'cgreGFP', 'ppluGFP', 'avGFP'}, set(self.proteins))
        for data in self.proteins.values():
            self.assertIn(frozenset(), data)

    def test_avgfp_brightness_is_converted_to_linear(self):
        self.assertAlmostEqual(10 ** 3.7192, self.proteins['avGFP'][frozenset()][1], delta=1)

    def test_recorded_verdicts(self):
        recorded = {'amacGFP': 'does not replicate', 'cgreGFP': 'replicates',
                    'ppluGFP': 'does not replicate'}
        for name, expected in recorded.items():
            data = self.proteins[name]
            intervals = multi.bootstrap(data, 0.2 * data[frozenset()][1], resamples=100)
            self.assertEqual(expected, multi.verdict(intervals))


if __name__ == '__main__':
    unittest.main()
