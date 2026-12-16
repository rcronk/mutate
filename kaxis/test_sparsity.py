""" Tests for the reward sparsity and flatness sweeps.

The schedule arithmetic is exact and pinned. The two "not the variable" claims
are tested twice over: their analysis functions are checked against synthetic
sweeps, where the answer is known by construction, and the simulation claims
that are large enough to survive a fast parameter regime are checked on the
engine. Deterministic under seeding.
"""

import unittest

from kaxis import sparsity

FAST = {'pop_size': 500, 'rate': 5e-4, 'budget': 8000, 'replicates': 30}


class TestLadder(unittest.TestCase):

    def test_a_ladder_has_one_entry_per_class(self):
        self.assertEqual(6, len(sparsity.ladder(5, (1, 2), 1.0)))

    def test_rewards_compound_at_and_above_their_stage(self):
        # Rewards at 1 and 3, doubling: classes 0..5 are 1, 2, 2, 4, 4, 4.
        self.assertEqual([1.0, 2.0, 2.0, 4.0, 4.0, 4.0],
                         sparsity.ladder(5, (1, 3), 1.0))

    def test_an_empty_schedule_is_flat(self):
        self.assertEqual([1.0] * 6, sparsity.ladder(5, (), 1.0))

    def test_a_zero_reward_is_flat_whatever_the_schedule(self):
        self.assertEqual([1.0] * 6, sparsity.ladder(5, (1, 2, 3, 4), 0.0))

    def test_a_ladder_never_descends(self):
        rungs = sparsity.ladder(5, (2, 4), 0.3)
        self.assertEqual(sorted(rungs), rungs)


class TestSchedules(unittest.TestCase):

    def test_the_target_stage_is_not_searchable(self):
        # Paying for the target cannot help the target be found.
        self.assertEqual((1, 2, 3, 4), sparsity.searchable_stages(5))

    def test_every_subset_of_the_searchable_stages_is_enumerated(self):
        schedules = sparsity.all_schedules(5)
        self.assertEqual(2 ** 4, len(schedules))
        self.assertEqual(len(set(schedules)), len(schedules))
        self.assertIn((), schedules)
        self.assertIn((1, 2, 3, 4), schedules)

    def test_neutral_runs_are_the_unrewarded_stretches(self):
        self.assertEqual([5], sparsity.neutral_runs(5, ()))
        self.assertEqual([1], sparsity.neutral_runs(5, (1, 2, 3, 4)))
        self.assertEqual([1, 2], sparsity.neutral_runs(5, (2, 3)))
        self.assertEqual([2, 1], sparsity.neutral_runs(5, (3, 4)))
        self.assertEqual([1, 1, 1], sparsity.neutral_runs(5, (2, 4)))

    def test_longest_run_is_the_largest_stretch(self):
        self.assertEqual(5, sparsity.longest_run(5, ()))
        self.assertEqual(2, sparsity.longest_run(5, (2, 3)))
        self.assertEqual(2, sparsity.longest_run(5, (1, 4)))

    def test_longest_run_is_zero_when_every_stage_pays(self):
        self.assertEqual(0, sparsity.longest_run(4, (1, 2, 3, 4)))


class TestAnalysisHelpers(unittest.TestCase):
    """ Checked against synthetic sweeps, where the answer is known exactly. """

    def test_count_is_not_enough_finds_a_planted_pair(self):
        sweep = {(2,): (1.0, 100.0), (1, 4): (1.0, 300.0)}
        (few, few_time), (many, many_time) = sparsity.count_is_not_enough(sweep)
        self.assertEqual((2,), few)
        self.assertEqual((1, 4), many)
        self.assertLess(few_time, many_time)

    def test_count_is_not_enough_reports_none_when_more_always_helps(self):
        sweep = {(): (1.0, 900.0), (2,): (1.0, 400.0), (1, 2): (1.0, 100.0)}
        self.assertIsNone(sparsity.count_is_not_enough(sweep))

    def test_run_is_not_enough_holds_count_and_run_fixed(self):
        # (2,3) and (1,4): two rewards each, longest run 2 each.
        sweep = {(2, 3): (1.0, 200.0), (1, 4): (1.0, 700.0)}
        (first, _), (second, _) = sparsity.run_is_not_enough(sweep)
        self.assertEqual(2, len(first))
        self.assertEqual(len(first), len(second))
        self.assertEqual(sparsity.longest_run(5, first),
                         sparsity.longest_run(5, second))

    def test_run_is_not_enough_ignores_pairs_of_unequal_count(self):
        # (1,2,3) and (3) share a longest run of 2 but differ in count, so this
        # pair must not be offered as evidence.
        sweep = {(1, 2, 3): (1.0, 130.0), (3,): (1.0, 800.0)}
        self.assertIsNone(sparsity.run_is_not_enough(sweep))


class TestSweeps(unittest.TestCase):

    def test_the_full_schedule_beats_no_schedule(self):
        full = sparsity.schedule_stats((1, 2, 3, 4), **FAST)[1]
        none = sparsity.schedule_stats((), **FAST)[1]
        self.assertGreater(none, 3.0 * full)

    def test_dropping_one_reward_costs_but_stays_close(self):
        # Finding 3: a single omission roughly triples the cost, which is why
        # Avida's middle arm barely moved.
        full = sparsity.schedule_stats((1, 2, 3, 4), **FAST)[1]
        dropped = sparsity.schedule_stats((1, 2, 3), **FAST)[1]
        self.assertGreater(dropped, full)
        self.assertLess(dropped, 10.0 * full)

    def test_placement_changes_the_cost_at_a_fixed_count(self):
        # The robust half of finding 2: same count, same longest run, far apart.
        good = sparsity.schedule_stats((2, 3), **FAST)[1]
        bad = sparsity.schedule_stats((1, 4), **FAST)[1]
        self.assertEqual(sparsity.longest_run(5, (2, 3)),
                         sparsity.longest_run(5, (1, 4)))
        self.assertGreater(bad, 2.0 * good)

    def test_a_one_percent_reward_already_pays(self):
        # Finding 4, the one that costs the objection most.
        flat = sparsity.schedule_stats((1, 2, 3, 4), selection=0.0, **FAST)[1]
        slight = sparsity.schedule_stats((1, 2, 3, 4), selection=0.01, **FAST)[1]
        self.assertGreater(flat, 2.0 * slight)

    def test_a_bigger_reward_is_never_dearer_across_the_sweep(self):
        swept = sparsity.flatness_sweep(selections=(0.0, 0.05, 0.5), **FAST)
        times = [swept[selection][1] for selection in (0.0, 0.05, 0.5)]
        self.assertEqual(sorted(times, reverse=True), times)

    def test_the_sparsity_sweep_covers_every_schedule(self):
        swept = sparsity.sparsity_sweep(**FAST)
        self.assertEqual(2 ** 4, len(swept))

    def test_is_deterministic_for_a_seed(self):
        first = sparsity.schedule_stats((2, 3), seed=11, **FAST)
        second = sparsity.schedule_stats((2, 3), seed=11, **FAST)
        self.assertEqual(first, second)


class TestMain(unittest.TestCase):

    def test_main_runs_and_reports_success(self):
        self.assertEqual(0, sparsity.main())


if __name__ == '__main__':
    unittest.main()
