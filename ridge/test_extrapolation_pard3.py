""" Tests for extrapolation_pard3.py. """

import contextlib
import io
import unittest

from ridge import extrapolation_gfp, extrapolation_multimutant as emm
from ridge import extrapolation_pard3 as pard3
from ridge import fetch_restricted, respecify


def toy():
    """ :return: Fitness table for a 3-site library where one pair of singles clash. """
    table = {'DKE': (1.0, 0.1)}
    for site in range(3):
        for new in 'AC':
            variant = list('DKE')
            variant[site] = new
            table[''.join(variant)] = (0.9, 0.1)
    for first in 'AC':
        for second in 'AC':
            table['D' + first + second] = (0.9, 0.1)
    table['DAA'] = (0.05, 0.1)
    return table


class TestConversion(unittest.TestCase):
    def test_wild_type_is_the_empty_set_at_one(self):
        data = pard3.as_mutations(toy())
        self.assertEqual(data[frozenset()], (1, 1.0))

    def test_names_carry_site_and_residue(self):
        data = pard3.as_mutations({'DKE': (1.0, 0.0), 'ILK': (0.2, 1.0)})
        self.assertIn(frozenset({'D1I', 'K2L', 'E3K'}), data)

    def test_one_substitution_is_a_single(self):
        data = pard3.as_mutations({'DKE': (1.0, 0.0), 'DAE': (0.5, 0.0)})
        self.assertIn(frozenset({'K2A'}), data)


class TestVerdict(unittest.TestCase):
    def test_needs_two_fold_an_interval_above_one_and_growth(self):
        low = emm.Interval(1.2, 1.1, 1.3)
        good = emm.Interval(2.5, 2.1, 2.9)
        self.assertEqual(pard3.verdict({2: low, 3: good}), 'replicates')
        self.assertEqual(pard3.verdict({2: good, 3: low}), 'does not replicate')
        self.assertEqual(pard3.verdict({2: low, 3: emm.Interval(1.9, 1.5, 2.2)}),
                         'does not replicate')
        self.assertEqual(pard3.verdict({2: low, 3: emm.Interval(2.5, 0.9, 3.0)}),
                         'does not replicate')

    def test_missing_counts_do_not_replicate(self):
        self.assertEqual(pard3.verdict({}), 'does not replicate')


class TestToy(unittest.TestCase):
    def test_independence_overcounts_when_a_pair_clashes(self):
        data = pard3.as_mutations(toy())
        rows = extrapolation_gfp.by_mutation_count(data, 0.2)
        self.assertGreater(rows[2].predicted, rows[2].observed)

    def test_multiplicative_rows_count_variants(self):
        rows = pard3.multiplicative_rows(pard3.as_mutations(toy()), 0.2)
        self.assertIn(2, rows)
        self.assertEqual(rows[2][0], 4)  # 2 residues at each of sites 2 and 3

    def test_exploratory_counts_by_distance(self):
        self.assertEqual(pard3.exploratory_counts({'DKE': (1, 0.9), 'ILK': (0.1, 0.9)}),
                         {0: 1, 3: 1})


@unittest.skipUnless(fetch_restricted.present(fetch_restricted.LITE),
                     fetch_restricted.SKIP_REASON)
class TestRealData(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = pard3.as_mutations(respecify.load())

    def test_all_fifty_seven_singles_are_measured(self):
        self.assertEqual(len(extrapolation_gfp.single_calls(self.data, 0.2)), 57)

    def test_counts_at_the_primary_bar(self):
        rows = extrapolation_gfp.by_mutation_count(self.data, 0.2)
        self.assertEqual((rows[2].count, rows[3].count), (1069, 6755))

    def test_independence_overcounts_and_grows(self):
        rows = extrapolation_gfp.by_mutation_count(self.data, 0.2)
        self.assertGreater(rows[3].predicted / rows[3].observed,
                           rows[2].predicted / rows[2].observed)

    def test_preregistered_prediction_does_not_replicate(self):
        intervals = emm.bootstrap(self.data, 0.2, resamples=200)
        self.assertEqual(pard3.verdict(intervals), 'does not replicate')
        self.assertLess(intervals[3].over, 2.0)
        self.assertGreater(intervals[3].low, 1.0)

    def test_main_runs(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(pard3.main(resamples=50), 0)
        self.assertIn('P3, primary bar: does not replicate', out.getvalue())


if __name__ == '__main__':
    unittest.main()
