""" Tests for the fitness provenance audit.

The classification is data and is pinned exactly, including that every entry
carries a checkable quote. The accessibility comparison is read off the same
landscapes slice 7 used, so the figures must agree with that slice.
"""

import unittest

from kaxis import provenance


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

    def test_betalactamase_matches_the_published_count(self):
        accessible, total = provenance.BETALACTAMASE_ACCESSIBLE
        self.assertEqual((18, 120), (accessible, total))


class TestMain(unittest.TestCase):

    def test_main_runs_and_reports_success(self):
        self.assertEqual(0, provenance.main())


if __name__ == '__main__':
    unittest.main()
