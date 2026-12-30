""" Tests for errorthreshold.py, the frozen design. """

import contextlib
import io
import math
import unittest

from bitrate import errorthreshold as et


class FreezeTest(unittest.TestCase):
    """ The design precedes the simulations. """

    def test_the_rules_were_committed_before_the_values(self):
        """Arm A, the amendment and arm B went in as three separate commits,
        in that order, with RESULTS empty until the last of them. The commit
        history is what actually shows it; this guards the declarations."""
        self.assertTrue(et.AMENDMENT_BEFORE_ARM_B)
        self.assertTrue(et.CONTROL_AMENDED)
        self.assertTrue(et.FROZEN_CRITERIA_WERE_INTERNALLY_INCONSISTENT)
        self.assertFalse(et.SIMULATIONS_RUN_BEFORE_RULES)
        self.assertEqual(et.FINITE_RESULTS, ())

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

    def test_main_returns_zero_and_reports_which_state_it_is_in(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(et.main(), 0)
        out = buf.getvalue()
        self.assertIn('before any simulation was run', out)
        self.assertIn('WHAT THIS CANNOT DO', out)
        self.assertIn('still computing', out)
        self.assertNotIn('RESULTS is empty', out)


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


class ArmBTest(unittest.TestCase):
    """ Section 4: the measured arm, partial, and its drift guards. """

    def test_the_arm_is_complete_and_nothing_is_left_out(self):
        """All three landscapes finished, and nothing is dropped from the
        table."""
        self.assertEqual(len(et.ARM_B_COMPLETE_FOR), 3)
        self.assertEqual(et.ARM_B_STILL_COMPUTING, ())
        covered = set(et.ARM_B_COMPLETE_FOR) | set(et.ARM_B_STILL_COMPUTING)
        self.assertEqual(len(covered), len(et.LANDSCAPES))
        frozen = {data.name for data in et.LANDSCAPES}
        # One frozen landscape is NOT covered, and that is the point: h1
        # failed the completeness rule, so h3 stands in its place as a
        # declared post-freeze substitution rather than silently in its slot.
        self.assertEqual(frozen - covered, {'CR9114 antibody, influenza H1'})
        self.assertEqual(covered - frozen, {'CR9114 antibody, influenza H3'})

    def test_incomplete_rows_have_no_collapse_numbers(self):
        """A row that has not converged carries None in every column that
        needs dynamics, instead of a guess."""
        for row in et.RESULTS:
            if row.defined:
                continue
            for column in (row.mu_half, row.ratio, row.width):
                self.assertIsNone(column, row)

    def test_every_landscape_located_at_least_one_half_point(self):
        defined = {r.name for r in et.RESULTS if r.defined}
        self.assertEqual(defined,
                         {'BFP->Kate red', 'Omicron/ACE2', 'CR9114/H3'})
        # Eight of twelve cells crossed; the four that did not are recorded
        # as measured-and-never-crossed, not as unrun.
        self.assertEqual(sum(1 for r in et.RESULTS if r.defined), 8)
        self.assertEqual(sum(1 for r in et.RESULTS if r.defined is False), 4)
        self.assertEqual(sum(1 for r in et.RESULTS if r.defined is None), 0)

    def test_the_highest_master_frequency_is_recorded_for_every_cell(self):
        """"Never reached a majority" has to be a number in the table, for
        all twelve cells and not only the convenient ones."""
        cells = {(r.name, r.transform) for r in et.RESULTS}
        self.assertEqual({(n, t) for n, t, _f in et.MAX_MASTER_FREQUENCY},
                         cells)
        reached = dict(((n, t), f) for n, t, f in et.MAX_MASTER_FREQUENCY)
        for row in et.RESULTS:
            peak = reached[(row.name, row.transform)]
            # A cell that located a half-point must have got past a half; one
            # that did not must not have.
            self.assertEqual(bool(row.defined), peak > 0.5, row)

    def test_all_four_frozen_transforms_appear_for_every_landscape(self):
        for name in ('BFP->Kate red', 'Omicron/ACE2', 'CR9114/H3'):
            ran = tuple(r.transform for r in et.RESULTS if r.name == name)
            self.assertEqual(ran, et.FITNESS_TRANSFORMS, name)

    def test_the_predicted_threshold_recomputes_from_sigma(self):
        """mu_pred is not a hand-entered number: it is the frozen closed form
        applied to the recorded sigma."""
        for row in et.RESULTS:
            expected = et.analytic_threshold(row.sigma, row.sites)
            self.assertAlmostEqual(row.mu_pred, expected, places=5, msg=row)

    def test_the_ratios_recompute(self):
        for row in et.RESULTS:
            if row.mu_half is None:
                continue
            self.assertAlmostEqual(row.ratio, row.mu_half / row.mu_pred,
                                   places=3, msg=row)

    def test_the_sigma_and_mu_pred_ranges_recompute(self):
        sigmas = [r.sigma for r in et.RESULTS]
        preds = [r.mu_pred for r in et.RESULTS]
        self.assertEqual(et.SIGMA_RANGE_ACROSS_TRANSFORMS,
                         (min(sigmas), max(sigmas)))
        self.assertAlmostEqual(et.MU_PRED_RANGE_ACROSS_TRANSFORMS[0],
                               min(preds), places=4)
        self.assertAlmostEqual(et.MU_PRED_RANGE_ACROSS_TRANSFORMS[1],
                               max(preds), places=6)

    def test_f4_fired_because_sigma_moves_with_the_units(self):
        """The same landscape under two transforms must give two different
        sigmas, or the claim that sigma is a units artifact is unsupported."""
        self.assertTrue(et.F4_FIRED)
        by_landscape = {}
        for row in et.RESULTS:
            by_landscape.setdefault(row.name, []).append(row.sigma)
        self.assertEqual(len(by_landscape), 3)
        for name, sigmas in by_landscape.items():
            self.assertEqual(len(sigmas), len(et.FITNESS_TRANSFORMS), name)
            self.assertGreater(max(sigmas) / min(sigmas), 3.8, name)

    def test_rank_sigma_is_exactly_two(self):
        """Evenly spread ranks have mean 0.5 and maximum 1, so sigma is 2.000
        on every landscape - it measures the mapping, not the biology."""
        self.assertTrue(et.RANK_SIGMA_IS_ALWAYS_TWO)
        ranked = [r for r in et.RESULTS if r.transform == 'rank']
        self.assertTrue(ranked)
        self.assertEqual(len(ranked), 3)
        self.assertEqual(tuple(sorted(r.sigma for r in ranked)),
                         et.RANK_SIGMA_MEASURED)
        for row in ranked:
            self.assertAlmostEqual(row.sigma, 2.0, places=3, msg=row)
        self.assertEqual(et.superiority(1.0, 0.5), 2.0)
        # The excess over 2 is a finite-size effect and nothing else: evenly
        # spread ranks reproduce each recorded sigma from the genotype count
        # alone, with no reference to the biology.
        for sigma, count in zip(et.RANK_SIGMA_MEASURED,
                                et.RANK_SIGMA_GENOTYPES):
            ranks = [1e-6 + k / (count - 1) for k in range(count)]
            rest = (sum(ranks) - max(ranks)) / (count - 1)
            self.assertAlmostEqual(et.superiority(max(ranks), rest), sigma,
                                   places=6)

    def test_sigma_does_not_predict_dominance(self):
        """The partial write-up's evidence for this was wrong and the
        correction is kept: the claim now rests on two landscapes read on the
        SAME scale, where the higher sigma is the one that fails."""
        self.assertFalse(et.SIGMA_PREDICTS_DOMINANCE)
        self.assertTrue(et.SIGMA_DOMINANCE_CLAIM_WAS_CORRECTED)
        reached = dict(((n, t), f) for n, t, f in et.MAX_MASTER_FREQUENCY)
        rows = {r.name: r for r in et.RESULTS if r.transform == 'identity'}
        weaker, stronger = rows['Omicron/ACE2'], rows['CR9114/H3']
        self.assertLess(weaker.sigma, stronger.sigma)
        self.assertGreater(reached[('Omicron/ACE2', 'identity')],
                           reached[('CR9114/H3', 'identity')])
        self.assertTrue(weaker.defined)
        self.assertFalse(stronger.defined)
        # And the claim that was retracted is retracted in fact: the cell the
        # partial write-up said never approached a majority did reach one.
        self.assertGreater(reached[('CR9114/H3', 'linear-rescaled')], 0.5)

    def test_the_master_collapse_is_sharp_by_the_calibration(self):
        """Sharp means as sharp as a true single peak at matched L, which is
        the amended criterion; by the frozen 0.5-decade rule neither the
        single peak nor the real landscape qualifies."""
        self.assertTrue(et.SHARP_TRANSITION_ON_REAL_LANDSCAPES)
        self.assertFalse(et.SINGLE_PEAK_IS_SHARP_BY_THE_FROZEN_RULE)
        outlier = et.WIDTH_OUTSIDE_THE_BAND[:2]
        for row in et.RESULTS:
            if row.width is None:
                continue
            self.assertFalse(et.is_sharp(row.width), row)
            self.assertEqual(et.is_sharp_by_calibration(row.width),
                             (row.name, row.transform) != outlier, row)

    def test_the_one_width_outside_the_band_is_declared_not_absorbed(self):
        """Five of six widths sit inside the control band and one does not.
        The exception has to be named, and it has to be ABOVE the band -
        broader, less sharp - or the reading of it would be wrong."""
        self.assertFalse(et.ALL_MEASURED_WIDTHS_ARE_SHARP_BY_CALIBRATION)
        widths = sorted(r.width for r in et.RESULTS if r.width is not None)
        self.assertEqual(tuple(widths), et.WIDTHS_MEASURED)
        low, high = et.SINGLE_PEAK_WIDTH_DECADES
        name, transform, width = et.WIDTH_OUTSIDE_THE_BAND
        self.assertGreater(width, high)
        self.assertEqual(sum(1 for w in widths if low <= w <= high), 5)
        self.assertEqual(sum(1 for w in widths if w > high), 1)
        row, = [r for r in et.RESULTS
                if r.name == name and r.transform == transform]
        self.assertEqual(row.width, width)
        # The one that misses is the censored landscape, which was flagged as
        # compromised before any of its dynamics were known.
        self.assertEqual(name, 'CR9114/H3')
        self.assertTrue(et.CR9114_IS_COMPROMISED)

    def test_the_collapse_comes_earlier_than_the_formula_allows(self):
        """Measured ratios must sit below the control arm's, or the claim that
        a real landscape is harsher than the textbook is unsupported."""
        control = [c.ratio for c in et.CONTROL_RESULTS]
        measured = [r.ratio for r in et.RESULTS if r.ratio is not None]
        self.assertEqual(len(measured), 8)
        self.assertLess(max(measured), min(control))
        self.assertEqual((min(measured), max(measured)),
                         et.MEASURED_RATIO_RANGE)

    def test_the_fold_shortfall_is_bracketed_not_cherry_picked(self):
        """Both ends of the comparison are recorded, so no single flattering
        fold figure can be quoted as the result."""
        control = [c.ratio for c in et.CONTROL_RESULTS]
        low, high = et.MEASURED_RATIO_RANGE
        self.assertAlmostEqual(et.TOLERANCE_SHORTFALL_FOLD[0],
                               min(control) / high, places=2)
        self.assertAlmostEqual(et.TOLERANCE_SHORTFALL_FOLD[1],
                               max(control) / low, places=2)
        self.assertLess(et.TOLERANCE_SHORTFALL_FOLD[0],
                        et.TOLERANCE_SHORTFALL_FOLD[1])


class PopulationFitnessTest(unittest.TestCase):
    """ The post-freeze secondary statistic, and what it costs us. """

    def test_the_mean_fitness_ratios_recompute(self):
        for name, master, fitness, ratio, _, _ in et.MEAN_FITNESS_RESULTS:
            self.assertAlmostEqual(ratio, fitness / master, places=2, msg=name)

    def test_the_mean_fitness_rows_match_the_frozen_table(self):
        """The post-freeze statistic is measured on the same runs, so its
        master column must equal the frozen table's - on THE SAME LANDSCAPE.
        Keying this by transform alone silently matched the wrong landscape
        once the other two finished, so the landscape is named here."""
        rows = {r.transform: r for r in et.RESULTS
                if r.name == 'BFP->Kate red' and r.defined}
        self.assertEqual(len(rows), 3)
        for name, master, _, _, width, _ in et.MEAN_FITNESS_RESULTS:
            self.assertIn(name, rows)
            self.assertEqual(master, rows[name].mu_half)
            self.assertEqual(width, rows[name].width)

    def test_the_population_outlasts_the_master(self):
        ratios = [row[3] for row in et.MEAN_FITNESS_RESULTS
                  if row[0] != 'exponential']
        self.assertEqual(et.POPULATION_OUTLASTS_THE_MASTER_BY,
                         (min(ratios), max(ratios)))
        for row in et.MEAN_FITNESS_RESULTS:
            self.assertGreater(row[2], row[1], row[0])

    def test_the_population_decline_is_not_sharp(self):
        """The crux: the master's collapse is as sharp as a single peak's and
        the population's is not, on the same runs."""
        self.assertFalse(et.SHARP_TRANSITION_OF_POPULATION_FITNESS)
        for name, _, _, _, master_width, fitness_width in \
                et.MEAN_FITNESS_RESULTS:
            if name == 'exponential':
                continue
            self.assertGreater(fitness_width, max(
                et.SINGLE_PEAK_WIDTH_DECADES), name)
            self.assertGreater(fitness_width, master_width, name)
            self.assertIsNone(et.is_sharp_by_calibration(None))

    def test_the_exponential_transform_closes_the_gap(self):
        """The internal check: making a real landscape more single-peak must
        recover the textbook picture, or the explanation is wrong."""
        self.assertTrue(et.EXPONENTIAL_NARROWS_THE_GAP)
        gaps = {row[0]: row[3] for row in et.MEAN_FITNESS_RESULTS}
        self.assertLess(gaps['exponential'], 2.0)
        self.assertGreater(min(gaps['identity'], gaps['linear-rescaled']),
                           4 * gaps['exponential'])

    def test_the_two_verdict_flags_say_opposite_things_deliberately(self):
        self.assertFalse(et.ERROR_THRESHOLD_IS_A_SINGLE_PEAK_ARTIFACT)
        self.assertFalse(et.ERROR_THRESHOLD_MEANS_LOSS_OF_FUNCTION)
        self.assertTrue(et.MEAN_FITNESS_IS_A_POST_FREEZE_ADDITION)

    def test_the_excluded_landscape_is_named_with_its_reason(self):
        """h1 was frozen in LANDSCAPES and is 442 genotypes short, so it is
        excluded by the completeness rule and h3 is labelled a substitution."""
        self.assertIn('442', et.CR9114_H1_EXCLUDED)
        self.assertIn('POST-FREEZE', et.CR9114_H1_EXCLUDED)
        self.assertTrue(et.REQUIRE_COMBINATORIALLY_COMPLETE)

    def test_the_compromised_landscape_is_flagged_before_its_result(self):
        """Pre-committing to how a censored landscape will be read is the
        point; it is flagged whichever way its dynamics come out."""
        self.assertTrue(et.CR9114_IS_COMPROMISED)
        self.assertGreater(et.CR9114_FLOORED_FRACTION, 0.8)
        self.assertIn('CR9114 antibody, influenza H3', et.ARM_B_COMPLETE_FOR)

    def test_the_findings_claim_exactly_what_was_finished(self):
        findings = et.what_the_landscapes_show()
        joined = ' '.join(' '.join(f.split()) for f in findings)
        self.assertIn('COMPLETE FOR ALL THREE', joined)
        # Both of the questions the partial write-up left open are answered,
        # and both corrections it forced are named rather than absorbed.
        self.assertIn('ANSWERED, and it answers against this project', joined)
        self.assertIn('does NOT generalise', joined)
        self.assertIn('CORRECTED', joined)
        self.assertIn('THAT COUNTS AGAINST THIS PROJECT', joined)
        self.assertIn('THAT COUNTS FOR THIS PROJECT', joined)

    def test_the_cost_to_our_own_position_is_stated(self):
        against = et.this_cuts_against_us()
        self.assertGreaterEqual(len(against), 3)
        joined = ' '.join(' '.join(a.split()) for a in against)
        self.assertIn('WRONG', joined)

    def test_the_open_questions_include_the_unrun_arm(self):
        joined = ' '.join(' '.join(o.split())
                          for o in et.what_this_does_not_settle())
        self.assertIn('Arm C', joined)
        self.assertIn('replicase', joined)
        self.assertIn('level 1 of 6', joined)
        self.assertEqual(et.FINITE_RESULTS, ())

    def test_main_prints_the_measured_table(self):
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            self.assertEqual(et.main(), 0)
        printed = buffer.getvalue()
        self.assertIn('WHAT THE LANDSCAPES SHOW', printed)
        self.assertIn('THIS CUTS AGAINST US', printed)
        self.assertIn('62.551', printed)
        self.assertIn('157.746', printed)
        self.assertIn('7.93', printed)


class ThreeLandscapeTest(unittest.TestCase):
    """ The generalisation question, answered on all three landscapes. """

    def test_every_cell_that_crossed_is_in_the_table(self):
        """The crossings table must cover exactly the nine measured cells -
        three landscapes by the three transforms the sweep was run under -
        with no cell quietly dropped."""
        cells = {(row[0], row[1]) for row in et.CROSSINGS}
        self.assertEqual(len(et.CROSSINGS), 9)
        self.assertEqual(len(cells), 9)
        for name, transform, *rest in et.CROSSINGS:
            self.assertIn(name, {'BFP->Kate red', 'Omicron/ACE2', 'CR9114/H3'})
            self.assertIn(transform,
                          ('identity', 'linear-rescaled', 'exponential'))
            self.assertEqual(len(rest), 4)

    def test_the_master_column_matches_the_frozen_table(self):
        """The master half-point here is the same number as in RESULTS, by
        landscape AND transform rather than by transform alone."""
        frozen = {(r.name, r.transform): r.mu_half for r in et.RESULTS}
        for name, transform, master, *_ in et.CROSSINGS:
            self.assertEqual(master, frozen[(name, transform)],
                             (name, transform))

    def test_the_population_series_are_ordered_as_they_must_be(self):
        """The median copy and the share above half function are two readings
        of the same thing and must cross within a grid step of each other; a
        table where they parted company would mean the run was wrong, not the
        finding. Two per cent is one step of the frozen 20-points-a-decade
        grid."""
        for name, transform, _m, mean, median, share in et.CROSSINGS:
            if median is None or share is None:
                self.assertIsNone(median, (name, transform))
                self.assertIsNone(share, (name, transform))
                continue
            self.assertAlmostEqual(median, share, delta=0.02 * share,
                                   msg=(name, transform))
            self.assertIsNotNone(mean, (name, transform))

    def test_the_strict_folds_recompute_from_the_crossings(self):
        folds = {(n, t): f for n, t, f in et.STRICT_FOLD}
        found = {}
        for name, transform, master, _mean, _median, share in et.CROSSINGS:
            if master is None or share is None:
                continue
            found[(name, transform)] = round(share / master, 2)
        self.assertEqual(found, folds)

    def test_the_reversal_generalises_and_says_so(self):
        """Every fold is above one: in no cell does the master outlast the
        population. That is the claim, and it is checked rather than asserted.
        """
        self.assertTrue(et.REVERSAL_GENERALISES_BEYOND_THIS_LANDSCAPE)
        self.assertTrue(all(f > 1.0 for _n, _t, f in et.STRICT_FOLD))
        landscapes = {n for n, _t, _f in et.STRICT_FOLD}
        self.assertEqual(len(landscapes), 3)

    def test_the_lower_bounds_are_bounds_not_values(self):
        """Where the population never crossed, the fold is reported as a
        bound set by the top of the grid, not as a measurement."""
        bounded = {(n, t) for n, t, _f in et.STRICT_FOLD_LOWER_BOUNDS}
        self.assertEqual(bounded, {('Omicron/ACE2', 'identity'),
                                   ('Omicron/ACE2', 'linear-rescaled')})
        crossings = {(n, t): (mean, median, share)
                     for n, t, _m, mean, median, share in et.CROSSINGS}
        measured = {(n, t) for n, t, _f in et.STRICT_FOLD}
        for name, transform in bounded:
            self.assertEqual(crossings[(name, transform)],
                             (None, None, None), (name, transform))
            self.assertNotIn((name, transform), measured)
        # A bound and a value are never reported for the same cell.
        self.assertEqual(bounded & measured, set())

    def test_the_smallest_gap_is_the_single_peak_distortion(self):
        """If the gap were an artifact, distorting a landscape towards a
        single peak would not be the thing that closes it."""
        self.assertTrue(et.SMALLEST_FOLD_IS_THE_SINGLE_PEAK_DISTORTION)
        smallest = min(et.STRICT_FOLD, key=lambda row: row[2])
        self.assertEqual(smallest[1], 'exponential')
        self.assertTrue(et.EXPONENTIAL_NARROWS_THE_GAP)

    def test_the_benign_baseline_does_not_generalise(self):
        """One of the three landscapes is lethal at full randomisation, and
        saying so is the point of running the other two."""
        self.assertFalse(et.BENIGN_NEIGHBOURHOOD_GENERALISES)
        self.assertEqual(et.RANDOMISATION_IS_DEATH_ON, ('CR9114/H3',))
        baseline = {n: (mean, floor) for n, mean, floor in et.RANDOM_BASELINE}
        self.assertEqual(len(baseline), 3)
        for name, (mean, floor) in baseline.items():
            dead = name in et.RANDOMISATION_IS_DEATH_ON
            self.assertEqual(dead, floor > 0.5, name)
            self.assertEqual(dead, mean < 0.1, name)

    def test_the_random_baseline_is_just_the_landscape_mean(self):
        """The correction to our own framing: at mu = 0.5 the population is
        uniform, so this number is arithmetic on the input. It must match the
        sweep's own top row on the landscape where both were recorded."""
        self.assertTrue(et.RANDOM_BASELINE_IS_THE_LANDSCAPE_MEAN)
        baseline = {n: mean for n, mean, _f in et.RANDOM_BASELINE}
        self.assertAlmostEqual(baseline['BFP->Kate red'],
                               et.RANDOM_GENOTYPE_RETAINS, places=3)
        floors = {n: floor for n, _m, floor in et.RANDOM_BASELINE}
        self.assertAlmostEqual(floors['BFP->Kate red'],
                               et.RANDOM_GENOTYPE_AT_FLOOR, places=4)
        # A factor of nearly twenty across three published datasets is the
        # reason the figure cannot be quoted as a result.
        self.assertGreater(max(baseline.values()) / min(baseline.values()), 19)

    def test_the_magnitude_is_not_offered_as_a_result(self):
        self.assertTrue(et.REVERSAL_SIZE_IS_SET_BY_THE_DATASET)
        folds = [f for _n, _t, f in et.STRICT_FOLD]
        bounds = [f for _n, _t, f in et.STRICT_FOLD_LOWER_BOUNDS]
        self.assertGreater(max(bounds) / min(folds), 500)

class DistributionTest(unittest.TestCase):
    """ The objection that a mean can be propped up by a minority, checked
    rather than waved through. """

    def test_the_cutoffs_were_declared_before_the_run(self):
        self.assertEqual(et.DISTRIBUTION_CUTS, (0.5, 0.25, 0.1))
        self.assertTrue(et.DISTRIBUTION_CUTS_DECLARED_BEFORE_THE_RUN)
        self.assertEqual(len(et.DISTRIBUTION[0]) - 5,
                         len(et.DISTRIBUTION_CUTS) + 1)

    def test_the_shares_are_nested_as_cutoffs_require(self):
        """A share above 0.5 of function cannot exceed the share above 0.25,
        and nothing can exceed one. A table that broke this would mean the
        run, not the finding, was wrong."""
        for row in et.DISTRIBUTION:
            high, mid, low, floor = row[5], row[6], row[7], row[8]
            self.assertLessEqual(high, mid, row)
            self.assertLessEqual(mid, low, row)
            self.assertLessEqual(low, 1.0, row)
            self.assertLessEqual(low + floor, 1.0001, row)

    def test_the_master_frequencies_match_the_frozen_sweep(self):
        """The distribution run is the same solver on the same landscape, so
        where the grids meet the master frequency must agree."""
        at_half = [r for r in et.DISTRIBUTION
                   if r[0] == 'identity' and 0.08 < r[1] < 0.1]
        self.assertEqual(len(at_half), 1)
        master = {name: mm for name, mm, _, _, _, _ in et.MEAN_FITNESS_RESULTS}
        self.assertLess(at_half[0][2], master['identity'])

    def test_the_mean_is_not_propped_up_by_a_minority(self):
        """The crux of the objection: if the median copy tracks the mean, the
        mean is describing the population and not a lucky tail."""
        self.assertFalse(et.MEAN_IS_PROPPED_UP_BY_A_MINORITY)
        median_cross, share_cross = et.MEDIAN_AND_SHARE_CROSSINGS
        self.assertLess(abs(median_cross - share_cross) / share_cross, 0.01)

    def test_most_copies_still_work_where_the_mean_halves(self):
        at_half = [r for r in et.DISTRIBUTION
                   if r[0] == 'identity' and 0.08 < r[1] < 0.1][0]
        self.assertGreater(at_half[5], 0.5)       # above half function
        self.assertGreater(at_half[4], 0.5)       # the median copy itself
        self.assertLess(at_half[8], 0.01)         # at the floor

    def test_the_strict_reading_still_favours_the_population(self):
        """Even demanding that MOST copies work, not that the average holds,
        the population outlasts the master by an order of magnitude."""
        master = dict((name, mm) for name, mm, _, _, _, _
                      in et.MEAN_FITNESS_RESULTS)['identity']
        self.assertAlmostEqual(et.POPULATION_OUTLASTS_THE_MASTER_BY_STRICT,
                               et.MOST_COPIES_FAIL_AT / master, places=1)
        self.assertGreater(et.POPULATION_OUTLASTS_THE_MASTER_BY_STRICT,
                           max(et.POPULATION_OUTLASTS_THE_MASTER_BY))
        self.assertEqual(et.MOST_COPIES_FAIL_AT,
                         et.MEDIAN_AND_SHARE_CROSSINGS[1])

    def test_the_benign_neighbourhood_is_recorded_against_the_finding(self):
        """The same run limits how far the result generalises, and that has to
        be in the module rather than only in the reply that reported it."""
        self.assertTrue(et.LANDSCAPE_IS_A_BENIGN_NEIGHBOURHOOD)
        self.assertGreater(et.RANDOM_GENOTYPE_RETAINS, 0.1)
        self.assertLess(et.RANDOM_GENOTYPE_AT_FLOOR, 0.01)
        # The limit was recorded before the other two landscapes were run and
        # it survived them: the reversal generalises, the benign baseline does
        # not. Both halves of that are asserted so neither can drift alone.
        self.assertTrue(et.REVERSAL_GENERALISES_BEYOND_THIS_LANDSCAPE)
        self.assertFalse(et.BENIGN_NEIGHBOURHOOD_GENERALISES)

    def test_the_random_baseline_matches_the_top_of_the_grid(self):
        top = [r for r in et.DISTRIBUTION
               if r[0] == 'identity' and r[1] > 0.5][0]
        self.assertEqual(top[3], et.RANDOM_GENOTYPE_RETAINS)
        self.assertEqual(top[8], et.RANDOM_GENOTYPE_AT_FLOOR)

    def test_the_single_peak_case_shows_the_other_outcome(self):
        """Under the transform that makes the landscape single-peak-like,
        randomisation does kill the population - which is the check that the
        benign baseline is a property of the landscape, not of the method."""
        top = [r for r in et.DISTRIBUTION
               if r[0] == 'exponential' and r[1] > 0.5][0]
        self.assertGreater(top[8], 0.8)
        self.assertLess(top[3], 0.05)

    def test_both_sides_of_the_distribution_result_are_in_the_findings(self):
        joined = ' '.join(' '.join(f.split())
                          for f in et.what_the_landscapes_show())
        self.assertIn('MEDIAN COPY', joined)
        self.assertIn('ORDER OF MAGNITUDE', joined)
        self.assertIn('RANDOMISATION IS NOT DEATH HERE', joined)
        against = ' '.join(' '.join(a.split())
                           for a in et.this_cuts_against_us())
        self.assertIn('checked rather than waved through', against)
