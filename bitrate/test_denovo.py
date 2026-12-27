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

    def test_the_bar_has_three_parts(self):
        self.assertEqual(len(denovo.bar_components()), 3)
        self.assertIn(denovo.FUNCTION_DEMONSTRATED, denovo.bar_components())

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

    def test_bsc4_clears_two_parts_of_three(self):
        cleared, met, total = denovo.bsc4_clears_the_bar()
        self.assertFalse(cleared)
        self.assertEqual((met, total), (2, 3))

    def test_the_part_bsc4_misses_is_the_substitutions(self):
        passed, _ = denovo.bsc4_scorecard()[denovo.SUBSTITUTIONS_NAMED]
        self.assertFalse(passed)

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


class TheSearchTest(unittest.TestCase):
    """The 2026-12-26 search for a case that names the creating substitutions."""

    def test_exactly_three_enablers_are_named(self):
        self.assertEqual(len(denovo.km_enablers()), 3)

    def test_each_gene_has_one_named_enabler(self):
        for gene in ('CLLU1', 'C22orf45', 'DNAH10OS'):
            self.assertEqual(len(denovo.km_enablers(gene)), 1)

    def test_every_named_enabler_only_removes_a_stop(self):
        only_stops, biggest = denovo.every_named_enabler_only_removes_a_stop()
        self.assertTrue(only_stops)
        self.assertEqual(biggest, 10)

    def test_the_named_changes_are_one_or_ten_bases(self):
        self.assertEqual(denovo.enabler_sizes_in_bases(), (1, 1, 10))

    def test_no_named_enabler_builds_a_protein(self):
        for row in denovo.km_enablers():
            self.assertIn(row.kind, (denovo.FRAMESHIFT, denovo.STOP_REMOVAL))

    def test_the_cllu1_enabler_is_shared_with_orangutan(self):
        species, why = denovo.cllu1_enabler_is_not_unique_to_humans()
        self.assertEqual(species, 'orangutan')
        self.assertIn('parallel mutation', why)

    def test_the_authors_found_no_constraint(self):
        constrained, why = denovo.km_found_no_constraint()
        self.assertFalse(constrained)
        self.assertIn('no selective sweep', why)

    def test_all_three_genes_are_annotated_noncoding_today(self):
        types, when = denovo.km_genes_are_annotated_noncoding_now()
        self.assertEqual(types, ('ncRNA', 'ncRNA', 'ncRNA'))
        self.assertEqual(when, '2026-12-26')

    def test_two_of_the_three_are_antisense_to_a_neighbour(self):
        antisense = [row for row in denovo.NCBI_NOW
                     if 'antisense' in row.designation or 'opposite strand' in row.designation]
        self.assertEqual(len(antisense), 2)

    def test_knowles_names_the_substitutions(self):
        passed, _ = denovo.km_scorecard()[denovo.SUBSTITUTIONS_NAMED]
        self.assertTrue(passed)

    def test_knowles_shows_the_orf_absent_in_the_ancestor(self):
        passed, _ = denovo.km_scorecard()[denovo.ORF_ABSENT]
        self.assertTrue(passed)

    def test_knowles_does_not_demonstrate_function(self):
        passed, _ = denovo.km_scorecard()[denovo.FUNCTION_DEMONSTRATED]
        self.assertFalse(passed)

    def test_knowles_clears_two_parts_of_three(self):
        cleared, met, total = denovo.km_clears_the_bar()
        self.assertFalse(cleared)
        self.assertEqual((met, total), (2, 3))

    def test_the_scorecard_covers_every_part_of_the_bar(self):
        self.assertEqual(set(denovo.km_scorecard()), set(denovo.bar_components()))

    def test_no_case_clears_the_whole_bar(self):
        nothing_clears, best, total = denovo.no_case_clears_all_three()
        self.assertTrue(nothing_clears)
        self.assertEqual((best, total), (2, 3))

    def test_the_two_best_cases_miss_different_parts(self):
        missed = denovo.the_halves_are_complementary()
        self.assertEqual(len(missed), 2)
        self.assertNotEqual(missed['BSC4'], missed['Knowles and McLysaght 2009'])

    def test_bsc4_misses_the_substitutions_and_knowles_misses_the_function(self):
        missed = denovo.the_halves_are_complementary()
        self.assertEqual(missed['BSC4'], (denovo.SUBSTITUTIONS_NAMED,))
        self.assertEqual(missed['Knowles and McLysaght 2009'], (denovo.FUNCTION_DEMONSTRATED,))

    def test_the_microprotein_control_nullifies_the_de_novo_link(self):
        total, with_phenotype, p_value = denovo.function_without_substitutions()
        self.assertEqual((total, with_phenotype), (155, 44))
        self.assertGreater(p_value, 0.9)

    def test_asr_gives_absence_at_scale_and_no_substitutions(self):
        unequivocal, cerevisiae_specific, ambiguous = denovo.orf_absence_at_scale()
        self.assertEqual((unequivocal, cerevisiae_specific), (49, 37))
        self.assertEqual(ambiguous, 0.25)

    def test_the_rung_bar_now_requires_a_demonstrated_function(self):
        self.assertIn('demonstrated function', denovo.what_would_earn_the_new_part_rung())


class WuIrwinZhangTest(unittest.TestCase):
    """The 60 claimed de novo human genes, checked against Ensembl on 2026-12-26."""

    def test_the_claim_is_sixty_genes(self):
        claimed, current, deleted = denovo.wu_claim()
        self.assertEqual(claimed, 60)
        self.assertEqual(current + deleted, claimed)

    def test_over_half_came_from_already_deleted_annotation(self):
        over_half, count, share = denovo.over_half_was_deleted_annotation_before_publication()
        self.assertTrue(over_half)
        self.assertEqual(count, 33)
        self.assertGreater(share, 0.5)

    def test_the_downloaded_tables_match_the_published_captions(self):
        self.assertTrue(denovo.wu_tables_match_their_captions())

    def test_the_stale_document_titles_are_recorded_and_not_used(self):
        self.assertEqual(denovo.WU_STALE_DOC_TITLES, (22, 52))
        self.assertNotEqual(sum(denovo.WU_STALE_DOC_TITLES), denovo.WU_CLAIMED)

    def test_the_current_annotation_accounts_for_all_sixty(self):
        self.assertEqual(sum(denovo.wu_current_annotation().values()), 60)

    def test_fifty_of_sixty_gene_models_are_retired(self):
        self.assertEqual(denovo.wu_current_annotation()['retired from Ensembl'], 50)

    def test_retirement_was_checked_against_renaming(self):
        replaced, history, what = denovo.retirement_is_removal_not_renaming()
        self.assertEqual((replaced, history), (1, 48))
        self.assertIn('conserved', what)

    def test_only_four_are_still_protein_coding(self):
        self.assertEqual(len(denovo.wu_survivors()), 4)
        self.assertEqual(denovo.wu_current_annotation()['still protein-coding'], 4)

    def test_every_survivor_now_has_orthologs_elsewhere(self):
        has_orthologs, fewest = denovo.every_survivor_now_has_orthologs()
        self.assertTrue(has_orthologs)
        self.assertGreater(fewest, 1)

    def test_three_survivors_have_a_chimpanzee_ortholog(self):
        with_chimp = [row for row in denovo.wu_survivors() if row.chimp]
        self.assertEqual(len(with_chimp), 3)

    def test_the_most_conserved_survivor_reaches_zebrafish(self):
        deepest = max(denovo.wu_survivors(), key=lambda row: row.species)
        self.assertEqual(deepest.symbol, 'KIRREL1')
        self.assertEqual(deepest.species, 189)

    def test_none_of_the_sixty_survives_its_own_definition(self):
        accounted, surviving = denovo.none_of_the_sixty_survives_as_claimed()
        self.assertTrue(accounted)
        self.assertEqual(surviving, 0)

    def test_they_name_a_disabler_class_and_not_a_mutation(self):
        named, what = denovo.wu_names_a_class_not_a_mutation()
        self.assertFalse(named)
        self.assertIn('class', what)

    def test_wu_clears_no_part_of_the_bar(self):
        cleared, met, total = denovo.wu_clears_the_bar()
        self.assertFalse(cleared)
        self.assertEqual((met, total), (0, 3))

    def test_the_scorecard_covers_every_part_of_the_bar(self):
        self.assertEqual(set(denovo.wu_scorecard()), set(denovo.bar_components()))

    def test_they_reported_the_erosion_of_the_earlier_three_themselves(self):
        genes, what = denovo.wu_corroborates_the_erosion_independently()
        self.assertEqual(genes, ('CLLU1', 'C22orf45', 'DNAH10OS'))
        self.assertIn('peptide support', what)

    def test_adding_wu_does_not_raise_the_best_score(self):
        _, best, total = denovo.no_case_clears_all_three()
        self.assertEqual((best, total), (2, 3))


class RetiredLociTranscriptionTest(unittest.TestCase):
    """Whether the 50 retired loci are still transcribed, answered 2026-12-26."""

    def test_the_retired_loci_are_still_transcribed(self):
        still, loci, clones = denovo.retired_loci_are_still_transcribed()
        self.assertTrue(still)
        self.assertEqual((loci, clones), (47, 74))

    def test_every_cdna_clone_still_exists_in_genbank(self):
        self.assertEqual(denovo.CDNA_STILL_IN_GENBANK, denovo.CDNA_ACCESSIONS)

    def test_the_breakdown_accounts_for_every_linked_record(self):
        self.assertEqual(sum(denovo.what_the_transcription_is_called_now().values()),
                         denovo.LINKED_GENE_RECORDS)

    def test_no_linked_record_is_a_new_protein_coding_gene(self):
        counts = denovo.what_the_transcription_is_called_now()
        self.assertEqual(counts['noncoding RNA'], 12)
        self.assertEqual(counts['pseudogene'], 2)
        self.assertEqual(len(denovo.LINKED_CONSERVED_GENES), 8)

    def test_many_clones_map_to_no_gene_record_at_all(self):
        nothing, somewhere, total = denovo.clones_landing_in_nothing_at_all()
        self.assertEqual((nothing, somewhere), (33, 40))
        self.assertEqual(nothing + somewhere, total)

    def test_transcription_is_not_what_the_rung_asks_for(self):
        demonstrated, why = denovo.transcription_was_never_the_question()
        self.assertTrue(demonstrated)
        self.assertIn('not', why)


class AntisenseAgainTest(unittest.TestCase):
    """Half the surviving noncoding records are antisense, which is the recurring pattern."""

    def test_six_of_the_twelve_noncoding_records_are_antisense(self):
        self.assertEqual(len(denovo.LINKED_ANTISENSE), 6)
        self.assertEqual(len(set(denovo.LINKED_ANTISENSE)), 6)

    def test_one_of_them_is_a_gene_from_the_earlier_slice(self):
        self.assertIn('DNAH10OS', denovo.LINKED_ANTISENSE)


class TranslationTest(unittest.TestCase):
    """Whether the unannotated loci are translated, answered 2026-12-26."""

    def test_all_but_one_of_the_unannotated_loci_are_testable(self):
        loci, testable, peps = denovo.unannotated_loci_peptide_coverage()
        self.assertEqual((loci, testable, peps), (26, 25, 49))
        self.assertEqual(loci - testable, denovo.UNANNOTATED_WITH_NO_PEPTIDE_AT_ALL)

    def test_exactly_one_locus_has_no_peptide_in_the_supplement(self):
        locus, table, clone = denovo.the_one_locus_with_no_peptide_listed()
        self.assertEqual(locus, 'ENSG00000227316')
        self.assertIn('Table S1', table)
        self.assertEqual(clone, 'AK074445.1')

    def test_the_first_parse_is_recorded_as_wrong(self):
        first, corrected, cause = denovo.the_first_parse_was_wrong_and_here_is_the_difference()
        self.assertEqual(first, (23, 49))
        self.assertEqual(corrected, (25, 51))
        self.assertIn('UTF-16', cause)
        self.assertLess(first[0], corrected[0])

    def test_a_large_minority_of_peptides_match_nothing(self):
        nomatch, match, total = denovo.claimed_peptides_matching_nothing()
        self.assertEqual((nomatch, match), (19, 30))
        self.assertEqual(nomatch + match, total)
        self.assertLess(nomatch, match)

    def test_eleven_loci_have_no_surviving_peptide_match(self):
        nomatch, match, total = denovo.loci_split_on_surviving_evidence()
        self.assertEqual((nomatch, match), (11, 14))
        self.assertEqual(nomatch + match, total)

    def test_no_locus_has_protein_level_evidence(self):
        none_at_protein_level, transcript, uncertain = denovo.no_locus_has_protein_level_evidence()
        self.assertTrue(none_at_protein_level)
        self.assertEqual(denovo.PE_PROTEIN_LEVEL, 0)
        self.assertEqual((transcript, uncertain), (12, 2))

    def test_the_existence_levels_account_for_every_entry(self):
        self.assertEqual(denovo.PE_TRANSCRIPT_LEVEL + denovo.PE_UNCERTAIN
                         + denovo.PE_PROTEIN_LEVEL, denovo.UNIPROT_ENTRIES_MATCHED)

    def test_most_entries_are_unreviewed(self):
        self.assertEqual(denovo.UNIPROT_REVIEWED + denovo.UNIPROT_UNREVIEWED,
                         denovo.UNIPROT_ENTRIES_MATCHED)
        self.assertGreater(denovo.UNIPROT_UNREVIEWED, denovo.UNIPROT_REVIEWED)

    def test_the_entries_are_named_after_clones(self):
        named, total, examples = denovo.the_entries_are_named_after_clones_not_proteins()
        self.assertEqual((named, total), (11, 14))
        self.assertTrue(any('clone' in name for name in examples))

    def test_each_step_of_the_ladder_loses_the_evidence_of_the_last(self):
        transcribed, translated, functional = denovo.translation_stops_where_transcription_did()
        self.assertTrue(transcribed[1])
        self.assertFalse(translated[1])
        self.assertFalse(functional[1])


class DirectDatabaseTest(unittest.TestCase):
    """PRIDE and PeptideAtlas queried directly, 2026-12-26."""

    def test_one_locus_rested_on_peptideatlas_and_fifty_nine_on_pride_alone(self):
        atlas, pride_only, pride_all = denovo.which_database_actually_carried_the_claim()
        self.assertEqual((atlas, pride_only, pride_all), (1, 59, 60))
        self.assertEqual(atlas + pride_only, pride_all)
        self.assertEqual(len(denovo.PEPTIDEATLAS_CITED_IDS), 2)
        self.assertEqual(len(denovo.PEPTIDEATLAS_CITED_PEPTIDES), 2)

    def test_every_pride_citation_is_accurate(self):
        confirmed, claims, peptides = denovo.every_pride_claim_checks_out()
        self.assertTrue(confirmed)
        self.assertEqual(claims, 181)
        self.assertEqual(peptides, 147)
        self.assertEqual(denovo.PRIDE_CLAIMS_CONFIRMED, denovo.PRIDE_CLAIMS_CHECKED)

    def test_the_archive_still_holds_every_cited_experiment(self):
        kept, cited = denovo.pride_kept_every_cited_experiment()
        self.assertTrue(kept)
        self.assertEqual(cited, 72)
        self.assertEqual(denovo.PRIDE_EXPERIMENTS_STILL_ARCHIVED, cited)

    def test_no_plasma_build_contains_any_claimed_peptide(self):
        plasma, loci, which = denovo.nothing_survives_uniform_reprocessing()
        self.assertEqual(plasma, 0)
        self.assertEqual(loci, 1)
        self.assertEqual(which, 'ENSG00000214707')
        self.assertEqual(denovo.PA_BUILDS_CHECKED, 11)

    def test_the_two_questions_are_kept_apart(self):
        first, reported, second, reproduced = denovo.submitted_is_not_reproduced()
        self.assertEqual(first, 'reported')
        self.assertTrue(reported)
        self.assertIn('reproduced', second)
        self.assertFalse(reproduced)

    def test_the_evidence_is_plasma_and_unpublished(self):
        covered, plasma, yprc, referenced = denovo.the_evidence_is_plasma_and_concentrated()
        self.assertEqual(covered, 44)
        self.assertEqual(plasma, 10)
        self.assertEqual(yprc, 16)
        self.assertFalse(referenced)

    def test_eighteen_loci_rest_on_a_single_peptide(self):
        one, one_each, rule = denovo.loci_below_peptideatlas_own_canonical_rule()
        self.assertEqual((one, one_each), (18, 15))
        self.assertLessEqual(one_each, one)
        self.assertIn('two distinct', rule)

    def test_no_peptide_belongs_to_a_better_candidate(self):
        clean, nowhere, own = denovo.no_peptide_is_shared_with_a_known_protein()
        self.assertTrue(clean)
        self.assertEqual((nowhere, own), (42, 7))
        self.assertEqual(nowhere + own, denovo.PEPTIDES_TESTED)
        self.assertEqual(denovo.PEPTIDES_SHARED_ACROSS_PROTEINS, 0)

    def test_the_supplement_substitutes_one_gene(self):
        missing, extra = denovo.the_supplement_swaps_one_gene()
        self.assertEqual(missing, 'ENSG00000227316')
        self.assertEqual(extra, 'ENSG00000230891')
        self.assertEqual(missing, denovo.PEPTIDELESS_LOCUS)

    def test_the_third_parse_weakened_this_repositorys_own_number(self):
        first, second, now, still_zero = denovo.the_second_parse_correction()
        self.assertEqual((first, second, now), (49, 51, 49))
        self.assertTrue(still_zero)
        self.assertLess(denovo.PEPTIDES_MATCHING_NOTHING, 21)

    def test_two_findings_went_against_this_repositorys_expectation(self):
        confirmed, _, _ = denovo.every_pride_claim_checks_out()
        clean, _, _ = denovo.no_peptide_is_shared_with_a_known_protein()
        self.assertTrue(confirmed)
        self.assertTrue(clean)


class CalibrationTest(unittest.TestCase):
    """Whether the PeptideAtlas absence survives its two obvious holes."""

    def test_the_engine_was_searching_for_these_sequences(self):
        in_space, no_decoy_artefact, entries = denovo.peptideatlas_did_search_for_them()
        self.assertEqual(in_space, 131)
        self.assertTrue(no_decoy_artefact)
        self.assertEqual(entries, 198259)
        self.assertEqual(denovo.CLAIMED_MATCHING_ONLY_A_DECOY, 0)

    def test_the_shortfall_survives_matching_on_reproducibility(self):
        expected, observed, pval = denovo.recovery_matched_on_reproducibility()
        self.assertEqual((expected, observed), (44.4, 3))
        self.assertLess(observed, expected)
        self.assertLess(pval, 1e-10)

    def test_the_matched_rate_is_an_order_of_magnitude_apart(self):
        others, claimed, short = denovo.the_deficit_is_not_a_selection_effect()
        self.assertAlmostEqual(others, 0.289)
        self.assertEqual(claimed, 0.0)
        self.assertTrue(short)

    def test_the_contemporaneous_plasma_comparison_claims_nothing(self):
        expected, pval, weak = denovo.the_contemporaneous_comparison_is_underpowered()
        self.assertEqual(expected, 3.0)
        self.assertTrue(weak)
        self.assertGreater(pval, 0.01)

    def test_the_weak_and_strong_comparisons_are_not_conflated(self):
        self.assertLess(denovo.MATCHED_P_MAIN, denovo.MATCHED_P_PLASMA_NOW)
        self.assertLess(denovo.MATCHED_P_PLASMA_NOW, denovo.MATCHED_P_PLASMA_2010)
        self.assertGreater(denovo.MATCHED_EXPECTED_MAIN,
                           denovo.MATCHED_EXPECTED_PLASMA_2010)


class ExactCalibrationTest(unittest.TestCase):
    """The calibration redone with exact matching, 2026-12-26."""

    def test_grep_had_undercounted_the_search_space(self):
        bad, good, total, worse = denovo.the_grep_undercount()
        self.assertEqual((bad, good, total), (148719, 178065, 315078))
        self.assertTrue(worse)
        self.assertLess(bad, good)

    def test_the_search_space_shrank_around_these_sequences(self):
        then, now = denovo.the_search_space_shrank_around_them()
        self.assertEqual((then, now), (131, 95))
        self.assertLess(now, then)

    def test_the_restricted_comparison_is_the_one_to_quote(self):
        expected, observed, pval, searchable = denovo.recovery_matched_and_restricted()
        self.assertEqual((expected, observed, searchable), (50.3, 3, 95))
        self.assertLess(pval, 1e-15)
        self.assertLess(observed, expected)

    def test_restricting_raised_the_baseline_rather_than_lowering_it(self):
        self.assertGreater(denovo.EXACT_BASELINE_SEEN_ONCE,
                           denovo.MATCHED_RATE_SEEN_ONCE)
        self.assertGreater(denovo.EXACT_EXPECTED_MAIN, denovo.MATCHED_EXPECTED_MAIN)

    def test_the_uncontrolled_confound_is_named(self):
        what, controlled = denovo.what_would_overturn_this()
        self.assertFalse(controlled)
        self.assertIn('detectability', what)


class DetectabilityTest(unittest.TestCase):
    """The detectability-matched control, 2026-12-27."""

    def test_the_claimed_peptides_are_compositionally_ordinary(self):
        lengths, tryptic, cys = denovo.the_claimed_peptides_are_not_unusual()
        self.assertEqual(lengths, (16, 16))
        self.assertAlmostEqual(tryptic[0] - tryptic[1], -0.029, places=3)
        self.assertGreater(cys[0], cys[1])

    def test_the_length_worry_is_recorded_as_unfounded(self):
        wrong, claimed, background = denovo.the_length_claim_was_wrong()
        self.assertTrue(wrong)
        self.assertEqual(claimed, background)

    def test_the_gap_survives_detectability_matching(self):
        expected, observed, pval, matched = denovo.recovery_matched_on_detectability()
        self.assertEqual((expected, observed, matched), (46.6, 3, 95))
        self.assertLess(pval, 1e-12)
        self.assertLess(observed, expected)

    def test_detectability_matching_barely_moved_the_expectation(self):
        self.assertLess(denovo.DETECT_EXPECTED, denovo.EXACT_EXPECTED_MAIN)
        self.assertGreater(denovo.DETECT_EXPECTED,
                           0.9 * denovo.EXACT_EXPECTED_MAIN)

    def test_a_stricter_stratum_floor_changes_nothing_material(self):
        self.assertEqual(denovo.DETECT_FLOOR100_MATCHED, 92)
        self.assertAlmostEqual(denovo.DETECT_FLOOR100_EXPECTED, 45.9)
        self.assertLess(abs(denovo.DETECT_FLOOR100_EXPECTED - denovo.DETECT_EXPECTED), 1.0)

    def test_the_size_of_confounder_needed_is_stated(self):
        matched, observed, factor = denovo.how_big_a_confounder_would_have_to_be()
        self.assertGreater(matched, observed)
        self.assertAlmostEqual(factor, 15.5)


class RawSpectraTest(unittest.TestCase):
    """The instrument output itself, for all 72 cited PRIDE experiments."""

    def test_most_claims_have_no_measurement_attached(self):
        """Thirty-seven of 72 experiments deposited no spectra at all."""
        empty, total, claims, loci = (
            denovo.most_of_the_evidence_has_no_measurement_attached())
        self.assertEqual((empty, total, claims, loci), (37, 72, 139, 33))
        self.assertGreater(empty, total - empty - 2)
        self.assertEqual(denovo.CLAIMS_WITH_SPECTRA + claims, 181)

    def test_the_largest_source_deposited_none(self):
        """The YPRC cluster carries the most claims and zero spectra."""
        total, withspec = denovo.the_largest_evidence_source_deposited_nothing()
        self.assertEqual((total, withspec), (17, 0))

    def test_claims_fail_the_era_standard(self):
        """One of 195 scored claims meets Washburn 2001."""
        passed, scored, source = (
            denovo.claimed_identifications_fail_the_standard_of_their_era())
        self.assertEqual((passed, scored), (1, 195))
        self.assertIn('Washburn', source)
        self.assertIn('2001', source)
        self.assertEqual(denovo.WASHBURN_DELTA_CN, 0.1)
        self.assertEqual(denovo.WASHBURN_XCORR['3'], 3.75)

    def test_the_control_that_nearly_erases_it_is_stated(self):
        """The background fails the same bar, so the claim must be qualified."""
        npass, scored, rate, pct = (
            denovo.but_so_does_almost_everything_in_the_same_files())
        self.assertEqual((npass, scored), (17020, 742460))
        self.assertAlmostEqual(rate, npass / scored, places=4)
        self.assertLess(rate, 0.03)
        self.assertGreater(pct, 25.0)
        self.assertLess(pct, 60.0)

    def test_existing_spectra_beat_their_decoys(self):
        """Reversed and shuffled sequences score far lower. Not noise."""
        real, rev, shuf, wins, n = (
            denovo.the_spectra_that_exist_do_beat_their_decoys())
        self.assertEqual((wins, n), (34, 47))
        self.assertGreater(real, rev)
        self.assertGreater(real, shuf)
        self.assertGreater(real / rev, 2.0)
        self.assertLess(denovo.FRAG_DECOY_P, 0.001)

    def test_but_fall_short_of_matched_controls(self):
        """Same file, same charge, same length band."""
        expected, observed, pval = denovo.and_still_fall_short_of_matched_controls()
        self.assertEqual((expected, observed), (0.0757, 0.0541))
        self.assertLess(observed, expected)
        self.assertLess(pval, 0.01)
        self.assertEqual(denovo.FRAG_MATCHED_N, 46)

    def test_none_reaches_a_solid_match(self):
        """Zero of 47 explain a fifth of their top peaks; 6.9% of controls do."""
        claimed, total, ctl = denovo.none_reaches_a_solid_match()
        self.assertEqual((claimed, total), (0, 47))
        self.assertGreater(ctl, 0.0)

    def test_the_confound_was_answered_backwards(self):
        """Detectability was the wrong worry; filtering was the right one."""
        verdict = denovo.the_confound_was_answered_backwards()
        self.assertIn('never filtered', verdict)
        self.assertIn('no measurement', verdict)

    def test_the_earlier_calibration_still_stands(self):
        """Both arms come from the same spectrum-less deposits."""
        self.assertTrue(denovo.this_does_not_undercut_the_earlier_calibration())

    def test_masses_were_derived_not_recalled(self):
        """The mass model came from NIST values and was validated on the data."""
        self.assertIn('NIST', denovo.MASS_SOURCE)
        self.assertIn('isotope ladder', denovo.MASS_VALIDATION)

    def test_the_fetch_was_complete(self):
        """All 72 downloaded and gzip-verified, nothing silently truncated."""
        self.assertEqual(denovo.RAW_FETCH_FAILURES, 0)
        self.assertEqual(
            denovo.EXPERIMENTS_WITH_SPECTRA + denovo.EXPERIMENTS_WITH_NO_SPECTRA,
            denovo.CITED_EXPERIMENTS)


class Bsc4RevisitedTest(unittest.TestCase):
    """The attack on this repository's own best rung-5 candidate."""

    def test_the_gene_is_named_for_stop_codon_bypass(self):
        """BSC means Bypass of Stop Codon; 9% reads through."""
        stands, systematic, orf1, orf2, through = (
            denovo.the_gene_is_named_for_stop_codon_bypass())
        self.assertEqual(stands, 'Bypass of Stop Codon')
        self.assertEqual(systematic, 'YNL269W')
        self.assertEqual((orf1, orf2), (396, 321))
        self.assertGreater(through, 0.0)

    def test_orf1_length_confirms_the_gene_identity(self):
        """396 bp is exactly the 132 codons already recorded."""
        matches, codons = denovo.the_orf1_length_confirms_the_identity()
        self.assertTrue(matches)
        self.assertEqual(codons, denovo.BSC4_LENGTH_AA)

    def test_namy_found_both_readthrough_genes(self):
        self.assertIn('BSC4', denovo.NAMY_ERF3_DEPENDENT)
        self.assertEqual(denovo.NAMY_SORFS_WITH_BYPASS, 8)
        self.assertLess(denovo.NAMY_SORFS_WITH_BYPASS, denovo.NAMY_SORFS_FOUND)

    def test_the_function_half_is_contested(self):
        """Two records of 141 carry the whole of BSC4's function evidence."""
        contested, lethals, total, ref = denovo.the_function_half_is_contested()
        self.assertTrue(contested)
        self.assertEqual((lethals, total), (2, 141))
        self.assertIn('Pan', ref)

    def test_every_curated_record_is_high_throughput(self):
        high, total = denovo.every_curated_interaction_is_high_throughput()
        self.assertEqual(high, total)
        self.assertEqual(total, denovo.SGD_RECORDS_TOTAL)

    def test_nothing_docks_with_the_protein(self):
        """Both physical records pull down the transcript, not the protein."""
        partners, physical, experiment = (
            denovo.nothing_is_known_to_dock_with_the_protein())
        self.assertEqual(partners, 0)
        self.assertEqual(physical, 2)
        self.assertIn('RNA', experiment)

    def test_the_half_is_contested_not_flipped(self):
        """Guarding against over-correction toward our own thesis."""
        scored, if_caveat, how = (
            denovo.the_function_half_is_not_flipped_and_here_is_why())
        self.assertEqual((scored, if_caveat), (2, 1))
        self.assertIn('not flipped', how)
        # the scorecard itself must still show the half as passing
        card = denovo.bsc4_scorecard()
        self.assertTrue(card[denovo.FUNCTION_DEMONSTRATED][0])

    def test_the_ancestor_claim_is_labelled_weak(self):
        """A review author's own reanalysis, hedged, near the noise floor."""
        rpkm, data, who, hedge = denovo.the_ancestor_may_have_been_translated_too()
        self.assertLess(rpkm, 1.0)
        self.assertIn('McManus', data)
        self.assertIn('no methods', who)
        self.assertIn('leaky', hedge)

    def test_both_sides_of_the_structure_are_reported(self):
        """Bungard's native-like findings are reported, not only the caveats."""
        native, non_native, verdict = denovo.what_the_product_actually_is()
        self.assertTrue(native)
        self.assertTrue(non_native)
        self.assertEqual(verdict, 'a rudimentary fold')
        self.assertTrue(any('hydrophobic core' in x for x in native))
        self.assertTrue(any('molten globule' in x for x in non_native))


class KnowlesProteomicsTest(unittest.TestCase):
    """The three genes put through the test that emptied the sixty."""

    def test_none_of_the_three_is_at_protein_level(self):
        level, total, rows = denovo.none_of_the_three_is_at_protein_level()
        self.assertEqual((level, total), (0, 3))
        self.assertTrue(any('dubious' in r.note for r in rows))
        for row in rows:
            self.assertNotIn('protein level', row.existence)

    def test_lengths_match_the_published_range(self):
        """121-163 aa, as Knowles and McLysaght reported."""
        low, high = denovo.KM_ORF_RANGE_AA
        for row in denovo.KM_UNIPROT:
            self.assertGreaterEqual(row.length, low)
            self.assertLessEqual(row.length, high)

    def test_the_named_peptide_is_gone(self):
        pep, pap, present = denovo.the_peptide_the_literature_named_is_gone()
        self.assertEqual(pep, 'HIIYSTFLSK')
        self.assertEqual(pap, 'PAp00140670')
        self.assertFalse(present)

    def test_the_2016_build_has_nothing_for_any_of_them(self):
        self.assertEqual(sum(denovo.KM_ATLAS_HITS_2016.values()), 0)
        self.assertLess(denovo.ATLAS_2016_PEPTIDES, denovo.ATLAS_2026_PEPTIDES)

    def test_two_of_three_go_the_way_the_sixty_went(self):
        cllu1, dnah, needs, meets = denovo.two_of_the_three_go_the_way_the_sixty_went()
        self.assertEqual(cllu1, 0)
        self.assertEqual(dnah, 1)
        self.assertLess(dnah, needs)
        self.assertFalse(meets)

    def test_c22orf45_clears_the_atlas_own_rule(self):
        """Reported as plainly as the findings that favour us."""
        peptides, needs, meets = denovo.but_c22orf45_clears_peptideatlas_own_rule()
        self.assertEqual(peptides, 3)
        self.assertGreaterEqual(peptides, needs)
        self.assertTrue(meets)

    def test_uniqueness_used_the_atlas_own_database(self):
        """Not a convenient subset; every peptide hit exactly one entry."""
        real, total, decoys, mapped = (
            denovo.uniqueness_was_tested_against_the_atlas_own_database())
        self.assertEqual(real, total - decoys)
        self.assertGreater(real, 1000000)
        self.assertEqual(mapped, len(denovo.C22ORF45_PEPTIDES)
                         + len(denovo.DNAH10OS_PEPTIDES))

    def test_the_disagreement_is_recorded_not_resolved(self):
        lines = denovo.three_authorities_disagree_about_one_locus()
        self.assertEqual(len(lines), 3)
        self.assertTrue(any('PeptideAtlas' in x for x in lines))
        self.assertTrue(any('dubious' in x for x in lines))
        self.assertTrue(any('ncRNA' in x for x in lines))
