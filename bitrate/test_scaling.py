""" Tests for scaling.py: measured functional information against the two limits."""

import unittest

from bitrate import scaling, threshold


class TestScaling(unittest.TestCase):
    """The ledger, the hole in it, and the correction it carries."""

    def test_every_figure_is_recorded_with_its_method(self):
        for name, (value, kind, note) in scaling.TARGETS.items():
            self.assertIn(kind, scaling.KINDS, name)
            self.assertGreater(value, 0.0, name)
            self.assertGreater(len(note), 30, name)

    def test_no_counted_frequency_reaches_the_blind_search_limit(self):
        limit = threshold.jump_limit(threshold.CELLS_EVER[0])
        for name in scaling.of_kind(*scaling.DIRECT):
            self.assertLess(scaling.bits_of(name), limit, name)

    def test_nothing_above_the_limit_was_ever_counted(self):
        limit = threshold.jump_limit(threshold.CELLS_EVER[1])
        for name, (value, kind, _) in scaling.TARGETS.items():
            if value > limit:
                self.assertNotIn(kind, scaling.DIRECT, name)

    def test_method_predicts_which_side_of_the_line_a_figure_falls_on(self):
        """The central claim: the split is by method, with no exceptions either way."""
        limit = threshold.jump_limit(threshold.CELLS_EVER[1])
        soft = (scaling.EXTRAPOLATED, scaling.COMPUTED, scaling.SECONDARY)
        for name, (value, kind, _) in scaling.TARGETS.items():
            if kind in scaling.DIRECT + (scaling.ALIGNMENT, scaling.LANDSCAPE,
                                         scaling.PATTERNED):
                self.assertLess(value, limit, name)
            else:
                self.assertIn(kind, soft, name)

    def test_the_empirical_hole_is_wide_and_contains_the_limit(self):
        low, high = scaling.empirical_hole()
        limit = threshold.jump_limit(threshold.CELLS_EVER[1])
        self.assertLess(low, limit)
        self.assertGreater(high, limit)
        self.assertGreater(high - low, 100.0)

    def test_the_largest_counted_figure_is_the_ribozyme_motif(self):
        name, value = scaling.largest_counted()
        self.assertIn('Gianni', name)
        self.assertAlmostEqual(value, 41.9, delta=0.2)

    def test_bits_agree_with_the_threshold_module(self):
        self.assertAlmostEqual(scaling.bits_of('Axe 2004, low end'),
                               threshold.bits(1e-77), places=6)
        self.assertAlmostEqual(scaling.bits_of('Keefe and Szostak 2001'),
                               threshold.bits(1e-11), places=6)

    def test_selection_budget_dwarfs_a_genome(self):
        """Recorded because it refutes the total-information form of the argument."""
        self.assertGreater(scaling.budget_exceeds_genome(), 1e4)
        self.assertGreater(scaling.selection_budget(1.3e12), 1e11)

    def test_a_genome_is_far_above_anything_measured(self):
        biggest = max(value for value, _, _ in scaling.TARGETS.values())
        self.assertGreater(scaling.UNMEASURED['JCVI-syn3.0 genome'], 1000 * biggest)

    def test_sorting_helpers(self):
        counted = scaling.of_kind(*scaling.DIRECT)
        self.assertEqual(len(counted), 2)
        self.assertLess(scaling.bits_of(counted[0]), scaling.bits_of(counted[1]))
        self.assertEqual(scaling.of_kind('nonesuch'), ())

    def test_taylor_is_no_longer_counted_as_a_random_frequency(self):
        """Checked at source 2026-12-24: the libraries were binary-patterned, not random."""
        _, kind, note = scaling.TARGETS['Taylor 2001, chorismate mutase']
        self.assertEqual(kind, scaling.PATTERNED)
        self.assertIn('binary-patterned', note)
        self.assertNotIn('Taylor 2001, chorismate mutase', scaling.of_kind(*scaling.DIRECT))

    def test_the_hole_begins_at_the_measurement_ceiling(self):
        """The gap is unreachable, not neglected: no library is big enough to probe it."""
        self.assertTrue(scaling.hole_is_unreachable())
        self.assertGreater(scaling.measurement_ceiling(), scaling.largest_counted()[1])
        self.assertLess(scaling.measurement_ceiling(),
                        threshold.jump_limit(threshold.CELLS_EVER[0]))

    def test_the_ceiling_follows_the_largest_library(self):
        self.assertAlmostEqual(scaling.measurement_ceiling(1e14), 46.5, delta=0.1)
        self.assertAlmostEqual(scaling.measurement_ceiling(1e13), 43.2, delta=0.1)

    def test_main_runs(self):
        self.assertEqual(scaling.main(), 0)


if __name__ == '__main__':
    unittest.main()
