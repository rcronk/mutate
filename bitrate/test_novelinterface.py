""" test_novelinterface.py - tests for the novel-interface question. """

import unittest

from bitrate import novelinterface as ni
from bitrate import scale


class QuoteTest(unittest.TestCase):
    """ Every quote carries its pointer. """

    def test_every_quote_is_verified(self):
        """ Nothing here rests on a subagent summary. """
        self.assertEqual(len(ni.QUOTES), len(ni.verified_quotes()))

    def test_every_quote_has_a_url_and_a_locator(self):
        """ The pointer is the point. """
        for quote in ni.QUOTES:
            self.assertTrue(quote.url.startswith('https://'), quote.source)
            self.assertTrue(quote.locator, quote.source)

    def test_the_markup_artifacts_are_recorded(self):
        """ U+2010 hyphens and the en dash are documented in the locators. """
        self.assertIn('U+2010', ni.QQS_MIMICS.locator)
        self.assertIn('en dash', ni.INTERFACE_GAIN_RATE.locator)


class OpenQuestionTest(unittest.TestCase):
    """ The direct answer. """

    def test_the_origin_has_not_been_reconstructed(self):
        """ Still no case, after a third search. """
        still_open, missing = ni.the_question_is_still_open()
        self.assertTrue(still_open)
        self.assertEqual(3, len(missing))

    def test_every_near_case_has_a_stated_shortfall(self):
        """ No case is listed without saying why it falls short. """
        for name, shortfall in ni.every_near_case_falls_short():
            self.assertTrue(shortfall, name)

    def test_four_near_cases_are_recorded(self):
        """ Three natural, one synthetic. """
        self.assertEqual(4, len(ni.CASES))

    def test_the_two_de_novo_cases_are_mimicry(self):
        """ Both work by reproducing the displaced partner's motif. """
        count, quotes = ni.the_de_novo_cases_are_mimicry()
        self.assertEqual(2, count)
        self.assertEqual(2, len(quotes))

    def test_the_synthetic_case_used_one_scaffold_twice(self):
        """ Z-domain against Z-domain is not an unrelated pair. """
        case = next(c for c in ni.CASES if 'Z-domain' in c.name)
        self.assertEqual(ni.HOMOLOGOUS_PAIR, case.shortfall)


class ShapeTest(unittest.TestCase):
    """ The shape term, measured, against the objection. """

    def test_shape_came_back_generic(self):
        """ Random docked structures reproduce most real interfaces. """
        test, result, caveat = ni.shape_came_back_generic()
        self.assertIn('not subject to evolutionary pressure', test.text)
        self.assertIn('83%', result.text)
        self.assertIn('ignores evolutionary selection', caveat.text)

    def test_random_sequences_were_actually_used(self):
        """ The method claim that makes the result load-bearing. """
        self.assertIn('random protein sequences', ni.RANDOM_SEQUENCES_WERE_USED.text)

    def test_geometry_is_not_claimed_to_be_affinity(self):
        """ The module refuses the overreach its own result invites. """
        self.assertIn('is not an affinity', ni.geometry_is_not_affinity())

    def test_the_authors_own_caveat_is_carried(self):
        """ They say the 60-million estimate ignores selection. """
        self.assertIn('dramatically reduces', ni.AUTHORS_OWN_CAVEAT.text)

    def test_the_sixty_million_reduction_is_quoted(self):
        """ The headline number of the paper. """
        self.assertIn('60 million', ni.SIXTY_MILLION_TO_ONE_THOUSAND.text)


class RouteTest(unittest.TestCase):
    """ The two routes and their disagreement. """

    def test_the_two_routes_disagree(self):
        """ Bits say impossible, rate says 0.1 Gyr. """
        cost, budget, gyr, disagree = ni.two_routes_disagree()
        self.assertTrue(disagree)
        self.assertGreater(cost, budget)
        self.assertLess(gyr, ni.WINDOW_GYR)

    def test_the_bits_route_uses_the_repository_figures(self):
        """ No new numbers invented for the comparison. """
        cost, _, _, _ = ni.two_routes_disagree()
        self.assertAlmostEqual(scale.FITS[0][1] * min(scale.BITS_PER_FIT), cost)

    def test_each_fit_needs_two_interface_ends(self):
        """ The rate route counts ends, not fits. """
        self.assertEqual(2 * scale.FITS[0][1], ni.interface_ends_needed())

    def test_the_rate_supplies_the_flagellum_within_the_window(self):
        """ 24 parts gain 46 ends in well under a billion years. """
        low, _ = ni.interfaces_gained(0.1)
        self.assertGreaterEqual(low, ni.interface_ends_needed())

    def test_interfaces_gained_scales_with_time(self):
        """ Sanity on the rate arithmetic. """
        self.assertAlmostEqual(10 * ni.interfaces_gained(0.1)[0],
                               ni.interfaces_gained(1.0)[0])

    def test_the_disagreement_is_the_g_question(self):
        """ The two routes assume opposite extremes of the same unknown. """
        rows = ni.the_disagreement_is_g_again()
        self.assertIn('every fit', rows[0][1])
        self.assertIn('one', rows[1][1])
        self.assertIn('neither route measures g', rows[2])

    def test_the_measured_rate_counts_the_easy_kind(self):
        """ Paralogue and self interactions dominate the conserved set. """
        quote, why = ni.the_rate_counts_the_easy_kind()
        self.assertIn('three to seven times', quote.text)
        self.assertIn('paralogue', why)


class TrapTest(unittest.TestCase):
    """ A prediction cited as an observation. """

    def test_the_review_wording_is_not_verified_here(self):
        """ Nothing depends on an unverified quote. """
        review, sources, verified = ni.a_prediction_was_cited_as_an_observation()
        self.assertFalse(verified)
        self.assertIn('observed', review)
        self.assertEqual(2, len(sources))

    def test_the_source_is_alphafold(self):
        """ The 83% counts models, not complexes. """
        self.assertIn('AlphaFold2-Multimer', ni.ALPHAFOLD_NOT_OBSERVATION.locator)

    def test_partners_were_chosen_not_measured(self):
        """ Co-expression picked the partners. """
        self.assertIn('chosen rather than measured',
                      ni.PARTNERS_CHOSEN_BY_COEXPRESSION.locator)


class HonestyTest(unittest.TestCase):
    """ What the module admits. """

    def test_the_module_states_it_goes_against_the_thesis(self):
        """ Reported, not buried. """
        self.assertTrue(ni.this_goes_against_the_thesis())

    def test_what_survives_is_stated_separately(self):
        """ Five lines, each one a real limit on the unfavourable results. """
        self.assertEqual(5, len(ni.what_survives_for_the_objection()))

    def test_the_missing_critique_is_named_first(self):
        """ A load-bearing result with no critique read is the weakest point. """
        self.assertIn('No peer-reviewed critique', ni.what_this_does_not_settle()[0])

    def test_the_gated_primary_is_admitted(self):
        """ The MDF1 primary returned 503 and the quote is a review's. """
        joined = ' '.join(ni.what_this_does_not_settle())
        self.assertIn('HTTP 503', joined)

    def test_the_survivor_list_keeps_the_affinity_term_intact(self):
        """ Gao and Skolnick do not touch the 19.9 to 33.2 bits. """
        joined = ' '.join(ni.what_survives_for_the_objection())
        self.assertIn('19.9 to', joined)


if __name__ == '__main__':
    unittest.main()
