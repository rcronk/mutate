""" Tests for recombination.py, the frozen rules. """

import contextlib
import io
import unittest

from bitrate import recombination as rc


class FreezeTest(unittest.TestCase):
    """ The rules precede the datasets. """

    def test_results_are_empty_in_the_committing_state(self):
        self.assertEqual(rc.RESULTS, ())
        self.assertEqual(rc.EXCLUDED, ())
        self.assertEqual(rc.NULL_RESULTS, ())
        self.assertIsNone(rc.RATE_SPREAD)
        self.assertIsNone(rc.RECOMBINATION_BOUNDS_U)

    def test_the_freeze_is_dated_and_declared(self):
        self.assertEqual(rc.RULES_FROZEN_ON, '2026-12-29')
        self.assertFalse(rc.DATASETS_SEEN_BEFORE_RULES)

    def test_the_prediction_about_u_is_on_record_before_the_data(self):
        self.assertFalse(rc.RECOMBINATION_BOUNDS_U_PREDICTED)
        self.assertIn('already exist', rc.PREDICTION_REASON)
        self.assertTrue(rc.WHAT_WOULD_OVERTURN_THE_PREDICTION)

    def test_the_prediction_is_separate_from_the_finding(self):
        """Predicted and measured are different names, so one cannot stand in
        for the other once values arrive."""
        self.assertIsNot(rc.RECOMBINATION_BOUNDS_U_PREDICTED,
                         rc.RECOMBINATION_BOUNDS_U)


class QualificationTest(unittest.TestCase):
    """ Section 1, mechanical admission. """

    def test_a_full_dataset_qualifies(self):
        self.assertTrue(rc.qualifies(3, 100, rc.Evidence(
            True, True, True, True)))

    def test_each_rule_can_reject_on_its_own(self):
        self.assertFalse(rc.qualifies(1, 100, rc.Evidence(
            True, True, True, True)))
        self.assertFalse(rc.qualifies(3, 19, rc.Evidence(
            True, True, True, True)))
        self.assertFalse(rc.qualifies(3, 100, rc.Evidence(
            False, True, True, True)))
        self.assertFalse(rc.qualifies(3, 100, rc.Evidence(
            True, False, True, True)))
        self.assertFalse(rc.qualifies(3, 100, rc.Evidence(
            True, True, False, True)))
        self.assertFalse(rc.qualifies(3, 100, rc.Evidence(
            True, True, True, False)))

    def test_the_chimera_floor_is_exactly_twenty(self):
        self.assertTrue(rc.qualifies(2, 20, rc.Evidence(
            True, True, True, True)))
        self.assertFalse(rc.qualifies(2, 19, rc.Evidence(
            True, True, True, True)))

    def test_loose_flags_are_refused(self):
        with self.assertRaises(TypeError):
            rc.qualifies(3, 100, (True, True, True, True))

    def test_point_mutant_libraries_are_not_this_question(self):
        self.assertTrue(rc.REQUIRE_NATURAL_PARENTS)
        self.assertGreaterEqual(rc.MIN_PARENTS, 2)


class StatisticTest(unittest.TestCase):
    """ Section 2. """

    def test_the_rate_is_a_plain_fraction(self):
        self.assertAlmostEqual(rc.rate(25, 100), 0.25)
        self.assertAlmostEqual(rc.rate(0, 50), 0.0)
        self.assertAlmostEqual(rc.rate(50, 50), 1.0)

    def test_an_impossible_rate_raises(self):
        with self.assertRaises(ValueError):
            rc.rate(10, 0)
        with self.assertRaises(ValueError):
            rc.rate(51, 50)
        with self.assertRaises(ValueError):
            rc.rate(-1, 50)

    def test_the_threshold_is_not_ours_to_choose(self):
        self.assertFalse(rc.THRESHOLD_CHOSEN_BY_US)
        self.assertTrue(rc.NO_RATE_WITHOUT_AN_AUTHORS_THRESHOLD)
        self.assertIn("authors", rc.THRESHOLD_SOURCE)


class FalsifierTest(unittest.TestCase):
    """ Section 3, both directions. """

    def test_a_high_rate_counts_against_us(self):
        self.assertIn('AGAINST', rc.verdict_for_rate(0.9))

    def test_a_low_rate_counts_for_us(self):
        self.assertIn('FOR THE USER', rc.verdict_for_rate(0.02))

    def test_the_middle_helps_neither(self):
        self.assertIn('intermediate', rc.verdict_for_rate(0.3))

    def test_an_unmeasured_rate_is_not_a_verdict(self):
        self.assertEqual(rc.verdict_for_rate(None), 'not measured')

    def test_the_bands_do_not_overlap_or_leave_a_gap(self):
        self.assertLess(rc.RATE_LOW_FOR_US, rc.RATE_HIGH_AGAINST_US)
        self.assertIn('intermediate',
                      rc.verdict_for_rate(rc.RATE_LOW_FOR_US))
        self.assertIn('intermediate',
                      rc.verdict_for_rate(rc.RATE_HIGH_AGAINST_US))

    def test_the_spread_falsifier_matches_the_one_that_fired_on_f(self):
        self.assertEqual(rc.SPREAD_THAT_WOULD_FALSIFY_A_SINGLE_NUMBER, 3.0)

    def test_spread_and_its_verdict(self):
        self.assertAlmostEqual(rc.spread([0.1, 0.2, 0.4]), 4.0)
        self.assertFalse(rc.a_single_rate_is_defensible([0.1, 0.4]))
        self.assertTrue(rc.a_single_rate_is_defensible([0.2, 0.3]))

    def test_spread_is_undefined_below_two_datasets(self):
        self.assertIsNone(rc.spread([0.2]))
        self.assertIsNone(rc.spread([]))
        self.assertIsNone(rc.a_single_rate_is_defensible([0.2]))

    def test_zero_rates_do_not_make_the_spread_infinite(self):
        self.assertAlmostEqual(rc.spread([0.0, 0.1, 0.2]), 2.0)


class NullTest(unittest.TestCase):
    """ Section 5. """

    def test_the_null_is_described_before_any_value(self):
        self.assertIn('BLOCK-SHUFFLE NULL', rc.__doc__)
        self.assertEqual(rc.NULL_RESULTS, ())

    def test_the_null_swallowing_the_result_is_registered_in_advance(self):
        self.assertTrue(rc.NULL_MAY_SWALLOW_THE_RESULT)
        self.assertIn('REGISTERED IN ADVANCE AS A REAL POSSIBILITY',
                      rc.__doc__)
        self.assertIn('eats the result is', ' '.join(rc.__doc__.split()))

    def test_the_reason_for_registering_a_null_cites_the_last_two(self):
        self.assertIn('manufactured 72% of its own value', rc.__doc__)
        self.assertIn('withdrawn entirely', rc.__doc__)


class LimitsTest(unittest.TestCase):
    """ Section 6, fixed before the answer. """

    def test_six_limits_are_recorded(self):
        self.assertEqual(len(rc.what_this_cannot_do()), 6)

    def test_the_limits_name_the_arrival_question(self):
        joined = ' '.join(rc.what_this_cannot_do())
        self.assertIn('arrival-of-the-fittest', joined)
        self.assertIn('CANNOT BOUND u', joined)
        self.assertIn('SHUFFLING, NOT BUILDING', joined)

    def test_the_scale_context_is_stated_in_the_limits_and_the_docstring(self):
        joined = ' '.join(rc.what_this_cannot_do())
        self.assertIn('Level 1 of 6', joined)
        self.assertIn('level 1 of 6', rc.__doc__)
        self.assertIn('signalling', rc.__doc__)

    def test_the_survivorship_risk_in_library_design_is_declared(self):
        joined = ' '.join(rc.what_this_cannot_do())
        self.assertIn('SURVIVORSHIP', joined)

    def test_the_exclusion_discipline_cites_the_past_failures(self):
        self.assertIn('editorial clause', rc.__doc__)
        self.assertIn('cites a rule or it does not', rc.__doc__)


class MainTest(unittest.TestCase):
    """ The module runs and says what state it is in. """

    def test_main_returns_zero_and_reports_the_empty_state(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(rc.main(), 0)
        out = buf.getvalue()
        self.assertIn('RESULTS is empty', out)
        self.assertIn('WHAT THIS CANNOT DO', out)
        self.assertIn('before any dataset was opened', out)


if __name__ == '__main__':
    unittest.main()
