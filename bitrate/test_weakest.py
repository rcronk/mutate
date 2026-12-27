""" Tests for weakest.py - the serial form of the chain argument.

The load-bearing test here is ExclusionTest. Admitting the extrapolated figures
would hand this repository the conclusion it is testing, in one line, for free.
The test proves that they WOULD do so and that they are excluded anyway.
"""

import unittest

from bitrate import scale
from bitrate import scaling
from bitrate import threshold
from bitrate import trials
from bitrate import weakest


class ScanTest(unittest.TestCase):
    """ The table itself: what is admitted, and what each margin means. """

    def test_only_counted_figures_are_admitted(self):
        for name, _, _ in weakest.admitted_steps():
            self.assertEqual(scaling.TARGETS[name][1], scaling.COUNTED, name)

    def test_every_counted_figure_is_admitted(self):
        counted = {name for name, row in scaling.TARGETS.items() if row[1] == scaling.COUNTED}
        self.assertEqual({name for name, _, _ in weakest.admitted_steps()}, counted)

    def test_the_scan_is_sorted_by_margin(self):
        margins = [row[2] for row in weakest.scan()]
        self.assertEqual(margins, sorted(margins))

    def test_the_budget_is_below_the_uncorrected_limit(self):
        """ The mutation-rate correction is negative, so it must cost bits, not give them. """
        cells = threshold.CELLS_EVER[0]
        self.assertLess(weakest.budget_bits(cells), threshold.jump_limit(cells))

    def test_the_budget_matches_trials(self):
        cells = threshold.CELLS_EVER[0]
        self.assertAlmostEqual(weakest.budget_bits(cells),
                               trials.corrected_jump_limit(cells, trials.DRAKE_MU), places=6)

    def test_narrowest_margin_is_the_dearest_counted_step(self):
        name, bits, _ = weakest.narrowest_margin()
        dearest = max(weakest.admitted_steps(), key=lambda row: row[1])
        self.assertEqual(name, dearest[0])
        self.assertAlmostEqual(bits, dearest[1], places=6)

    def test_margins_are_budget_minus_cost(self):
        budget = weakest.budget_bits()
        for _, bits, margin in weakest.scan():
            self.assertAlmostEqual(margin, budget - bits, places=6)


class VerdictTest(unittest.TestCase):
    """ The result, including the negative control that makes it falsifiable. """

    def test_no_measured_step_breaks_the_chain(self):
        """ The result, and it goes against the argument being tested. """
        self.assertEqual(weakest.the_chain_breaks_at(), ())

    def test_the_verdict_says_so_plainly(self):
        self.assertIn('no measured step breaks the chain', weakest.the_answer_to_the_prompt())

    def test_the_closest_measured_step_is_not_close(self):
        """ 79 bits of slack is not a near miss, and the wording must not imply one. """
        self.assertGreater(weakest.narrowest_margin()[2], 50.0)

    def test_a_broken_link_would_be_reported(self):
        """ Negative control: a tiny budget must make the verdict flip. """
        broken = weakest.the_chain_breaks_at(cells=1e3)
        self.assertTrue(broken)
        self.assertIn('the chain breaks at', weakest.the_answer_to_the_prompt(cells=1e3))


class ExclusionTest(unittest.TestCase):
    """ Proof that the scan refuses figures that would settle the question for free. """

    def test_extrapolated_figures_would_break_the_chain(self):
        budget = weakest.budget_bits()
        over = [name for name, row in scaling.TARGETS.items()
                if row[1] == scaling.EXTRAPOLATED and row[0] > budget]
        self.assertTrue(over, 'the exclusion is only meaningful if these exceed the budget')

    def test_and_they_are_excluded_anyway(self):
        admitted = {name for name, _, _ in weakest.admitted_steps()}
        for name, row in scaling.TARGETS.items():
            if row[1] != scaling.COUNTED:
                self.assertNotIn(name, admitted, name)

    def test_axe_is_not_in_the_scan(self):
        """ Named because it is the specific figure this argument is usually built on. """
        names = {name for name, _, _ in weakest.scan()}
        self.assertNotIn('Axe 2004, low end', names)


class FormTest(unittest.TestCase):
    """ That the product form stays refused and each objection is answered by name. """

    def test_the_product_form_is_not_used(self):
        self.assertTrue(weakest.the_product_form_is_not_used())
        self.assertEqual(weakest.FORM_USED, weakest.SERIAL_FORM)

    def test_every_objection_has_a_matching_immunity(self):
        """ The serial form earns its place only if it answers each objection by name. """
        objections = {name for name, _ in weakest.PRODUCT_OBJECTIONS}
        immunities = {name for name, _ in weakest.SERIAL_IMMUNITIES}
        self.assertEqual(objections, immunities)

    def test_the_three_objections_are_the_known_three(self):
        self.assertEqual({name for name, _ in weakest.PRODUCT_OBJECTIONS},
                         {'independence', 'no target', 'no parts list'})


class GroupTest(unittest.TestCase):
    """ The breaking group size, and that its existence is not claimed. """

    def test_a_dearer_fit_breaks_the_chain_sooner(self):
        groups = [group for _, group in weakest.group_size_range()]
        self.assertEqual(groups, sorted(groups, reverse=True))

    def test_the_breaking_group_is_a_true_boundary(self):
        """ g-1 must fit inside the budget and g must not, or the number is meaningless. """
        fits = scale.FITS[1][1]
        budget = weakest.budget_bits()
        for bits, group in weakest.group_size_range():
            self.assertLessEqual(scale.cost_bits(fits, bits, group - 1), budget, bits)
            self.assertGreater(scale.cost_bits(fits, bits, group), budget, bits)

    def test_the_breaking_group_is_small(self):
        """ The headline: single digits out of 178, at every measured per-fit cost. """
        for _, group in weakest.group_size_range():
            self.assertLess(group, 10)

    def test_the_group_is_not_claimed_to_exist(self):
        doc = weakest.group_size_range.__doc__
        self.assertIn('unmeasured', doc)
        self.assertIn('not', doc.lower())


class HonestyTest(unittest.TestCase):
    """ The scope limits, asserted so they cannot quietly drift. """

    def test_three_routes_name_their_modules(self):
        for module, _, _ in weakest.three_routes_to_one_unknown():
            self.assertTrue(module.endswith('.py'), module)

    def test_the_scope_names_the_levels_it_does_not_reach(self):
        text = ' '.join(weakest.what_this_does_not_touch())
        self.assertIn('level 1', text)
        self.assertIn('2 to 6', text)

    def test_absence_of_measurement_is_not_a_low_value(self):
        text = ' '.join(weakest.what_this_does_not_touch())
        self.assertIn('absence of', text)

    def test_the_budget_is_declared_generous(self):
        text = ' '.join(weakest.what_this_does_not_touch())
        self.assertIn('generous', text)

    def test_a_margin_is_not_a_route(self):
        """ The distinction that keeps this module from overreaching in the other direction. """
        text = ' '.join(weakest.what_this_does_not_touch())
        self.assertIn('margin is not a route', text)

    def test_what_would_break_it_gives_thresholds_not_hopes(self):
        items = weakest.what_would_break_it()
        self.assertEqual(len(items), 3)
        for what, why in items:
            self.assertTrue(what and why)

    def test_the_direct_measurement_route_is_declared_impossible(self):
        """ Honesty about our own best evidence: the decisive library cannot be built. """
        text = ' '.join(what for what, _ in weakest.what_would_break_it())
        text += ' '.join(why for _, why in weakest.what_would_break_it())
        self.assertIn('cannot be measured directly', text)


if __name__ == '__main__':
    unittest.main()
