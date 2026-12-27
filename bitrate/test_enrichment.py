""" Tests for enrichment.py - what a round of selection actually selects for. """

import unittest

from bitrate import enrichment


class ArtifactTest(unittest.TestCase):
    """ Plessers 2021: amplification beat affinity in one of two selections. """

    def test_artifacts_outran_the_putative_binders(self):
        """The quantitative core: magnitude cannot separate them."""
        artifact, motif, won = enrichment.artifacts_outran_the_putative_binders()
        self.assertTrue(won)
        self.assertGreater(artifact, motif)
        self.assertGreater(artifact, 500.0)
        self.assertGreater(motif, 100.0)

    def test_a_clone_absent_from_the_naive_library_reached_seven_percent(self):
        """DEL2 was undetectable at round zero and 7.39% at round four."""
        absent = enrichment.undetectable_in_the_naive_library()
        self.assertEqual(len(absent), 1)
        self.assertEqual(absent[0].name, 'FTO DEL2 frameshift')
        self.assertGreater(absent[0].r4, 7.0)
        self.assertIsNone(enrichment.enrichment_fold(absent[0]))

    def test_the_intended_clone_was_depleted_in_the_fto_selection(self):
        """67.69% to 5.74% over four rounds."""
        self.assertTrue(enrichment.the_intended_clone_lost(enrichment.FTO_SERIES))

    def test_the_motifs_were_called_false_positives(self):
        """Both would have been reported as hits by sequencing alone."""
        self.assertEqual(len(enrichment.FTO_MOTIFS), 2)
        for _, naive, final in enrichment.FTO_MOTIFS:
            self.assertGreater(final, naive * 20)
        self.assertIn('stronger than', enrichment.PLESSERS_VERDICT)

    def test_enrichment_happened_without_any_target(self):
        """A growth-competition control with no target and no induction."""
        self.assertGreater(enrichment.NO_TARGET_PURE_CULTURE_FOLD, 1000.0)
        self.assertGreater(enrichment.NO_TARGET_ONE_TO_ONE_FOLD, 1.0)


class BalanceTest(unittest.TestCase):
    """ The counterpoint must stay in: this is not a general debunk. """

    def test_both_directions_are_reported(self):
        """One selection was dominated by amplification and one was not."""
        fto_lost, alkb_won = enrichment.both_directions_occur()
        self.assertTrue(fto_lost)
        self.assertTrue(alkb_won)

    def test_the_alkb_counterpoint_is_quoted(self):
        """The authors' own words for the selection that worked."""
        self.assertIn('genuine target binding',
                      enrichment.PLESSERS_ALKB_COUNTERPOINT)

    def test_the_alkb_intended_clone_gained(self):
        """77.09% to 85.79%, the opposite of the FTO case."""
        self.assertFalse(enrichment.the_intended_clone_lost(enrichment.ALKB_SERIES))


class LibraryTest(unittest.TestCase):
    """ Sloth 2022: the physical library is not the advertised one. """

    def test_the_library_was_fortythree_fold_short(self):
        """100 copies per sequence specified, 2.3 measured."""
        fold, expected, observed, titre_fold = enrichment.library_shortfall()
        self.assertAlmostEqual(fold, 100.0 / 2.3, places=6)
        self.assertGreater(fold, 40.0)
        self.assertEqual(expected, 100.0)
        self.assertEqual(observed, 2.3)
        self.assertAlmostEqual(titre_fold, fold, places=0)

    def test_composition_is_not_uniform(self):
        """A uniform library would put every residue near 5%."""
        high, low, spread = enrichment.composition_spread()
        self.assertGreater(high, 10.0)
        self.assertLess(low, 2.0)
        self.assertGreater(spread, 5.0)

    def test_the_summary_figure_keeps_its_marker(self):
        """The effective-size number was never reached verbatim."""
        with open('bitrate/enrichment.py', encoding='utf-8') as handle:
            text = handle.read()
        line = [x for x in text.splitlines()
                if x.startswith('SLOTH_EFFECTIVE_SIZE')][0]
        self.assertIn('[summary]', line)

    def test_a_published_binder_is_a_suspect(self):
        """The wild-type clone has been reported as a hit elsewhere."""
        self.assertIn('casts doubt', enrichment.SLOTH_SUSPECT_BINDER)
        self.assertEqual(enrichment.SLOTH_WILDTYPE_CLONE, 'AETVESCLAKSH')


class DenominatorTest(unittest.TestCase):
    """ The question this module was written to answer. """

    def test_round_by_round_sequencing_is_not_a_denominator(self):
        """Five reasons, the first being sequence frequency versus function."""
        reasons = enrichment.why_this_is_not_a_denominator()
        self.assertGreaterEqual(len(reasons), 5)
        self.assertIn('FUNCTION', reasons[0])

    def test_nothing_is_deposited_under_an_accession(self):
        """Neither paper archives its reads."""
        self.assertFalse(enrichment.DEPOSITED_UNDER_AN_ACCESSION)
        self.assertIn('not an archive accession',
                      enrichment.SLOTH_DATA_LOCATION)

    def test_what_would_supply_one_names_a_no_target_arm(self):
        """The control whose absence makes a hit count uninterpretable."""
        wanted = enrichment.what_would_supply_one()
        self.assertTrue(any('no-target' in x for x in wanted))
        self.assertTrue(any('zero' in x for x in wanted))


class LimitTest(unittest.TestCase):
    """ The honesty constraint: this does not reach cell-free display. """

    def test_the_mechanism_is_phage_specific(self):
        """Host growth competition has no analogue in mRNA display."""
        phage, cellfree, shows = enrichment.the_limit_of_this_evidence()
        self.assertTrue(phage)
        self.assertFalse(cellfree)
        self.assertIn('argument', shows)

    def test_the_module_says_wilson_is_not_impeached(self):
        """Stated in the file, not merely implied."""
        with open('bitrate/enrichment.py', encoding='utf-8') as handle:
            text = handle.read()
        self.assertIn('THIS PAPER DOES NOT IMPEACH IT', text)


if __name__ == '__main__':
    unittest.main()
