""" Tests for the gradient audit of Lenski et al. (2003).

Two kinds of check. The arithmetic on the paper's published figures is exact and
is pinned here, including the consistency check that catches a misread alphabet
or genome length. The simulation claims are structural and run on a fast
parameter regime; they are deterministic under seeding.
"""

import math
import unittest

from kaxis import avida

FAST = {'pop_size': 500, 'rate': 5e-4, 'replicates': 40}


class TestPublishedFigures(unittest.TestCase):

    def test_every_published_figure_carries_its_source_sentence(self):
        for key, entry in avida.PUBLISHED.items():
            self.assertEqual(2, len(entry), f'{key} is not (value, quote)')
            self.assertIsInstance(entry[1], str, f'{key} has no quote')
            self.assertGreater(len(entry[1]), 20, f'{key} quote is too short to check')

    def test_alphabet_and_length_reproduce_the_papers_genotype_count(self):
        # If these disagree, the alphabet size or the genome length has been
        # misread and every bit figure below it is wrong.
        derived, stated = avida.genotype_space_bits()
        self.assertAlmostEqual(derived, stated, places=1)

    def test_one_instruction_costs_log2_of_the_alphabet(self):
        self.assertAlmostEqual(math.log2(26), avida.instruction_bits())


class TestStaircaseBits(unittest.TestCase):

    def test_the_parts_sum_to_the_total(self):
        total, supplied, written = avida.staircase_bits()
        self.assertAlmostEqual(total, supplied + written)

    def test_the_reward_schedule_held_most_of_the_budget(self):
        total, supplied, _ = avida.staircase_bits()
        self.assertGreater(supplied / total, 0.5)

    def test_the_figures_match_the_papers_counts(self):
        total, supplied, _ = avida.staircase_bits()
        per = avida.instruction_bits()
        self.assertAlmostEqual(35 * per, total)
        self.assertAlmostEqual(22 * per, supplied)

    def test_the_residual_is_inside_the_blind_jump_ceiling(self):
        # Reported as a finding, so pinned: what EQU needed on its own was
        # findable, which is consistent with it having been found.
        _, _, written = avida.staircase_bits()
        self.assertLess(written, avida.JUMP_LIMIT_BITS)


class TestResolution(unittest.TestCase):

    def test_zero_successes_in_fifty_runs_bounds_p_near_three_fiftieths(self):
        bound = avida.zero_success_bound(50)
        self.assertAlmostEqual(0.0582, bound, places=3)
        self.assertLess(abs(bound - 3.0 / 50), 0.01)

    def test_the_bound_tightens_as_runs_grow(self):
        self.assertGreater(avida.zero_success_bound(50),
                           avida.zero_success_bound(500))

    def test_the_published_design_resolves_only_a_few_bits(self):
        # The central claim of finding 2: 0 of 50 is a floor, and a low one.
        self.assertLess(avida.resolvable_bits(), 10.0)
        self.assertGreater(avida.resolvable_bits(), 0.0)

    def test_more_replicates_would_resolve_more(self):
        self.assertGreater(avida.resolvable_bits(runs=5000),
                           avida.resolvable_bits(runs=50))

    def test_runs_to_resolve_inverts_resolvable_bits(self):
        needed = avida.runs_to_resolve(20.0)
        self.assertAlmostEqual(20.0, avida.resolvable_bits(runs=needed), places=2)

    def test_resolving_the_measured_contribution_is_out_of_reach(self):
        _, supplied, _ = avida.staircase_bits()
        self.assertGreater(avida.runs_to_resolve(supplied), 1e20)

    def test_an_unreachably_large_target_does_not_raise(self):
        # Guards the float underflow in the bound this used to divide by.
        self.assertEqual(float('inf'), avida.runs_to_resolve(10000.0))

    def test_efficiency_is_successes_per_genotype_tested(self):
        self.assertAlmostEqual(0.5 / 100.0, avida.success_efficiency(5, 10, 100.0))


class TestRegimes(unittest.TestCase):

    def test_removing_the_gradient_makes_k_five_much_dearer(self):
        self.assertGreater(avida.cost_ratio(budget=60000, **FAST), 5.0)

    def test_a_band_of_budgets_splits_the_two_regimes(self):
        # The published split should not need a lucky budget. At least one
        # budget must build with a gradient and almost never build without.
        swept = avida.budget_sweep(budgets=(300, 800, 2000), **FAST)
        split = [budget for budget, (with_gradient, without) in swept.items()
                 if with_gradient >= 0.5 and without <= 0.05]
        self.assertTrue(split, f'no budget split the regimes: {swept}')

    def test_a_large_enough_budget_builds_without_a_gradient(self):
        # Reported as a finding: no gradient is dearer, not impossible.
        stats = avida.regime_check(budget=100000, **FAST)
        self.assertGreater(stats['no_gradient'][0], 0.5)

    def test_is_deterministic_for_a_seed(self):
        first = avida.regime_check(budget=2000, **FAST)
        second = avida.regime_check(budget=2000, **FAST)
        self.assertEqual(first, second)


class TestMain(unittest.TestCase):

    def test_main_runs_and_reports_success(self):
        self.assertEqual(0, avida.main())


if __name__ == '__main__':
    unittest.main()
