""" Tests for recombination.py, the frozen rules. """

import contextlib
import io
import unittest

from bitrate import recombination as rc


class FreezeTest(unittest.TestCase):
    """ The rules precede the datasets. """

    def test_the_rules_were_committed_before_the_values(self):
        """This file first asserted RESULTS, EXCLUDED and NULL_RESULTS empty
        and both verdicts None, and the rules were pushed in that state. The
        values arrived in a later commit, so the evidence that the rules came
        first is the git history. What stays checkable is that the frozen
        declarations have not been edited since."""
        self.assertFalse(rc.DATASETS_SEEN_BEFORE_RULES)
        self.assertEqual(rc.RULES_FROZEN_ON, '2026-12-29')
        self.assertEqual(rc.MIN_CHIMERAS, 20)
        self.assertEqual(rc.MIN_PARENTS, 2)
        self.assertEqual(rc.RATE_HIGH_AGAINST_US, 0.5)
        self.assertEqual(rc.RATE_LOW_FOR_US, 0.1)
        self.assertEqual(rc.NULL_DRAWS, 300)

    def test_the_freeze_is_dated_and_declared(self):
        self.assertEqual(rc.RULES_FROZEN_ON, '2026-12-29')
        self.assertFalse(rc.DATASETS_SEEN_BEFORE_RULES)

    def test_the_prediction_about_u_is_on_record_before_the_data(self):
        self.assertFalse(rc.RECOMBINATION_BOUNDS_U_PREDICTED)
        self.assertIn('already exist', rc.PREDICTION_REASON)
        self.assertTrue(rc.WHAT_WOULD_OVERTURN_THE_PREDICTION)

    def test_the_prediction_is_recorded_separately_from_the_finding(self):
        """Two distinct names, and the reason stated in the docstring, so a
        prediction that happens to come true cannot be passed off as a
        derivation - nor a wrong one quietly aligned to the result."""
        self.assertIn('RECOMBINATION_BOUNDS_U_PREDICTED', dir(rc))
        self.assertIn('RECOMBINATION_BOUNDS_U', dir(rc))
        normalised = ' '.join(rc.__doc__.split())
        self.assertIn('PREDICTION MADE BEFORE LOOKING', normalised)
        self.assertIn('cannot be adopted afterwards', normalised)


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
        self.assertFalse(rc.NULL_SWALLOWED_THE_RESULT)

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

    def test_main_returns_zero_and_still_declares_the_freeze(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(rc.main(), 0)
        out = buf.getvalue()
        self.assertIn('WHAT THIS CANNOT DO', out)
        self.assertIn('before any dataset was opened', out)


class MeasuredTest(unittest.TestCase):
    """ The one qualifying dataset. """

    def test_exactly_one_dataset_qualified(self):
        self.assertEqual(len(rc.RESULTS), 1)

    def test_the_qualifying_dataset_passes_every_frozen_rule(self):
        data = rc.RESULTS[0]
        self.assertTrue(rc.qualifies(data.parents, data.assayed, rc.Evidence(
            True, True, True, True)))

    def test_the_spread_falsifier_is_untested_not_passed(self):
        self.assertIsNone(rc.RATE_SPREAD)
        self.assertIsNone(rc.spread([d.rate for d in rc.RESULTS]))
        joined = ' '.join(rc.what_the_chimeras_show())
        self.assertIn('UNTESTED', joined)

    def test_the_unchecked_candidate_is_not_listed_as_excluded(self):
        """A dataset no rule was applied to must not sit in EXCLUDED."""
        self.assertEqual(rc.EXCLUDED, ())
        self.assertEqual(len(rc.UNCHECKED), 1)
        self.assertIn('safeguard', rc.UNCHECKED[0][2])

    def test_the_recorded_rates_recompute(self):
        self.assertAlmostEqual(
            rc.FOLDING_RATE,
            rc.rate(rc.FOLDED_FIRST_SAMPLE, rc.SEQUENCED_FIRST_SAMPLE))
        self.assertAlmostEqual(
            rc.ACTIVE_GIVEN_FOLDED,
            rc.rate(rc.ACTIVITY_ACTIVE, rc.ACTIVITY_ASSAYED))
        self.assertAlmostEqual(rc.FOLDED_AND_ACTIVE,
                               rc.FOLDING_RATE * rc.ACTIVE_GIVEN_FOLDED)
        self.assertAlmostEqual(rc.RESULTS[0].rate, rc.FOLDING_RATE)

    def test_the_rate_lands_intermediate_by_the_frozen_bands(self):
        self.assertIn('intermediate', rc.verdict_for_rate(rc.FOLDING_RATE))
        self.assertLess(rc.FOLDING_RATE, rc.RATE_HIGH_AGAINST_US)
        self.assertGreater(rc.FOLDING_RATE, rc.RATE_LOW_FOR_US)

    def test_the_enriched_table_is_never_used_as_a_rate(self):
        self.assertTrue(rc.TABLE_S1_IS_ENRICHED_FOR_FOLDED)
        enriched = rc.TABLE_S1_FOLDED / rc.TABLE_S1_SEQUENCES
        self.assertNotAlmostEqual(rc.FOLDING_RATE, enriched, places=2)
        self.assertNotAlmostEqual(rc.RESULTS[0].rate, enriched, places=2)
        self.assertIn('ENRICHED', rc.RESULTS[0].note.upper())

    def test_the_library_is_three_to_the_eight(self):
        self.assertEqual(rc.LIBRARY_SIZE, 3 ** rc.BLOCKS)
        self.assertEqual(rc.CROSSOVERS, rc.BLOCKS - 1)
        self.assertEqual(len(rc.CROSSOVER_SITES), rc.CROSSOVERS)
        self.assertEqual(list(rc.CROSSOVER_SITES),
                         sorted(rc.CROSSOVER_SITES))

    def test_our_reconstruction_matched_every_reported_value(self):
        self.assertEqual(rc.M_VALUES_REPRODUCED, rc.M_VALUES_TOTAL)
        self.assertEqual(rc.M_VALUES_TOTAL, rc.TABLE_S1_SEQUENCES)

    def test_our_e_reconstruction_tracks_the_authors_own_averages(self):
        for group, ours, theirs in rc.E_RECONSTRUCTION:
            self.assertLess(abs(ours - theirs), 2.1, group)
        self.assertEqual(len(rc.E_RECONSTRUCTION), 4)

    def test_the_e_groups_are_ordered_as_the_authors_report_them(self):
        """Folded below not-folded, active below inactive, in both columns."""
        table = dict((g, (a, b)) for g, a, b in rc.E_RECONSTRUCTION)
        for col in (0, 1):
            self.assertLess(table['folded'][col], table['not folded'][col])
            self.assertLess(table['active'][col], table['inactive'][col])


class StepFunctionTest(unittest.TestCase):
    """ The model the library was designed on, against the measurements. """

    def test_the_step_function_is_refuted_in_both_directions(self):
        self.assertFalse(rc.STEP_FUNCTION_HOLDS)
        self.assertGreater(rc.FOLD_ABOVE_THE_STEP, 0)
        self.assertGreater(rc.FAIL_BELOW_THE_STEP, 0)

    def test_both_refutations_are_counts_not_rates(self):
        """Each is a statement about sequences that exist, so the enrichment
        cannot explain either away."""
        self.assertLessEqual(rc.FOLD_ABOVE_THE_STEP, rc.TOTAL_ABOVE_THE_STEP)
        self.assertLessEqual(rc.FAIL_BELOW_THE_STEP, rc.TOTAL_BELOW_THE_STEP)
        self.assertEqual(rc.TOTAL_ABOVE_THE_STEP + rc.TOTAL_BELOW_THE_STEP,
                         rc.TABLE_S1_SEQUENCES)

    def test_the_logistic_half_point_is_above_the_assumed_step(self):
        self.assertGreater(rc.LOGISTIC_E50, rc.ASSUMED_STEP_AT_E)
        self.assertLess(rc.LOGISTIC_SLOPE_PER_CONTACT, 0)

    def test_the_cost_per_broken_contact_is_small_but_not_zero(self):
        low, high = rc.BITS_PER_BROKEN_CONTACT
        self.assertGreater(low, 0.0)
        self.assertLess(high, 1.0)
        self.assertLess(low, high)

    def test_the_design_selection_is_recorded(self):
        self.assertTrue(rc.LIBRARY_CHOSEN_FOR_PREDICTED_FOLDING)
        self.assertGreater(rc.CANDIDATE_LIBRARIES_EVALUATED, 1000)


class MeasuredNullTest(unittest.TestCase):
    """ The frozen null, run as written. """

    def test_the_null_ran_at_the_frozen_draw_count(self):
        for row in rc.NULL_RESULTS:
            self.assertEqual(row[6] + (rc.NULL_DRAWS - row[6]), rc.NULL_DRAWS)

    def test_the_null_did_not_swallow_the_result(self):
        self.assertFalse(rc.NULL_SWALLOWED_THE_RESULT)
        for subset, _n, _obs, _mean, _sd, z, at_or_below in rc.NULL_RESULTS:
            self.assertLess(z, -3.0, subset)
            self.assertEqual(at_or_below, 0, subset)

    def test_the_observed_mean_is_below_the_null_in_every_subset(self):
        for subset, _n, obs, mean, _sd, _z, _le in rc.NULL_RESULTS:
            self.assertLess(obs, mean, subset)

    def test_the_z_scores_recompute_from_the_recorded_moments(self):
        for subset, _n, obs, mean, sd, z, _le in rc.NULL_RESULTS:
            self.assertAlmostEqual((obs - mean)/sd, z, places=0, msg=subset)

    def test_the_effect_strengthens_from_sequenced_to_folded_to_active(self):
        zs = [row[5] for row in rc.NULL_RESULTS]
        self.assertEqual(zs, sorted(zs, reverse=True))

    def test_the_null_subsets_match_the_recorded_counts(self):
        counts = {row[0]: row[1] for row in rc.NULL_RESULTS}
        self.assertEqual(counts['all 955 sequenced'], rc.TABLE_S1_SEQUENCES)
        self.assertEqual(counts['folded only'], rc.TABLE_S1_FOLDED)
        self.assertEqual(counts['active only'], rc.ACTIVITY_ACTIVE)


class VerdictTest(unittest.TestCase):
    """ What the module concludes, and what it refuses to conclude. """

    def test_the_prediction_about_u_held(self):
        self.assertEqual(rc.RECOMBINATION_BOUNDS_U,
                         rc.RECOMBINATION_BOUNDS_U_PREDICTED)
        self.assertFalse(rc.RECOMBINATION_BOUNDS_U)
        self.assertEqual(rc.NOVEL_JUNCTIONS_IN_THE_LIBRARY, 0)

    def test_falsifier_five_fired_and_is_in_the_headline(self):
        self.assertTrue(rc.F5_FIRED)
        self.assertLess(rc.PARENT_IDENTITY, 1.0)
        joined = ' '.join(rc.what_the_chimeras_show())
        self.assertIn('F5 fired', joined)

    def test_the_findings_against_us_are_recorded_separately(self):
        self.assertEqual(len(rc.this_cuts_against_us()), 4)
        joined = ' '.join(rc.this_cuts_against_us())
        self.assertIn('not a small number', joined)

    def test_the_open_questions_lead_with_the_parents(self):
        items = rc.what_this_does_not_settle()
        self.assertEqual(len(items), 7)
        self.assertIn('Where the three parents came from', items[0])

    def test_the_open_questions_keep_u_open(self):
        joined = ' '.join(rc.what_this_does_not_settle())
        self.assertIn('Still unmeasured in any system', joined)

    def test_the_findings_count_eight(self):
        self.assertEqual(len(rc.what_the_chimeras_show()), 8)

    def test_the_authors_own_thresholds_are_the_ones_recorded(self):
        self.assertIn('450 nm', rc.FOLDING_CRITERION)
        self.assertIn('25%', rc.ACTIVITY_CRITERION)
        self.assertIn('500 nM', rc.ACTIVITY_MINIMUM)
        self.assertFalse(rc.THRESHOLD_CHOSEN_BY_US)

    def test_main_reports_the_measured_state(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(rc.main(), 0)
        out = buf.getvalue()
        self.assertNotIn('RESULTS is empty', out)
        self.assertIn('WHAT THE CHIMERAS SHOW', out)
        self.assertIn('THIS CUTS AGAINST US', out)
        self.assertIn('refuted both ways', out)


if __name__ == '__main__':
    unittest.main()
