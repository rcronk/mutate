"""Tests for waiting.py: the Durrett-Schmidt result and where its answer lives."""

import math
import unittest

from bitrate import waiting


class FormulaTest(unittest.TestCase):
    """Their closed forms, and the square root that distinguishes them."""

    def test_the_neutral_formula_matches_its_closed_form(self):
        got = waiting.waiting_time(1e6, 1e-8, 1e-9)
        self.assertAlmostEqual(got, 1.0 / (2.0 * 1e6 * 1e-8 * math.sqrt(1e-9)), places=3)

    def test_the_deleterious_case_drops_the_square_root(self):
        population, first, second = 1e6, 1e-8, 1e-9
        neutral = waiting.waiting_time(population, first, second)
        harsh = waiting.waiting_time_deleterious(population, first, second)
        self.assertGreater(harsh, neutral)

    def test_the_square_root_term_is_the_large_factor(self):
        self.assertGreater(waiting.square_root_advantage(1e-9), 1000.0)

    def test_a_rarer_second_mutation_takes_longer(self):
        slow = waiting.waiting_time(1e6, 1e-8, 1e-12)
        fast = waiting.waiting_time(1e6, 1e-8, 1e-9)
        self.assertGreater(slow, fast)

    def test_a_bigger_population_waits_less(self):
        small = waiting.waiting_time(1e4, 1e-8, 1e-9)
        large = waiting.waiting_time(1e8, 1e-8, 1e-9)
        self.assertGreater(small, large)


class ConcessionTest(unittest.TestCase):
    """Both sides gave ground, and the amounts are recorded."""

    def test_behes_granted_point_is_thirtyfold(self):
        self.assertEqual(waiting.BEHE_CONCEDED_FACTOR, 30.0)

    def test_the_corrected_overestimate_follows_from_it(self):
        self.assertAlmostEqual(waiting.corrected_overestimate(),
                               waiting.DS_OVERESTIMATE / 30.0, places=3)

    def test_mild_deleteriousness_was_conceded_only_as_a_small_factor(self):
        low, high = waiting.MILD_DELETERIOUS_FACTOR
        self.assertLess(high, 10.0)
        self.assertLessEqual(low, high)

    def test_the_lottery_gap_is_enormous_and_recorded(self):
        self.assertGreater(waiting.LOTTERY_QUOTED_ODDS / waiting.LOTTERY_ACTUAL, 1e9)


class DivisorTest(unittest.TestCase):
    """The whole answer sits in k."""

    def test_k_is_genes_times_pairs_per_gene(self):
        low, high = waiting.target_count()
        self.assertEqual(low, waiting.GENES_IN_HUMAN_GENOME * waiting.PAIRS_PER_GENE[0])
        self.assertEqual(high, waiting.GENES_IN_HUMAN_GENOME * waiting.PAIRS_PER_GENE[1])

    def test_dividing_by_k_collapses_216_million_years_to_centuries(self):
        fast, slow = waiting.divided_waiting_time()
        self.assertLess(slow, 1e4)
        self.assertLess(fast, slow)

    def test_the_answer_lives_in_k_not_in_the_rates(self):
        self.assertTrue(waiting.answer_lives_in_k())


class ProvenanceTest(unittest.TestCase):
    """What is theirs, what is mine, and what nobody has measured."""

    def test_my_own_extension_is_flagged_as_mine_in_the_docstring(self):
        self.assertIn('MINE, AND MARKED AS MINE', waiting.__doc__)

    def test_k_for_a_machine_is_recorded_as_unmeasured_by_both_sides(self):
        unmeasured, caveat = waiting.k_is_unmeasured_for_a_machine()
        self.assertTrue(unmeasured)
        self.assertIn('not established', caveat)

    def test_the_docstring_credits_their_mathematics(self):
        self.assertIn('the mathematics is settled and it is theirs', waiting.__doc__)


if __name__ == '__main__':
    unittest.main()
