""" Tests for cellfree.py - the verified/unverified boundary, enforced. """

import unittest

from bitrate import cellfree, enrichment, firstinterface


class VerifiedTest(unittest.TestCase):
    """ What was read at its own source, pinned verbatim. """

    def test_every_listed_quote_is_marked_verified(self):
        for quote in cellfree.verified_quotes():
            self.assertTrue(quote.verified)
            self.assertTrue(quote.section)

    def test_the_acellular_claim_says_reduced_not_absent(self):
        """The field's own word is 'reduced'. That is the whole point."""
        self.assertIn('reduced biases', cellfree.ACELLULAR_CLAIM.text)
        self.assertNotIn('no biases', cellfree.ACELLULAR_CLAIM.text)
        self.assertNotIn('eliminate', cellfree.ACELLULAR_CLAIM.text)

    def test_the_persistence_quote_is_hedged_and_says_so(self):
        """preliminary / suggests / may - all three, verbatim."""
        for word in ('preliminary', 'suggests', 'may be amplified'):
            self.assertIn(word, cellfree.PERSISTENCE.text)

    def test_the_contaminants_introduce_frame_shifts(self):
        self.assertIn('frame shifts', cellfree.CONTAMINANTS.text)

    def test_the_four_track_design_is_verified(self):
        established, why = cellfree.the_practice_exists_in_cell_free_display()
        self.assertTrue(established)
        self.assertIn('4-Track mRNA Display', why)
        self.assertTrue(cellfree.FOUR_TRACK.verified)

    def test_blanco_describes_no_no_target_arm(self):
        """Searched for and absent, rather than unlooked-for."""
        self.assertFalse(cellfree.BLANCO_DESCRIBES_A_NO_TARGET_ARM)
        self.assertEqual(cellfree.BLANCO_CONTROL_WORD_COUNT, 4)


class UnverifiedTest(unittest.TestCase):
    """ The gap is explicit and no figure escapes from it. """

    def test_the_primary_paper_was_not_read(self):
        self.assertFalse(cellfree.VINOGRADOV_READ)
        self.assertEqual(cellfree.VINOGRADOV_HTTP_STATUS, 403)

    def test_the_review_was_only_partly_readable(self):
        self.assertLess(cellfree.TRIFONOV_VERBATIM_CHARS_READ,
                        cellfree.TRIFONOV_TOTAL_CHARS)

    def test_the_noise_fraction_is_not_a_module_constant(self):
        """93.6 must appear only as prose in UNVERIFIED, never as a number.

        The failure mode this guards against is somebody later lifting the
        figure into a calculation because it is sitting there as a float.
        """
        for name in dir(cellfree):
            value = getattr(cellfree, name)
            if isinstance(value, float):
                self.assertNotAlmostEqual(value, 93.6, places=1)
                self.assertNotAlmostEqual(value, 0.936, places=3)

    def test_each_unverified_claim_carries_its_reason(self):
        self.assertGreaterEqual(len(cellfree.UNVERIFIED), 5)
        for claim, note in cellfree.UNVERIFIED:
            self.assertTrue(claim.strip())
            self.assertTrue(note.strip())


class HonestyTest(unittest.TestCase):
    """ The findings that run against our own interest. """

    def test_the_cell_free_evidence_is_called_weaker(self):
        """Stated plainly, because it would be convenient to overstate it."""
        weaker, why = cellfree.the_cell_free_evidence_is_weaker_than_the_phage_evidence()
        self.assertTrue(weaker)
        self.assertIn('preliminary', why)

    def test_wilson_is_still_not_impeached(self):
        """Consistent with enrichment.py, which says the same of phage."""
        self.assertFalse(cellfree.THIS_IMPEACHES_WILSON)
        with open('bitrate/enrichment.py', encoding='utf-8') as handle:
            self.assertIn('THIS PAPER DOES NOT IMPEACH IT', handle.read())

    def test_the_frame_shift_note_names_both_causes(self):
        note = cellfree.FRAME_SHIFT_NOTE
        self.assertIn('motif-rich frame', note)
        self.assertIn('synthesis contamination', note)
        self.assertIn('not sequenced', note)

    def test_the_frame_shift_premise_matches_firstinterface(self):
        """The two modules must not disagree about Wilson's frames."""
        self.assertTrue(cellfree.WILSON_WINNERS_SHIFTED_FRAME)
        self.assertTrue(firstinterface.WILSON_WINNERS_SHIFTED_FRAME)
        self.assertFalse(cellfree.WILSON_NAIVE_LIBRARY_WAS_SEQUENCED)

    def test_the_scale_context_is_not_forgotten(self):
        """Still level 1 of 6, and a peptide at that."""
        self.assertTrue(any('levels 2 to 6' in item.lower() or
                            'level' in item.lower()
                            for item in cellfree.what_this_does_not_touch()))

    def test_the_settling_experiment_names_the_unselected_library(self):
        """Sequencing round zero is the thing Wilson 2001 did not do."""
        self.assertIn('unselected library', cellfree.what_would_settle_it())


class ContinuityTest(unittest.TestCase):
    """ This module answers the question enrichment.py left open. """

    def test_enrichment_still_reports_both_directions(self):
        """The phage counterpoint is untouched by anything here."""
        self.assertTrue(enrichment.both_directions_occur())

    def test_the_phage_numbers_are_unchanged(self):
        artifact, motif, won = enrichment.artifacts_outran_the_putative_binders()
        self.assertTrue(won)
        self.assertGreater(artifact, motif)


if __name__ == '__main__':
    unittest.main()
