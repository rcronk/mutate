""" Tests for the Avida origin audit.

Every number is arithmetic on counts the paper reports, so each is pinned exactly,
including the checks that recompute the paper's own figures (5.9 mers, 5.81 mers,
the 50,000-year search) and the identity that ties the measured density to the
cost of naming one genome.
"""

import io
import math
import unittest
from contextlib import redirect_stdout

from kaxis import avida_origin as ao


class TestPublished(unittest.TestCase):

    def test_every_entry_has_a_quote_and_a_place(self):
        for key, entry in ao.PUBLISHED.items():
            self.assertEqual(3, len(entry), key)
            self.assertGreater(len(entry[1]), 20, f'{key} quote too short to check')

    def test_constants_agree_with_the_quotes(self):
        self.assertEqual(ao.PUBLISHED['found'][0], ao.REPLICATORS)
        self.assertEqual(ao.PUBLISHED['minimal'][0], ao.LENGTH)
        self.assertEqual(ao.PUBLISHED['three_instructions'][0],
                         ao.REPLICATION_INSTRUCTIONS)


class TestCensus(unittest.TestCase):

    def test_genome_count_is_2_09e11_not_the_discussions_2_8e11(self):
        self.assertEqual(208827064576, ao.genomes())

    def test_authors_unit_is_5_9_mers(self):
        self.assertAlmostEqual(5.9, ao.mers(), places=1)

    def test_sampled_estimate_is_5_81_mers(self):
        self.assertAlmostEqual(5.81, math.log(1e9 / ao.SAMPLED_PER_BILLION, 26), places=2)

    def test_price_is_27_8_bits_and_sample_agrees_within_a_bit(self):
        self.assertAlmostEqual(27.77, ao.price_bits(), places=2)
        self.assertLess(abs(ao.price_bits() - ao.sampled_price_bits()), 1.0)

    def test_density_identity(self):
        # density bits + log2(replicators) = bits to name one genome exactly.
        self.assertAlmostEqual(ao.exact_bits(),
                               ao.price_bits() + ao.multiplicity_bits())

    def test_price_is_far_inside_the_blind_jump_limit(self):
        self.assertLess(ao.price_bits(), 130.0 / 4)


class TestMachinery(unittest.TestCase):

    def test_inclusion_exclusion_on_a_small_case(self):
        # Length 3 over alphabet 3, all three symbols required: 3! = 6 strings.
        self.assertEqual(6, ao.contain_all(3, 3, 3))
        # Length 2 cannot hold three required symbols.
        self.assertEqual(0, ao.contain_all(3, 2, 3))

    def test_one_required_symbol(self):
        self.assertEqual(26 ** 8 - 25 ** 8, ao.contain_all(1))

    def test_split_adds_up(self):
        self.assertAlmostEqual(ao.price_bits(),
                               ao.contain_all_bits() + ao.arrangement_bits())

    def test_holding_the_instructions_is_the_smaller_part(self):
        self.assertAlmostEqual(6.13, ao.contain_all_bits(), places=2)
        self.assertGreater(ao.arrangement_bits(), 3 * ao.contain_all_bits())

    def test_every_replicator_fits_inside_the_containing_set(self):
        self.assertLess(ao.REPLICATORS, ao.contain_all())


class TestPapersOwnChecks(unittest.TestCase):

    def test_fifty_thousand_years(self):
        years = ao.search_years(15)
        self.assertGreater(years, 40000)
        self.assertLess(years, 60000)

    def test_length_seven_is_a_small_enumeration(self):
        self.assertEqual(26 ** 7, ao.genomes(7))
        self.assertLess(ao.search_years(7), 1e-3)


class TestMain(unittest.TestCase):

    def test_output_states_its_limits(self):
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            ao.main()
        text = buffer.getvalue()
        self.assertIn('derived, not the authors', text)
        self.assertIn('Two kinds of number', text)
        self.assertIn('fundamental aspect of biochemistry', text)


if __name__ == '__main__':
    unittest.main()
