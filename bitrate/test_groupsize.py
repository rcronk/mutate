""" Tests for groupsize.py - the definition of g and what can measure it.

The load-bearing tests are in DirectionTest. The module's whole claim is that
knockout experiments bound g on the wrong side, which makes them unable to settle
the question however they come out. If that claim is ever weakened or quietly
dropped, these fail.
"""

import unittest

from bitrate import groupsize
from bitrate import weakest


class DefinitionTest(unittest.TestCase):
    """ That g stays defined in terms a non-biologist can check. """

    def test_the_definition_is_one_sentence(self):
        text = groupsize.plain_definition()
        self.assertEqual(text.count('.'), 1)
        self.assertLess(len(text), 200)

    def test_the_definition_avoids_jargon(self):
        """ It was asked for in plain English, so the usual words are banned. """
        text = groupsize.plain_definition().lower()
        for word in ('epistasis', 'fitness landscape', 'allele', 'locus', 'phenotype'):
            self.assertNotIn(word, text)

    def test_the_reason_is_that_selection_sees_only_function(self):
        reason = groupsize.why_it_decides_everything()[0]
        self.assertIn('selection can only keep what it can see', reason)

    def test_both_regimes_are_named(self):
        text = ' '.join(groupsize.why_it_decides_everything())
        self.assertIn('add', text)
        self.assertIn('multipl', text)


class TwoQuantitiesTest(unittest.TestCase):
    """ That g_now and g_hist stay distinct and the right one stays load-bearing. """

    def test_the_two_are_different(self):
        self.assertNotEqual(groupsize.G_NOW, groupsize.G_HIST)

    def test_the_arithmetic_needs_the_historical_one(self):
        self.assertEqual(groupsize.THE_ARITHMETIC_NEEDS, groupsize.G_HIST)

    def test_both_are_described_with_a_method(self):
        rows = groupsize.the_two_quantities()
        self.assertEqual(len(rows), 2)
        for _, what, how in rows:
            self.assertTrue(what and how)

    def test_the_historical_one_has_no_routine_assay(self):
        rows = dict((name, how) for name, _, how in groupsize.the_two_quantities())
        self.assertIn('no routine assay', rows[groupsize.G_HIST])


class DirectionTest(unittest.TestCase):
    """ The result: which routes bound g_hist from below, and which cannot. """

    def test_knockouts_bound_the_wrong_side(self):
        ok, why = groupsize.knockouts_bound_the_wrong_side()
        self.assertTrue(ok)
        self.assertIn('floor', why)
        self.assertIn('ceiling', why)

    def test_co_option_only_lowers_the_requirement(self):
        self.assertTrue(groupsize.co_option_lowers_the_requirement())

    def test_knockouts_are_classed_as_a_ceiling(self):
        routes = {row[0]: row[2] for row in groupsize.ROUTES}
        self.assertEqual(routes['knockout and omission'], groupsize.CEILING)

    def test_knockouts_measure_the_other_quantity(self):
        routes = {row[0]: row[1] for row in groupsize.ROUTES}
        self.assertEqual(routes['knockout and omission'], groupsize.G_NOW)

    def test_exactly_one_route_supplies_a_floor(self):
        """ If this ever becomes two, the second one is the news. """
        self.assertEqual(len(groupsize.routes_that_could_break_the_chain()), 1)

    def test_the_floor_route_is_the_measured_valley(self):
        self.assertEqual(groupsize.routes_that_could_break_the_chain()[0][0],
                         'measured fitness valley')

    def test_a_ceiling_route_cannot_break_the_chain(self):
        for _, _, bound, _ in groupsize.routes_that_cannot():
            self.assertEqual(bound, groupsize.CEILING)

    def test_every_route_declares_its_reach_limit(self):
        for route, _, _, limit in groupsize.ROUTES:
            self.assertTrue(limit, route)


class CorrectionTest(unittest.TestCase):
    """ That the superseded recommendation travels with its correction. """

    def test_the_correction_names_the_experiments(self):
        _, experiments, _, _ = groupsize.what_this_corrects()
        self.assertEqual(len(experiments), 3)
        self.assertIn('flagellar-motor hub test', experiments)

    def test_they_are_recorded_as_measuring_the_wrong_quantity(self):
        _, _, measures, _ = groupsize.what_this_corrects()
        self.assertEqual(measures, groupsize.G_NOW)

    def test_they_are_not_dismissed_outright(self):
        """ A ceiling is still a result; the correction must not overshoot either. """
        _, _, _, verdict = groupsize.what_this_corrects()
        self.assertIn('still worth having', verdict)

    def test_the_correction_is_dated(self):
        date, _, _, _ = groupsize.what_this_corrects()
        self.assertRegex(date, r'^\d{4}-\d{2}-\d{2}$')


class HonestyTest(unittest.TestCase):
    """ That the module supplies no number it has not got. """

    def test_no_measured_floor_is_claimed(self):
        self.assertEqual(groupsize.MEASURED_FLOORS, ())

    def test_the_question_is_recorded_as_open(self):
        self.assertTrue(groupsize.the_question_is_still_open())

    def test_the_scaffolding_exception_is_recorded_not_used(self):
        """ The one route by which g_hist could exceed g_now, and it is unmeasured. """
        self.assertFalse(groupsize.SCAFFOLDING_IS_MEASURED)
        text = ' '.join(groupsize.what_this_does_not_touch())
        self.assertIn('recorded and not used', text)

    def test_g_is_not_assumed_constant_across_machines(self):
        text = ' '.join(groupsize.what_this_does_not_touch())
        self.assertIn('per machine', text)

    def test_the_scope_names_level_one(self):
        text = ' '.join(groupsize.what_this_does_not_touch())
        self.assertIn('level 1', text)

    def test_the_module_says_it_supplies_no_value(self):
        text = ' '.join(groupsize.what_this_does_not_touch())
        self.assertIn('supplies none', text)


class ContinuityTest(unittest.TestCase):
    """ That the threshold has one definition, in weakest.py. """

    def test_the_breaking_group_matches_weakest(self):
        self.assertEqual(groupsize.breaking_group(), weakest.group_size_range())

    def test_the_breaking_group_is_single_digit(self):
        for _, group in groupsize.breaking_group():
            self.assertLess(group, 10)


if __name__ == '__main__':
    unittest.main()
