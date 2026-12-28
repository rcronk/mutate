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
        self.assertEqual(0.0, fg.site_bits(1000.0, 1000.0))
        self.assertEqual(0.0, fg.site_bits(900.0, 1000.0))

    def test_doubling_the_surface_adds_one_bit(self):
        """ Patches scale with area. """
        self.assertAlmostEqual(1.0, fg.site_bits(2000.0, 1000.0))
        self.assertAlmostEqual(2.0, fg.site_bits(4000.0, 1000.0))

    def test_register_tightens_logarithmically(self):
        """ Halving the tolerance adds one bit. """
        self.assertAlmostEqual(fg.register_bits(10.0) - fg.register_bits(20.0), 1.0)

    def test_register_of_a_full_half_turn_is_free(self):
        """ A tolerance of 180 degrees constrains nothing. """
        self.assertAlmostEqual(0.0, fg.register_bits(180.0))

    def test_placement_counts_both_partners(self):
        """ The patch must be chosen on A and on B. """
        both = fg.placement_bits(16000.0, 1000.0, 180.0)
        self.assertAlmostEqual(2 * fg.site_bits(16000.0, 1000.0), both)

    def test_placement_range_is_single_digit_to_low_double(self):
        """ The headline: roughly 6 to 14 bits. """
        low, high = fg.placement_range()
        self.assertAlmostEqual(5.9, low, places=1)
        self.assertAlmostEqual(14.1, high, places=1)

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
        combined = fg.placement_bits(15000.0, 1500.0, tol)
        self.assertNotAlmostEqual(
            combined, fg.placement_bits(15000.0, 1500.0, tol)
            + fg.free_body_orientation_bits(tol))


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
        self.assertEqual(3, tightest)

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

    def test_the_areas_are_marked_unsourced(self):
        """ No measured interface area has been read here. """
        self.assertFalse(fg.AREAS_ARE_SOURCED)

    def test_the_unsettled_list_names_the_areas(self):
        """ The weakest input is named first. """
        self.assertIn('AREAS_ARE_SOURCED is False', fg.what_this_does_not_settle()[0])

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


if __name__ == '__main__':
    unittest.main()
