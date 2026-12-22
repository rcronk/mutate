""" Tests for the ribosome partner counts and the deletion comparison. """

import io
import itertools
import unittest
from contextlib import redirect_stdout

from bitrate import ribosome as rb


class TestRibosome(unittest.TestCase):

    def setUp(self):
        self.data = rb.load()

    def test_protein_count_and_missing_chains(self):
        counts = rb.protein_counts(self.data)
        self.assertEqual(49, len(counts))
        for absent in ('L1', 'L10', 'L11', 'S1'):
            self.assertNotIn(absent, counts)

    def test_deletable_list_is_22(self):
        self.assertEqual(22, len(rb.DELETABLE))
        self.assertEqual(32, rb.not_deletable())

    def test_partners_on_a_toy_structure(self):
        toy = {'chains': ['S1', 'S2', '16S rRNA'],
               'pairs': {'4.0': [['S1', 'S2', 9], ['16S rRNA', 'S1', 50]]}}
        self.assertEqual({'S1': 1, 'S2': 0}, rb.protein_counts(toy))
        self.assertEqual({'S1': 2, 'S2': 1}, rb.protein_counts(toy, minimum=1))

    def test_no_protein_has_more_than_six_partners_at_any_threshold(self):
        for row in rb.sensitivity(self.data):
            self.assertLessEqual(row[3], 6, row)

    def test_rrnas_are_the_hubs(self):
        found = rb.partners(self.data)
        for name in ('16S rRNA', '23S rRNA'):
            self.assertGreater(sum(map(rb.is_protein, found[name])), 6)

    def test_permutation_matches_brute_force(self):
        values, chosen = [1, 1, 2, 3, 5, 6], [1, 2]
        sums = [sum(c) for c in itertools.combinations(values, 2)]
        self.assertAlmostEqual(sum(s <= 3 for s in sums) / len(sums),
                               rb.permutation_p(values, chosen))

    def test_main(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rb.main()
        self.assertIn('Not deletable one at a time: 32 of 54', buf.getvalue())


if __name__ == '__main__':
    unittest.main()
