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

    def test_every_ordering_onward_from_d16_loses_activity(self):
        dips, loss = paths.orderings_from_d16_all_dip()
        self.assertTrue(dips)
        self.assertGreater(loss, 0.0)

    def test_a_dip_free_route_exists_and_is_marked_as_unobserved(self):
        exists, cost, standing = paths.dip_free_route_is_proposed()
        self.assertTrue(exists)
        self.assertEqual(cost, 8)
        self.assertIn('not observed', standing)

    def test_the_dip_free_route_costs_more_mutations(self):
        short, long_route = paths.shortest_route_costs_less_but_dips()
        self.assertLess(short, long_route)

    def test_the_overclaim_is_corrected_in_the_docstring_not_quietly_dropped(self):
        self.assertIn('CORRECTION', paths.__doc__)
        self.assertIn('TOO STRONG', paths.__doc__)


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

    def test_the_weinreich_body_is_now_read_at_source(self):
        self.assertTrue(paths.WEINREICH_READ_AT_SOURCE)
        self.assertIn('READ IN FULL 2026-12-27', paths.__doc__)
        self.assertNotIn('ABSTRACT ONLY', paths.__doc__)

    def test_the_effective_route_count_is_below_the_climbable_count(self):
        """ Climbable is not walked; two of eighteen carry half the density. """
        accessible, _ = paths.accessible_trajectories()
        self.assertEqual(18, accessible)
        self.assertEqual(2, paths.effective_route_count())
        self.assertEqual(4, paths.effective_route_count(correlated=False))
        self.assertLess(paths.effective_route_count(), accessible)

    def test_the_half_density_quote_is_in_the_docstring(self):
        self.assertIn('will follow just four', paths.__doc__)

    def test_most_individual_steps_are_uphill(self):
        """ The half of the result that runs against this repository. """
        uphill, total, step_share, path_share = \
            paths.steps_are_uphill_but_paths_are_not()
        self.assertEqual(59, uphill)
        self.assertEqual(80, total)
        self.assertGreater(step_share, 0.7)
        self.assertLess(path_share, 0.2)
        self.assertGreater(step_share, path_share)

    def test_table_two_rows_sum_to_the_background_count(self):
        """ Each mutation was tested on every one of the 16 backgrounds. """
        for row in paths.WEINREICH_TABLE_TWO:
            self.assertEqual(paths.BACKGROUNDS_PER_MUTATION,
                             row.positive + row.negative + row.negligible,
                             row.mutation)

    def test_independence_is_close_on_the_count_and_wrong_on_the_shape(self):
        """ Being nearly right about 15% is not being right about the landscape. """
        predicted, observed, (climbable, effective) = \
            paths.independence_would_have_been_close_and_still_wrong()
        self.assertLess(abs(predicted - observed), 0.1)
        self.assertGreater(predicted, observed)
        self.assertLess(effective, climbable / 5)

    def test_the_unconditionally_beneficial_mutation_is_recorded(self):
        """ G238S resists the module's own thesis and is kept anyway. """
        row, unconditional = paths.one_mutation_is_unconditionally_beneficial()
        self.assertEqual('G238S', row.mutation)
        self.assertTrue(unconditional)
        self.assertEqual(paths.BACKGROUNDS_PER_MUTATION, row.positive)

    def test_the_resistance_gain_is_recorded_as_a_real_improvement(self):
        """ 100,000-fold, measured, on an existing enzyme's existing job. """
        self.assertEqual(1.0e5, paths.RESISTANCE_FOLD_INCREASE)
        self.assertIn('beta-lactamase came from',
                      ' '.join(u.question for u in paths.ORIGINATION))

    def test_the_authors_own_opposite_conclusion_is_recorded(self):
        self.assertIn('reproducible and even', paths.__doc__)


if __name__ == '__main__':
    unittest.main()


class EpistasisTest(unittest.TestCase):
    """Table 6.4 of the thesis: context dependence, counted."""

    def test_every_mutation_has_a_complete_tally(self):
        for row in paths.epistasis_rows():
            self.assertGreater(row.increase + row.no_effect + row.decrease, 0)

    def test_both_classes_appear(self):
        self.assertEqual({row.cls for row in paths.epistasis_rows()}, {'ET', 'TD'})

    def test_filtering_by_mutation_returns_only_that_mutation(self):
        for row in paths.epistasis_rows('K76T'):
            self.assertEqual(row.mutation, 'K76T')

    def test_the_obligatory_mutation_never_reduced_transport(self):
        for row in paths.epistasis_rows('K76T'):
            self.assertEqual(row.decrease, 0)

    def test_the_most_context_dependent_mutation_is_i356t(self):
        worst = paths.most_context_dependent_mutation()
        self.assertEqual(worst.mutation, 'I356T')
        self.assertGreater(worst.decrease, worst.increase)

    def test_some_mutation_both_helped_and_hurt_depending_on_background(self):
        self.assertTrue(paths.effect_depends_on_background())

    def test_some_mutations_never_hurt_in_any_background(self):
        self.assertGreater(len(paths.never_harmful_mutations()), 0)

    def test_the_chimera_incompatibility_is_quoted_in_their_words(self):
        self.assertIn('NOT COMPATIBLE OR', paths.__doc__)


class OriginCountTest(unittest.TestCase):
    """How often resistance arose at all, and through what."""

    def test_resistance_arose_a_handful_of_times_worldwide(self):
        low, high = paths.independent_origins()
        self.assertLess(high, 10)
        self.assertEqual(high - low, 1)

    def test_every_origin_went_through_position_76(self):
        universal, scope = paths.every_origin_went_through_one_position()
        self.assertTrue(universal)
        self.assertIn('all', scope)

    def test_more_residues_are_polymorphic_than_any_haplotype_carries(self):
        self.assertGreater(paths.POLYMORPHIC_RESIDUES, paths.FIELD_HAPLOTYPE_RANGE[1])

    def test_the_fold_belongs_to_a_superfamily_that_predates_the_drug(self):
        family, superfamily, relatives = paths.the_fold_predates_the_drug()
        self.assertIn('CRT', family)
        self.assertIn('Transporter', superfamily)
        self.assertIn('bacterial', relatives)

    def test_the_thesis_is_cited_as_a_source(self):
        self.assertIn('thesis', paths.THESIS)
        self.assertIn('repurposing', paths.__doc__)
