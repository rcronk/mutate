""" Tests for cellfree.py - the no-target control, found in the right platform. """

import unittest

from bitrate import cellfree, enrichment, firstinterface


class ControlArmTest(unittest.TestCase):
    """ The question is answered: tracks 1 and 2 contain no enzyme. """

    def test_the_control_was_run(self):
        yes, how = cellfree.the_control_was_run()
        self.assertTrue(yes)
        self.assertIn(cellfree.DRA_ACCESSION, how)

    def test_the_answering_quote_says_in_the_absence_of_the_enzyme(self):
        """The verbatim phrase the whole module rests on."""
        self.assertIn('in the absence of a dhAAR enzyme',
                      cellfree.NO_ENZYME_TRACKS.text)
        self.assertTrue(cellfree.NO_ENZYME_TRACKS.verified)

    def test_it_ran_for_five_rounds(self):
        self.assertEqual(cellfree.ROUNDS, 5)
        self.assertIn('five rounds', cellfree.CONVERGENCE.text)

    def test_every_track_has_its_own_accession(self):
        """What the phage papers in enrichment.py could not supply."""
        self.assertEqual(len(cellfree.TRACK_ACCESSIONS), 6)
        for accession in cellfree.TRACK_ACCESSIONS.values():
            self.assertTrue(accession.startswith('DRX'))

    def test_the_enzyme_free_tracks_are_the_ones_with_no_enzyme(self):
        for key in cellfree.TRACK_ACCESSIONS:
            track, _, enzyme = key
            self.assertEqual(enzyme is None, track in (1, 2))


class StatisticsTest(unittest.TestCase):
    """ Table S5, and the arithmetic behind it. """

    def test_the_table_is_self_consistent(self):
        """Each stated percentage is recomputed from its own two counts."""
        self.assertTrue(cellfree.the_table_is_self_consistent())

    def test_the_headline_number_is_the_wmnjc_selection(self):
        """93.6178%, and specifically of unique sequences at round five."""
        worst = cellfree.worst_selection()
        self.assertEqual(worst.enzyme, 'WmnJC')
        self.assertEqual(worst.kind, 'selection')
        self.assertAlmostEqual(worst.noise_pct, 93.6178, places=3)
        self.assertAlmostEqual(cellfree.recomputed_noise(worst), 93.6178,
                               places=3)

    def test_the_other_enzyme_is_also_a_majority(self):
        """MaeJC at 54.96% - the finding is not one freak selection."""
        mae = [d for d in cellfree.selections() if d.enzyme == 'MaeJC'][0]
        majority, pct = cellfree.the_majority_was_not_the_target(mae)
        self.assertTrue(majority)
        self.assertAlmostEqual(pct, 54.9643, places=3)

    def test_both_enzymes_agree_in_direction(self):
        self.assertTrue(cellfree.both_enzymes_agree_in_direction())

    def test_the_antiselection_arms_rule_out_a_trivial_classifier(self):
        """A denoiser that flagged everything would flag these too. It does not."""
        clean, why = cellfree.the_antiselection_arms_are_the_internal_control()
        self.assertTrue(clean)
        self.assertIn('factor of', why)
        for row in cellfree.antiselections():
            self.assertLess(row.noise_pct, 0.1)

    def test_there_are_two_selections_and_two_antiselections(self):
        self.assertEqual(len(cellfree.selections()), 2)
        self.assertEqual(len(cellfree.antiselections()), 2)


class MechanismTest(unittest.TestCase):
    """ What won in a tube with no cells and no enzyme in it. """

    def test_the_mechanism_needs_no_host(self):
        chemical, why = cellfree.the_mechanism_is_chemistry_not_propagation()
        self.assertTrue(chemical)
        self.assertIn('oxidative elimination', why)
        self.assertIn('Michael addition', why)

    def test_the_authors_say_a_peptide_can_enrich_by_both_routes(self):
        """The cell-free form of 'magnitude cannot separate them'."""
        self.assertIn('simultaneously enriched', cellfree.BOTH_PATHWAYS.text)
        self.assertTrue(cellfree.BOTH_PATHWAYS.verified)

    def test_the_acellular_claim_says_reduced_not_absent(self):
        """Blanco's wording, and the reason this result is not a surprise."""
        self.assertIn('reduced biases', cellfree.ACELLULAR_CLAIM.text)
        self.assertNotIn('no biases', cellfree.ACELLULAR_CLAIM.text)


class HonestyTest(unittest.TestCase):
    """ The limits, stated against our own interest. """

    def test_wilson_is_still_not_impeached(self):
        safe, why = cellfree.this_still_does_not_impeach_wilson()
        self.assertTrue(safe)
        self.assertFalse(cellfree.THIS_IMPEACHES_WILSON)
        self.assertIn('AFFINITY selection', why)
        self.assertIn('off-platform', why)

    def test_the_earlier_mistake_is_recorded_in_the_code(self):
        """Not only in git history, where nobody reading the module looks."""
        correction = cellfree.what_the_first_version_got_wrong()
        self.assertIn('wrong', correction)
        self.assertIn('weaker', correction)

    def test_the_endpoint_limitation_is_named(self):
        """Round five only - a parallel comparison, not a trajectory."""
        self.assertIn('endpoint', cellfree.what_would_still_help())
        self.assertTrue(any('round five' in note
                            for _, note in cellfree.UNVERIFIED))

    def test_the_article_itself_is_still_unread(self):
        self.assertFalse(cellfree.VINOGRADOV_ARTICLE_READ)
        self.assertEqual(cellfree.VINOGRADOV_ARTICLE_HTTP_STATUS, 403)
        self.assertTrue(cellfree.VINOGRADOV_SI_READ)

    def test_the_review_rounded_one_case_and_dropped_the_other(self):
        """Why the repository prefers the spreadsheet to the review."""
        self.assertTrue(any('rounds one case' in note
                            for _, note in cellfree.UNVERIFIED))

    def test_the_scale_context_is_not_forgotten(self):
        self.assertTrue(any('levels 2 to 6' in item
                            for item in cellfree.what_this_does_not_touch()))

    def test_every_listed_quote_is_marked_verified(self):
        quotes = cellfree.verified_quotes()
        self.assertGreaterEqual(len(quotes), 12)
        for quote in quotes:
            self.assertTrue(quote.verified)
            self.assertTrue(quote.section)


class ContinuityTest(unittest.TestCase):
    """ Agreement with the modules this one extends. """

    def test_the_phage_finding_is_unchanged(self):
        artifact, motif, won = enrichment.artifacts_outran_the_putative_binders()
        self.assertTrue(won)
        self.assertGreater(artifact, motif)
        self.assertTrue(enrichment.both_directions_occur())

    def test_the_frame_shift_premise_matches_firstinterface(self):
        self.assertTrue(cellfree.WILSON_WINNERS_SHIFTED_FRAME)
        self.assertTrue(firstinterface.WILSON_WINNERS_SHIFTED_FRAME)
        self.assertFalse(cellfree.WILSON_NAIVE_LIBRARY_WAS_SEQUENCED)

    def test_the_four_track_caption_still_backs_the_design(self):
        self.assertTrue(cellfree.FOUR_TRACK.verified)
        self.assertIn('Four-track', cellfree.FOUR_TRACK.text)


if __name__ == '__main__':
    unittest.main()


class DenoiserTest(unittest.TestCase):
    """ The method behind the 93.62%, audited from the authors' repository. """

    def test_the_definition_of_noise_is_not_circular(self):
        """Both training classes come from arms containing no enzyme."""
        sound, why = cellfree.the_definition_is_not_circular()
        self.assertTrue(sound)
        self.assertIn('no enzyme', why)
        self.assertIn('track 1', cellfree.POSITIVE_LABEL_IS)
        self.assertIn('track 2', cellfree.NEGATIVE_LABEL_IS)

    def test_noise_means_resembling_a_no_enzyme_winner(self):
        self.assertIn('no enzyme was present', cellfree.NOISE_MEANS)

    def test_the_figure_is_a_classification_not_a_measurement(self):
        """Stated so the number is never quoted as if it were counted."""
        model_based, why = cellfree.the_number_is_a_verdict_not_a_count()
        self.assertTrue(model_based)
        self.assertIn('parameters', why)
        self.assertEqual(cellfree.DISCARD_THRESHOLD, 0.5)

    def test_the_architecture_matches_the_supporting_information(self):
        """Input (18, 204) in the code equals the SI's stated representation."""
        self.assertEqual(cellfree.MODEL_INPUT_SHAPE, (18, 204))
        self.assertEqual(cellfree.MODEL_OUTPUT_UNITS, 1)
        self.assertGreater(cellfree.MODEL_TOTAL_PARAMS, 3_000_000)
        self.assertEqual(len(cellfree.MODEL_FORKS), 4)

    def test_the_training_set_was_pre_filtered(self):
        """pop_interset deletes anything appearing in both control arms."""
        filtered, doc = cellfree.the_training_set_is_not_a_random_sample()
        self.assertTrue(filtered)
        self.assertIn('pop it from X1 and X2', doc)
        self.assertIn('pop_interset', cellfree.PREPROCESSING)

    def test_the_authors_avoid_a_hard_artifact_real_split(self):
        self.assertTrue(cellfree.the_authors_hedge_the_same_way())

    def test_the_repository_log_restates_the_published_table(self):
        """Different artifact, same read count - the two agree."""
        self.assertEqual(cellfree.LOG_CONFIRMS_TRACK1_READS,
                         cellfree.NO_ENZYME_TRACK_READS[1])

    def test_the_weights_are_shipped_but_not_self_describing(self):
        self.assertEqual(len(cellfree.WEIGHT_FILES), 3)
        self.assertFalse(cellfree.WEIGHTS_ARE_SELF_DESCRIBING)
        self.assertEqual(len(cellfree.DENOISER_WEIGHTS_SHA256), 64)

    def test_the_code_was_read_and_not_executed(self):
        """Third-party research code from the internet."""
        self.assertTrue(cellfree.REPO_READ_NOT_RUN)

    def test_reproducibility_names_what_is_missing(self):
        lines = cellfree.reproducibility()
        self.assertTrue(any('195 Gb' in line for line in lines))
        self.assertTrue(any('DDBJ' in line for line in lines))
