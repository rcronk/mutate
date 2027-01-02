""" Guards for nocopy.py. The feasibility arithmetic and the control latency are
recomputed or checked for internal consistency, so prose cannot drift from them.
"""

import unittest

from kaxis import nocopy


class FreezeTest(unittest.TestCase):
    """ The rules were frozen before any arm ran. """

    def test_rules_frozen_with_results_empty(self):
        self.assertTrue(nocopy.RESULTS_WERE_EMPTY_WHEN_RULES_WERE_FROZEN)
        self.assertEqual(nocopy.RULES_FROZEN_ON, '2027-01-01')

    def test_control_arm_is_not_re_run(self):
        self.assertTrue(nocopy.CONTROL_ARM_IS_NOT_RE_RUN)
        self.assertTrue(nocopy.BUILD_REPRODUCES_ARCHIVED_CONTROL_LOG)

    def test_every_rule_and_falsifier_is_tagged(self):
        for tag, text in nocopy.RULES + nocopy.FALSIFIERS:
            self.assertRegex(tag, r'^[RF]\d$')
            self.assertGreater(len(text), 40)


class FeasibilityTest(unittest.TestCase):
    """ The calculation that fired before any arm ran. """

    def test_transfer_cost_matches_the_loop_it_describes(self):
        """ [ - >^k + <^k ] is 2k + 4 instructions a pass, once per unit of value. """
        self.assertEqual(nocopy.transfer_cost(1, 64), 132)
        self.assertEqual(nocopy.transfer_cost(3, 1), 18)

    def test_mean_operative_byte_is_the_mean_of_the_characters(self):
        expected = sum(nocopy.OPERATIVE_BYTES) / 8
        self.assertAlmostEqual(nocopy.mean_operative_byte(), expected)
        self.assertEqual(len(nocopy.OPERATIVE_BYTES), 8)

    def test_operative_bytes_are_the_bff_characters(self):
        self.assertEqual(sorted(nocopy.OPERATIVE_BYTES),
                         sorted(ord(c) for c in '[]+-<>{}'))

    def test_cheapest_assembled_copy_recomputes(self):
        expected = nocopy.REPLICATOR_BODY_BYTES * nocopy.transfer_cost(
            nocopy.mean_operative_byte(), nocopy.TAPE_BYTES)
        self.assertAlmostEqual(nocopy.assembled_self_copy_cost(), expected)

    def test_the_step_budget_is_binding(self):
        """ The registered prediction: the budget, not search, is the constraint. """
        self.assertGreater(nocopy.budget_shortfall(nocopy.SOUP_STEP_BUDGET), 1.0)
        self.assertAlmostEqual(nocopy.budget_shortfall(nocopy.SOUP_STEP_BUDGET), 59.5,
                               places=1)

    def test_both_budgets_are_the_same_and_the_old_value_is_kept(self):
        """ The correction: --run_steps never reaches the soup. """
        self.assertEqual(nocopy.SOUP_STEP_BUDGET, nocopy.DETECTOR_STEP_BUDGET)
        self.assertEqual(nocopy.REGISTERED_SOUP_BUDGET_WAS_WRONG, 32768)


class ThresholdTest(unittest.TestCase):
    """ The threshold was calibrated on the control, not chosen by taste. """

    def test_a_threshold_of_one_was_rejected(self):
        self.assertTrue(nocopy.THRESHOLD_ONE_FIRES_ON_NOISE)
        self.assertGreater(nocopy.ANY_DETECTION_COUNT, 1)

    def test_the_sensitive_threshold_is_below_the_takeoff_one(self):
        self.assertLess(nocopy.ANY_DETECTION_COUNT, nocopy.TAKEOFF_COUNT)
        self.assertEqual(len(nocopy.THRESHOLDS), 2)

    def test_declared_before_the_logs_were_read(self):
        self.assertTrue(nocopy.SECOND_THRESHOLD_DECLARED_BEFORE_READING_LOGS)


class LatencyTest(unittest.TestCase):
    """ The control's latency is what sizes every arm. """

    def test_slowest_start_is_the_slowest_recorded_start(self):
        starts = [row[1] for row in nocopy.CONTROL_LATENCY if row[1] is not None]
        self.assertEqual(nocopy.CONTROL_SLOWEST_START, max(starts))

    def test_detection_never_follows_takeover(self):
        for seed, started, took in nocopy.CONTROL_LATENCY:
            if started is None:
                self.assertIsNone(took, seed)
            else:
                self.assertLessEqual(started, took, seed)

    def test_one_control_seed_never_replicated(self):
        """ Seed 5 is why a threshold of one fires on noise. """
        never = [row for row in nocopy.CONTROL_LATENCY if row[1] is None]
        self.assertEqual(len(never), 1)

    def test_the_registered_budget_clears_the_control_latency(self):
        self.assertGreater(nocopy.EPOCH_BUDGET, nocopy.CONTROL_SLOWEST_START)
        self.assertTrue(nocopy.EPOCH_BUDGET_IS_SIZED_BY_THE_CONTROL)


class DroppedArmTest(unittest.TestCase):
    """ Arm NB was designed, costed and dropped, and must stay on the record. """

    def test_arm_nb_is_recorded_as_dropped_and_never_run(self):
        self.assertTrue(nocopy.ARM_NB_DROPPED)
        self.assertFalse(nocopy.ARM_NB_EVER_RAN)
        self.assertEqual(nocopy.ARM_NB_DROPPED_ON, '2027-01-02')

    def test_arm_nb_is_still_listed_so_it_was_not_quietly_removed(self):
        keys = [arm.key for arm in nocopy.ARMS]
        self.assertIn('NB', keys)
        nb = [arm for arm in nocopy.ARMS if arm.key == 'NB'][0]
        self.assertIn('DROPPED', nb.name)

    def test_the_deviation_record_names_the_drop_first(self):
        self.assertEqual(nocopy.DEVIATIONS[0][0], 'arm NB')
        self.assertIn('DROPPED', nocopy.DEVIATIONS[0][2])

    def test_the_arm_was_a_probe_not_a_search(self):
        self.assertTrue(nocopy.ARM_NB_IS_A_PROBE_NOT_A_SEARCH)

    def test_the_limitation_it_leaves_is_stated_first(self):
        """ The peer's ask: a reader should find it, not notice its absence. """
        limits = nocopy.what_this_cannot_do()
        self.assertIn('not binding', limits[0])
        self.assertIn('arithmetic', limits[0])
        self.assertTrue(nocopy.BUDGET_QUESTION_ANSWERED_BY_ARITHMETIC_NOT_BY_A_RUN)

    def test_the_level_limit_is_stated(self):
        self.assertIn('Level 1 of 6', ' '.join(nocopy.what_this_cannot_do()))

    def test_a_null_is_limited_to_a_bound(self):
        self.assertIn('never to a proof', ' '.join(nocopy.what_this_cannot_do()))


if __name__ == '__main__':
    unittest.main()
