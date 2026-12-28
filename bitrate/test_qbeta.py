""" test_qbeta.py - tests for the Qbeta template-free dispute module.

These tests exist to stop the episode being told as a one-sided story. Several
of them assert that the material against this project is present and reachable,
which is the point: a later edit that quietly drops RQ135 should fail here.
"""

import unittest

from bitrate import qbeta as qb


class QuoteTest(unittest.TestCase):
    """Every quote carries its provenance."""

    def test_there_are_quotes_on_both_sides(self):
        """The registry is not a one-sided collection."""
        self.assertGreaterEqual(len(qb.QUOTES), 22)
        self.assertTrue(qb.FOR_US)
        self.assertTrue(qb.AGAINST_US)

    def test_every_quote_has_a_source_and_a_url(self):
        """No floating quotes."""
        for quote in qb.QUOTES:
            self.assertTrue(quote.text.strip(), quote)
            self.assertTrue(quote.source.strip(), quote)
            self.assertTrue(quote.url.startswith('https://'), quote)
            self.assertTrue(quote.locator.strip(), quote)

    def test_every_quote_says_whether_the_body_was_read(self):
        """No body text was read, and each quote admits it."""
        for quote in qb.QUOTES:
            self.assertTrue(quote.abstract_at_source, quote)
            self.assertFalse(quote.body_read, quote)

    def test_every_locator_names_a_source_type(self):
        """PRIMARY or REVIEW, so a reader knows what they are leaning on."""
        for quote in qb.QUOTES:
            self.assertTrue(
                'PRIMARY' in quote.locator or 'REVIEW' in quote.locator,
                quote.locator)

    def test_the_two_registries_are_drawn_from_the_quotes(self):
        """FOR_US and AGAINST_US cannot smuggle in new material."""
        for quote in qb.FOR_US + qb.AGAINST_US:
            self.assertIn(quote, qb.QUOTES)

    def test_the_sides_do_not_overlap(self):
        """A quote cannot be filed as both for and against."""
        self.assertFalse(set(qb.FOR_US) & set(qb.AGAINST_US))


class DisputeTest(unittest.TestCase):
    """The chain of papers."""

    def test_the_dispute_ran_in_both_directions(self):
        """Claims and denials alternate, not one burst."""
        claims, denials, _, _ = qb.the_claim_was_overturned()
        self.assertEqual(len(claims), 2)
        self.assertGreaterEqual(len(denials), 3)

    def test_the_settlement_came_after_the_rebuttal(self):
        """Chetverin 1991 answers Biebricher 1986, not the other way round."""
        _, _, settled_by, _ = qb.the_claim_was_overturned()
        self.assertEqual(settled_by.year, 1991)
        self.assertIn('Chetverin', settled_by.cite)
        rebuttal = [p for p in qb.THE_DISPUTE if p.year == 1986][0]
        self.assertLess(rebuttal.year, settled_by.year)

    def test_the_claim_survived_published_objection_before_it_fell(self):
        """It was not overturned on first contact."""
        years, rounds = qb.how_long_it_took()
        self.assertEqual(years, 16)
        self.assertGreaterEqual(rounds, 3)

    def test_the_last_word_is_not_the_claim(self):
        """The most recent paper in the chain denies the claim."""
        _, _, _, last = qb.the_claim_was_overturned()
        self.assertEqual(last.position, qb.DENIAL)

    def test_every_paper_records_its_access_state(self):
        """So nobody is told to buy something that is free."""
        allowed = (qb.FREE, qb.CLOSED, qb.BOT_BLOCKED)
        for paper in qb.THE_DISPUTE:
            self.assertIn(paper.access, allowed, paper)
            self.assertTrue(paper.doi, paper)


class SettlementTest(unittest.TestCase):
    """The answer itself."""

    def test_the_answer_names_the_laboratory_air(self):
        """The finding is concrete and is quoted concretely."""
        first, _ = qb.the_answer_was_in_the_air()
        self.assertIn('template directed', first.text)
        self.assertIn('laboratory air', first.text)

    def test_the_author_of_the_review_scare_quotes_template_free(self):
        """The concession is the field's, not ours."""
        self.assertIn('"template-free"', qb.THE_AUTHOR_SCARE_QUOTES_IT.text)


class AgainstUsTest(unittest.TestCase):
    """RQ135 must stay in the module and stay unsoftened."""

    def test_rq135_is_recorded_as_a_real_counterexample(self):
        """The first item against us names it outright."""
        self.assertIn('RQ135', qb.this_cuts_against_us()[0])
        self.assertEqual(qb.RQ135_LENGTH, 135)
        self.assertEqual(qb.RQ135_DONOR_COUNT, len(qb.RQ135_DONORS))

    def test_rq135_matched_the_best_known_variant(self):
        """Not merely functional."""
        self.assertIn('equal to the most efficient',
                      qb.IT_WORKED_AS_WELL_AS_THE_BEST.text)

    def test_the_strongest_sentence_against_us_is_quoted_whole(self):
        """Both clauses, including "can appear as a result of recombination"."""
        text = qb.FUNCTION_WAS_NOT_CONFINED_TO_THE_VIRUS.text
        self.assertIn('not confined to viral RNA', text)
        self.assertIn('result of recombination', text)

    def test_the_cost_list_refuses_to_call_it_a_scandal(self):
        """Being wrong after answering an objection is ordinary science."""
        joined = ' '.join(qb.this_cuts_against_us())
        self.assertIn('were not careless', joined)
        self.assertIn('ordinary science', joined)

    def test_recombination_is_admitted_to_be_unpriced(self):
        """The project has priced point mutation, not recombination."""
        self.assertIn('Recombination', ' '.join(qb.this_cuts_against_us()))


class LimitsTest(unittest.TestCase):
    """The limits that keep RQ135 from settling more than it does."""

    def test_rq135_is_recorded_as_not_catalytic(self):
        """A template is not a machine."""
        self.assertFalse(qb.RQ135_IS_CATALYTIC)
        self.assertIn('not a catalyst', qb.what_this_does_not_settle()[0])

    def test_the_donors_are_admitted_to_be_evolved_sequence(self):
        """23S rRNA is not random sequence."""
        self.assertIn('not starting from random sequence',
                      ' '.join(qb.what_this_does_not_settle()))

    def test_no_body_text_was_read_and_it_says_so(self):
        """The weakest part of the module is stated in the module."""
        self.assertIn('No body text was read',
                      ' '.join(qb.what_this_does_not_settle()))

    def test_no_gate_was_circumvented(self):
        """Cloudflare challenges were reported, not worked around."""
        self.assertIn('circumvented',
                      ' '.join(qb.what_this_does_not_settle()))

    def test_the_level_caveat_travels_with_it(self):
        """Still level 1 of 6, and RQ135 is below it."""
        self.assertIn('level 1 of 6',
                      ' '.join(qb.what_this_does_not_settle()))

    def test_the_replicase_itself_is_admitted_to_be_assumed(self):
        """Every paper in the dispute assumes the enzyme."""
        self.assertIn('assumed throughout',
                      ' '.join(qb.what_this_does_not_settle()))


class VerdictTest(unittest.TestCase):
    """The user's actual question."""

    def test_the_answer_is_do_not_buy(self):
        """And the price is flagged unverified."""
        worth, price, verified, reasons = qb.should_we_buy_it()
        self.assertFalse(worth)
        self.assertGreater(price, 0)
        self.assertFalse(verified)
        self.assertGreaterEqual(len(reasons), 4)

    def test_the_reasons_rest_on_the_overturning(self):
        """Not on the price."""
        self.assertIn('overturned', ' '.join(qb.should_we_buy_it()[3]))

    def test_the_reading_list_is_ordered_worst_news_first(self):
        """RQ135 before the contamination story."""
        first = qb.what_to_read_instead()[0]
        self.assertIn('Munishkin', first[0])
        self.assertIn('strongest thing against us', first[1])

    def test_the_reading_list_marks_what_is_free(self):
        """So nobody pays for a bot block."""
        accesses = [item[2] for item in qb.what_to_read_instead()]
        self.assertIn(qb.BOT_BLOCKED, accesses)


class FitnessTest(unittest.TestCase):
    """The one measured fitness in the episode."""

    def test_the_wave_fitness_is_recorded_with_its_precision(self):
        """Plus or minus a tenth of a percent."""
        self.assertIn('0.1%', qb.FITNESS_TO_A_TENTH_OF_A_PERCENT.text)

    def test_it_is_not_claimed_to_supply_s(self):
        """Same category limit as Biebricher and Lincoln and Joyce."""
        joined = ' '.join(qb.what_this_does_not_settle())
        self.assertIn('not a functional-versus-random ratio', joined)


if __name__ == '__main__':
    unittest.main()
