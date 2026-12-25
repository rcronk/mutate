"""Tests for paths.py: route count, path accessibility, and what neither covers."""

import math
import unittest

from bitrate import paths
from bitrate import waiting


class QuantityTest(unittest.TestCase):
    """The two quantities this module exists to keep apart."""

    def test_the_two_quantities_are_not_the_same_thing(self):
        self.assertTrue(paths.quantities_are_distinct())

    def test_there_are_exactly_two_quantities(self):
        self.assertEqual(len(paths.QUANTITIES), 2)

    def test_every_finding_names_one_of_them(self):
        for row in paths.findings():
            self.assertIn(row.quantity, paths.QUANTITIES)

    def test_filtering_by_quantity_returns_only_that_quantity(self):
        for quantity in paths.QUANTITIES:
            for row in paths.findings(quantity):
                self.assertEqual(row.quantity, quantity)

    def test_both_quantities_have_at_least_one_measured_row(self):
        for quantity in paths.QUANTITIES:
            self.assertGreater(len(paths.findings(quantity)), 0)

    def test_an_unknown_quantity_is_refused_rather_than_answered(self):
        with self.assertRaises(ValueError):
            paths.findings('how hard it looks')

    def test_every_finding_cites_a_source(self):
        for row in paths.findings():
            self.assertIn(row.source, (paths.SUMMERS, paths.WEINREICH))


class RouteCountTest(unittest.TestCase):
    """Summers et al. counted the routes, and the count is small."""

    def test_the_measured_route_count_is_two(self):
        self.assertEqual(paths.measured_route_count(), 2)

    def test_the_two_routes_are_not_independent(self):
        shared, mutation, _ = paths.routes_share_an_obligatory_mutation()
        self.assertTrue(shared)
        self.assertEqual(mutation, 'K76T')

    def test_two_mutations_are_needed_before_anything_works(self):
        self.assertEqual(paths.MUTATIONS_FOR_LOW_ACTIVITY, 2)

    def test_full_activity_needs_fewer_mutations_than_the_haplotype_carries(self):
        self.assertLess(paths.MUTATIONS_FOR_FULL_ACTIVITY, paths.MUTATIONS_IN_DD2_HAPLOTYPE)

    def test_field_haplotypes_carry_more_than_the_working_minimum(self):
        low, high = paths.FIELD_HAPLOTYPE_RANGE
        self.assertGreaterEqual(low, paths.MUTATIONS_FOR_FULL_ACTIVITY)
        self.assertGreater(high, low)

    def test_the_two_solutions_do_not_combine_into_a_better_one(self):
        self.assertFalse(paths.solutions_combine())

    def test_no_chimera_came_out_between_the_parents(self):
        rows = [r for r in paths.findings() if 'hybrids' in r.claim]
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0].value, 0.0)

    def test_the_variant_count_is_recorded_as_a_floor(self):
        self.assertGreaterEqual(paths.VARIANTS_ASSAYED, 100)
        self.assertGreater(paths.VARIANTS_ASSAYED, paths.CHIMERAS_ASSAYED)


class AccessibilityTest(unittest.TestCase):
    """Weinreich et al. enumerated the orderings, and most are closed."""

    def test_the_enumeration_covers_every_ordering_of_five_mutations(self):
        self.assertEqual(paths.TRAJECTORIES_TOTAL, math.factorial(paths.MUTATIONS_ENUMERATED))

    def test_most_trajectories_are_inaccessible(self):
        accessible, total = paths.accessible_trajectories()
        self.assertLess(accessible, total / 2)

    def test_eighteen_of_one_hundred_twenty_remain(self):
        self.assertEqual(paths.accessible_trajectories(), (18, 120))

    def test_the_accessible_fraction_is_under_a_fifth(self):
        self.assertLess(paths.accessibility_fraction(), 0.2)

    def test_every_ordering_to_the_full_haplotype_loses_activity(self):
        dips, loss = paths.every_order_dips()
        self.assertTrue(dips)
        self.assertGreater(loss, 0.0)


class AssayTest(unittest.TestCase):
    """What the oocyte measurement is worth against living parasites."""

    def test_the_proxy_tracks_resistance_in_parasites(self):
        validated, values = paths.proxy_is_validated()
        self.assertTrue(validated)
        self.assertEqual(len(values), 3)

    def test_all_three_correlations_are_strong(self):
        for value in paths.PROXY_R_SQUARED:
            self.assertGreater(value, 0.8)
            self.assertLessEqual(value, 1.0)


class DivisorTest(unittest.TestCase):
    """The comparison against waiting.py's assumed k."""

    def test_the_assumed_divisor_dwarfs_the_measured_route_count(self):
        low, high = paths.gap_against_assumed_k()
        self.assertGreater(low, 1e4)
        self.assertGreater(high, low)

    def test_dividing_by_the_measured_count_leaves_a_hundred_million_years(self):
        self.assertGreater(paths.waiting_time_at_measured_k(), 1e8)

    def test_the_assumed_divisor_matches_the_waiting_module(self):
        self.assertEqual(paths.ASSUMED_K, waiting.target_count())

    def test_the_prespecified_figure_matches_the_waiting_module(self):
        self.assertEqual(paths.HUMAN_ONE_PAIR_YEARS, waiting.HUMAN_ONE_PAIR_YEARS)


class OriginationTest(unittest.TestCase):
    """The elephant: neither paper measures where the protein came from."""

    def test_origination_is_recorded_as_unaddressed(self):
        self.assertGreater(len(paths.origination_is_not_addressed()), 0)

    def test_both_papers_have_an_unaddressed_origination_question(self):
        self.assertEqual(len(paths.origination_is_not_addressed()), 2)

    def test_every_unaddressed_question_carries_its_reason(self):
        for row in paths.origination_is_not_addressed():
            self.assertTrue(row.question)
            self.assertGreater(len(row.why), 40)

    def test_both_cases_start_from_a_protein_that_already_works(self):
        self.assertTrue(paths.both_cases_start_from_a_working_protein())

    def test_the_summary_sentence_says_connection_points_not_origination(self):
        said = paths.what_is_measured_here()
        self.assertIn('already there', said)
        self.assertIn('not the origination', said)

    def test_the_docstring_names_the_elephant_rather_than_implying_it(self):
        self.assertIn('THE ELEPHANT', paths.__doc__)
        self.assertIn('REWIRING CONNECTION POINTS', paths.__doc__)

    def test_the_weinreich_body_is_marked_as_not_obtained(self):
        self.assertIn('ABSTRACT ONLY', paths.__doc__)

    def test_the_authors_own_opposite_conclusion_is_recorded(self):
        self.assertIn('reproducible and even', paths.__doc__)


if __name__ == '__main__':
    unittest.main()
