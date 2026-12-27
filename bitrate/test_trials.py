""" Tests for trials.py - the per-cell trial count, bounded in both directions. """

import math
import unittest

from bitrate import threshold
from bitrate import trials


class CancellationTest(unittest.TestCase):
    """ The structural result: the loci terms cancel exactly. """

    def test_the_two_terms_cancel_at_every_locus_count(self):
        """Widening the target buys exactly what diluting the supply costs."""
        for loci in (2, 64, 4000, 4000000, 3200000000):
            total, cancels = trials.the_two_terms_cancel(loci)
            self.assertTrue(cancels, loci)
            self.assertAlmostEqual(total, 0.0, places=9)

    def test_the_terms_are_equal_and_opposite(self):
        """Not a coincidence of one value: they are negatives by construction."""
        for loci in (10, 1000, 1e6):
            self.assertAlmostEqual(trials.loci_multiplier_bits(loci),
                                   -trials.per_locus_dilution_bits(loci))

    def test_the_cancellation_is_pinned_as_the_argument(self):
        """If this flag ever goes False the module's premise has changed."""
        self.assertTrue(trials.LOCI_TERM_CANCELS_DILUTION)


class OneLocusTest(unittest.TestCase):
    """ A cell holds one allele, so one locus gets no multiplier. """

    def test_trials_at_one_locus_is_the_cell_count(self):
        """No multiplier, however many loci the genome carries."""
        self.assertEqual(trials.trials_at_one_locus(1e40), 1e40)
        self.assertEqual(trials.trials_at_one_locus(7), 7)


class CorrectionTest(unittest.TestCase):
    """ The correction is log2(mu), and its sign follows mu. """

    def test_distinct_variants_scales_with_mu(self):
        """A variant needs a mutation, so mu is the supply."""
        self.assertAlmostEqual(trials.distinct_variants(1e12, 1e-3), 1e9)
        self.assertAlmostEqual(trials.distinct_variants(1e12, 10.0), 1e13)

    def test_correction_is_log2_of_mu(self):
        """The whole correction, with no locus count in it."""
        self.assertAlmostEqual(trials.correction_bits(1.0), 0.0)
        self.assertAlmostEqual(trials.correction_bits(0.5), -1.0)
        self.assertAlmostEqual(trials.correction_bits(2.0), 1.0)

    def test_a_low_mutation_rate_lowers_the_limit(self):
        """Cells-ever over-counts genotypes whenever mu is below one."""
        cells = 1e40
        self.assertLess(trials.corrected_jump_limit(cells, 1e-3),
                        threshold.jump_limit(cells))

    def test_a_high_mutation_rate_raises_it(self):
        """Reported rather than hidden: mu above one goes the other way."""
        cells = 1e40
        self.assertGreater(trials.corrected_jump_limit(cells, 100.0),
                           threshold.jump_limit(cells))

    def test_the_assumption_is_generous_below_one(self):
        """The finding that goes against this repository's own interest."""
        self.assertTrue(trials.the_assumption_is_generous(1e-3))
        self.assertFalse(trials.the_assumption_is_generous(1.0))
        self.assertFalse(trials.the_assumption_is_generous(70.0))


class BoundTest(unittest.TestCase):
    """ The red team's open item: is the correction bounded? """

    def test_the_correction_is_bounded_both_ways(self):
        """Finding 4 said neither direction was bounded. Both now are."""
        down, up = trials.bounded_both_ways()
        self.assertLess(down, 0.0)
        self.assertGreater(up, 0.0)
        self.assertGreater(down, -15.0)
        self.assertLess(up, 10.0)

    def test_the_bound_is_small_beside_the_limit_it_corrects(self):
        """Both ends are under a tenth of the ~133-bit limit."""
        down, up = trials.bounded_both_ways()
        limit = threshold.jump_limit(threshold.CELLS_EVER[1])
        self.assertLess(max(abs(down), abs(up)), limit / 10.0)

    def test_the_table_brackets_mu_equals_one(self):
        """The sign change must be inside the reported range."""
        rows = trials.table()
        self.assertTrue(any(row[3] for row in rows))
        self.assertTrue(any(not row[3] for row in rows))

    def test_the_table_is_monotonic_in_mu(self):
        """Sanity: more mutations, more variants, higher limit."""
        rows = trials.table()
        limits = [row[2] for row in rows]
        self.assertEqual(limits, sorted(limits))


class HonestyTest(unittest.TestCase):
    """ The unsourced parameter must stay labelled. """

    def test_mu_is_now_read_at_source(self):
        """Closed hours after it opened: Drake 1991, body and all."""
        mu, source, body, ambiguous = trials.the_measured_rate()
        self.assertEqual(mu, 0.0033)
        self.assertIn('PMC52253', source)
        self.assertIn('read at source', source)
        self.assertTrue(body)
        self.assertFalse(ambiguous)

    def test_the_denominator_is_the_whole_genome(self):
        """The abstract's "nonfrivolous fraction" is not what was computed."""
        self.assertIn('entire genome', trials.DRAKE_DENOMINATOR)
        self.assertIn('replication', trials.DRAKE_DENOMINATOR)

    def test_the_recovered_rates_reproduce_drakes_own_summary(self):
        """The check that the right eleven values were read out of the body."""
        mean, stated, fold, stated_fold, agree = \
            trials.the_recovered_set_reproduces_drake()
        self.assertTrue(agree)
        self.assertAlmostEqual(mean, stated, places=3)
        self.assertAlmostEqual(fold, stated_fold, delta=0.1)
        self.assertEqual(len(trials.DRAKE_RATES),
                         trials.DRAKE_RATES_ESTIMATED
                         - trials.DRAKE_OUTLIERS_EXCLUDED)

    def test_the_measured_correction_is_about_minus_eight_bits(self):
        """And the whole eleven-organism set spans under 1.5 bits."""
        mid, low, high = trials.measured_correction()
        self.assertLess(mid, -8.0)
        self.assertGreater(mid, -8.5)
        self.assertLess(high - low, 1.5)

    def test_the_sign_is_robust(self):
        """It takes a 300-fold error in mu to flip the correction positive."""
        negative, bits, flip, _ = trials.how_wrong_could_it_be()
        self.assertTrue(negative)
        self.assertLess(bits, 0.0)
        self.assertGreater(flip, 250.0)

    def test_the_invariance_is_recorded(self):
        """6,500-fold of genome size, 1.3 bits of per-genome spread."""
        gsize, perbase, pergenome, spread = \
            trials.the_constancy_is_the_striking_part()
        self.assertGreater(gsize, 1000.0)
        self.assertGreater(perbase, 1000.0)
        self.assertLess(pergenome, 3.0)
        self.assertLess(spread, 1.5)

    def test_the_uncovered_regimes_are_named(self):
        """Drake covers DNA microbes only, and the module must say so."""
        self.assertFalse(trials.DRAKE_COVERS_RNA_VIRUSES)
        self.assertFalse(trials.DRAKE_COVERS_MULTICELLULAR_EUKARYOTES)
        items = trials.what_this_does_not_touch()
        self.assertTrue(any('RNA virus' in x for x in items))

    def test_the_conclusion_does_not_depend_on_the_value(self):
        """Widen the range tenfold each way; it stays small."""
        down, up = trials.bounded_both_ways((1e-4, 1e3))
        limit = threshold.jump_limit(threshold.CELLS_EVER[1])
        self.assertLess(max(abs(down), abs(up)), limit / 8.0)

    def test_caveats_are_listed(self):
        """Including the one that undercuts the independence assumption."""
        items = trials.what_this_does_not_touch()
        self.assertGreaterEqual(len(items), 4)
        self.assertTrue(any('clonal' in x for x in items))
        self.assertTrue(any('source' in x for x in items))

    def test_math_import_is_used(self):
        """Guard against the module drifting away from exact log2."""
        self.assertAlmostEqual(trials.correction_bits(8.0), math.log2(8.0))


if __name__ == '__main__':
    unittest.main()
