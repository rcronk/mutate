""" Tests for bootstrap.py. """

import unittest

from bitrate import bootstrap as bs


class QuoteTest(unittest.TestCase):
    """ Every quote is sourced, and the one exception is inert. """

    def test_the_quote_count_is_fixed(self):
        """ Nineteen quotes, eighteen verified at source. """
        self.assertEqual(19, len(bs.QUOTES))
        self.assertEqual(18, sum(1 for q in bs.QUOTES if q.verified))

    def test_every_quote_has_a_url_and_a_locator(self):
        """ No quote floats free of its pointer. """
        for quote in bs.QUOTES:
            self.assertTrue(quote.url.startswith('http'), quote.text[:30])
            self.assertGreater(len(quote.locator), 40, quote.text[:30])
            self.assertTrue(quote.source, quote.text[:30])

    def test_the_unverified_quote_is_declared_inert(self):
        """ The one unverified quote is named and nothing depends on it. """
        unverified = [q for q in bs.QUOTES if not q.verified]
        self.assertEqual(1, len(unverified))
        self.assertIs(bs.COEVOLUTION_IS_THE_STANDARD_MOVE, unverified[0])
        self.assertIn('UNVERIFIED', unverified[0].locator)
        self.assertIn('Nothing here depends on it',
                      ' '.join(bs.what_this_does_not_settle()))

    def test_every_quote_records_what_kind_of_source_it_is(self):
        """ Hypothesis, review, primary or peer review, stated in the locator. """
        kinds = ('HYPOTHESIS', 'REVIEW', 'PRIMARY', 'PEER REVIEW', 'FOOTNOTE',
                 'RENDERING', 'Reviewers', 'Abstract', 'Premises', 'Appendix',
                 'Conclusion', 'Section', 'Hypothesis', 'footnote')
        for quote in bs.QUOTES:
            self.assertTrue(any(k in quote.locator for k in kinds),
                            quote.text[:40])


class ChainTest(unittest.TestCase):
    """ The proposed answer, and how much of it is evidence. """

    def test_the_users_guess_matches_the_proposal(self):
        """ A different copier did come first, and it is named. """
        matches, copier, evidence, total = bs.the_prior_copier_is_the_answer()
        self.assertTrue(matches)
        self.assertIn('RNA-dependent RNA polymerase', copier.text)
        self.assertTrue(copier.verified)
        self.assertEqual(6, total)
        self.assertEqual(2, evidence)

    def test_the_evidence_is_outnumbered_by_scenario(self):
        """ Two links are evidence, four are scenario. """
        evidence, scenario = bs.the_evidence_is_lopsided()
        self.assertEqual(2, len(evidence))
        self.assertEqual(4, len(scenario))
        self.assertEqual(len(bs.THE_CHAIN), len(evidence) + len(scenario))

    def test_the_evidence_links_are_about_what_not_whence(self):
        """ Both hard links describe present machinery, not its history. """
        evidence, _ = bs.the_evidence_is_lopsided()
        for link in evidence:
            self.assertEqual(bs.EVIDENCE, link.kind)
        joined = ' '.join(link.step for link in evidence)
        self.assertIn('non-homologous', joined)
        self.assertIn('protoribosome', joined)

    def test_the_chain_is_hedged_in_its_own_source(self):
        """ "We assume" and "probably" in one sentence. """
        self.assertIn('We assume', bs.THE_CHAIN_IS_ASSUMED.text)
        self.assertIn('probably', bs.THE_CHAIN_IS_ASSUMED.locator)


class SelfReferenceTest(unittest.TestCase):
    """ Von Neumann settles it, and the settling is conceded loose. """

    def test_self_encoding_is_refused_as_the_objection(self):
        """ The module declines the user's strongest-feeling intuition. """
        is_problem, settling, concession = (
            bs.self_reference_is_not_the_objection())
        self.assertFalse(is_problem)
        self.assertFalse(bs.SELF_REFERENCE_IS_THE_PROBLEM)
        self.assertIn('dual role', settling.text)
        self.assertIn('loose', concession.text)

    def test_the_concession_is_located_in_a_footnote(self):
        """ The weakness sits in footnote 5, and the module says where. """
        loose, quote, where = bs.but_the_defence_is_conceded_to_be_loose()
        self.assertTrue(loose)
        self.assertIn('footnote', where)
        self.assertIn('FOOTNOTE', quote.locator)
        self.assertIn('does not directly construct itself', quote.locator)

    def test_the_ribosome_clause_is_quoted_separately(self):
        """ The clause the objection turns on stands on its own. """
        self.assertEqual('does not directly construct itself',
                         bs.DOES_NOT_CONSTRUCT_ITSELF.text)
        self.assertTrue(bs.DOES_NOT_CONSTRUCT_ITSELF.verified)


class NumbersTest(unittest.TestCase):
    """ Koonin's own quantitative treatment. """

    def test_his_component_arithmetic_reproduces(self):
        """ 1000 + 300 + 500 = 1800, checked rather than assumed. """
        parts, total, stated, agree = bs.the_parts_he_priced()
        self.assertEqual(3, len(parts))
        self.assertEqual(1800, total)
        self.assertEqual(stated, total)
        self.assertTrue(agree)

    def test_the_exponent_is_recorded_with_its_rendering_artifact(self):
        """ PMC drops the superscript; the raw markup was checked. """
        self.assertEqual(-1018, bs.KOONIN_EXPONENT)
        self.assertIn('drops the superscript', bs.THE_PROBABILITY.locator)
        self.assertIn('raw markup', bs.THE_PROBABILITY.locator)

    def test_his_budget_is_more_generous_than_ours(self):
        """ Blocks the reply that the budget was chosen to get the answer. """
        his, ours, diff, larger = bs.his_budget_is_more_generous_than_ours()
        self.assertTrue(larger)
        self.assertGreater(diff, 50.0)
        self.assertAlmostEqual(203.2, his, delta=0.5)
        self.assertEqual(bs.OUR_BUDGET_BITS, ours)

    def test_the_requirement_dwarfs_both_budgets(self):
        """ 3600 bits against 203 and 121. """
        budget, ours, required, reachable = bs.koonin_bits()
        self.assertGreater(required, budget * 10.0)
        self.assertGreater(required, ours * 10.0)
        self.assertEqual(102, reachable)

    def test_the_toy_caveat_travels_with_the_number(self):
        """ The exponent is never stated without its author's disclaimer. """
        self.assertTrue(bs.KOONIN_CALLS_IT_A_TOY)
        self.assertIn('THE_TOY_CAVEAT', bs.THE_PROBABILITY.locator)
        self.assertIn('THE_REFEREE_OBJECTS', bs.THE_PROBABILITY.locator)
        self.assertIn('not supposed to be realistic', bs.THE_TOY_CAVEAT.text)

    def test_the_number_is_not_transferred_to_the_replisome(self):
        """ His figure is for replication-translation, and the module says so. """
        unsettled = ' '.join(bs.what_this_does_not_settle())
        self.assertIn('NOT for the DNA replisome', unsettled)
        self.assertIn('would be our error', unsettled)


class HandoffTest(unittest.TestCase):
    """ Where this module stops and fidelity.py starts. """

    def test_chance_reaches_it_and_error_loses_it(self):
        """ The two arguments are complementary, not competing. """
        reachable, quote, moves_to = (
            bs.chance_can_reach_it_but_error_cannot_hold_it())
        self.assertEqual(102, reachable)
        self.assertIn('fidelity.py', moves_to)
        self.assertIn('cannot be ruled out', quote.text)

    def test_the_concession_is_listed_against_us(self):
        """ Koonin's 100 nt concession is on the contrary list. """
        quotes = [q for q, _ in bs.this_cuts_against_us()]
        self.assertIn(bs.THE_SMALL_REPLICASE_IS_CONCEDED, quotes)
        self.assertIn(bs.VON_NEUMANN_DUAL_ROLE, quotes)
        self.assertIn(bs.THE_PROTORIBOSOME_WORKS, quotes)


class HonestyTest(unittest.TestCase):
    """ The limits are stated in the module. """

    def test_no_paper_frames_the_question_as_asked(self):
        """ The user's framing is his own, and that is said plainly. """
        self.assertFalse(bs.A_DISTINCT_PAPER_ON_THIS_EXISTS)
        first = bs.what_this_does_not_settle()[0]
        self.assertIn('NO peer-reviewed paper', first)
        self.assertIn('will not manufacture a citation', first)

    def test_no_gate_was_circumvented(self):
        """ The standing rule, stated in place. """
        unsettled = ' '.join(bs.what_this_does_not_settle())
        self.assertIn('No gate was circumvented', unsettled)
        self.assertIn('proof-of-work', unsettled)

    def test_unfalsifiable_is_not_treated_as_refuted(self):
        """ The module refuses to overread Forterre's admission. """
        unsettled = ' '.join(bs.what_this_does_not_settle())
        self.assertIn('is not evidence that it is false', unsettled)

    def test_the_contrary_findings_are_substantial(self):
        """ Five items against, not a token one. """
        self.assertGreaterEqual(len(bs.this_cuts_against_us()), 5)
        for quote, why in bs.this_cuts_against_us():
            self.assertGreater(len(why), 60, quote.text[:30])

    def test_the_hard_evidence_is_not_minimised(self):
        """ The protoribosome result is called real, in the docstring. """
        self.assertIn('does not minimise it', bs.__doc__)
        self.assertIn('at the bench', bs.__doc__)


if __name__ == '__main__':
    unittest.main()
