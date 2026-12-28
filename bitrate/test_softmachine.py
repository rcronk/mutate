""" test_softmachine.py - tests for whether bearing intuition transfers. """

import unittest

from bitrate import softmachine as sm


class QuoteTest(unittest.TestCase):
    """ Pointers, and which quotes were actually checked. """

    def test_every_quote_has_a_source_and_a_locator(self):
        """ The pointer is the point. """
        for quote in sm.QUOTES:
            self.assertTrue(quote.url.startswith('https://'), quote.source)
            self.assertTrue(quote.locator, quote.source)
            self.assertTrue(quote.text, quote.source)

    def test_most_quotes_are_verified(self):
        """ Nine of eleven were grep-matched here. """
        self.assertGreater(len(sm.verified_quotes()), len(sm.unverified_quotes()))

    def test_nothing_unverified_remains(self):
        """ Purcell was the last gap and the user closed it on 2026-12-27. """
        self.assertTrue(sm.nothing_depends_on_the_unverified())
        self.assertTrue(sm.every_quote_is_verified())
        self.assertEqual(0, len(sm.unverified_quotes()))

    def test_the_unverified_quotes_say_so_in_their_locator(self):
        """ The flag travels with the quote, not just with the list. """
        for quote in sm.unverified_quotes():
            self.assertIn('UNVERIFIED HERE', quote.locator)

    def test_every_purcell_quote_records_how_it_was_verified(self):
        """ A verified claim names the date and the artifact that nearly hid it. """
        purcell = [q for q in sm.QUOTES if 'Purcell' in q.source]
        self.assertEqual(3, len(purcell))
        for quote in purcell:
            self.assertTrue(quote.verified)
            self.assertIn('VERIFIED 2026-12-27', quote.locator)

    def test_the_rendering_artifacts_are_recorded_not_hidden(self):
        """ Three greps nearly failed on markup; the reasons are in the file. """
        self.assertIn('slows.down', sm.COASTING_DISTANCE.locator)
        self.assertIn('angstrom symbol', sm.COASTING_DISTANCE.locator)
        self.assertIn('renders "ma" as "rna"', sm.INERTIA_IRRELEVANT.locator)

    def test_the_clause_the_argument_leans_on_is_quoted_in_the_locator(self):
        """ No memory means no momentum means no jam. """
        self.assertIn('nothing in the past', sm.NO_INERTIA.locator)

    def test_the_arxiv_version_is_distinguished_from_the_journal(self):
        """ The preprint was read, the version of record was not. """
        self.assertIn('NOT checked', sm.ANY_INTERACTION_SUFFICES.locator)


class InertiaTest(unittest.TestCase):
    """ The jamming argument needs inertia. """

    def test_jamming_is_identified_as_an_inertial_event(self):
        """ The structure of the objection, named. """
        _, _, why = sm.jamming_requires_inertia()
        self.assertIn('inertial event', why)

    def test_the_coasting_figure_is_sub_atomic(self):
        """ 0.1 angstrom is smaller than an atom. """
        coast, _, _ = sm.jamming_requires_inertia()
        self.assertIn('0.1 A', coast.text)

    def test_the_internal_discrepancy_is_recorded(self):
        """ The paper gives 0.6 microseconds in text and 0.3 in a figure. """
        self.assertIn('discrepancy', sm.COASTING_DISTANCE.locator)


class SpringTest(unittest.TestCase):
    """ The measured softness. """

    def test_the_rotor_twists_further_than_the_bearing(self):
        """ 42 degrees against under 2. """
        twist, bearing_twist, _, _ = sm.the_shaft_is_a_spring()
        self.assertEqual(42, twist)
        self.assertEqual(2, bearing_twist)
        self.assertGreater(twist, 20 * bearing_twist)

    def test_even_the_stiff_part_jitters(self):
        """ 7 degrees FWHM while locked, at room temperature. """
        _, _, jitter, _ = sm.the_shaft_is_a_spring()
        self.assertEqual(7, jitter)

    def test_the_jitter_is_the_measurement_method(self):
        """ The stiffness was read off the thermal wobble. """
        self.assertIn('measurement method', sm.EVEN_THE_STIFF_PART_JITTERS.locator)

    def test_the_twist_quote_notes_the_pmc_fraction_artifact(self):
        """ 50/68 renders as "50 68". """
        self.assertIn('50 68', sm.THE_ROTOR_TWISTS.locator)


class InterchangeTest(unittest.TestCase):
    """ Compliance buys tolerance. """

    def test_two_gear_ratios_are_recorded(self):
        """ 3:10 and 3:15. """
        ratios, _, _ = sm.compliance_buys_interchangeability()
        self.assertEqual(((3, 10), (3, 15)), ratios)

    def test_the_gear_ratio_span_is_fifty_percent(self):
        """ 3.33 to 5.0 turns per three steps. """
        low, high = sm.gear_ratio_span()
        self.assertAlmostEqual(10 / 3, low)
        self.assertAlmostEqual(5.0, high)
        self.assertAlmostEqual(1.5, high / low)

    def test_this_answers_the_few_parts_can_fit_premise(self):
        """ A precision tolerance does not survive a change of organism. """
        _, _, answers = sm.compliance_buys_interchangeability()
        self.assertIn('change of organism', answers)

    def test_the_chimera_evidence_is_in_the_quote(self):
        """ Halves from different organisms drive each other. """
        self.assertIn('different sources', sm.COMPLIANCE_BUYS_INTERCHANGE.locator)


class EnergyTest(unittest.TestCase):
    """ Working energy against thermal energy. """

    def test_atp_is_about_twenty_kt(self):
        """ Not thousands. """
        atp, photon, _ = sm.the_working_energy_is_near_the_noise()
        self.assertEqual(20, atp)
        self.assertEqual(100, photon)

    def test_a_photon_carries_five_times_more(self):
        """ Why the flash-of-light animation convention misleads. """
        atp, photon, _ = sm.the_working_energy_is_near_the_noise()
        self.assertEqual(5, photon // atp)

    def test_the_animation_convention_is_named(self):
        """ ATP hydrolysis drawn as a flash of light. """
        self.assertIn('flash of light', sm.ANIMATIONS_MISLEAD.locator)


class WaterTest(unittest.TestCase):
    """ Wet interfaces. """

    def test_interfaces_hold_tens_of_waters(self):
        """ 1 to 69, averaging 27. """
        (low, high, mean), _ = sm.interfaces_are_wet()
        self.assertEqual((1, 69, 27), (low, high, mean))
        self.assertLess(low, mean)
        self.assertLess(mean, high)


class LimitTest(unittest.TestCase):
    """ The honest boundary. """

    def test_contact_is_admitted_to_be_real(self):
        """ The parts do touch; the module says so. """
        _, _, limit = sm.contact_is_real_but_loose()
        self.assertIn('the parts do touch', limit)

    def test_the_sloppiness_claim_is_bounded(self):
        """ Imprecise contact, not absent contact. """
        _, _, limit = sm.contact_is_real_but_loose()
        self.assertIn('has to be precise', limit)

    def test_the_engineering_reading_is_kept(self):
        """ The same authors endorse the metaphor, and the quote stays. """
        self.assertIn('good mechanical engineering',
                      sm.the_engineering_reading_is_kept().text)

    def test_the_module_states_it_goes_against_the_thesis(self):
        """ Reported, not buried. """
        self.assertTrue(sm.this_goes_against_the_thesis())

    def test_the_limit_of_purcell_is_named_first(self):
        """ Verified does not mean load-bearing for more than it says. """
        first = sm.what_this_does_not_settle()[0]
        self.assertIn('He does not say a protein', first)
        self.assertIn('separate question', first)

    def test_softness_is_not_claimed_to_answer_the_origin(self):
        """ Tolerance is not arrival. """
        joined = ' '.join(sm.what_this_does_not_settle())
        self.assertIn('still the g question', joined)

    def test_no_gate_was_circumvented(self):
        """ Two 403s and a paywall, reported not worked around. """
        joined = ' '.join(sm.what_this_does_not_settle())
        self.assertIn('No gate was circumvented', joined)


if __name__ == '__main__':
    unittest.main()
