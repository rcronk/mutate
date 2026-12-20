""" Tests for the Computational Life audit.

The arithmetic follows from constants read in the authors' code and paper, and is
pinned exactly. The structural claims (a blind jump cannot pay for the replicator;
failures sit at the long-replicator end) are checked so a changed constant that
reversed a claim would fail here.
"""

import io
import math
import unittest
from contextlib import redirect_stdout

from kaxis import computational_life as cl


class TestPublished(unittest.TestCase):

    def test_every_entry_has_a_quote_and_a_place(self):
        for key, entry in cl.PUBLISHED.items():
            self.assertEqual(3, len(entry), key)
            self.assertGreater(len(entry[1]), 20, f'{key} quote too short to check')
            self.assertTrue(entry[2], key)

    def test_every_code_fact_names_its_file(self):
        for key, entry in cl.CODE.items():
            self.assertEqual(3, len(entry), key)
            self.assertTrue(entry[1].endswith(('.cc', '.h')), key)

    def test_code_constants_match_the_papers_defaults(self):
        self.assertEqual(131072, cl.CODE['programs'][0])
        self.assertAlmostEqual(0.000244, cl.CODE['mutation_prob'][0], places=6)


class TestArithmetic(unittest.TestCase):

    def test_pairs_per_epoch_is_half_the_programs(self):
        self.assertEqual(65536, cl.pairs_per_epoch())
        self.assertEqual(5, cl.pairs_per_epoch(10))

    def test_executions_in_a_16k_run(self):
        self.assertEqual(16384 * 65536, cl.executions(16 * 1024))
        self.assertAlmostEqual(30.0, cl.bits_of(cl.executions(16 * 1024)))

    def test_figure_4_replicator_has_sixteen_coding_characters(self):
        self.assertEqual(16, len(cl.FIGURE_4_REPLICATOR))
        for char in cl.FIGURE_4_REPLICATOR:
            self.assertIn(char, '<>{}-+.,[]')

    def test_exact_bits(self):
        self.assertAlmostEqual(128.0, cl.exact_bits(16))
        self.assertAlmostEqual(8.0, cl.exact_bits(1))

    def test_blind_jump_cannot_pay_for_the_figure_4_replicator(self):
        self.assertGreater(cl.shortfall_bits(16, 16 * 1024), 90)

    def test_the_initial_soup_does_not_contain_it_by_chance(self):
        self.assertLess(cl.initial_soup_chance(16), 1e-30)

    def test_a_one_byte_replicator_is_in_the_initial_soup_many_times(self):
        # 131072 tapes x 64 bytes = 8,388,608 positions, one in 256 is the byte.
        self.assertAlmostEqual(8388608 / 256, cl.initial_soup_chance(1), places=3)

    def test_chance_formula_counts_positions(self):
        self.assertTrue(math.isclose(cl.initial_soup_chance(64, programs=1), 2.0 ** -512))


class TestLanguages(unittest.TestCase):

    def test_published_lengths_agree_with_the_table(self):
        lengths = {name: n for name, n, _ in cl.LANGUAGES}
        self.assertEqual(cl.PUBLISHED['subleq_60'][0], lengths['SUBLEQ'])
        self.assertEqual(cl.PUBLISHED['rsubleq_25'][0], lengths['RSUBLEQ4'])
        self.assertEqual(cl.PUBLISHED['trivial_forth'][0],
                         lengths['Forth (soup variant)'])

    def test_every_language_that_failed_has_a_longer_replicator_than_every_success(self):
        emerged = [n for _, n, ok in cl.LANGUAGES if ok]
        failed = [n for _, n, ok in cl.LANGUAGES if not ok]
        self.assertLess(max(emerged), min(failed))


class TestMain(unittest.TestCase):

    def test_output_states_its_limits(self):
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            cl.main()
        text = buffer.getvalue()
        self.assertIn('preprint', text.lower())
        self.assertIn('not the right bound here', text)
        self.assertIn('three languages do not fit a law', text)


if __name__ == '__main__':
    unittest.main()
