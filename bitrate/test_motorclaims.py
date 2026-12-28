""" test_motorclaims.py - the two performance claims and the two closed gaps. """

import unittest

from bitrate import motorclaims as mc


class QuoteTest(unittest.TestCase):
    """ Every quote was grep-matched by this session. """

    def test_every_quote_is_verified(self):
        """ No second-hand quote in this module. """
        self.assertEqual(len(mc.QUOTES), len(mc.verified_quotes()))
        self.assertEqual(16, len(mc.QUOTES))

    def test_each_quote_names_its_locator_and_url(self):
        """ The contract: text, source, locator, url. """
        for quote in mc.QUOTES:
            self.assertTrue(quote.locator)
            self.assertTrue(quote.url.startswith('https://'))
            self.assertTrue(quote.source)

    def test_the_degree_sign_artifact_is_recorded(self):
        """ pdftotext maps the degree sign to x in the review. """
        self.assertIn('37 xC', mc.MAXIMUM_SPEED.locator)

    def test_the_pmc_unit_spacing_artifact_is_recorded(self):
        """ PMC splits the units and the subscript. """
        self.assertIn('pN nm rad -1 s -1', mc.DRAG_COEFFICIENT.locator)

    def test_reviews_are_distinguished_from_measurements(self):
        """ The record speed comes from a review and the file says so. """
        self.assertIn('REVIEW, not a primary measurement',
                      mc.MAXIMUM_SPEED.locator)
        self.assertIn('PRIMARY measurement', mc.ECOLI_ZERO_LOAD.locator)


class SpeedTest(unittest.TestCase):
    """ Claim one holds, with qualifiers. """

    def test_the_claim_holds(self):
        """ 1700 Hz is 102,000 rpm. """
        verdict, row, revs, qualifiers = mc.the_speed_claim()
        self.assertEqual(mc.HOLDS, verdict)
        self.assertEqual(1700.0, row.hz)
        self.assertAlmostEqual(102000.0, revs, places=3)
        self.assertIn('sodium-driven', qualifiers)

    def test_the_record_is_sodium_driven(self):
        """ The fast motor is not the proton motor. """
        self.assertEqual('Na+', mc.fastest().ion)
        self.assertEqual('V. alginolyticus', mc.fastest().organism)

    def test_the_methods_disagree_by_more_than_a_factor_of_two(self):
        """ Dark-field 1700 against bead assay 700, unreconciled. """
        dark, bead, ratio, quote = mc.the_methods_disagree()
        self.assertEqual(1700.0, dark)
        self.assertEqual(700.0, bead)
        self.assertGreater(ratio, 2.0)
        self.assertIn('zero-torque', quote.text)

    def test_the_disagreement_is_flagged_as_unreconciled(self):
        """ No source resolves it and the locator says so. """
        self.assertIn('No source', mc.BEAD_ASSAYS_DISAGREE.locator)
        self.assertIn('reconciles', mc.BEAD_ASSAYS_DISAGREE.locator)

    def test_the_animated_organism_is_much_slower(self):
        """ Every audited animation shows E. coli, at 18,000 rpm. """
        hz, revs, ratio = mc.the_animated_organism_is_slower()
        self.assertEqual(300.0, hz)
        self.assertAlmostEqual(18000.0, revs, places=3)
        self.assertGreater(ratio, 5.0)

    def test_every_speed_row_carries_its_conditions(self):
        """ A speed without a load condition is meaningless. """
        for row in mc.SPEEDS:
            self.assertTrue(row.organism)
            self.assertTrue(row.ion)
            self.assertTrue(row.method)
            self.assertGreater(row.celsius, 0.0)


class SwitchTest(unittest.TestCase):
    """ Claim two fails as stated, then lands near the mean. """

    def test_the_claim_fails_as_stated(self):
        """ There is no reversal angle, only a distribution. """
        verdict, spread, quote = mc.the_quarter_turn_claim()
        self.assertEqual(mc.FAILS, verdict)
        self.assertEqual(4, len(spread))
        self.assertIn('Some switches require more than', quote.text)

    def test_the_slow_tail_exceeds_a_full_revolution(self):
        """ The refuting fact, in the authors' own words. """
        self.assertIn('one revolution for completion',
                      mc.MORE_THAN_ONE_REVOLUTION.locator)
        longest = next(turns for what, _, turns in mc.derived_revolutions()
                       if what == 'longest')
        self.assertGreater(longest, 1.0)

    def test_the_durations_span_a_factor_of_fifty(self):
        """ 2 ms to 100 ms. """
        self.assertEqual(50.0, mc.SWITCH_LONGEST_MS / mc.SWITCH_SHORTEST_MS)

    def test_the_derived_mean_is_about_a_quarter_turn(self):
        """ The honest other half: the claim is near one measurement's mean. """
        claimed, mean_turns, near = mc.the_claim_is_near_the_mean()
        self.assertEqual(0.25, claimed)
        self.assertAlmostEqual(0.26, mean_turns, places=2)
        self.assertTrue(near)

    def test_the_anchor_speed_comes_from_one_caption(self):
        """ 78.4 ms taking about one revolution implies 12.8 Hz. """
        self.assertAlmostEqual(12.755, mc.anchor_hz(), places=2)
        self.assertIn('only statement in the paper tying a duration to an '
                      'angle', mc.THE_SPEED_ANCHOR.locator)

    def test_the_paper_states_no_speed_in_hz(self):
        """ Which is why the conversion is ours, and is labelled so. """
        self.assertTrue(mc.ANCHOR_IS_OURS)
        self.assertIn('zero occurrences of "Hz"', mc.THE_SPEED_ANCHOR.locator)

    def test_the_derived_numbers_are_marked_as_ours(self):
        """ The docstring must not let these be mistaken for published. """
        self.assertIn("THIS SESSION'S ARITHMETIC",
                      mc.derived_revolutions.__doc__)
        joined = ' '.join(mc.what_this_does_not_settle())
        self.assertIn('is this session\'s arithmetic', joined)

    def test_the_resolution_was_adequate_to_settle_it(self):
        """ One degree and one millisecond; earlier work was not. """
        self.assertIn('angular resolution', mc.SWITCH_RESOLUTION.text)


class EfficiencyTest(unittest.TestCase):
    """ The gap closes, and the talking point inverts. """

    def test_the_two_efficiencies_differ_tenfold(self):
        """ 0.5 at stall against 0.05 swimming. """
        stall, swimming, why, quotes = mc.efficiency_inverts_the_talking_point()
        self.assertEqual((0.5, 0.9), stall)
        self.assertEqual(0.05, swimming)
        self.assertIn('stall limit', why)
        self.assertEqual(3, len(quotes))

    def test_the_ratio_is_at_least_ten(self):
        """ The quoted figure flatters by an order of magnitude. """
        self.assertGreaterEqual(mc.efficiency_ratio(), 10.0)

    def test_the_swimming_figure_is_quoted_verbatim(self):
        """ The number nobody cites is the one with a quote behind it. """
        self.assertIn('0.05', mc.SWIMMING_EFFICIENCY.text)

    def test_the_loss_is_internal_not_to_the_medium(self):
        """ The 95 percent is dissipated inside the machine. """
        self.assertIn('internal to the motor', mc.LOSS_IS_INTERNAL.text)

    def test_the_stall_figure_rests_on_a_stated_assumption(self):
        """ Tight coupling at 1240 protons per revolution, assumed. """
        self.assertEqual(1240, mc.PROTONS_PER_REVOLUTION)
        self.assertIn('assumption', mc.TIGHT_COUPLING_ASSUMED.locator)

    def test_the_review_never_mentions_efficiency(self):
        """ Checked by grep over the full review text. """
        self.assertTrue(mc.REVIEW_NEVER_SAYS_EFFICIENCY)


class DragTest(unittest.TestCase):
    """ Internal drag measured; bearing drag still not. """

    def test_the_internal_drag_is_measured(self):
        """ A quantity that did not exist before 2020. """
        drag, err, before, bearing, quote = \
            mc.internal_drag_is_measured_but_not_decomposed()
        self.assertEqual(0.10, drag)
        self.assertEqual(0.01, err)
        self.assertEqual(0.02, before)
        self.assertFalse(bearing)
        self.assertIn('molecular dynamics', quote.text)

    def test_the_previous_model_was_out_by_five(self):
        """ A sphere in a lipid: plausible, and wrong by five times. """
        self.assertAlmostEqual(5.0, mc.the_estimate_was_wrong_by(), places=6)

    def test_the_factor_can_be_returned_with_its_quote(self):
        """ The claim travels with its evidence when asked. """
        factor, quote = mc.the_estimate_was_wrong_by(factor_only=False)
        self.assertAlmostEqual(5.0, factor, places=6)
        self.assertIn('never measured experimentally', quote.text)

    def test_bearing_friction_is_absent_by_quote_not_by_failed_search(self):
        """ The structural authors say it awaits simulation. """
        self.assertFalse(mc.BEARING_DRAG_MEASURED)
        self.assertIn('requires fully atomic molecular dynamics',
                      mc.BEARING_AWAITS_SIMULATION.text)


class HonestyTest(unittest.TestCase):
    """ What the module refuses to claim. """

    def test_both_claims_are_reported_with_verdicts(self):
        """ One holds, one fails, and both are named. """
        verdicts = mc.claims_checked()
        self.assertEqual(2, len(verdicts))
        self.assertEqual(mc.HOLDS, verdicts[0][0])
        self.assertEqual(mc.FAILS, verdicts[1][0])

    def test_the_unread_primary_is_named_first(self):
        """ The weakest evidential point is stated first. """
        first = mc.what_this_does_not_settle()[0]
        self.assertIn('Magariyama', first)
        self.assertIn('NOT read', first)
        self.assertIn('No gate was circumvented', first)

    def test_the_organisms_are_not_silently_merged(self):
        """ Four numbers, three organisms, and the file says so. """
        joined = ' '.join(mc.what_this_does_not_settle())
        self.assertIn('No single organism has all four numbers', joined)

    def test_performance_is_not_treated_as_evidence_of_origin(self):
        """ The standing point: fast is not the question. """
        joined = ' '.join(mc.what_this_does_not_settle())
        self.assertIn('nothing here prices arrival', joined)

    def test_the_tension_with_rotorstator_is_recorded_not_resolved(self):
        """ A sibling module is undercut in place rather than quietly. """
        quote, tension = mc.this_cuts_against_rotorstator()
        self.assertIn('26-fold symmetry', quote.text)
        self.assertIn('not resolved', tension)


if __name__ == '__main__':
    unittest.main()
