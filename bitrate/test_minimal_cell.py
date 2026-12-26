""" Tests for minimal_cell.py. """

import unittest

from bitrate import minimal_cell


class TestMinimalCell(unittest.TestCase):

    def test_census_counts_as_published(self):
        cells = {cell.name: cell for cell in minimal_cell.load()}
        self.assertEqual(452, cells['JCVI-syn3A'].proteins)
        self.assertEqual(91, cells['JCVI-syn3A'].unknown)
        self.assertEqual(271 + 113, cells['JCVI-syn3A essential or quasi-essential'].proteins)
        self.assertEqual(30 + 32, cells['JCVI-syn3A essential or quasi-essential'].unknown)
        self.assertIsNone(cells['Universal ancestor (conservative)'].unknown)

    def test_unknown_never_exceeds_total(self):
        for cell in minimal_cell.load():
            if cell.unknown is not None:
                self.assertLess(cell.unknown, cell.proteins)

    def test_stages_round_up(self):
        self.assertEqual(128, minimal_cell.stages(384, 3))
        self.assertEqual(129, minimal_cell.stages(385, 3))
        self.assertIsNone(minimal_cell.stages(384, 0))

    def test_years_per_stage(self):
        self.assertAlmostEqual(1e6, minimal_cell.years_per_stage(300, 3, 1e8))
        self.assertIsNone(minimal_cell.years_per_stage(300, 0, 1e8))

    def test_main_runs(self):
        self.assertEqual(0, minimal_cell.main())


class TestEnvironmentConditioning(unittest.TestCase):
    """The correction: no gene count is reported without what it was measured in."""

    def test_every_row_names_its_environment(self):
        self.assertTrue(minimal_cell.every_count_carries_its_environment())

    def test_the_engineered_rows_were_scored_in_rich_medium(self):
        for cell in minimal_cell.built_organisms():
            self.assertTrue(minimal_cell.is_laboratory_scored(cell))

    def test_the_inferred_rows_name_no_environment_at_all(self):
        for cell in minimal_cell.inferred_rather_than_measured():
            self.assertIn('not reconstructed', cell.environment)

    def test_the_smallest_floor_is_returned_with_its_condition(self):
        count, condition = minimal_cell.smallest_measured_floor()
        self.assertEqual(count, 438)
        self.assertIn('rich medium', condition)

    def test_no_floor_is_offered_for_a_cell_that_feeds_itself(self):
        figure, reason = minimal_cell.floor_for_a_cell_that_feeds_itself()
        self.assertIsNone(figure)
        self.assertIn('no count exists', reason)

    def test_the_medium_supplies_four_classes_of_small_molecule(self):
        self.assertEqual(len(minimal_cell.what_the_medium_supplies()), 4)

    def test_essentiality_cannot_be_claimed_without_an_environment(self):
        standalone, reason = minimal_cell.essentiality_is_environment_indexed()
        self.assertFalse(standalone)
        self.assertIn('untested environmental conditions', reason)

    def test_the_authors_own_hedge_is_carried_verbatim(self):
        said = minimal_cell.authors_own_description()
        self.assertIn('working approximation', said)
        self.assertIn('experimental organism', said)

    def test_the_correction_is_recorded_rather_than_quietly_applied(self):
        self.assertIn('CORRECTION', minimal_cell.__doc__)
        self.assertIn('IN THE LABORATORY', minimal_cell.__doc__)


class TestKinds(unittest.TestCase):
    """A built organism, a gene class and an inference are three different things."""

    def test_every_row_declares_one_of_the_three_kinds(self):
        for cell in minimal_cell.load():
            self.assertIn(cell.kind, minimal_cell.KINDS)

    def test_an_unknown_kind_is_refused(self):
        with self.assertRaises(ValueError):
            minimal_cell.of_kind('hoped for')

    def test_the_essential_gene_class_is_not_counted_as_a_cell(self):
        names = minimal_cell.gene_classes_were_never_built_as_cells()
        self.assertIn('JCVI-syn3A essential or quasi-essential', names)
        for cell in minimal_cell.built_organisms():
            self.assertNotIn('essential or quasi-essential', cell.name)

    def test_the_smallest_built_cell_is_larger_than_the_essential_gene_class(self):
        count, _ = minimal_cell.smallest_measured_floor()
        gene_class = minimal_cell.of_kind(minimal_cell.GENE_CLASS)
        self.assertGreater(count, min(c.proteins for c in gene_class))

    def test_the_inferred_ancestor_dwarfs_the_engineered_floor(self):
        self.assertGreater(minimal_cell.engineered_floor_against_inferred_ancestor(), 5.0)


class TestEnvironmentEffect(unittest.TestCase):
    """Gislason et al. 2017: the same organism, the same method, three environments."""

    def test_a_defined_medium_needs_more_genes_than_broth(self):
        rich, minimal, _ = minimal_cell.environment_effect_measured()
        self.assertGreater(minimal, rich)

    def test_the_extra_requirement_is_a_third_again(self):
        self.assertGreater(minimal_cell.environment_effect_ratio(), 1.25)

    def test_the_extra_genes_are_biosynthesis_not_miscellany(self):
        categories = minimal_cell.what_the_extra_genes_do()
        self.assertIn('amino acid', categories)
        self.assertIn('purine', categories)

    def test_the_minimal_medium_specific_count_matches_the_difference_roughly(self):
        rich, minimal, extra = minimal_cell.environment_effect_measured()
        self.assertGreaterEqual(extra, minimal - rich)

    def test_the_two_published_counts_are_both_recorded(self):
        body, abstract = minimal_cell.counts_disagree_between_abstract_and_body()
        self.assertNotEqual(body, abstract)
        self.assertLess(abs(body - abstract), 10)

    def test_the_core_essential_set_is_smaller_than_every_condition(self):
        core, _ = minimal_cell.the_intersection_is_not_a_viable_genome()
        for count in (minimal_cell.ESSENTIAL_IN_RICH,
                      minimal_cell.ESSENTIAL_IN_MINIMAL,
                      minimal_cell.ESSENTIAL_IN_MICROOXIC):
            self.assertLess(core, count)

    def test_a_cell_with_only_the_core_set_could_not_grow_in_broth(self):
        _, shortfall = minimal_cell.the_intersection_is_not_a_viable_genome()
        self.assertGreater(shortfall, 0)

    def test_the_inference_is_marked_as_ours_not_theirs(self):
        self.assertIn('MINE, not theirs',
                      minimal_cell.the_intersection_is_not_a_viable_genome.__doc__)

    def test_the_burkholderia_rows_are_gene_classes_not_built_cells(self):
        for cell in minimal_cell.load():
            if 'cenocepacia' in cell.name:
                self.assertEqual(cell.kind, minimal_cell.GENE_CLASS)

    def test_the_syn3_figure_is_still_refused_rather_than_borrowed(self):
        figure, reason = minimal_cell.floor_for_a_cell_that_feeds_itself()
        self.assertIsNone(figure)
        self.assertIn('not transferable', reason)


if __name__ == '__main__':
    unittest.main()
