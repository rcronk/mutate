""" Tests for errorthreshold.py, the frozen design. """

import contextlib
import io
import math
import unittest

from bitrate import errorthreshold as et


class FreezeTest(unittest.TestCase):
    """ The design precedes the simulations. """

    def test_the_measured_arm_has_not_been_run_yet(self):
        """Arm A is in; arm B is not. The amendment below was therefore made
        before any measured landscape was touched, which the commit history is
        what actually shows."""
        self.assertEqual(et.RESULTS, ())
        self.assertEqual(et.FINITE_RESULTS, ())
        self.assertIsNone(et.SHARP_TRANSITION_ON_REAL_LANDSCAPES)
        self.assertIsNone(et.ERROR_THRESHOLD_IS_A_SINGLE_PEAK_ARTIFACT)
        self.assertTrue(et.AMENDMENT_BEFORE_ARM_B)

    def test_the_freeze_is_dated_and_declared(self):
        self.assertEqual(et.RULES_FROZEN_ON, '2026-12-29')
        self.assertFalse(et.SIMULATIONS_RUN_BEFORE_RULES)

    def test_the_circularity_is_named_before_the_design(self):
        normalised = ' '.join(et.__doc__.split())
        self.assertIn('THE CIRCULARITY IS THE WHOLE PROBLEM', normalised)
        self.assertIn('confirmed its own premise', normalised)

    def test_the_condition_for_building_it_at_all_is_recorded(self):
        normalised = ' '.join(et.__doc__.split())
        self.assertIn('ONLY IF A TEST THAT CAN FAIL CAN BE DESIGNED',
                      normalised)
        self.assertTrue(et.A_TEST_THAT_CAN_FAIL_WAS_POSSIBLE)


class DesignTest(unittest.TestCase):
    """ Section 1: what makes the test capable of failing. """

    def test_both_halves_of_the_design_are_declared(self):
        normalised = ' '.join(et.__doc__.split())
        self.assertIn('THE LANDSCAPE IS NOT MODELLED', normalised)
        self.assertIn('THE CONTROL ARM MUST SUCCEED', normalised)

    def test_no_landscape_is_modelled(self):
        self.assertTrue(et.REQUIRE_COMBINATORIALLY_COMPLETE)
        for data in et.LANDSCAPES:
            self.assertEqual(data.genotypes, 2 ** data.sites, data.name)

    def test_every_landscape_is_redistributable(self):
        self.assertTrue(et.REQUIRE_REDISTRIBUTABLE)
        self.assertEqual(et.RESTRICTED_TABLES_USED, ())
        for data in et.LANDSCAPES:
            self.assertTrue(data.licence, data.name)
            self.assertNotIn('restricted', data.licence.lower(), data.name)

    def test_the_landscapes_are_not_all_the_same_kind_of_assay(self):
        """Two binding landscapes and one brightness, so a result is not a fact
        about one assay type."""
        notes = ' '.join(data.note for data in et.LANDSCAPES)
        self.assertIn('not binding', notes)

    def test_three_landscapes_at_three_sizes(self):
        sizes = sorted(data.sites for data in et.LANDSCAPES)
        self.assertEqual(sizes, [13, 15, 16])

    def test_the_censored_landscape_is_flagged_in_its_own_note(self):
        flagged = [d for d in et.LANDSCAPES if 'FLOORED' in d.note]
        self.assertEqual(len(flagged), 1)
        self.assertIn('F5', flagged[0].note)


class ClosedFormTest(unittest.TestCase):
    """ Section 2, arm A: the control the solver must pass. """

    def test_the_closed_form_matches_hand_computation(self):
        self.assertAlmostEqual(et.analytic_threshold(2.0, 1), 0.5)
        self.assertAlmostEqual(et.analytic_threshold(4.0, 2), 0.5)
        self.assertAlmostEqual(et.analytic_threshold(2.0, 10),
                               1.0 - 2.0 ** -0.1)

    def test_a_longer_genome_lowers_the_threshold(self):
        values = [et.analytic_threshold(10.0, L) for L in (10, 20, 40, 80)]
        self.assertEqual(values, sorted(values, reverse=True))

    def test_a_fitter_master_raises_the_threshold(self):
        values = [et.analytic_threshold(s, 20) for s in (2.0, 5.0, 10.0)]
        self.assertEqual(values, sorted(values))

    def test_the_threshold_times_length_approaches_log_sigma(self):
        """Eigen's rule of thumb: L * mu* -> ln(sigma) as L grows.

        It is a limit, not an identity: at L = 1000 and sigma = 100 the
        second-order term still leaves 0.2 per cent, so the convergence is
        what gets tested, not equality at any one L.
        """
        for sigma in (2.0, 10.0, 100.0):
            errors = [abs(L * et.analytic_threshold(sigma, L)
                          / math.log(sigma) - 1.0)
                      for L in (100, 1000, 10000, 100000)]
            self.assertEqual(errors, sorted(errors, reverse=True), sigma)
            self.assertLess(errors[-1], 1e-4, sigma)

    def test_an_unfit_master_is_refused(self):
        with self.assertRaises(ValueError):
            et.analytic_threshold(1.0, 10)
        with self.assertRaises(ValueError):
            et.analytic_threshold(0.5, 10)

    def test_a_zero_length_genome_is_refused(self):
        with self.assertRaises(ValueError):
            et.analytic_threshold(2.0, 0)

    def test_the_control_tolerance_is_relative_and_tight(self):
        self.assertTrue(et.control_passed(0.100, 0.100))
        self.assertTrue(et.control_passed(0.104, 0.100))
        self.assertFalse(et.control_passed(0.120, 0.100))
        self.assertLessEqual(et.CONTROL_TOLERANCE, 0.05)

    def test_a_zero_closed_form_is_refused(self):
        with self.assertRaises(ValueError):
            et.control_passed(0.1, 0.0)


class PredictionTest(unittest.TestCase):
    """ The prediction comes from the data, not from the simulation. """

    def test_superiority_is_a_plain_ratio(self):
        self.assertAlmostEqual(et.superiority(10.0, 2.0), 5.0)

    def test_a_dead_background_is_refused(self):
        with self.assertRaises(ValueError):
            et.superiority(10.0, 0.0)

    def test_the_predicted_threshold_uses_the_same_closed_form(self):
        self.assertAlmostEqual(et.predicted_threshold(10.0, 2.0, 16),
                               et.analytic_threshold(5.0, 16))

    def test_a_landscape_with_no_peak_is_refused(self):
        """If the fittest genotype is not above the mean, there is no master
        sequence and the formula does not apply."""
        with self.assertRaises(ValueError):
            et.predicted_threshold(1.0, 1.0, 16)


class FalsifierTest(unittest.TestCase):
    """ Section 3, both directions. """

    def test_sharpness_uses_the_frozen_width(self):
        self.assertTrue(et.is_sharp(et.TRANSITION_WIDTH_DECADES / 2))
        self.assertFalse(et.is_sharp(et.TRANSITION_WIDTH_DECADES * 2))
        self.assertFalse(et.is_sharp(et.TRANSITION_WIDTH_DECADES))
        self.assertIsNone(et.is_sharp(None))

    def test_agreement_is_symmetric_in_the_ratio(self):
        self.assertTrue(et.agrees_with_prediction(0.1, 0.1))
        self.assertTrue(et.agrees_with_prediction(0.3, 0.1))
        self.assertTrue(et.agrees_with_prediction(0.1, 0.3))
        self.assertFalse(et.agrees_with_prediction(0.4, 0.1))
        self.assertFalse(et.agrees_with_prediction(0.1, 0.4))

    def test_agreement_is_undefined_without_both_numbers(self):
        self.assertIsNone(et.agrees_with_prediction(None, 0.1))
        self.assertIsNone(et.agrees_with_prediction(0.1, None))
        self.assertIsNone(et.agrees_with_prediction(0.1, 0.0))

    def test_a_sharp_threshold_where_predicted_counts_for_the_user(self):
        self.assertIn('COUNTS FOR THE USER', et.verdict(True, True))
        self.assertIn('F2', et.verdict(True, True))

    def test_no_sharp_transition_counts_against_the_user(self):
        self.assertIn('COUNTS AGAINST THE USER', et.verdict(False, True))
        self.assertIn('F3', et.verdict(False, True))

    def test_sharp_but_misplaced_also_counts_against_the_user(self):
        self.assertIn('COUNTS AGAINST THE USER', et.verdict(True, False))
        self.assertIn('the formula fails', et.verdict(True, False))

    def test_an_unmeasured_verdict_is_not_a_verdict(self):
        self.assertEqual(et.verdict(None, None), 'not measured')
        self.assertEqual(et.verdict(True, None), 'not measured')

    def test_the_transform_sweep_has_more_than_one_transform(self):
        self.assertGreaterEqual(len(et.FITNESS_TRANSFORMS), 4)
        self.assertIn('identity', et.FITNESS_TRANSFORMS)

    def test_the_mutation_grid_spans_the_interesting_range(self):
        low, high = et.MUTATION_RANGE
        self.assertLess(low, 1e-4)
        self.assertGreaterEqual(high, 0.5)
        self.assertGreaterEqual(et.MUTATION_GRID_PER_DECADE, 10)

    def test_the_grid_is_fine_enough_to_resolve_a_sharp_transition(self):
        """A transition the frozen rules would call sharp must span several
        grid points, or sharpness could not be measured."""
        points = et.TRANSITION_WIDTH_DECADES * et.MUTATION_GRID_PER_DECADE
        self.assertGreaterEqual(points, 5)

    def test_all_five_falsifiers_are_written_down(self):
        normalised = ' '.join(et.__doc__.split())
        for tag in ('F1.', 'F2.', 'F3.', 'F4.', 'F5.'):
            self.assertIn(tag, normalised)

    def test_the_control_failing_is_declared_a_live_possibility(self):
        normalised = ' '.join(et.__doc__.split())
        self.assertIn('live possibility and not a formality', normalised)


class LimitsTest(unittest.TestCase):
    """ Section 4, fixed before the answer. """

    def test_six_limits_are_recorded(self):
        self.assertEqual(len(et.what_this_cannot_do()), 6)

    def test_the_limits_concede_the_experiment_is_still_undone(self):
        joined = ' '.join(et.what_this_cannot_do())
        self.assertIn('experimentally undemonstrated', joined)
        self.assertIn('PHENOTYPE IS NOT FITNESS', joined)
        self.assertIn('NOT REPLICATORS', joined)

    def test_the_limits_refuse_to_overclaim_in_either_direction(self):
        joined = ' '.join(et.what_this_cannot_do())
        self.assertIn('Removing an argument for a conclusion is not an '
                      'argument against it', joined)

    def test_the_genome_length_gap_is_admitted(self):
        joined = ' '.join(et.what_this_cannot_do())
        self.assertIn('FIFTEEN SITES IS NOT A GENOME', joined)

    def test_the_scale_context_is_stated(self):
        self.assertIn('Level 1 of 6', ' '.join(et.what_this_cannot_do()))
        self.assertIn('Level 1 of 6', ' '.join(et.__doc__.split()))


class MainTest(unittest.TestCase):
    """ The module runs and says what state it is in. """

    def test_main_returns_zero_and_reports_the_empty_state(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(et.main(), 0)
        out = buf.getvalue()
        self.assertIn('RESULTS is empty', out)
        self.assertIn('the circularity', out)
        self.assertIn('before any simulation was run', out)
        self.assertIn('WHAT THIS CANNOT DO', out)


class ControlArmTest(unittest.TestCase):
    """ Arm A ran, and it found the frozen criteria wanting. """

    def test_every_cell_of_the_frozen_grid_was_run(self):
        self.assertEqual(len(et.CONTROL_RESULTS),
                         len(et.CONTROL_SITES) * len(et.CONTROL_SIGMAS))
        got = {(c.sites, c.sigma) for c in et.CONTROL_RESULTS}
        want = {(L, s) for L in et.CONTROL_SITES for s in et.CONTROL_SIGMAS}
        self.assertEqual(got, want)

    def test_the_closed_form_in_each_cell_recomputes(self):
        for c in et.CONTROL_RESULTS:
            self.assertAlmostEqual(
                c.mu_star, et.analytic_threshold(c.sigma, c.sites), places=6,
                msg=f'L={c.sites} sigma={c.sigma}')

    def test_the_recorded_ratios_recompute(self):
        for c in et.CONTROL_RESULTS:
            self.assertAlmostEqual(c.ratio, c.mu_half / c.mu_star, places=3,
                                   msg=f'L={c.sites} sigma={c.sigma}')

    def test_the_control_failed_as_literally_frozen(self):
        self.assertFalse(et.CONTROL_PASSED)
        for c in et.CONTROL_RESULTS:
            self.assertFalse(et.control_passed(c.mu_half, c.mu_star),
                             f'L={c.sites} sigma={c.sigma}')

    def test_defect_one_the_half_crossing_does_not_locate_mu_star(self):
        """At mu* the master frequency is tiny, so a 0.5 crossing cannot sit
        there. This is the inconsistency in the frozen rules."""
        low, high = et.MASTER_FREQUENCY_AT_MU_STAR
        self.assertLess(high, 0.05)
        for c in et.CONTROL_RESULTS:
            self.assertTrue(low <= c.master_freq_at_mu_star <= high,
                            f'L={c.sites} sigma={c.sigma}')
            self.assertLess(c.master_freq_at_mu_star, et.COLLAPSE_FRACTION)
        self.assertTrue(et.FROZEN_CRITERIA_WERE_INTERNALLY_INCONSISTENT)

    def test_defect_two_a_true_single_peak_is_not_sharp(self):
        """The frozen sharpness rule cannot be met by the model the rule was
        written to detect, at any L in the frozen grid."""
        low, high = et.SINGLE_PEAK_WIDTH_DECADES
        self.assertGreater(low, et.TRANSITION_WIDTH_DECADES)
        for c in et.CONTROL_RESULTS:
            self.assertTrue(low <= c.width_decades <= high,
                            f'L={c.sites} sigma={c.sigma}')
            self.assertFalse(et.is_sharp(c.width_decades))
        self.assertFalse(et.SINGLE_PEAK_IS_SHARP_BY_THE_FROZEN_RULE)

    def test_defect_two_would_have_scored_against_us_unnoticed(self):
        """Recorded because the undetected version of this error favoured
        neither side by accident: it would have produced an F3."""
        with open(et.__file__, encoding='utf-8') as fh:
            normalised = ' '.join(fh.read().split())
        self.assertIn('scored as F3 AGAINST this project', normalised)

    def test_the_failure_is_attributed_to_the_criteria_not_the_solver(self):
        self.assertIn('not the solver', et.CONTROL_FAILURE_CAUSE)
        self.assertTrue(et.CONTROL_VALIDATED_AGAINST_SECOND_CLOSED_FORM)
        self.assertTrue(et.CONTROL_PASSED_AS_CALIBRATION)

    def test_the_class_reduction_was_verified_before_being_relied_on(self):
        self.assertLessEqual(et.CLASS_REDUCTION_VERIFIED_TO, 1e-12)
        self.assertIn(20, et.CONTROL_SITES)
        self.assertIn(13, et.CONTROL_SITES)

    def test_the_ratio_tracks_sigma_and_barely_moves_with_length(self):
        """The signature that says criterion, not bug."""
        by_sigma = {}
        for c in et.CONTROL_RESULTS:
            by_sigma.setdefault(c.sigma, []).append(c.ratio)
        for sigma, ratios in by_sigma.items():
            self.assertLess(max(ratios) - min(ratios), 0.02, sigma)
        means = [sum(v)/len(v) for _k, v in sorted(by_sigma.items())]
        self.assertEqual(means, sorted(means, reverse=True))

    def test_the_amendment_is_declared_not_applied_silently(self):
        self.assertTrue(et.CONTROL_AMENDED)
        with open(et.__file__, encoding='utf-8') as fh:
            normalised = ' '.join(fh.read().split())
        self.assertIn('AMENDMENT, made 2026-12-29 after arm A and BEFORE',
                      normalised)
        self.assertIn('The original F1/F2/F3 wording is left above',
                      normalised)

    def test_the_original_falsifier_wording_is_still_present(self):
        """The amendment must not have rewritten what was frozen."""
        normalised = ' '.join(et.__doc__.split())
        self.assertIn('F1. CONTROL FAILS', normalised)
        self.assertIn('F2. SHARP TRANSITION AT THE PREDICTED RATE',
                      normalised)
        self.assertIn('F3. NO SHARP TRANSITION', normalised)


if __name__ == '__main__':
    unittest.main()
