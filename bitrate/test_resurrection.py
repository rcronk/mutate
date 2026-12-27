""" Tests for resurrection.py - ancestral resurrection as evidence about g_hist.

Two things are asserted hardest here. That every quote carries a pointer, which
is the delegation contract made mechanical. And that the result is recorded as
going against this repository's thesis, since the temptation to soften it is the
whole reason for writing it down.
"""

import unittest

from bitrate import groupsize
from bitrate import resurrection


class QuoteTest(unittest.TestCase):
    """ That nothing counts as verified without a re-checkable pointer. """

    def test_every_quote_carries_a_pointer(self):
        self.assertTrue(resurrection.every_quote_carries_a_pointer())

    def test_every_verified_quote_is_flagged_verified(self):
        for quote in resurrection.verified_quotes():
            self.assertTrue(quote.verified, quote.text[:40])

    def test_every_url_is_a_url(self):
        for quote in resurrection.verified_quotes():
            self.assertTrue(quote.url.startswith('https://'), quote.url)

    def test_there_are_quotes_from_both_sides(self):
        """ A one-sided quote list would not be evidence. """
        sources = {quote.source for quote in resurrection.verified_quotes()}
        self.assertIn(resurrection.BEHE, sources)
        self.assertIn(resurrection.FINNIGAN, sources)

    def test_unverified_items_are_recorded(self):
        self.assertTrue(resurrection.UNVERIFIED)

    def test_no_unverified_item_is_a_quote_object(self):
        """ Unverified material must not be able to reach a printer by accident. """
        for item in resurrection.UNVERIFIED:
            self.assertIsInstance(item, str)


class ResultTest(unittest.TestCase):
    """ The finding, in the direction it actually came out. """

    def test_every_simpler_ancestor_worked(self):
        self.assertTrue(resurrection.every_ancestor_worked())

    def test_the_floor_is_low(self):
        low, highest = resurrection.the_floor_is_low()
        self.assertTrue(low)
        self.assertLessEqual(highest, 2)

    def test_the_floor_is_below_the_breaking_group(self):
        """ The point: a floor of 2 cannot break a chain that needs 4 to 6. """
        _, highest = resurrection.the_floor_is_low()
        smallest_break = min(group for _, group in groupsize.breaking_group())
        self.assertLess(highest, smallest_break)

    def test_the_result_is_recorded_as_going_against_the_thesis(self):
        self.assertTrue(resurrection.this_goes_against_the_thesis())

    def test_at_least_two_machines_have_a_number(self):
        self.assertGreaterEqual(len(resurrection.measured_g_hist()), 2)


class CriticTest(unittest.TestCase):
    """ That the critic's concession and his actual objection stay separate. """

    def test_the_critic_concedes_sequentiality(self):
        concedes, quote = resurrection.the_critic_concedes_sequentiality()
        self.assertTrue(concedes)
        self.assertIn('do not have to happen together', quote.text)

    def test_the_concession_comes_from_the_other_side(self):
        _, quote = resurrection.the_critic_concedes_sequentiality()
        self.assertEqual(quote.source, resurrection.BEHE)

    def test_the_objection_is_classified_as_rarity(self):
        _, about = resurrection.the_critics_objection_is_rarity_not_simultaneity()
        self.assertIn('frequency', about)
        self.assertIn('not how many steps', about)

    def test_the_rarity_objection_is_left_unanswered(self):
        """ It is a different argument; the module must not pretend to settle it. """
        text = ' '.join(resurrection.what_this_does_not_touch())
        self.assertIn('rarity objection is untouched', text)


class MechanismTest(unittest.TestCase):
    """ Entrenchment: how g_now rises without g_hist rising. """

    def test_entrenchment_is_quoted_from_source(self):
        quote, _ = resurrection.entrenchment_explains_a_high_g_now()
        self.assertTrue(quote.verified)
        self.assertIn('deleterious for the standalone complex components', quote.text)

    def test_entrenchment_is_explained_as_the_gap(self):
        _, meaning = resurrection.entrenchment_explains_a_high_g_now()
        self.assertIn('without any step', meaning)

    def test_the_mechanism_matches_the_distinction_groupsize_draws(self):
        """ Continuity: the two modules must be talking about the same two numbers. """
        self.assertNotEqual(groupsize.G_NOW, groupsize.G_HIST)
        self.assertTrue(groupsize.co_option_lowers_the_requirement())


class LimitTest(unittest.TestCase):
    """ What survives for the other side, asserted so it cannot be dropped. """

    def test_no_case_tested_a_novel_interface(self):
        self.assertTrue(resurrection.no_case_tested_a_novel_interface())

    def test_the_untested_cost_is_named_in_bits(self):
        _, bits, _ = resurrection.what_was_not_measured()
        self.assertEqual(bits, (19.9, 33.2))

    def test_every_case_declares_why_it_misses(self):
        _, _, cases = resurrection.what_was_not_measured()
        for machine, kind in cases:
            self.assertTrue(kind, machine)

    def test_the_authors_concede_the_paralogue_restriction(self):
        quote, note = resurrection.the_authors_concede_the_restriction()
        self.assertTrue(quote.verified)
        self.assertIn('concedes the restriction', note)

    def test_the_field_is_thin_in_the_authors_own_words(self):
        quote, cases = resurrection.the_field_is_thin()
        self.assertIn('aware of no other mechanistic analyses', quote.text)
        self.assertLessEqual(cases, 5)

    def test_three_cases_are_not_called_a_sample(self):
        text = ' '.join(resurrection.what_this_does_not_touch())
        self.assertIn('is not a sample', text)

    def test_reconstruction_error_is_declared_two_sided(self):
        text = ' '.join(resurrection.what_this_does_not_touch())
        self.assertIn('cuts in both directions', text)


if __name__ == '__main__':
    unittest.main()
