"""Tests for denovo.py: the birth funnel, and outcomes versus routes."""

import unittest

from bitrate import denovo


class FunnelTest(unittest.TestCase):
    """Transcribed, translated, characterised, and the attrition between them."""

    def test_the_funnel_narrows_at_every_stage(self):
        counts = [stage.count for stage in denovo.funnel()]
        self.assertEqual(counts, sorted(counts, reverse=True))

    def test_every_stage_names_the_evidence_it_rests_on(self):
        for stage in denovo.funnel():
            self.assertGreater(len(stage.evidence), 20)

    def test_fewer_than_half_of_transcripts_show_translation(self):
        self.assertLess(denovo.attrition(), 0.5)

    def test_only_one_case_carries_an_experiment(self):
        characterised = [s for s in denovo.funnel() if s.stage == 'characterised']
        self.assertEqual(len(characterised), 1)
        self.assertEqual(characterised[0].count, 1)

    def test_the_quoted_number_is_the_widest_stage(self):
        self.assertEqual(denovo.funnel()[0].count, denovo.TRANSCRIBED)

    def test_more_proteins_than_translated_transcripts(self):
        self.assertGreater(denovo.PROTEINS, denovo.TRANSLATED)


class ShareTest(unittest.TestCase):
    """Their two published fractions, both carried."""

    def test_the_strict_fraction_is_about_four_percent(self):
        self.assertAlmostEqual(denovo.fraction_of_expressed_genes(), 0.044, places=3)

    def test_dropping_the_cutoff_raises_the_fraction(self):
        self.assertGreater(denovo.fraction_of_expressed_genes(strict=False),
                           denovo.fraction_of_expressed_genes())

    def test_the_loose_fraction_is_about_six_percent(self):
        self.assertAlmostEqual(denovo.fraction_of_expressed_genes(strict=False), 0.062,
                               places=3)

    def test_the_rate_is_about_ten_transcripts_a_million_years(self):
        self.assertAlmostEqual(denovo.birth_rate_per_million_years(), 10.65, places=2)


class RawMaterialTest(unittest.TestCase):
    """Their finding: the sequence was already there, on the other strand."""

    def test_the_raw_material_was_not_unused_sequence(self):
        constrained, reason = denovo.raw_material_was_not_free_sequence()
        self.assertTrue(constrained)
        self.assertIn('antisense', reason)

    def test_their_co_evolution_conclusion_is_carried(self):
        _, reason = denovo.raw_material_was_not_free_sequence()
        self.assertIn('co-evolve', reason)

    def test_the_finding_is_attributed_to_them_not_to_us(self):
        self.assertIn('it is theirs, not mine', denovo.__doc__)


class NewPartTest(unittest.TestCase):
    """AUA1 clears the new-part rung, and the repository says so plainly."""

    def test_the_new_part_claim_was_withdrawn_after_checking_the_methods(self):
        self.assertFalse(denovo.construction_is_real_here())

    def test_their_criterion_is_absent_homology_not_demonstrated_origination(self):
        cutoff, basis = denovo.de_novo_status_rests_on_absent_homology()
        self.assertEqual(cutoff, 0.05)
        self.assertIn('syntenic', basis)
        self.assertIn('DNA is present', basis)

    def test_no_mutation_was_identified(self):
        self.assertTrue(denovo.no_mutation_was_identified())

    def test_the_sequence_overlapped_a_gene_already_under_selection(self):
        overlaps, why = denovo.the_sequence_was_already_under_selection()
        self.assertEqual(overlaps, 'WWM1')
        self.assertIn('maintained for that gene', why)

    def test_de_novo_orfs_score_far_below_conserved_genes_as_coding(self):
        conserved, de_novo, lower = denovo.de_novo_orfs_barely_look_coding()
        self.assertGreater(conserved, de_novo)
        self.assertLess(lower, 0.0)

    def test_newly_detected_is_not_separated_from_newly_arisen(self):
        unresolved, reason = denovo.newly_detected_is_not_separated_from_newly_arisen()
        self.assertTrue(unresolved)
        self.assertIn('newly detected', reason)

    def test_the_bar_for_the_new_part_rung_is_stated_so_it_cannot_move(self):
        requirement = denovo.what_would_earn_the_new_part_rung()
        self.assertIn('ancestral sequence reconstruction', requirement)
        self.assertIn('substitutions', requirement)

    def test_the_correction_is_recorded_rather_than_quietly_applied(self):
        self.assertIn('CORRECTION', denovo.__doc__)
        self.assertIn('That was WRONG', denovo.__doc__)

    def test_yona_is_named_as_the_case_that_still_clears_the_bar(self):
        self.assertIn('Yona 2018 still', denovo.__doc__)

    def test_the_one_experiment_is_an_inactivation(self):
        _, experiment, _ = denovo.a_new_part_with_an_experiment()
        self.assertIn('inactivation', experiment)

    def test_the_new_protein_is_short(self):
        length, _, _ = denovo.a_new_part_with_an_experiment()
        self.assertLess(length, 100)

    def test_it_overlaps_an_existing_gene(self):
        _, _, overlap = denovo.a_new_part_with_an_experiment()
        self.assertIn('opposite strand', overlap)

    def test_the_smallest_named_protein_is_smaller_still(self):
        self.assertLess(denovo.MIN3_LENGTH_AA, denovo.AUA1_LENGTH_AA)

    def test_the_unknown_function_range_is_recorded_in_amino_acids(self):
        low, high = denovo.UNKNOWN_FUNCTION_RANGE_AA
        self.assertLess(low, high)
        self.assertLess(high, denovo.AUA1_LENGTH_AA)


class OutcomesVersusRoutesTest(unittest.TestCase):
    """The distinction that leaves the original question open."""

    def test_outcomes_and_routes_are_different_quantities(self):
        outcomes, routes, _ = denovo.outcomes_are_not_routes()
        self.assertNotEqual(outcomes, routes)

    def test_both_quantities_are_declared(self):
        self.assertEqual(len(denovo.QUANTITIES), 2)

    def test_the_route_count_is_reported_as_still_missing(self):
        _, _, standing = denovo.outcomes_are_not_routes()
        self.assertIn('no paper read here', standing)

    def test_the_inference_is_marked_as_ours(self):
        self.assertIn('MINE', denovo.outcomes_are_not_routes.__doc__)

    def test_the_ceiling_claim_is_untouched_by_this_study(self):
        untouched, reason = denovo.interfaces_are_untouched()
        self.assertTrue(untouched)
        self.assertIn('top rung stays empty', reason)

    def test_the_switch_reading_is_stated_plainly(self):
        self.assertIn('a switch, not a construction', denovo.__doc__)


if __name__ == '__main__':
    unittest.main()


class Bsc4Test(unittest.TestCase):
    """BSC4 put to the stated bar, scored on each half rather than waved through."""

    def test_the_bar_has_two_halves(self):
        self.assertEqual(len(denovo.bar_components()), 2)

    def test_the_scorecard_covers_every_half_of_the_bar(self):
        self.assertEqual(set(denovo.bsc4_scorecard()), set(denovo.bar_components()))

    def test_orf_absence_is_established_by_genome_comparison(self):
        passed, why = denovo.bsc4_scorecard()[denovo.ORF_ABSENT]
        self.assertTrue(passed)
        self.assertIn('sequenced genomes', why)

    def test_the_creating_substitutions_are_not_identified(self):
        passed, why = denovo.bsc4_scorecard()[denovo.SUBSTITUTIONS_NAMED]
        self.assertFalse(passed)
        self.assertIn('does not enumerate', why)

    def test_bsc4_clears_exactly_half_the_bar(self):
        cleared, met, total = denovo.bsc4_clears_the_bar()
        self.assertFalse(cleared)
        self.assertEqual((met, total), (1, 2))

    def test_the_ancestral_sequence_was_already_transcribed(self):
        transcribed, quote = denovo.bsc4_ancestor_was_already_transcribed()
        self.assertTrue(transcribed)
        self.assertIn('previously expressed noncoding sequence', quote)

    def test_the_published_challenge_is_recorded_as_weak_on_this_gene(self):
        weak, standing = denovo.bsc4_challenge_is_weak_on_this_gene()
        self.assertTrue(weak)
        self.assertIn('contested, not refuted', standing)

    def test_the_challenge_concession_is_quoted_against_itself(self):
        said = denovo.bsc4_challenge_is_weak_on_this_gene.__doc__
        self.assertIn('threshold for significance', said)
        self.assertIn('supporting its de novo status', said)

    def test_synthetic_lethality_does_not_settle_the_rung(self):
        partners, why = denovo.bsc4_rung_is_unresolved()
        self.assertEqual(partners, ('DUN1', 'RPN4'))
        self.assertIn('does not establish that anything must dock', why)
