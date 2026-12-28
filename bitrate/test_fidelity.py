""" test_fidelity.py - the copier must be encoded in what it copies. """

import unittest

from bitrate import fidelity as fy
from bitrate import ribozymes as rz


class QuoteTest(unittest.TestCase):
    """ Every quote was grep-matched by this session. """

    def test_every_quote_is_verified(self):
        """ No second-hand quote carries weight here. """
        self.assertEqual(len(fy.QUOTES), len(fy.verified_quotes()))
        self.assertEqual(36, len(fy.QUOTES))

    def test_each_quote_names_its_locator_and_url(self):
        """ The delegation contract. """
        for quote in fy.QUOTES:
            self.assertTrue(quote.locator)
            self.assertTrue(quote.url.startswith('https://'))

    def test_every_quote_is_sorted_onto_one_side(self):
        """ No quote is collected and then left out of the tally. """
        for_it, against = fy.both_sides_are_recorded()
        self.assertEqual(len(fy.QUOTES), len(for_it) + len(against))

    def test_both_sides_are_substantial(self):
        """ A module with no contrary evidence has not looked. """
        for_it, against = fy.both_sides_are_recorded()
        self.assertGreaterEqual(len(against), 5)
        self.assertGreater(len(for_it), len(against))

    def test_the_journal_misspelling_is_preserved(self):
        """ "absense" is as printed and is not silently corrected. """
        self.assertIn('absense', fy.NO_THRESHOLD_WITH_LETHALS.text)
        self.assertIn('as printed on the page',
                      fy.NO_THRESHOLD_WITH_LETHALS.locator)

    def test_the_unicode_artifacts_are_recorded(self):
        """ Greek nu and almost-equal nearly hid two greps. """
        self.assertIn('Greek character', fy.THE_WORKED_CEILING.locator)
        self.assertIn('PMC renders the display equation',
                      fy.THE_RELATION_IS_NAMED.locator)

    def test_commentary_is_labelled_as_commentary(self):
        """ Holmes is News and Views, not a research result. """
        self.assertIn('peer-reviewed commentary', fy.MOST_INTRACTABLE.locator)


class RelationTest(unittest.TestCase):
    """ Eigen's ceiling, as a function. """

    def test_the_relation_matches_the_published_worked_example(self):
        """ Takeuchi's own input gives Takeuchi's own answer. """
        self.assertAlmostEqual(70.0, fy.maintainable_length(0.033, 10.0),
                               delta=1.0)

    def test_the_relation_is_logarithmic_in_advantage(self):
        """ Doubling s does not double the ceiling. """
        at_ten = fy.maintainable_length(0.01, 10.0)
        at_twenty = fy.maintainable_length(0.01, 20.0)
        self.assertLess(at_twenty / at_ten, 1.5)

    def test_the_relation_is_inverse_in_error_rate(self):
        """ Halving the error rate doubles the ceiling exactly. """
        self.assertAlmostEqual(2.0,
                               fy.maintainable_length(0.005) /
                               fy.maintainable_length(0.01), places=9)

    def test_an_advantage_of_one_is_refused(self):
        """ The relation is undefined there and must not return a number. """
        with self.assertRaises(ValueError):
            fy.maintainable_length(0.01, 1.0)
        with self.assertRaises(ValueError):
            fy.maintainable_length(0.01, 0.5)

    def test_an_impossible_error_rate_is_refused(self):
        """ Outside (0, 1) there is nothing to compute. """
        for bad in (0.0, 1.0, -0.1, 2.0):
            with self.assertRaises(ValueError):
                fy.maintainable_length(bad)


class LadderTest(unittest.TestCase):
    """ The measured rungs. """

    def test_the_ladder_spans_eight_orders_of_magnitude(self):
        """ 0.11 to 2.2e-10. """
        self.assertGreater(fy.the_ladder_spans(), 8.0)

    def test_every_rung_names_a_source_and_a_kind(self):
        """ Primary, review or model, never unlabelled. """
        for rung in fy.LADDER:
            self.assertTrue(rung.source)
            self.assertIn(rung.kind, (fy.PRIMARY, fy.REVIEW, fy.THEORY))

    def test_the_ladder_is_monotonic_in_ceiling(self):
        """ Lower error rate holds more; the function must not invert. """
        pairs = sorted(((r.error_rate, c) for r, c in fy.the_ladder()),
                       reverse=True)
        ceilings = [c for _, c in pairs]
        self.assertEqual(ceilings, sorted(ceilings))

    def test_the_best_ribozyme_is_the_horning_measurement(self):
        """ 96.6 percent fidelity is 0.034 error. """
        self.assertAlmostEqual(0.034, fy.best_ribozyme().error_rate, places=6)
        self.assertEqual(fy.PRIMARY, fy.best_ribozyme().kind)

    def test_the_thermodynamic_floor_is_where_prebiotic_chemistry_sits(self):
        """ Base pairing alone gives ~1e-2; measured prebiotic is 6e-2. """
        floor = next(r for r in fy.LADDER if 'thermodynamic floor' in r.what)
        best_prebiotic = next(r for r in fy.LADDER if 'best to date' in r.what)
        self.assertEqual(0.01, floor.error_rate)
        self.assertGreater(best_prebiotic.error_rate, floor.error_rate)


class CoreResultTest(unittest.TestCase):
    """ The machine is longer than it can hold. """

    def test_every_ribozyme_exceeds_its_own_ceiling(self):
        """ Fidelity-matched: six of six cannot hold their own length. """
        rows, failing, total = fy.the_machine_exceeds_its_own_ceiling()
        self.assertEqual(6, total)
        self.assertEqual(6, failing)
        for rib, ceiling, ratio in rows:
            self.assertGreater(rib.length, ceiling, rib.name)
            self.assertGreater(ratio, 1.0, rib.name)

    def test_the_comparison_holds_fidelity_and_length_to_one_molecule(self):
        """ The old mismatched pair is gone; each row is one ribozyme. """
        rows, _, _ = fy.the_machine_exceeds_its_own_ceiling()
        for rib, ceiling, ratio in rows:
            expected = fy.maintainable_length(rib.error_rate)
            self.assertAlmostEqual(expected, ceiling, places=9, msg=rib.name)
            self.assertAlmostEqual(rib.length / expected, ratio, places=9)

    def test_the_core_pair_is_the_best_sourced_one(self):
        """ QT45: 45 nt against a 31 nt ceiling, both from one paper. """
        ceiling, length, ratio, fails = fy.the_core_pair()
        self.assertEqual(45.0, length)
        self.assertAlmostEqual(31.1, ceiling, delta=0.5)
        self.assertAlmostEqual(1.45, ratio, delta=0.02)
        self.assertTrue(fails)

    def test_the_result_survives_the_whole_plausible_advantage_range(self):
        """ The tightest pair fails across the plausible range of s. """
        for advantage in (2.0, 10.0, 27.0):
            _, _, _, fails = fy.the_core_pair(advantage)
            self.assertTrue(fails, advantage)

    def test_a_large_enough_advantage_does_dissolve_it(self):
        """ Stated honestly: the result is not unconditional. """
        _, _, _, fails = fy.the_core_pair(1000.0)
        self.assertFalse(fails)

    def test_the_authors_reached_the_same_conclusion_first(self):
        """ Their own Eigen model on their own landscape: under 0.5 percent. """
        active, rescue_q, rescue_f, theirs = (
            fy.the_authors_ran_this_calculation_themselves())
        self.assertTrue(theirs)
        self.assertLess(active, 0.01)
        self.assertGreater(rescue_f, active)
        self.assertAlmostEqual(0.974, rescue_q, places=3)

    def test_the_old_mismatched_headline_is_recorded_as_wrong(self):
        """ 165 was obsolete and the pairing inverted, and both are stated. """
        doc = fy.the_machine_exceeds_its_own_ceiling.__doc__
        self.assertIn('mismatched', doc)
        self.assertIn('inverts', doc)
        self.assertEqual(165, rz.SUPERSEDED_LENGTH)
        self.assertEqual(45, rz.SMALLEST_POLYMERASE_RIBOZYME)

    def test_the_advantage_barely_moves_the_ceiling(self):
        """ 500-fold in s buys 10-fold in length. """
        low, high, at_low, at_high, factor = fy.advantage_hardly_matters()
        self.assertEqual((2.0, 1000.0), (low, high))
        self.assertLess(factor, 11.0)
        self.assertLess(at_low, at_high)
        # A 500-fold sweep in s buys only a 10-fold sweep in length.
        self.assertGreater((high / low) / factor, 40.0)

    def test_the_rescuing_advantage_is_reported_per_molecule(self):
        """ 14 to 4e11, not one averaged figure. """
        needed = fy.the_advantage_needed_to_rescue_it()
        self.assertEqual(len(fy.RIBOZYMES), len(needed))
        values = [s for _, s in needed]
        self.assertLess(min(values), 30.0)
        self.assertGreater(max(values), 1.0e9)

    def test_the_cheapest_rescue_is_admitted_to_be_small(self):
        """ The weakness is stated in the module, not left for a critic. """
        cheap, dear, measured, short = (
            fy.the_rescue_is_cheapest_for_the_smallest())
        self.assertLess(cheap, 30.0)
        self.assertGreater(dear, 1.0e9)
        self.assertAlmostEqual(2.55, measured, delta=0.05)
        self.assertGreater(short, 1.0)
        doc = fy.the_rescue_is_cheapest_for_the_smallest.__doc__
        self.assertIn('not that RNA self-replication is ruled out', doc)

    def test_enrichment_is_refused_as_a_substitute_for_s(self):
        """ The number that looks like a rescue is the wrong quantity. """
        low, high, rate_ratio, same = fy.enrichment_is_not_the_advantage()
        self.assertFalse(same)
        self.assertFalse(fy.ENRICHMENT_IS_THE_SAME_QUANTITY)
        self.assertGreaterEqual(high, 10000.0)
        self.assertLess(rate_ratio, high / 100.0)
        self.assertIn('category error',
                      fy.enrichment_is_not_the_advantage.__doc__)
        self.assertGreater(low, 0.0)

    def test_no_measured_advantage_exists(self):
        """ The quantity the whole result turns on is unmeasured. """
        self.assertFalse(rz.MEASURED_S_EXISTS)

    def test_folding_is_recorded_as_lowering_the_advantage(self):
        """ Measured, unquantified, and in the direction that helps us. """
        measured, quantified, direction = fy.folding_penalises_its_own_copying()
        self.assertTrue(measured)
        self.assertFalse(quantified)
        self.assertIn('lowers', direction)

    def test_the_weakest_link_is_named_in_the_contrary_findings(self):
        """ The unmeasured advantage is listed against the module's own case. """
        reasons = ' '.join(why for _, why in fy.this_cuts_against_us())
        self.assertIn('weakest link', reasons)
        self.assertIn('nobody has measured the actual advantage', reasons)
        self.assertIn('165 nt to 45 nt', reasons)
        self.assertIn('10,000-fold', reasons)

    def test_selection_for_speed_made_fidelity_worse(self):
        """ The only directed evolution result went the wrong way. """
        start, evolved, quote = fy.selection_made_the_copier_worse()
        self.assertLess(start, evolved)
        self.assertAlmostEqual(0.034, start, places=6)
        self.assertAlmostEqual(0.080, evolved, places=6)
        self.assertIn('higher error rate', quote.text)


class NarrowingTest(unittest.TestCase):
    """ The gap is at the RNA stage, not the DNA stage. """

    def test_an_unproofread_polymerase_can_already_encode_itself(self):
        """ Which locates the problem precisely. """
        ribozyme, polymerase, factor = fy.the_gap_is_at_the_rna_stage()
        self.assertLess(ribozyme, 100)
        self.assertGreater(polymerase, 20000)
        self.assertAlmostEqual(340.0, factor, delta=1.0)

    def test_the_rescue_target_has_not_been_reached(self):
        """ 1e-3 needed, 3.4e-2 measured. """
        target, best, short, quote = fy.the_rescue_target_is_unreached()
        self.assertEqual(1.0e-3, target)
        self.assertEqual(fy.best_ribozyme().error_rate, best)
        self.assertGreater(best, target)
        self.assertGreater(short, 30.0)
        self.assertIn('DNA replication', quote.text)


class CriticismTest(unittest.TestCase):
    """ What the criticism breaks, and what it does not. """

    def test_the_sharp_threshold_is_not_claimed(self):
        """ The module concedes it rather than defending it. """
        sharp, ceiling, broke, survived = fy.what_the_critics_broke()
        self.assertFalse(sharp)
        self.assertTrue(ceiling)
        self.assertEqual(2, len(broke))
        self.assertEqual(3, len(survived))

    def test_the_answer_comes_from_the_critical_camp(self):
        """ Takeuchi grants the premise and keeps the conclusion. """
        _, _, _, survived = fy.what_the_critics_broke()
        for quote in survived:
            self.assertIn('Takeuchi', quote.source)

    def test_the_never_demonstrated_finding_is_recorded_against_us(self):
        """ The strongest contrary fact is in this_cuts_against_us. """
        sources = [q.source for q, _ in fy.this_cuts_against_us()]
        self.assertIn('Bull, Meyers and Lachmann 2005, PLoS Comput Biol 1:e61',
                      sources)
        self.assertFalse(fy.EMPIRICALLY_DEMONSTRATED)

    def test_the_neutrality_disagreement_is_reported_not_resolved(self):
        """ A factor of two against an order of magnitude. """
        low, high, kun_obtained, quote = fy.neutrality_disagreement()
        self.assertAlmostEqual(2.0, low, places=6)
        self.assertAlmostEqual(1.25, high, places=6)
        self.assertFalse(kun_obtained)
        self.assertIn('DISAGREES', quote.locator)

    def test_the_measured_failure_mode_is_recorded(self):
        """ Deletions make s < 1, which breaks the relation's precondition. """
        self.assertIn('shorter sequences', fy.ERRORS_ARE_DELETIONS.text)
        self.assertIn('cannot be sustained', fy.ERRORS_ARE_DELETIONS.locator)


class HonestyTest(unittest.TestCase):
    """ What the module refuses to claim. """

    def test_the_never_demonstrated_limit_is_stated_first(self):
        """ The weakest evidential point leads. """
        first = fy.what_this_does_not_settle()[0]
        self.assertIn('never been demonstrated experimentally', first)

    def test_the_ocr_route_to_eigen_is_disclosed(self):
        """ A scan read by OCR is weaker evidence and the file says so. """
        self.assertTrue(fy.EIGEN_READ_BY_OCR)
        joined = ' '.join(fy.what_this_does_not_settle())
        self.assertIn('read by OCR of a scan', joined)

    def test_the_unobtained_rescue_primary_is_named(self):
        """ Kun 2005 is the strongest rescue and was not obtained. """
        joined = ' '.join(fy.what_this_does_not_settle())
        self.assertIn('Kun, Santos and Szathmary 2005', joined)
        self.assertIn('No gate was circumvented', joined)

    def test_the_length_side_is_marked_weaker_than_the_fidelity_side(self):
        """ 165 nt comes from a review, not its primary. """
        self.assertTrue(rz.RIBOZYME_LENGTH_READ_AT_SOURCE)
        self.assertEqual(165, rz.SUPERSEDED_LENGTH)
        unsettled = ' '.join(fy.what_this_does_not_settle())
        self.assertIn('obsolete as well as unsourced', unsettled)
        self.assertIn('are NOT', unsettled)
        joined = ' '.join(fy.what_this_does_not_settle())
        self.assertIn('165-nucleotide figure', joined)

    def test_a_ceiling_is_not_claimed_to_be_a_probability(self):
        """ The module prices maintenance, not arrival. """
        joined = ' '.join(fy.what_this_does_not_settle())
        self.assertIn('not a probability', joined)
        self.assertIn('whether one could be kept once it existed', joined)

    def test_the_level_caveat_is_present(self):
        """ The standing six-level framing. """
        joined = ' '.join(fy.what_this_does_not_settle())
        self.assertIn('level 1 of 6', joined)

    def test_the_geometry_route_is_explicitly_abandoned(self):
        """ The docstring says why this is not another shape argument. """
        self.assertIn('abandons the geometry argument', fy.__doc__)
        self.assertIn('geometry lost in all four', fy.__doc__)

    def test_eigens_own_bound_is_recorded(self):
        """ 30 to 100 digits, from the 1971 paper. """
        self.assertEqual((30, 100), fy.EIGEN_OWN_BOUND)
        low, high = fy.EIGEN_OWN_BOUND
        ceiling = fy.maintainable_length(0.01)
        self.assertGreater(ceiling, high)
        self.assertLess(ceiling, 10 * high)
        self.assertGreater(low, 0)


if __name__ == '__main__':
    unittest.main()
