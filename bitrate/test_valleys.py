""" Tests for valleys.py - the floor route and the second empirical hole.

UnitTest is the one that matters most. An earlier draft of the module compared a
measured d against a breaking g directly and reported a band three integers wide.
That was a unit error - interfaces cost four to eight times what a substitution
costs - and these tests exist so the two axes cannot silently merge again.
"""

import math
import unittest

from bitrate import groupsize
from bitrate import scaling
from bitrate import valleys
from bitrate import weakest


class QuoteTest(unittest.TestCase):
    """ That nothing counts as verified without a re-checkable pointer. """

    def test_every_quote_carries_a_pointer(self):
        self.assertTrue(valleys.every_quote_carries_a_pointer())

    def test_every_url_is_a_url(self):
        for quote in valleys.verified_quotes():
            self.assertTrue(quote.url.startswith('https://'), quote.url)

    def test_quotes_come_from_both_sides(self):
        sources = {quote.source for quote in valleys.verified_quotes()}
        self.assertIn(valleys.BEHE_SNOKE, sources)
        self.assertIn(valleys.LYNCH, sources)
        self.assertIn(valleys.MEYER, sources)

    def test_the_rendering_artifact_is_documented(self):
        """ The one quote whose grep failed on PMC's hyphen rendering, not on its content. """
        self.assertIn('line-break hyphen', valleys.NON_DARWINIAN.locator)

    def test_unread_sources_are_recorded_not_summarised(self):
        self.assertTrue(valleys.UNREAD)
        for item in valleys.UNREAD:
            self.assertIsInstance(item, str)


class UnitTest(unittest.TestCase):
    """ That d and g stay on separate axes, with bits as the only bridge. """

    def test_the_two_axes_are_different_units(self):
        ok, note = valleys.the_two_axes_are_different_units()
        self.assertTrue(ok)
        self.assertIn('unit error', note)

    def test_an_interface_costs_more_than_a_substitution(self):
        self.assertGreater(valleys.PER_FIT_BITS[0], valleys.BITS_PER_SUBSTITUTION)

    def test_the_substitution_cost_is_log2_of_the_alternatives(self):
        self.assertAlmostEqual(valleys.BITS_PER_SUBSTITUTION,
                               math.log2(valleys.AMINO_ACID_ALTERNATIVES), places=9)

    def test_the_position_cost_is_declared_ignored(self):
        """ Ignoring it is generous to chance, which is the house assumption. """
        self.assertTrue(valleys.POSITION_COST_IGNORED)

    def test_the_breaking_depth_comes_from_the_budget(self):
        affords = valleys.substitutions_the_budget_affords()
        self.assertLessEqual(affords * valleys.BITS_PER_SUBSTITUTION, weakest.budget_bits())
        self.assertGreater((affords + 1) * valleys.BITS_PER_SUBSTITUTION, weakest.budget_bits())

    def test_the_breaking_depth_is_not_the_breaking_group(self):
        """ The specific confusion the correction exists to prevent. """
        breaking_d = valleys.substitutions_the_budget_affords() + 1
        breaking_g = min(group for _, group in groupsize.breaking_group())
        self.assertNotEqual(breaking_d, breaking_g)
        self.assertGreater(breaking_d, breaking_g)


class BandTest(unittest.TestCase):
    """ The hole, and which part of it an experiment can reach. """

    def test_the_deepest_measured_floor_is_two(self):
        _, floor = valleys.deepest_measured_floor()
        self.assertEqual(floor, 2)

    def test_the_floor_is_below_the_breaking_point(self):
        ok, floor, breaking = valleys.the_floor_is_below_the_breaking_point()
        self.assertTrue(ok)
        self.assertLess(floor, breaking)

    def test_the_band_starts_above_the_floor(self):
        _, floor = valleys.deepest_measured_floor()
        low, _ = valleys.the_unmeasured_band()
        self.assertEqual(low, floor + 1)

    def test_the_measurable_end_is_inside_the_band(self):
        low, high = valleys.the_unmeasured_band()
        mlow, mhigh = valleys.the_measurable_end_of_the_band()
        self.assertGreaterEqual(mlow, low)
        self.assertLessEqual(mhigh, high)

    def test_the_measurable_end_is_actually_buildable(self):
        """ 19^6 must land in a range deep mutational scanning reaches. """
        _, high = valleys.the_measurable_end_of_the_band()
        self.assertLess(valleys.variants_to_build(high), 1e8)

    def test_two_more_substitutions_is_already_out_of_reach(self):
        _, high = valleys.the_measurable_end_of_the_band()
        self.assertGreater(valleys.variants_to_build(high + 2), 1e9)

    def test_this_hole_differs_from_the_bits_hole(self):
        closeable, _ = valleys.this_hole_can_be_closed()
        _, other, _ = valleys.the_other_hole_cannot()
        self.assertTrue(closeable)
        self.assertFalse(other)

    def test_the_bits_hole_matches_scaling(self):
        """ Continuity: the contrast is only meaningful if the other hole is the real one. """
        bits, _, _ = valleys.the_other_hole_cannot()
        self.assertEqual(bits, tuple(round(x) for x in scaling.empirical_hole()))


class PatternTest(unittest.TestCase):
    """ How each published value of d was obtained. """

    def test_large_d_is_always_assumed(self):
        self.assertTrue(valleys.large_d_is_always_assumed())

    def test_the_assumption_is_quoted_from_the_paper_that_makes_it(self):
        self.assertIn('By hypothesis', valleys.BY_HYPOTHESIS.text)
        self.assertEqual(valleys.BY_HYPOTHESIS.source, valleys.BEHE_SNOKE)

    def test_every_measured_case_declares_what_the_intermediates_were(self):
        for case in valleys.measured_cases():
            self.assertIn('measured', case.intermediates)

    def test_there_is_at_least_one_of_each_kind(self):
        self.assertTrue(valleys.measured_cases())
        self.assertTrue(valleys.assumed_cases())

    def test_the_gap_is_stated_symmetrically(self):
        """ The hole is not evidence for either side, and must not be written as if it were. """
        _, both = valleys.nobody_measured_a_deep_valley()
        self.assertIn('being crossed', both)
        self.assertIn('blocking anything', both)


class PhageTest(unittest.TestCase):
    """ The all-or-none case, measured, and resolved the other way. """

    def test_the_phage_case_separates_the_two_g_values(self):
        g_now, g_hist, _ = valleys.the_phage_case_is_the_gap_again()
        self.assertEqual(g_now, 4)
        self.assertEqual(g_hist, 1)

    def test_the_intermediates_were_measured_selectable(self):
        _, _, quote = valleys.the_phage_case_is_the_gap_again()
        self.assertTrue(quote.verified)
        self.assertIn('selection acted on the J protein', quote.text)

    def test_it_is_consistent_with_groupsize(self):
        """ The same gap groupsize.py predicts, in a measured landscape. """
        g_now, g_hist, _ = valleys.the_phage_case_is_the_gap_again()
        self.assertLessEqual(g_hist, g_now)
        self.assertTrue(groupsize.co_option_lowers_the_requirement())

    def test_it_evolved_repeatedly(self):
        self.assertIn('25', valleys.EVOLVED_TWENTY_FIVE_TIMES.text)


class HonestyTest(unittest.TestCase):
    """ Scope limits, asserted so they cannot drift. """

    def test_the_decisive_experiment_demands_measured_intermediates(self):
        text = ' '.join(valleys.the_decisive_experiment())
        self.assertIn('measured, not assumed', text)

    def test_the_decisive_experiment_demands_a_novel_interface(self):
        text = ' '.join(valleys.the_decisive_experiment())
        self.assertIn('unrelated proteins', text)

    def test_the_digital_case_is_flagged_as_digital(self):
        digital = [c for c in valleys.CASES if 'digital' in c.study]
        self.assertTrue(digital)
        self.assertIn('DIGITAL', digital[0].note)

    def test_four_cases_are_not_called_a_survey(self):
        text = ' '.join(valleys.what_this_does_not_touch())
        self.assertIn('is not a survey', text)

    def test_the_band_width_is_not_a_prediction(self):
        text = ' '.join(valleys.what_this_does_not_touch())
        self.assertIn('not a prediction', text)

    def test_the_untested_interface_cost_is_named(self):
        _, bits = valleys.what_was_not_measured()
        self.assertEqual(bits, (19.9, 33.2))


if __name__ == '__main__':
    unittest.main()
