""" Tests for machine.py. """

import unittest

from bitrate import machine


class TestMachine(unittest.TestCase):

    def test_bits_add_across_parts(self):
        self.assertEqual(24 * 37, machine.all_at_once_bits(24, 37))
        self.assertEqual(24 * 47, machine.all_at_once_bits(24, 37, 10))

    def test_three_generous_parts_fit_the_limit_and_four_do_not(self):
        self.assertEqual(3, machine.simultaneous_parts(133, 37))
        self.assertLess(133, machine.all_at_once_bits(4, 37))

    def test_interface_cost_reduces_what_fits(self):
        self.assertEqual(2, machine.simultaneous_parts(133, 37, 20))

    def test_no_part_fits_under_the_extrapolated_figures(self):
        self.assertEqual(0, machine.simultaneous_parts(133, 256))
        self.assertIsNone(machine.fewest_steps(24, 0))

    def test_fewest_steps_rounds_up(self):
        self.assertEqual(8, machine.fewest_steps(24, 3))
        self.assertEqual(12, machine.fewest_steps(24, 2))
        self.assertEqual(24, machine.fewest_steps(24, 1))


if __name__ == '__main__':
    unittest.main()
