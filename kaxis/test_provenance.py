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

MIC_TABLE = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'ridge',
                         'data', 'weinreich2006_betalactamase_mic.csv')
MIC_SITES = ('g4205a', 'A42G', 'E104K', 'M182T', 'G238S')


def strictly_accessible_paths():
    """ Recomputes the accessibility count from the deposited table under the
    criterion ridge/data/SOURCE.md states: MIC increases at every step.

    :return: (accessible, total) over all orderings of the five mutations. """
    with open(MIC_TABLE, encoding='utf-8') as handle:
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

    def test_betalactamase_published_count_does_not_reproduce(self):
        """The old version of this test asserted (18, 120) == (18, 120), which
        cannot fail and is why a published figure and a recomputed one sat in
        this repository for weeks without being compared. This one recomputes
        from the deposited table.

        It passes on a KNOWN, RECORDED discrepancy and fails the moment either
        side of it moves: if the data or the recomputation changes, or if
        somebody "corrects" the published constant to the recomputed value and
        so hides the discrepancy instead of resolving it."""
        published, total = provenance.BETALACTAMASE_ACCESSIBLE
        recomputed, recomputed_total = provenance.BETALACTAMASE_RECOMPUTED
        self.assertEqual((published, total), (18, 120))
        self.assertEqual(total, recomputed_total)
        self.assertEqual(strictly_accessible_paths(),
                         (recomputed, recomputed_total))
        self.assertNotEqual(published, recomputed)
        self.assertTrue(provenance.BETALACTAMASE_DOES_NOT_REPRODUCE)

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
        self.assertEqual(len(cells), 5)
        for triple, genotype in (((0.063, 0.063, 0.088), '00010'),
                                 ((0.18, 0.18, 0.13), '00110'),
                                 ((1500, 1500, 2100), '11101')):
            _median, mean = cells[genotype]
            self.assertAlmostEqual(sum(triple) / 3, mean,
                                   delta=max(1e-4, 0.005 * mean), msg=genotype)
        self.assertTrue(sourceaudit.MEAN_VERSUS_MEDIAN_IS_ARITHMETIC)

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
