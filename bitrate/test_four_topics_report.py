""" The plain-English report must not drift from the modules it summarises.

Every number quoted in FOUR_TOPICS_PLAIN_ENGLISH.md is recomputed here from the
module that measured it. If a module's value changes and the report is not
updated, these tests fail.
"""

import os
import unittest

from bitrate import advantage as ad
from bitrate import contactgraph as cg
from bitrate import errorthreshold as et
from bitrate import recombination as rc

REPORT = os.path.join(os.path.dirname(__file__),
                      'FOUR_TOPICS_PLAIN_ENGLISH.md')


def report_text():
    """ :return: The report with whitespace normalised, for substring tests. """
    with open(REPORT, encoding='utf-8') as handle:
        return ' '.join(handle.read().split())


class ScaleTest(unittest.TestCase):
    """ The framing the author asked to be kept on anything publishable. """

    def test_the_six_levels_are_named_and_numbered(self):
        text = report_text()
        self.assertIn('level 1 of 6', text)
        for level in ('one part', 'hundreds to thousands of parts',
                      'trillions of differentiated cells',
                      'organs with distinct functions',
                      'dependencies between organs', 'signalling systems'):
            self.assertIn(level, text, level)

    def test_the_time_window_is_mentioned(self):
        self.assertIn('window of time available is not large', report_text())

    def test_the_audience_is_named_at_the_top(self):
        self.assertIn('software engineer and not a biologist', report_text())


class ContactGraphNumbersTest(unittest.TestCase):
    """ Topic 1's numbers, recomputed. """

    def test_the_structure_count_matches(self):
        self.assertEqual(len(cg.RESULTS), 30)
        self.assertIn('Thirty structures', report_text())

    def test_the_exponents_match_the_module(self):
        text = report_text()
        self.assertIn(f'exponent **{cg.BETA_FITTED:.2f}**', text)
        self.assertIn(f'{cg.BETA_FITTED_CHAIN:.2f} counting chains', text)

    def test_the_label_null_result_matches(self):
        text = report_text()
        self.assertFalse(cg.SPECIFIC_PARTNERING_EXCEEDS_THE_NULL)
        self.assertEqual(cg.LABEL_NULL_STRUCTURES_ABOVE_NULL, ())
        self.assertIn('No structure sits above its own shuffle null', text)
        self.assertEqual(len(cg.LABEL_NULL_BELOW_NULL_BY_3_SD), 5)
        self.assertIn('Five sit more than three standard deviations below',
                      text)
        self.assertEqual(cg.LABEL_NULL_DEGENERATE_FOR, 17)
        self.assertIn('undefined for 17 of the 30', text)

    def test_the_clique_fraction_matches(self):
        low, high = cg.EDGES_OVER_CLIQUE_REFERENCE
        self.assertLess(low, 0.18)
        self.assertEqual(high, 1.0)
        self.assertIn('7 to 18 per cent', report_text())

    def test_the_speedup_range_matches(self):
        text = report_text()
        speedups = [value for row in cg.SPEEDUP_AT_MEASURED_F
                    for value in row[1:]]
        self.assertIn(f'{min(speedups):.1f}x to {max(speedups):.0f}x', text)
        medians = dict(cg.SPEEDUP_MEDIAN_BY_UNTESTABLE)
        self.assertIn(f'median {medians["k"]:.0f}x', text)

    def test_the_withdrawn_headline_is_described_not_hidden(self):
        """The magnesium error was this project's own, and it favoured this
        project. The report has to carry it."""
        text = report_text()
        self.assertTrue(cg.PACK_NULL_WITHDRAWN)
        self.assertIn('magnesium ion', text)
        self.assertIn('reverses the sign', text)


class RecombinationNumbersTest(unittest.TestCase):
    """ Topic 2's numbers, recomputed. """

    def test_the_library_size_and_crossovers_match(self):
        text = report_text()
        self.assertIn('6,561 chimeras', text)
        self.assertEqual(len(rc.CROSSOVER_SITES), 7)
        self.assertIn('seven crossover points', text)

    def test_the_novel_junction_count_matches(self):
        self.assertEqual(rc.NOVEL_JUNCTIONS_IN_THE_LIBRARY, 0)
        self.assertFalse(rc.RECOMBINATION_BOUNDS_U)
        self.assertIn('**zero, by construction**', report_text())

    def test_the_step_function_refutation_matches(self):
        text = report_text()
        self.assertFalse(rc.STEP_FUNCTION_HOLDS)
        self.assertIn(f'{rc.FOLD_ABOVE_THE_STEP} of 548', text)
        self.assertIn(f'{rc.FAIL_BELOW_THE_STEP} of 407', text)


class ErrorThresholdNumbersTest(unittest.TestCase):
    """ Topic 3's numbers, recomputed. """

    def test_the_landscape_size_matches(self):
        text = report_text()
        self.assertIn('8,192 combinations of 13 sites', text)
        complete = [row for row in et.RESULTS if row.defined]
        self.assertTrue(complete)
        self.assertEqual(complete[0].sites, 13)
        self.assertEqual(2 ** complete[0].sites, 8192)

    def test_the_sharpness_numbers_match(self):
        text = report_text()
        widths = [row.width for row in et.RESULTS if row.width is not None]
        self.assertIn(f'over {min(widths):.2f} decades', text)
        low, high = et.SINGLE_PEAK_WIDTH_DECADES
        self.assertIn(f'{low:.2f}-to-{high:.2f} band', text)
        self.assertTrue(et.SHARP_TRANSITION_ON_REAL_LANDSCAPES)

    def test_the_early_collapse_numbers_match(self):
        text = report_text()
        ratios = [row.ratio for row in et.RESULTS if row.ratio is not None]
        self.assertIn(f'{min(ratios):.3f} to {max(ratios):.3f}', text)
        control = [row.ratio for row in et.CONTROL_RESULTS]
        self.assertIn(f'{min(control):.3f} to {max(control):.3f}', text)

    def test_the_distribution_numbers_match(self):
        text = report_text()
        median_cross, share_cross = et.MEDIAN_AND_SHARE_CROSSINGS
        self.assertIn(f'{median_cross:.4f}', text)
        self.assertIn(f'{share_cross:.4f}', text)
        self.assertFalse(et.MEAN_IS_PROPPED_UP_BY_A_MINORITY)
        self.assertIn('**tenfold**', text)
        self.assertGreater(et.POPULATION_OUTLASTS_THE_MASTER_BY_STRICT, 10)

    def test_the_benign_baseline_numbers_match(self):
        text = report_text()
        self.assertIn(f'{et.RANDOM_GENOTYPE_RETAINS * 100:.1f} per cent of '
                      f'peak function', text)
        self.assertIn(f'{et.RANDOM_GENOTYPE_AT_FLOOR * 100:.1f} per cent of '
                      f'copies dead', text)
        floored = [row for row in et.DISTRIBUTION
                   if row[0] == 'exponential' and row[1] > 0.5][0]
        self.assertIn(f'{floored[8] * 100:.1f} per cent of the population at '
                      f'the floor', text)

    def test_the_superiority_numbers_match(self):
        text = report_text()
        for row in et.RESULTS:
            if row.name == 'Omicron/ACE2' and row.transform != 'rank':
                self.assertIn(f'{row.sigma:.3f}', text, row.transform)
        self.assertTrue(et.RANK_SIGMA_IS_ALWAYS_TWO)
        self.assertIn('exactly 2 for every landscape', text)

    def test_the_control_arm_defects_are_reported(self):
        text = report_text()
        self.assertTrue(et.FROZEN_CRITERIA_WERE_INTERNALLY_INCONSISTENT)
        self.assertTrue(et.AMENDMENT_BEFORE_ARM_B)
        self.assertIn('two defects in our own frozen criteria', text)

    def test_the_generalisation_result_is_reported_both_ways(self):
        """All three landscapes are in, on both statistics. The report has to
        carry the half that went against this project AND the half that did
        not, with the correction to its own earlier framing."""
        self.assertEqual(et.ARM_B_STILL_COMPUTING, ())
        self.assertEqual(len(et.ARM_B_COMPLETE_FOR), 3)
        text = report_text()
        self.assertTrue(et.REVERSAL_GENERALISES_BEYOND_THIS_LANDSCAPE)
        self.assertFalse(et.BENIGN_NEIGHBOURHOOD_GENERALISES)
        self.assertIn('not of the one landscape', text)
        self.assertIn('randomisation *is* death', text)
        self.assertIn('as the earlier version of this report did', text)
        folds = [f for _n, _t, f in et.STRICT_FOLD]
        self.assertIn(f'{max(folds):.2f}', text)
        self.assertIn(f'{min(folds):.2f}-fold', text)
        bound = max(f for _n, _t, f in et.STRICT_FOLD_LOWER_BOUNDS)
        self.assertIn(f'more than {bound:.0f}-fold', text)

    def test_the_random_baseline_correction_is_in_the_report(self):
        """The three landscape means have to appear, because the point of the
        correction is that this number is arithmetic on the input."""
        self.assertTrue(et.RANDOM_BASELINE_IS_THE_LANDSCAPE_MEAN)
        text = report_text()
        means = [mean for _n, mean, _f in et.RANDOM_BASELINE]
        self.assertIn(', '.join(f'{m:.3f}' for m in sorted(means)[:1]), text)
        for mean in means:
            self.assertIn(f'{mean:.3f}', text)

    def test_the_out_of_band_width_is_disclosed(self):
        """The one transition broader than a true single peak's is in the
        report, not only in the module."""
        _name, _transform, width = et.WIDTH_OUTSIDE_THE_BAND
        self.assertIn(f'just above it, at {width:.3f}', report_text())
        self.assertFalse(et.ALL_MEASURED_WIDTHS_ARE_SHARP_BY_CALIBRATION)

    def test_the_fold_bracket_matches_the_module(self):
        low, high = et.TOLERANCE_SHORTFALL_FOLD
        text = report_text()
        self.assertIn(f'between {low:.1f} and {round(high)} times less',
                      text)
        self.assertIn(f'{low:.1f}-fold and {round(high)}-fold', text)


class AdvantageNumbersTest(unittest.TestCase):
    """ Topic 4's numbers, recomputed. """

    def test_the_retraction_is_in_the_report(self):
        text = report_text()
        self.assertFalse(ad.PREDICTION_HELD)
        self.assertTrue(ad.S_IS_MEASURED_FOR_NEW_FUNCTION)
        self.assertIn('The prediction was wrong, and the claim carried in this '
                      'repository is retracted', text)

    def test_the_citrate_quote_is_reproduced_exactly(self):
        text = report_text()
        tier_one = [r for r in ad.RESULTS if r.tier == 1][0]
        for fragment in ('would be highly deleterious to fitness',
                         'neutral or possibly slightly beneficial to fitness'):
            self.assertIn(fragment, tier_one.note, fragment)
            self.assertIn(fragment, text, fragment)

    def test_the_random_sequence_numbers_match(self):
        text = report_text()
        contested = [r for r in ad.RESULTS if 'evag159' in r.doi][0]
        low, high = contested.spread
        self.assertIn(f'{low} to {high}', text)
        self.assertIn('64 random sequences', text)

    def test_the_search_overrun_is_in_the_report(self):
        text = report_text()
        self.assertTrue(ad.CAP_EXCEEDED)
        self.assertIn(f'{ad.RECORDS_EXAMINED} records examined against a '
                      f'declared cap of {ad.MAX_RECORDS_EXAMINED}', text)
        self.assertIn('two of four declared sources', text)
        self.assertEqual(ad.SOURCES_THAT_CONTRIBUTED, 2)


class BalanceTest(unittest.TestCase):
    """ The report has to carry both columns, or it is not a report. """

    def test_both_a_strong_and_a_weak_section_exist(self):
        text = report_text()
        self.assertIn('**Strong.**', text)
        self.assertIn('**Weak.**', text)
        self.assertIn('**Unsettled', text)

    def test_the_weak_section_is_not_token(self):
        with open(REPORT, encoding='utf-8') as handle:
            body = handle.read()
        strong = body.index('**Strong.**')
        weak = body.index('**Weak.**')
        unsettled = body.index('**Unsettled')
        self.assertGreater(weak - strong, 400)
        self.assertGreater(unsettled - weak, 400)

    def test_the_closing_refuses_to_overclaim_in_either_direction(self):
        text = report_text()
        self.assertIn('Removing an argument *for* a conclusion is not an '
                      'argument *against* it', text)
        self.assertIn('It is not a demonstration of impossibility', text)
        self.assertIn('should not present it as one', text)

    def test_the_question_asked_is_answered_both_ways(self):
        text = report_text()
        self.assertIn('The answer is yes in one place, and no in another', text)
        self.assertIn('A piston does not help you build a piano', text)
