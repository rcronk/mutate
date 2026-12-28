""" test_bearing.py - tests for pricing a turning contact. """

import math
import unittest

from bitrate import bearing
from bitrate import scale
from bitrate import weakest


class SurfaceTest(unittest.TestCase):
    """ The blind-search cost of a rotationally invariant surface. """

    def test_one_angle_costs_nothing(self):
        """ With a single angular sample there is nothing to agree with. """
        self.assertEqual(0.0, bearing.surface_of_revolution_bits(8, 1, 10))

    def test_cost_grows_with_angles(self):
        """ Every extra angle must match the reference profile. """
        self.assertLess(bearing.surface_of_revolution_bits(8, 8, 5),
                        bearing.surface_of_revolution_bits(8, 16, 5))

    def test_cost_grows_with_rings(self):
        """ A longer bearing has more profile to match. """
        self.assertLess(bearing.surface_of_revolution_bits(8, 12, 5),
                        bearing.surface_of_revolution_bits(8, 12, 10))

    def test_the_formula_is_the_stated_one(self):
        """ K * (M - 1) * log2(A), computed independently here. """
        self.assertAlmostEqual(10 * 11 * math.log2(8),
                               bearing.surface_of_revolution_bits(8, 12, 10))

    def test_the_table_covers_every_combination(self):
        """ Two level counts, three angle counts, two ring counts. """
        self.assertEqual(len(bearing.LEVELS) * len(bearing.ANGLES) * len(bearing.RINGS),
                         len(bearing.pricing_table()))


class ObjectionTest(unittest.TestCase):
    """ The objection, scored on its own terms. """

    def test_most_of_the_range_breaks_the_budget(self):
        """ The first term in the project that comes down for the objection. """
        breaking, rows, budget = bearing.blind_search_breaks_the_budget()
        self.assertGreater(len(breaking), len(rows) / 2)
        self.assertGreater(budget, 100.0)

    def test_the_budget_is_the_repository_budget(self):
        """ No new budget invented for this comparison. """
        _, _, budget = bearing.blind_search_breaks_the_budget()
        self.assertAlmostEqual(weakest.budget_bits(), budget)

    def test_a_turning_contact_costs_more_than_a_static_one(self):
        """ The objection's central claim, and it holds. """
        cheapest = min(r.bits for r in bearing.pricing_table())
        self.assertGreater(cheapest, max(scale.BITS_PER_FIT))

    def test_a_tiny_budget_breaks_everything(self):
        """ Negative control on the budget argument. """
        breaking, rows, _ = bearing.blind_search_breaks_the_budget(cells=1e3)
        self.assertEqual(len(rows), len(breaking))


class SymmetryTest(unittest.TestCase):
    """ The collapse, and the prediction that follows. """

    def test_a_symmetric_ring_costs_one_fit(self):
        """ The self-interface, and the symmetry comes free. """
        self.assertEqual(min(scale.BITS_PER_FIT), bearing.symmetric_ring_bits())

    def test_symmetry_saves_hundreds_of_bits(self):
        """ 330 bits down to 19.9 at the midpoint of the range. """
        blind, symmetric, saved = bearing.symmetry_discount()
        self.assertGreater(saved, 100.0)
        self.assertAlmostEqual(blind - symmetric, saved)

    def test_an_asymmetric_ring_scales_with_its_parts(self):
        """ n distinct parts, n fits. """
        self.assertAlmostEqual(2 * bearing.asymmetric_ring_bits(5),
                               bearing.asymmetric_ring_bits(10))

    def test_every_asymmetric_ring_is_unaffordable(self):
        """ The prediction: a bearing in this budget must be repeated copies. """
        forced, rows, budget = bearing.the_architecture_is_forced()
        self.assertTrue(forced)
        for parts, bits in rows:
            self.assertGreater(bits, budget, f'{parts} parts')

    def test_a_two_part_ring_would_be_affordable(self):
        """ Negative control: the prediction is about large rings, not all rings. """
        forced, _, _ = bearing.the_architecture_is_forced(sizes=(2,))
        self.assertFalse(forced)

    def test_the_clash_condition_is_free_under_symmetry(self):
        """ The sharpest form of the objection, answered. """
        self.assertIn('same configuration', bearing.clash_is_free_under_symmetry())


class TrackTest(unittest.TestCase):
    """ Periodic tracks and the walkers. """

    def test_repeats_divide_length_by_pitch(self):
        """ 10 micrometres at 8 nanometres. """
        self.assertAlmostEqual(1250.0, bearing.repeats(bearing.TRACKS[0]))

    def test_matching_one_repeat_is_one_fit(self):
        """ The track is periodic, so one site stands for all of them. """
        _, _, one, _ = bearing.periodic_track_discount()
        self.assertEqual(min(scale.BITS_PER_FIT), one)

    def test_matching_every_repeat_would_be_absurd(self):
        """ The alternative nobody proposes, priced to show why. """
        _, independent, one, _ = bearing.periodic_track_discount()
        self.assertGreater(independent, 1000 * one)

    def test_naming_the_repeat_is_description_not_search(self):
        """ log2 of the repeat count, and it is small. """
        count, _, _, locator = bearing.periodic_track_discount()
        self.assertAlmostEqual(math.log2(count), locator)
        self.assertLess(locator, 11.0)


class HonestyTest(unittest.TestCase):
    """ What the module admits. """

    def test_the_rotor_stator_coupling_is_named_as_uncovered(self):
        """ Where the objection now lives. """
        self.assertIn('rotor-to-stator', bearing.what_symmetry_does_not_cover()[0])

    def test_the_self_interface_is_not_claimed_to_be_free(self):
        """ Symmetry is cheap given a self-binding subunit, not instead of one. """
        joined = ' '.join(bearing.what_symmetry_does_not_cover())
        self.assertIn('does not price that self-interface', joined)

    def test_no_tolerance_is_claimed_to_be_measured(self):
        """ The model prices invariance, not how invariant is enough. """
        joined = ' '.join(bearing.what_symmetry_does_not_cover())
        self.assertIn('Nothing here measures a tolerance', joined)

    def test_the_affinity_mobility_trade_is_admitted_unpriced(self):
        """ A surface can be invariant and still bind too tightly to turn. """
        joined = ' '.join(bearing.what_symmetry_does_not_cover())
        self.assertIn('bind too tightly to turn', joined)

    def test_the_model_parameters_are_marked_unmeasured(self):
        """ LEVELS, ANGLES and RINGS are a model. """
        self.assertIn('not measurements', bearing.what_this_does_not_settle()[0])

    def test_the_module_turns_its_own_objection_on_itself(self):
        """ Blind search is the wrong model here for the same reason as elsewhere. """
        joined = ' '.join(bearing.what_this_does_not_settle())
        self.assertIn('against our own number', joined)

    def test_the_structural_claim_is_marked_a_prediction(self):
        """ Nothing here asserts the structures without evidence attached. """
        joined = ' '.join(bearing.what_this_does_not_settle())
        self.assertIn('is a prediction here', joined)


if __name__ == '__main__':
    unittest.main()
