"""Tests for firstinterface.py, the specification of the missing experiment."""

import unittest

from bitrate import firstinterface
from bitrate import threshold
from bitrate import scaling


class ConditionsTest(unittest.TestCase):
    """The five conditions and the studies that fail them."""

    def test_five_conditions_each_naming_a_failing_study(self):
        rows = firstinterface.conditions()
        self.assertEqual(len(rows), 5)
        for what, why in rows:
            self.assertTrue(what)
            self.assertTrue(why)

    def test_the_conditions_cover_scaffold_triage_and_respecification(self):
        joined = ' '.join(what for what, _ in firstinterface.conditions())
        self.assertIn('scaffold', joined)
        self.assertIn('triage', joined)
        self.assertIn('re-specified', joined)


class ArithmeticTest(unittest.TestCase):
    """Library sizing and the rule of three."""

    def test_library_for_detection_scales_inversely(self):
        self.assertAlmostEqual(
            firstinterface.library_for_detection(1e-10, wanted_hits=3.0), 3e10)
        self.assertAlmostEqual(
            firstinterface.library_for_detection(1e-12, wanted_hits=3.0), 3e12)

    def test_the_rule_of_three_bound(self):
        self.assertAlmostEqual(firstinterface.library_for_a_bound(1e-10), 3e10)
        self.assertEqual(firstinterface.RULE_OF_THREE, 3.0)

    def test_detection_probability_is_poisson(self):
        # three expected hits should almost always give at least one
        prob = firstinterface.detection_probability(3e10, 1e-10)
        self.assertGreater(prob, 0.94)
        self.assertLess(prob, 1.0)
        # a library a tenth the size should often give nothing
        self.assertLess(firstinterface.detection_probability(3e9, 1e-10), 0.3)

    def test_bits_agree_with_the_shared_converter(self):
        for density, bits, _, _, _ in firstinterface.pricing():
            self.assertAlmostEqual(bits, threshold.bits(density), places=6)


class CapacityTest(unittest.TestCase):
    """Verified platform capacities, and the spread between sources."""

    def test_capacities_came_from_a_read_source(self):
        self.assertIn('read at source', firstinterface.CAPACITY_SOURCE)
        self.assertIn('PMC', firstinterface.CAPACITY_SOURCE)

    def test_every_platform_carries_an_optimistic_figure_too(self):
        """Sources disagree by orders of magnitude; both are kept."""
        for item in firstinterface.PLATFORMS:
            self.assertGreaterEqual(item.optimistic, item.capacity)
            self.assertTrue(item.note)

    def test_cell_free_display_is_the_largest(self):
        best = max(firstinterface.PLATFORMS, key=lambda p: p.capacity)
        self.assertIn('mRNA', best.name)
        self.assertEqual(best.capacity, firstinterface.BEST_VERIFIED_CAPACITY)


class WallTest(unittest.TestCase):
    """Where the experiment stops being possible."""

    def test_the_wall_is_rarer_on_optimistic_capacity(self):
        verified, _ = firstinterface.the_wall()
        optimistic, _ = firstinterface.the_wall(optimistic=True)
        self.assertLess(optimistic, verified)

    def test_reachability_falls_off_with_rarity(self):
        self.assertTrue(firstinterface.is_reachable(1e-10))
        self.assertFalse(firstinterface.is_reachable(1e-13))
        self.assertFalse(firstinterface.is_reachable(1e-15, optimistic=True))

    def test_the_experiment_is_reachable_at_the_implied_density(self):
        """The scale is inside verified capacity - and was reached in 2001."""
        now, optimistic, bits = firstinterface.the_verdict()
        self.assertTrue(now)
        self.assertTrue(optimistic)
        self.assertGreater(bits, 30.0)

    def test_what_stops_it_is_diversity_not_cost(self):
        limit, why = firstinterface.what_stops_it_is_not_money()
        self.assertIn('diversity', limit)
        self.assertTrue(why)


class AnchorTest(unittest.TestCase):
    """The density anchors are this repository's own, with provenance."""

    def test_every_anchor_explains_its_own_weakness(self):
        for item in firstinterface.ANCHORS:
            self.assertTrue(item.what)
            self.assertGreater(item.density, 0.0)
            self.assertLess(item.density, 1.0)

    def test_the_designed_scaffold_anchor_bounds_the_undesigned_case(self):
        """42 of 96 undetectable at 1e10 with a scaffold; undesigned must be worse."""
        bound = [a for a in firstinterface.ANCHORS if 'undetectable' in a.name][0]
        self.assertAlmostEqual(bound.density, 3e-10)


if __name__ == '__main__':
    unittest.main()


class CorrectionTest(unittest.TestCase):
    """ The 2026-12-27 correction: the scale WAS reached, against a pocket. """

    def test_the_experiment_was_run_at_twenty_times_the_scale(self):
        """6.7e12 displayed peptides where the specification asked for 3e11."""
        source, library, residues, binders, met = firstinterface.it_was_actually_run()
        self.assertIn('Wilson', source)
        self.assertIn('PMC31124', source)
        self.assertEqual(library, 6.7e12)
        self.assertEqual(residues, 88)
        self.assertEqual(binders, 20)
        self.assertEqual(met, (1, 2, 4))
        self.assertGreater(library / 3e11, 20.0)

    def test_the_abstract_figure_is_kept_apart_from_the_methods_figure(self):
        """1e13 is the abstract's rounding; 6.7e12 is what Methods supports."""
        self.assertEqual(firstinterface.WILSON_LIBRARY_ABSTRACT, 1e13)
        self.assertLess(firstinterface.WILSON_LIBRARY,
                        firstinterface.WILSON_LIBRARY_ABSTRACT)
        self.assertTrue(firstinterface.WILSON_COMPLEXITY_IS_ASSERTED_NOT_COUNTED)

    def test_nineteen_of_twenty_not_all_twenty(self):
        """My first write-up said every one. It is 19 of 20."""
        self.assertEqual(firstinterface.WILSON_CLONES_WITH_HPQ, 19)
        self.assertLess(firstinterface.WILSON_CLONES_WITH_HPQ,
                        firstinterface.WILSON_BINDERS)

    def test_five_of_twenty_carry_two_motifs_not_most(self):
        """My first write-up said most. It is a quarter."""
        self.assertEqual(firstinterface.WILSON_CLONES_WITH_TWO_HPQ, 5)
        self.assertLess(firstinterface.WILSON_CLONES_WITH_TWO_HPQ,
                        firstinterface.WILSON_BINDERS / 2)

    def test_the_count_is_a_floor_not_a_frequency(self):
        """Seven rounds of amplification destroy the starting frequency."""
        floor, ceiling, why, bounded = \
            firstinterface.the_density_is_a_floor_not_a_frequency()
        self.assertAlmostEqual(floor, 20 / 6.7e12)
        self.assertGreater(ceiling, 38.0)
        self.assertLess(ceiling, 39.0)
        self.assertFalse(bounded)
        self.assertIn('amplification', why)

    def test_the_floor_sits_below_the_empirical_hole(self):
        """A ceiling on bits below 42 does not intrude on the hole."""
        _, ceiling, _, _ = firstinterface.the_density_is_a_floor_not_a_frequency()
        self.assertLess(ceiling, scaling.empirical_hole()[0])

    def test_the_library_was_mostly_patterned(self):
        """89% carried a designed binary pattern, so condition 1 is weak."""
        helix, strand, flat, shifted = firstinterface.the_library_was_patterned()
        self.assertAlmostEqual(helix + strand + flat, 1.0, places=2)
        self.assertGreater(helix + strand, 0.85)
        self.assertTrue(shifted)

    def test_the_winning_frame_is_the_motif_rich_frame(self):
        """Frame 3 enriched; frame 3 is where HPQ is commonest."""
        frame, rich, frame1, rand, fold = \
            firstinterface.the_winning_frame_is_the_motif_rich_frame()
        self.assertEqual(frame, 3)
        self.assertGreater(rich, frame1)
        self.assertGreater(rich, rand)
        self.assertGreater(fold, 2.5)
        self.assertLess(fold, 3.5)

    def test_the_caveat_is_contemporaneous(self):
        """Gold 2001 made the HPQ point in the same journal weeks later."""
        source, named, instead = firstinterface.the_caveat_is_contemporaneous()
        self.assertIn('PMC33119', source)
        self.assertTrue(named)
        self.assertIn('diversity', instead)

    def test_our_table_two_comparison_is_labelled_as_ours(self):
        """The 0.16-vs-86 reading is this repo's, not a claim of the paper."""
        self.assertTrue(firstinterface.WILSON_OUR_COMPARISON_IS_OURS)
        self.assertIn('4-fold', firstinterface.WILSON_AUTHORS_COMPARISON)

    def test_no_scaffold_and_no_disulfides(self):
        """Conditions 1 and 2 really are satisfied, in the authors' own words."""
        self.assertFalse(firstinterface.WILSON_SCAFFOLD)
        self.assertFalse(firstinterface.WILSON_DISULFIDES)

    def test_the_condition_it_dodges_is_the_target(self):
        """Condition 3 - an arbitrary surface, not a ligand pocket."""
        loophole, targets, dodged = firstinterface.the_target_choice_is_the_loophole()
        self.assertTrue(loophole)
        self.assertEqual(dodged, 3)
        self.assertEqual(targets, ('streptavidin', 'MDM2'))
        self.assertNotIn(dodged, firstinterface.WILSON_CONDITIONS_MET)

    def test_the_motif_was_already_known(self):
        """HPQ came from earlier phage display, so it was rediscovered."""
        self.assertTrue(firstinterface.WILSON_MOTIF_WAS_ALREADY_KNOWN)
        self.assertEqual(firstinterface.WILSON_MOTIF, 'HPQ')
        self.assertIn('biotin', firstinterface.WILSON_MOTIF_SITE)

    def test_what_it_priced_is_stated_as_rediscovery(self):
        """The density is real; what it measures is not blind complementarity."""
        density, bits, measures = firstinterface.what_wilson_actually_priced()
        self.assertAlmostEqual(density, 2e-12)
        self.assertGreater(bits, 38.0)
        self.assertLess(bits, 40.0)
        self.assertIn('known motif', measures)

    def test_the_denominator_is_unpublishable(self):
        """Practitioners say in print that failed selections do not appear."""
        publishable, source = firstinterface.the_denominator_is_unpublishable()
        self.assertFalse(publishable)
        self.assertIn('PMC13348032', source)

    def test_seven_reasons_ranked(self):
        """Seven, best evidenced first, each with its own evidence line."""
        reasons = firstinterface.why_nobody_has_run_it()
        self.assertEqual(len(reasons), 7)
        self.assertEqual([r.rank for r in reasons], [1, 2, 3, 4, 5, 6, 7])
        for item in reasons:
            self.assertTrue(item.reason)
            self.assertTrue(item.evidence)
        self.assertIn('pocket', reasons[0].reason)

    def test_the_module_no_longer_says_the_experiment_is_unrun(self):
        """The original claim is gone from the file, not merely qualified."""
        with open('bitrate/firstinterface.py', encoding='utf-8') as handle:
            text = handle.read()
        self.assertNotIn('the experiment is possible and nobody', text)
        self.assertNotIn('reachable today and simply has not been run', text)
        self.assertIn('CORRECTED 2026-12-27', text)
        self.assertIn('THE ANSWER IS THAT SOMEBODY DID', text)

    def test_wilson_is_an_anchor(self):
        """The measured density joins the anchor table."""
        names = [a.name for a in firstinterface.ANCHORS]
        self.assertTrue(any('Wilson' in name for name in names))
