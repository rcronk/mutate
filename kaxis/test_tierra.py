""" Tests for the Tierra audit.

The arithmetic is exact and pinned. The transcribed table is checked for internal
consistency (26 rows, as the source says) and for the structural claims the module
makes about it, so a mistranscribed row that changed a claim would fail here.
"""

import io
import math
import unittest
from contextlib import redirect_stdout

from kaxis import tierra


class TestPublished(unittest.TestCase):

    def test_every_entry_has_a_quote_and_a_place(self):
        for key, entry in tierra.PUBLISHED.items():
            self.assertEqual(3, len(entry), key)
            self.assertGreater(len(entry[1]), 20, f'{key} quote too short to check')
            self.assertTrue(entry[2], f'{key} has no source location')

    def test_five_bits_per_instruction(self):
        self.assertAlmostEqual(5.0, tierra.BITS_PER_INSTRUCTION)

    def test_ancestor_genome_is_400_bits(self):
        self.assertAlmostEqual(400.0, tierra.genome_bits())

    def test_standish_density_is_300_bits(self):
        self.assertAlmostEqual(300.0, tierra.standish_density_bits())

    def test_nop_count_agrees_with_the_quote(self):
        self.assertEqual(tierra.ANCESTOR_NOPS, tierra.PUBLISHED['nops'][0])
        self.assertLess(tierra.ANCESTOR_NOPS, tierra.ANCESTOR_LENGTH)


class TestTable(unittest.TestCase):

    def test_twenty_six_archetypes(self):
        self.assertEqual(26, len(tierra.ARCHETYPES))

    def test_names_are_unique(self):
        names = [row[0] for row in tierra.ARCHETYPES]
        self.assertEqual(len(names), len(set(names)))

    def test_name_prefix_is_the_genome_length_in_range(self):
        for name, _, _, _ in tierra.ARCHETYPES:
            self.assertTrue(name[:4].isdigit(), name)
            self.assertLessEqual(int(name[:4]), 400, name)

    def test_c2_never_below_the_non_volatile_count_by_a_wide_margin(self):
        # Standish: the non-volatile count is a good proxy and the worst case
        # was 58% off. One row (0155aab) is printed with C2 = 5 against CNV = 4.
        for name, _, cnv, c2 in tierra.ARCHETYPES:
            self.assertLessEqual(c2 / cnv, 1.6, name)

    def test_ancestor_is_the_top_row(self):
        self.assertTrue(tierra.ancestor_is_top())
        self.assertEqual('0080aaa', tierra.rank_by_c2()[0][0])

    def test_top_claim_fails_if_a_row_is_inflated(self):
        rows = list(tierra.ARCHETYPES) + [('0999zzz', 4000, 90, 80.0)]
        self.assertFalse(tierra.ancestor_is_top(rows))

    def test_best_after_excludes_early_rows(self):
        best = tierra.best_after(100)
        self.assertGreater(best[1], 100)
        self.assertLess(best[3], tierra.ancestor_row()[3])

    def test_best_after_with_nothing_later(self):
        self.assertIsNone(tierra.best_after(10 ** 9))

    def test_ancestor_is_beyond_the_blind_jump_limit(self):
        bits = tierra.c2_bits(tierra.ancestor_row()[3])
        self.assertAlmostEqual(349.79, bits, places=2)
        self.assertGreater(tierra.excess_over_jump(bits), 200)

    def test_excess_is_arithmetic(self):
        self.assertAlmostEqual(20.0, tierra.excess_over_jump(150.0, 130.0))
        self.assertTrue(math.isclose(0.0, tierra.excess_over_jump(130.0)))


class TestMain(unittest.TestCase):

    def test_output_states_its_limits(self):
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            tierra.main()
        text = buffer.getvalue()
        self.assertIn('not functional information', text)
        self.assertIn('One run, one phenotype definition', text)
        self.assertIn('top of table: True', text)


if __name__ == '__main__':
    unittest.main()
