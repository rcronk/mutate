"""Tests for firstinterface.py, the specification of the missing experiment."""

import unittest

from bitrate import firstinterface
from bitrate import threshold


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
        """The uncomfortable answer: it is doable now and simply undone."""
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
