""" test_fitgeometry.py - tests for the 3D-fit decomposition. """

import math
import unittest

from bitrate import fitgeometry as fg
from bitrate import scale


class TermTest(unittest.TestCase):
    """ The four terms and where each already sits. """

    def test_every_term_says_where_it_sits(self):
        """ No term is left unclassified. """
        places = (fg.IN_OUR_NUMBER, fg.IN_A_SEQUENCE_FIGURE, fg.IN_BOTH,
                  fg.IN_NEITHER, fg.NOT_A_PROBABILITY)
        for term in fg.TERMS:
            self.assertIn(term.where, places, term.name)

    def test_affinity_is_the_only_term_our_number_covers(self):
        """ scale.py's 19.9-33.2 bits prices one of the five. """
        covered = [t for t in fg.TERMS if t.where == fg.IN_OUR_NUMBER]
        self.assertEqual(['affinity'], [t.name for t in covered])

    def test_two_terms_are_in_neither_figure(self):
        """ Placement and exclusion are the genuine gaps. """
        self.assertEqual({'placement', 'exclusion'}, {t.name for t in fg.UNPRICED})

    def test_shape_is_in_both_not_in_neither(self):
        """ The shape term is double-priced, not missing. """
        shape = next(t for t in fg.TERMS if t.name == 'shape')
        self.assertEqual(fg.IN_BOTH, shape.where)

    def test_the_objection_holds_in_part(self):
        """ Two terms missing, one small, one potentially large. """
        missing, small, large = fg.the_objection_holds_in_part()
        self.assertEqual(2, len(missing))
        self.assertEqual('placement', small.name)
        self.assertEqual('exclusion', large.name)


class PlacementTest(unittest.TestCase):
    """ The patch-and-register arithmetic. """

    def test_a_surface_holding_one_patch_costs_nothing(self):
        """ No choice, no bits. """
        self.assertEqual(0.0, fg.site_bits(1.0))
        self.assertEqual(0.0, fg.site_bits(0.5))

    def test_doubling_the_patch_count_adds_one_bit(self):
        """ Bits are the log of the alternatives. """
        self.assertAlmostEqual(1.0, fg.site_bits(2.0))
        self.assertAlmostEqual(2.0, fg.site_bits(4.0))

    def test_register_tightens_logarithmically(self):
        """ Halving the tolerance adds one bit. """
        self.assertAlmostEqual(fg.register_bits(10.0) - fg.register_bits(20.0), 1.0)

    def test_register_of_a_full_half_turn_is_free(self):
        """ A tolerance of 180 degrees constrains nothing. """
        self.assertAlmostEqual(0.0, fg.register_bits(180.0))

    def test_placement_counts_both_partners(self):
        """ The patch must be chosen on A and on B. """
        both = fg.placement_bits(16.0, 180.0)
        self.assertAlmostEqual(2 * fg.site_bits(16.0), both)

    def test_placement_range_on_the_measured_patch_count(self):
        """ The headline: 7.8 to 11.3 bits, from Janin's 6-12 patches. """
        low, high = fg.placement_range()
        self.assertAlmostEqual(7.8, low, places=1)
        self.assertAlmostEqual(11.3, high, places=1)

    def test_placement_is_smaller_than_affinity(self):
        """ Against the objection: placing a part costs less than sticking it. """
        smaller, place, affinity = fg.placement_is_small_against_affinity()
        self.assertTrue(smaller)
        self.assertLess(place, affinity)
        self.assertEqual(min(scale.BITS_PER_FIT), affinity)

    def test_free_body_orientation_matches_the_so3_measure(self):
        """ (t - sin t) / pi, computed independently here. """
        t = math.radians(20.0)
        expected = -math.log2((t - math.sin(t)) / math.pi)
        self.assertAlmostEqual(expected, fg.free_body_orientation_bits(20.0))

    def test_the_orientation_bound_is_not_added_to_placement(self):
        """ Choosing both patches already fixes two rotational degrees. """
        tol = fg.REGISTER_TOLERANCE_RANGE[0]
        combined = fg.placement_bits(12.0, tol)
        self.assertNotAlmostEqual(
            combined, combined + fg.free_body_orientation_bits(tol))


class ExclusionTest(unittest.TestCase):
    """ The cost of not binding the wrong partners. """

    def test_no_partners_costs_nothing(self):
        """ Nothing to avoid. """
        self.assertEqual(0.0, fg.exclusion_bits(0, 1e-3))

    def test_a_zero_rate_costs_nothing(self):
        """ Nothing sticks, nothing to pay. """
        self.assertEqual(0.0, fg.exclusion_bits(2000, 0.0))

    def test_certain_binding_is_impossible_to_avoid(self):
        """ A rate of one leaves no escape. """
        self.assertEqual(float('inf'), fg.exclusion_bits(2000, 1.0))

    def test_exclusion_is_free_at_the_densities_we_hold(self):
        """ At one in a million, avoiding 2000 proteins is under a hundredth of a bit. """
        self.assertLess(fg.exclusion_bits(2000, 1e-6), 0.01)

    def test_exclusion_breaks_the_budget_at_a_sticky_rate(self):
        """ The knife-edge: a 10% rate costs more than the whole budget. """
        self.assertGreater(fg.exclusion_bits(2000, 0.1), fg.weakest.budget_bits())

    def test_exclusion_is_monotonic_in_the_rate(self):
        """ Stickier is always dearer. """
        rows = fg.exclusion_is_rate_limited()
        self.assertEqual(sorted(b for _, b in rows), [b for _, b in rows])

    def test_the_rate_is_the_whole_question(self):
        """ Five orders of magnitude in the rate span free to budget-breaking. """
        rows = dict(fg.exclusion_is_rate_limited())
        self.assertLess(rows[1e-6], 1.0)
        self.assertGreater(rows[1e-1], 100.0)


class CapTest(unittest.TestCase):
    """ The surface budget. """

    def test_the_cap_is_a_floor_division(self):
        """ Three 2500-square-angstrom contacts on an 8000-square-angstrom surface. """
        self.assertEqual(3, fg.surface_cap(8000.0, 2500.0))

    def test_each_fit_has_two_ends(self):
        """ A fit is shared between two parts. """
        self.assertAlmostEqual(2.0, fg.interface_ends_per_part(10, 10))

    def test_the_flagellum_core_is_inside_the_tightest_cap(self):
        """ Against the objection again: under two ends per part. """
        inside, mean, tightest = fg.the_cap_does_not_bite_on_average()
        self.assertTrue(inside)
        self.assertLess(mean, 2.0)
        self.assertEqual(6.0, tightest)

    def test_the_cap_uses_the_flagellum_count_from_scale(self):
        """ No new parts count is invented here. """
        _, mean, _ = fg.the_cap_does_not_bite_on_average()
        self.assertAlmostEqual(2.0 * scale.FITS[0][1] / 24, mean)

    def test_the_cap_is_not_a_probability(self):
        """ It is classified as a cap, not a cost. """
        cap = next(t for t in fg.TERMS if t.name == 'surface budget')
        self.assertEqual(fg.NOT_A_PROBABILITY, cap.where)


class DoubleCountTest(unittest.TestCase):
    """ The guard against multiplying incompatible pricings. """

    def test_a_sequence_figure_may_not_take_a_geometry_factor(self):
        """ The sequence already determines the structure. """
        allowed, reason = fg.may_be_multiplied(fg.SEQUENCE_FIGURE, fg.GEOMETRY_FACTOR)
        self.assertFalse(allowed)
        self.assertIn('twice', reason)

    def test_the_refusal_is_symmetric(self):
        """ Order of the two factors does not matter. """
        self.assertEqual(fg.may_be_multiplied(fg.GEOMETRY_FACTOR, fg.SEQUENCE_FIGURE),
                         fg.may_be_multiplied(fg.SEQUENCE_FIGURE, fg.GEOMETRY_FACTOR))

    def test_the_two_pricings_are_alternatives_not_factors(self):
        """ Binder density and whole-sequence price the same object. """
        allowed, reason = fg.may_be_multiplied(fg.SEQUENCE_FIGURE, fg.BINDING_FIGURE)
        self.assertFalse(allowed)
        self.assertIn('alternatives', reason)

    def test_an_unlisted_pair_is_permitted(self):
        """ The guard refuses named pairs, it does not refuse everything. """
        allowed, reason = fg.may_be_multiplied(fg.BINDING_FIGURE, 'a trials count')
        self.assertTrue(allowed)
        self.assertIsNone(reason)

    def test_ten_to_the_seventyseven_already_clears_the_budget(self):
        """ Geometry cannot decide a case that is already decided. """
        over, slack = fg.geometry_cannot_rescue_an_estimate()
        self.assertTrue(over)
        self.assertGreater(slack, 130.0)

    def test_the_figure_is_the_log_of_ten_to_the_seventyseven(self):
        """ 255.8 bits is where one in 10^77 lands. """
        self.assertAlmostEqual(255.8, math.log2(1e77), places=1)

    def test_a_small_figure_does_not_clear_the_budget(self):
        """ Negative control. """
        over, slack = fg.geometry_cannot_rescue_an_estimate(bits=40.0)
        self.assertFalse(over)
        self.assertLess(slack, 0.0)


class HonestyTest(unittest.TestCase):
    """ What the module admits. """

    def test_the_patch_count_is_sourced_and_the_register_is_not(self):
        """ One input is measured, the other is an assumption, and both say so. """
        self.assertTrue(fg.PATCHES_ARE_SOURCED)
        self.assertFalse(fg.REGISTER_IS_SOURCED)

    def test_the_unsettled_list_names_the_register(self):
        """ The weakest input is named first. """
        self.assertIn('REGISTER_IS_SOURCED is False', fg.what_this_does_not_settle()[0])

    def test_a_moving_contact_is_admitted_unpriced(self):
        """ The rotor bearing is not covered by anything in the repository. """
        joined = ' '.join(fg.what_this_does_not_settle())
        self.assertIn('MOVING', joined)

    def test_the_hub_subunit_is_admitted_uncovered(self):
        """ The cap is a per-part average. """
        joined = ' '.join(fg.what_this_does_not_settle())
        self.assertIn('hub subunit', joined)

    def test_the_module_concedes_the_objection_in_part(self):
        """ Two of five terms really are missing from our number. """
        missing, _, _ = fg.the_objection_holds_in_part()
        self.assertTrue(missing)


class ExclusionEvidenceTest(unittest.TestCase):
    """ The measured answer to the knife-edge. """

    def test_every_exclusion_quote_is_verified(self):
        """ Nothing here rests on a subagent summary. """
        self.assertEqual(len(fg.EXCLUSION_QUOTES), len(fg.verified_exclusion_quotes()))

    def test_every_exclusion_quote_has_a_url_and_a_locator(self):
        """ The pointer is the point. """
        for quote in fg.EXCLUSION_QUOTES:
            self.assertTrue(quote.url.startswith('https://'), quote.source)
            self.assertTrue(quote.locator, quote.source)

    def test_the_measured_rate_comes_from_two_unselected_proteomes(self):
        """ 1,583 interactions across 7,240 by 3,778 pairs. """
        self.assertAlmostEqual(1583 / (7240 * 3778), fg.measured_spurious_rate())

    def test_the_measured_rate_is_about_six_in_a_hundred_thousand(self):
        """ The one empirical handle on spurious binding. """
        self.assertLess(fg.measured_spurious_rate(), 1e-4)
        self.assertGreater(fg.measured_spurious_rate(), 1e-5)

    def test_the_knife_edge_resolves_against_the_objection(self):
        """ A fraction of a bit, not 29 and not 304. """
        cheap, bits, budget = fg.the_knife_edge_resolves_against_the_objection()
        self.assertTrue(cheap)
        self.assertLess(bits, 1.0)
        self.assertGreater(budget, 100.0)

    def test_the_measured_rate_is_a_floor_not_a_ceiling(self):
        """ Two-hybrid false negatives mean the true rate is at least this. """
        self.assertIn('floor on the rate', fg.measured_spurious_rate.__doc__)

    def test_cells_tolerate_rather_than_exclude(self):
        """ 22% of free yeast cytoplasmic protein sits in non-functional complexes. """
        fraction, quote, caveat = fg.cells_tolerate_rather_than_exclude()
        self.assertAlmostEqual(0.22, fraction)
        self.assertIn('22%', quote.text)
        self.assertIn('systematically disrupt', caveat.text)

    def test_the_burden_has_never_been_directly_measured(self):
        """ The authors of the best estimate say so themselves. """
        self.assertIn('inferred', fg.NEVER_DIRECTLY_MEASURED.locator)

    def test_the_register_requirement_is_standard_in_the_field(self):
        """ Not an invention of this repository. """
        quote = fg.the_register_requirement_is_not_ours()
        self.assertIn('rotated or translated interfaces', quote.text)

    def test_the_asymmetry_is_recorded(self):
        """ N functional against almost N-squared nonfunctional opportunities. """
        self.assertIn('almost N 2 nonspecific', fg.THE_ASYMMETRY.text)

    def test_the_superscript_artifact_is_explained(self):
        """ "N 2" is PMC markup, not the published form. """
        self.assertIn('N-squared', fg.THE_ASYMMETRY.locator)

    def test_exclusion_at_the_measured_rate_scales_with_partners(self):
        """ Twice the partners, twice the bits, at a small rate. """
        self.assertAlmostEqual(2 * fg.exclusion_at_the_measured_rate(1000),
                               fg.exclusion_at_the_measured_rate(2000), places=4)


if __name__ == '__main__':
    unittest.main()
