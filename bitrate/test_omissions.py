""" Tests for omissions.py - the ceiling route.

The point this file defends hardest is that the module stays labelled a ceiling.
Its numbers are the most quotable in the repository and the easiest to misread as
settling something they cannot settle.
"""

import unittest

from bitrate import groupsize
from bitrate import omissions


class CeilingTest(unittest.TestCase):
    """ That the module keeps saying what kind of bound it is. """

    def test_it_is_a_ceiling_not_a_floor(self):
        ok, why = omissions.this_is_a_ceiling_not_a_floor()
        self.assertTrue(ok)
        self.assertIn('ceiling', why)

    def test_it_defers_to_groupsize_for_the_direction(self):
        self.assertEqual(omissions.this_is_a_ceiling_not_a_floor(),
                         groupsize.knockouts_bound_the_wrong_side())

    def test_the_scope_says_it_cannot_break_the_chain(self):
        text = ' '.join(omissions.what_this_does_not_touch())
        self.assertIn('cannot break the chain', text)


class CountTest(unittest.TestCase):
    """ How much of each machine is individually removable. """

    def test_some_part_of_every_machine_is_removable(self):
        for machine, deletable, _, _ in omissions.fraction_removable():
            self.assertGreater(deletable, 0, machine)

    def test_no_machine_is_entirely_removable(self):
        for machine, _, _, fraction in omissions.fraction_removable():
            self.assertLess(fraction, 1.0, machine)

    def test_the_fractions_are_consistent(self):
        for machine, deletable, parts, fraction in omissions.fraction_removable():
            self.assertAlmostEqual(fraction, deletable / parts, places=9, msg=machine)

    def test_bypassed_requirements_are_recorded(self):
        self.assertEqual(len(omissions.BYPASSED), 2)
        for part, how in omissions.BYPASSED:
            self.assertTrue(part and how)


class HazardTest(unittest.TestCase):
    """ The methodological finding: in vitro overstates indispensability. """

    def test_in_vitro_overstates_indispensability(self):
        ok, quotes = omissions.in_vitro_overstates_indispensability()
        self.assertTrue(ok)
        self.assertEqual(len(quotes), 2)

    def test_both_hazard_quotes_are_verified(self):
        _, quotes = omissions.in_vitro_overstates_indispensability()
        for quote in quotes:
            self.assertTrue(quote.verified, quote.text[:40])

    def test_the_hazard_covers_both_directions(self):
        """ One protein required in vitro but deletable in vivo; one giving both verdicts. """
        _, quotes = omissions.in_vitro_overstates_indispensability()
        text = ' '.join(quote.text for quote in quotes)
        self.assertIn('contrary to expectations', text)
        self.assertIn('fully active', text)

    def test_the_route_dependence_is_explained_in_the_locator(self):
        self.assertIn('defective in functional tests',
                      omissions.THE_SAME_PROTEIN_BOTH_WAYS.locator)


class GateTest(unittest.TestCase):
    """ That unreadable primary data is recorded as unread. """

    def test_the_foundational_tables_are_unread(self):
        count, gates, circumvented = omissions.the_foundational_tables_are_unread()
        self.assertGreater(count, 0)
        self.assertEqual(count, len(gates))
        self.assertFalse(circumvented)

    def test_no_gate_was_circumvented(self):
        self.assertTrue(omissions.NO_GATE_WAS_CIRCUMVENTED)

    def test_no_per_protein_activity_figure_is_claimed(self):
        self.assertFalse(omissions.PER_PROTEIN_ACTIVITY_READ)

    def test_every_gate_names_how_it_refused(self):
        _, gates, _ = omissions.the_foundational_tables_are_unread()
        for source, gate in gates:
            self.assertTrue(source and gate)

    def test_the_gap_is_declared_not_approximated(self):
        text = ' '.join(omissions.what_this_does_not_touch())
        self.assertIn('rather than approximated', text)


class QuoteTest(unittest.TestCase):
    """ The delegation contract, made mechanical. """

    def test_every_quote_carries_a_pointer(self):
        self.assertTrue(omissions.every_quote_carries_a_pointer())

    def test_every_url_is_a_url(self):
        for quote in omissions.verified_quotes():
            self.assertTrue(quote.url.startswith('https://'), quote.url)

    def test_the_markup_artifact_is_documented(self):
        """ PMC italicises gene names, which is why this quote's grep needed care. """
        self.assertIn('italicises gene names', omissions.SIX_OF_TWENTYONE.locator)


class HonestyTest(unittest.TestCase):
    """ The caveats that keep the ceiling from being read as more than it is. """

    def test_essential_does_not_mean_zero_activity(self):
        quote, why = omissions.essential_does_not_mean_zero_activity()
        self.assertIn('colony formation', quote.text)
        self.assertIn('generous', why)

    def test_one_at_a_time_is_not_together(self):
        text = ' '.join(omissions.what_this_does_not_touch())
        self.assertIn('not deletable together', text)

    def test_viable_is_not_unaffected(self):
        text = ' '.join(omissions.what_this_does_not_touch())
        self.assertIn('is not "unaffected"', text)


if __name__ == '__main__':
    unittest.main()
