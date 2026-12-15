""" Tests for the luck budget arithmetic. """

import unittest

from bitrate import luck


class TestLuck(unittest.TestCase):

    def test_bits_are_log2_of_trials(self):
        self.assertAlmostEqual(10.0, luck.luck_bits(1024))

    def test_trials_multiply_the_four_factors(self):
        self.assertAlmostEqual(luck.AVOGADRO * 6.0, luck.trials(1.0, 1.0, 2.0, 3.0))

    def test_a_millionfold_error_in_trials_is_twenty_bits(self):
        base = luck.trials(*luck.SCENARIOS['modest'])
        self.assertAlmostEqual(19.93, luck.luck_bits(base * 1e6) - luck.luck_bits(base),
                               places=2)

    def test_budget_brackets(self):
        modest = luck.luck_bits(luck.trials(*luck.SCENARIOS['modest']))
        generous = luck.luck_bits(luck.trials(*luck.SCENARIOS['generous']))
        self.assertAlmostEqual(136.0, modest, delta=1.0)
        self.assertAlmostEqual(167.0, generous, delta=1.0)
        self.assertGreater(modest, luck.KEEFE_SZOSTAK_BITS)
        self.assertLess(luck.longest_exact_rna(generous),
                        luck.POLYMERASE_RIBOZYME_NUCLEOTIDES[0])


if __name__ == '__main__':
    unittest.main()
