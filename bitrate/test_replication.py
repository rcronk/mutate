""" Tests for the copier-circle arithmetic. """

import io
import math
import unittest
from contextlib import redirect_stdout

from bitrate import replication as rp
from bitrate import threshold


class TestReplication(unittest.TestCase):  # pylint: disable=too-many-public-methods

    def test_table_rows_sum_to_the_papers_34(self):
        self.assertEqual(34, rp.preservation_total())
        self.assertEqual(34, rp.PRESERVATION_TEXT[0])

    def test_mutual_dependence_is_229_of_473(self):
        total, fraction = rp.mutual_dependence()
        self.assertEqual(229, total)
        self.assertAlmostEqual(0.484, fraction, places=3)

    def test_linking_number(self):
        self.assertAlmostEqual(51057.7, rp.linking_number(531000), places=1)

    def test_error_free_chance_for_45_nt(self):
        self.assertAlmostEqual(0.941 ** 45, 10 ** rp.perfect_copy_log10(45, 0.941))

    def test_error_free_copy_of_34_genes_is_below_1e_1000(self):
        length = int(round(34 * rp.mean_gene_bp()))
        self.assertLess(rp.perfect_copy_log10(length, 0.941), -1000)

    def test_bound_scales_inversely_with_length(self):
        self.assertAlmostEqual(rp.max_error_rate(45, 2) * 45,
                               rp.max_error_rate(4500, 2) * 4500)
        self.assertAlmostEqual(math.log(2), rp.max_error_rate(10, 2) * 10)

    def test_gap_grows_with_length(self):
        short = rp.fidelity_gap(45, 0.941, 2.0)
        long = rp.fidelity_gap(38000, 0.941, 2.0)
        self.assertGreater(long, 100 * short)

    def test_equation_2_reproduces_the_papers_lengths(self):
        low, high = rp.KUN_THRESHOLD_NT
        for neutral in rp.KUN_NEUTRAL:
            length = rp.kun_length(rp.KUN_FIDELITY, neutral)
            self.assertGreaterEqual(length, low * 0.99)
            self.assertLessEqual(length, high * 1.01)

    def test_equation_2_reproduces_the_papers_250_for_the_polymerase_ribozyme(self):
        self.assertAlmostEqual(250, rp.kun_length(0.97), delta=15)

    def test_allowed_error_inverts_the_length(self):
        length = rp.kun_length(0.999)
        self.assertAlmostEqual(0.001, rp.kun_allowed_error(length), places=6)

    def test_most_of_the_gain_is_the_advantage_not_neutrality(self):
        advantage_gain, neutral_gain = rp.relaxation_parts()
        self.assertGreater(advantage_gain, 8)
        self.assertLess(neutral_gain, 1.4)

    def test_relaxed_gap_for_34_genes_is_still_hundreds(self):
        length = int(round(34 * rp.mean_gene_bp()))
        self.assertGreater(rp.relaxed_gap(length, 0.941), 100)

    def test_a_45_nt_copier_is_inside_the_relaxed_limit(self):
        self.assertLess(rp.relaxed_gap(45, 0.941), 1)

    def test_copying_one_gene_at_a_time_cuts_the_gap_but_leaves_it_above_one(self):
        gene = int(round(rp.mean_gene_bp()))
        whole = rp.relaxed_gap(34 * gene, 0.941)
        single = rp.relaxed_gap(gene, 0.941)
        self.assertGreater(whole / single, 20)
        self.assertGreater(single, 1)

    def test_best_directed_copier_is_inside_the_relaxed_limit_on_itself(self):
        self.assertLess(rp.relaxed_gap(rp.TC9Y['length'], rp.TC9Y['fidelity']), 1)
        self.assertGreater(rp.fidelity_gap(rp.TC9Y['length'], rp.TC9Y['fidelity'], 2.0), 5)

    def test_best_directed_copier_still_misses_the_gene_set(self):
        length = int(round(34 * rp.mean_gene_bp()))
        self.assertGreater(rp.relaxed_gap(length, rp.TC9Y['fidelity']), 100)
        gene = int(round(rp.mean_gene_bp()))
        self.assertGreater(rp.relaxed_gap(gene, rp.TC9Y['fidelity']), 1)

    def test_ribozyme_abundance_bits_are_far_below_the_blind_jump_limit(self):
        limit = threshold.jump_limit(threshold.CELLS_EVER[0])
        self.assertAlmostEqual(53.2, rp.abundance_bits(rp.QT_FOLD_ABUNDANCE), places=1)
        self.assertAlmostEqual(41.9, rp.pool_bound_bits(), places=1)
        self.assertLess(rp.abundance_bits(rp.QT_FOLD_ABUNDANCE), limit / 2)

    def test_self_copied_fraction_is_at_most_a_fifth(self):
        self.assertAlmostEqual(0.207, rp.self_copied_fraction_max(), places=3)

    def test_qt45_abundance_reproduces_the_supplement(self):
        self.assertAlmostEqual(9.5e-17, rp.qt45_abundance(), delta=0.05e-17)
        self.assertEqual(30, len(rp.QT45_SINGLES))

    def test_required_advantage_matches_the_papers_fig_s32(self):
        qt = rp.required_advantage(*rp.BOTH_STRANDS['QT45'])
        self.assertAlmostEqual(166, qt, delta=3)
        self.assertLess(abs(math.log(rp.required_advantage(*rp.BOTH_STRANDS['tC9Y']) / 1.1e4)), 0.1)
        t5 = rp.required_advantage(*rp.BOTH_STRANDS['t5+1'])
        self.assertLess(abs(math.log(t5 / 2.6e6)), 0.25)

    def test_longer_copiers_need_far_larger_advantages(self):
        values = [rp.required_advantage(*v) for v in rp.BOTH_STRANDS.values()]
        self.assertEqual(sorted(values), values)

    def test_copier_errors_are_ordered(self):
        values = list(rp.COPIERS.values())
        self.assertEqual(sorted(values, reverse=True), values)

    def test_main(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rp.main()
        self.assertIn('229 of 473', buf.getvalue())


if __name__ == '__main__':
    unittest.main()
