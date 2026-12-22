""" Tests for the copier-circle arithmetic. """

import io
import math
import unittest
from contextlib import redirect_stdout

from bitrate import replication as rp


class TestReplication(unittest.TestCase):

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

    def test_kun_relaxation_is_about_ten(self):
        self.assertAlmostEqual(10.1, rp.relaxation_factor(), places=1)

    def test_relaxed_gap_is_the_plain_gap_over_the_factor(self):
        plain = rp.fidelity_gap(38000, 0.941, 2.0)
        self.assertAlmostEqual(plain / rp.relaxation_factor(), rp.relaxed_gap(38000, 0.941))
        self.assertGreater(rp.relaxed_gap(38000, 0.941), 100)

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
