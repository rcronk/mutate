""" Tests for the fitness provenance audit.

The classification is data and is pinned exactly, including that every entry
carries a checkable quote. The accessibility comparison is read off the same
landscapes slice 7 used, so the figures must agree with that slice.
"""

import csv
import itertools
import os
import unittest

from bitrate import sourceaudit
from kaxis import provenance
from ridge import betalactamase

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'ridge',
                        'data')
MIC_TABLE = os.path.join(DATA_DIR, 'weinreich2006_betalactamase_mic.csv')
THIRD_PARTY_TABLE = os.path.join(
    DATA_DIR, 'weinreich2006_betalactamase_mic_ogplexus_means.csv')
MIC_SITES = ('g4205a', 'A42G', 'E104K', 'M182T', 'G238S')


def strictly_accessible_paths(path=MIC_TABLE):
    """ Recomputes the accessibility count from a deposited table under the
    criterion ridge/data/SOURCE.md states: MIC increases at every step.

    :return: (accessible, total) over all orderings of the five mutations. """
    with open(path, encoding='utf-8') as handle:
        rows = list(csv.DictReader(handle))
    mic = {tuple(int(row[site]) for site in MIC_SITES): float(row['MIC'])
           for row in rows}
    accessible = 0
    orderings = list(itertools.permutations(range(len(MIC_SITES))))
    for ordering in orderings:
        genotype = [0] * len(MIC_SITES)
        previous = mic[tuple(genotype)]
        for site in ordering:
            genotype[site] = 1
            current = mic[tuple(genotype)]
            if not current > previous:
                break
            previous = current
        else:
            accessible += 1
    return accessible, len(orderings)


class TestClassification(unittest.TestCase):

    def test_every_source_declares_a_known_class(self):
        allowed = {provenance.REPRODUCTIVE, provenance.PROXY, provenance.DESIGNED}
        for name, entry in provenance.SOURCES.items():
            self.assertIn(entry['class'], allowed, name)

    def test_every_source_carries_a_checkable_quote(self):
        # The class must be auditable against the source document, not trusted.
        for name, entry in provenance.SOURCES.items():
            for field in ('measured', 'quote', 'why'):
                self.assertIn(field, entry, f'{name} lacks {field}')
                self.assertGreater(len(entry[field]), 15, f'{name}.{field} too short')

    def test_the_reproductive_sources_are_the_two_growth_assays(self):
        grouped = provenance.by_class()
        self.assertEqual(2, len(grouped[provenance.REPRODUCTIVE]))
        joined = ' '.join(grouped[provenance.REPRODUCTIVE])
        self.assertIn('Weinreich', joined)
        self.assertIn('Johnston', joined)

    def test_avida_is_the_only_designed_source(self):
        grouped = provenance.by_class()
        self.assertEqual(1, len(grouped[provenance.DESIGNED]))
        self.assertIn('Avida', grouped[provenance.DESIGNED][0])

    def test_most_landscape_evidence_is_proxy(self):
        # The audit's headline claim about this repository's own slices.
        reproductive, proxy = provenance.landscape_share()
        self.assertEqual((2, 6), (reproductive, proxy))
        self.assertGreater(proxy, reproductive)

    def test_classes_partition_the_sources(self):
        grouped = provenance.by_class()
        counted = sum(len(names) for names in grouped.values())
        self.assertEqual(len(provenance.SOURCES), counted)


class TestPreconditions(unittest.TestCase):

    def test_reproduction_is_the_first_precondition(self):
        conditions = provenance.selection_preconditions()
        self.assertEqual('reproduction', conditions[0])
        self.assertEqual(3, len(conditions))


class TestComparison(unittest.TestCase):

    def test_shares_are_fractions_with_real_target_counts(self):
        share, targets = provenance.accessible_share('TrpB', 3)
        self.assertGreater(targets, 100)
        self.assertTrue(0.0 <= share <= 1.0)

    def test_the_refuted_hypothesis_stays_refuted(self):
        # If the two landscapes ever diverge at short distances, the module's
        # claim that assay class does not predict ruggedness must be revisited.
        pairs = provenance.comparison(distances=(2, 3))
        for distance, pair in pairs.items():
            proxy = pair['GB1'][0]
            reproductive = pair['TrpB'][0]
            self.assertLess(abs(proxy - reproductive), 0.10,
                            f'landscapes diverged at distance {distance}')

    def test_betalactamase_published_count_reproduces(self):
        """The ancestor of this test asserted (18, 120) == (18, 120), which
        cannot fail, and that is why a published figure and a recomputed one
        sat in this repository for weeks without being compared. This one
        recomputes from the data file the analysis actually reads."""
        published, total = provenance.BETALACTAMASE_ACCESSIBLE
        self.assertEqual((published, total), (18, 120))
        self.assertEqual(strictly_accessible_paths(), (published, total))
        self.assertEqual(provenance.BETALACTAMASE_RECOMPUTED,
                         provenance.BETALACTAMASE_ACCESSIBLE)
        self.assertFalse(provenance.BETALACTAMASE_DOES_NOT_REPRODUCE)
        self.assertTrue(provenance.BETALACTAMASE_REPRODUCES_THE_PAPER)

    def test_the_superseded_table_is_kept_and_still_gives_twenty(self):
        """The third-party recomputation is kept beside the data so the
        discrepancy stays checkable. If it ever stops giving 20, either it has
        been edited or the two files have been swapped."""
        self.assertTrue(provenance.BETALACTAMASE_THIRD_PARTY_IS_KEPT)
        self.assertTrue(os.path.exists(THIRD_PARTY_TABLE))
        self.assertEqual(strictly_accessible_paths(THIRD_PARTY_TABLE),
                         provenance.BETALACTAMASE_THIRD_PARTY)

    def test_putting_the_old_table_back_would_fail_loudly(self):
        """THE POINT OF THE WHOLE EXERCISE. The original failure was two
        numbers coexisting because nothing compared them, so the fix is only
        as good as the thing that would notice it reverting. These are the
        six cells that differ: the canonical file must hold the paper's
        medians and the kept file must hold the means, cell by cell. This test
        is what found the sixth - the first comparison used a 1 per cent
        tolerance and missed a cell differing by 0.83 per cent."""
        canonical = self._mic(MIC_TABLE)
        superseded = self._mic(THIRD_PARTY_TABLE)
        differing = {g: (median, mean) for g, median, mean
                     in sourceaudit.CELLS_THAT_DIFFER}
        self.assertEqual(len(differing), 6)
        for genotype, (median, mean) in differing.items():
            key = tuple(int(bit) for bit in genotype)
            self.assertAlmostEqual(canonical[key], median, places=6,
                                   msg=f'{genotype} is not the paper median')
            self.assertAlmostEqual(superseded[key], mean, places=4,
                                   msg=f'{genotype} is not the deposit mean')
            self.assertNotEqual(canonical[key], superseded[key], genotype)
        # The 26 cells that agree must still agree, or something else moved.
        agreeing = set(canonical) - {tuple(int(b) for b in g)
                                     for g in differing}
        self.assertEqual(len(agreeing), 26)
        for key in agreeing:
            self.assertAlmostEqual(canonical[key], superseded[key], places=4,
                                   msg=str(key))

    def test_the_analysis_reads_the_paper_table_not_the_deposit(self):
        """A swap that left the analysis pointed at the old file would pass
        every numeric test above, so the path itself is pinned."""
        self.assertEqual(os.path.basename(betalactamase.DATA),
                         'weinreich2006_betalactamase_mic.csv')
        self.assertEqual(betalactamase.analyse()['strict'],
                         provenance.BETALACTAMASE_ACCESSIBLE[0])
        # And the drift figure is the one that was the same on both tables,
        # which is why no conclusion moved when the data was replaced.
        self.assertEqual(betalactamase.analyse()['drift'],
                         sourceaudit.PAPER_TABLE_NON_DECREASING)

    @staticmethod
    def _mic(path):
        with open(path, encoding='utf-8') as handle:
            return {tuple(int(row[site]) for site in MIC_SITES):
                    float(row['MIC']) for row in csv.DictReader(handle)}

    def test_the_cause_of_the_discrepancy_is_resolved(self):
        """Resolved by reading the paper. The expected cause - a significance
        requirement in the accessibility criterion - was wrong; the deposit
        reports replicate means where the paper reports medians."""
        self.assertFalse(provenance.BETALACTAMASE_CAUSE_IS_UNRESOLVED)
        self.assertFalse(provenance.BETALACTAMASE_PAPER_BODY_IS_UNREAD)
        self.assertIn('means', provenance.BETALACTAMASE_CAUSE)
        self.assertIn('medians', provenance.BETALACTAMASE_CAUSE)
        self.assertTrue(provenance.BETALACTAMASE_DRIFT_IS_UNAFFECTED)

    def test_the_published_figure_reproduces_from_the_papers_own_table(self):
        """The point of the whole exercise: the published 18 is recoverable,
        from the paper's medians, under the criterion we had written down.
        Our gloss was right and the deposited table is what differs."""
        self.assertEqual(sourceaudit.PAPER_TABLE_STRICT,
                         provenance.BETALACTAMASE_ACCESSIBLE[0])
        self.assertTrue(sourceaudit.OUR_GLOSS_OF_THE_CRITERION_WAS_CORRECT)
        self.assertTrue(sourceaudit.SIGNIFICANCE_HYPOTHESIS_WAS_WRONG)
        # And the deposit still yields what this module records for it.
        self.assertEqual(strictly_accessible_paths()[0],
                         provenance.BETALACTAMASE_RECOMPUTED[0])

    def test_the_differing_cells_are_means_of_the_papers_medians(self):
        """Five cells differ, and each is arithmetic rather than noise. If the
        deposit were merely noisy this reconstruction would not close."""
        cells = dict((g, (median, mean))
                     for g, median, mean in sourceaudit.CELLS_THAT_DIFFER)
        self.assertEqual(len(cells), 6)
        for triple, genotype in (((0.063, 0.063, 0.088), '00010'),
                                 ((0.18, 0.18, 0.13), '00110'),
                                 ((1500, 1500, 2100), '11101')):
            _median, mean = cells[genotype]
            self.assertAlmostEqual(sum(triple) / 3, mean,
                                   delta=max(1e-4, 0.005 * mean), msg=genotype)
        self.assertTrue(sourceaudit.MEAN_VERSUS_MEDIAN_IS_ARITHMETIC)
        self.assertTrue(sourceaudit.TOLERANCE_HID_A_SIXTH_CELL)

    def test_the_paper_was_unlocated_not_paywalled(self):
        """Recorded because it is the cheaper failure and the likelier one to
        repeat: a copy was on the machine while the file said unobtainable."""
        self.assertTrue(sourceaudit.WAS_NOT_PAYWALLED_BUT_UNLOCATED)

    def test_the_discrepancy_does_not_reach_the_conclusion(self):
        """18 against 20 moves the strict share from 15 to 17 per cent, and
        the argument runs on strict against drift, not on either alone."""
        self.assertTrue(provenance.BETALACTAMASE_CONCLUSION_IS_UNAFFECTED)
        recomputed, total = provenance.BETALACTAMASE_RECOMPUTED
        published, _total = provenance.BETALACTAMASE_ACCESSIBLE
        self.assertLess(abs(recomputed / total - published / total), 0.03)


class TestMain(unittest.TestCase):

    def test_main_runs_and_reports_success(self):
        self.assertEqual(0, provenance.main())


if __name__ == '__main__':
    unittest.main()
