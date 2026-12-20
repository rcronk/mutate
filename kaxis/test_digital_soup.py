""" Tests for the digital primordial soup audit.

The numbers are arithmetic on constants the paper prints (Table 1, Methods 4.5), so
each is pinned, and the quotes are checked in the saved text by the audit script.
"""

import io
import math
import unittest
from contextlib import redirect_stdout

from kaxis import digital_soup as ds


class TestConstants(unittest.TestCase):

    def test_population_is_32_niches_of_128_squared(self):
        self.assertEqual(32 * 128 * 128, ds.TAPES)
        self.assertEqual(524288, ds.TAPES)

    def test_tape_is_256_bits(self):
        self.assertEqual(256, ds.tape_bits())

    def test_every_entry_has_a_quote_and_a_place(self):
        for key, entry in ds.PUBLISHED.items():
            self.assertEqual(3, len(entry), key)
            self.assertGreater(len(entry[1]), 20, key)


class TestBits(unittest.TestCase):

    def test_exact_bits_of_the_replicators(self):
        self.assertEqual(32, ds.exact_bits(ds.LDIR_BYTES))
        self.assertEqual(88, ds.exact_bits(ds.LDD_BYTES))
        self.assertEqual(16, ds.exact_bits(ds.LOAD_PUSH_MOTIF_BYTES))

    def test_interaction_upper_bound(self):
        self.assertEqual(26214400, ds.interactions_upper())
        self.assertAlmostEqual(24.64, ds.bits_of(ds.interactions_upper()), places=2)

    def test_ldir_string_is_not_in_the_initial_soup(self):
        self.assertAlmostEqual(2.0 ** 19 / 2.0 ** 32, ds.expected_in_initial_soup(4))
        self.assertLess(ds.expected_in_initial_soup(4), 1e-3)

    def test_offsets_scale_linearly(self):
        self.assertAlmostEqual(29 * ds.expected_in_initial_soup(4),
                               ds.expected_in_initial_soup(4, offsets=29))

    def test_chance_matches_bits(self):
        self.assertEqual(-32, math.log2(ds.fixed_offset_chance(4)))

    def test_mutation_events(self):
        self.assertEqual(8192, ds.mutation_events(1))


class TestOutput(unittest.TestCase):

    def test_output_states_its_limits(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            ds.main()
        text = buf.getvalue()
        self.assertIn('Two kinds of number', text)
        self.assertIn('Preprint', text)
        self.assertIn('designed block copy', text)


if __name__ == '__main__':
    unittest.main()
