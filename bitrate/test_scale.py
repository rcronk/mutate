""" Tests for the fits-at-scale arithmetic. """

import io
import unittest
from contextlib import redirect_stdout

from bitrate import scale


class TestScale(unittest.TestCase):

    def test_floor_is_one_fit_per_complex(self):
        self.assertEqual(62 + 116, dict(scale.FITS)['small bacterium, soluble complexes, at least'])

    def test_all_at_once(self):
        self.assertAlmostEqual(178 * 19.9, scale.all_at_once_bits(178, 19.9))

    def test_single_fit_steps_cost_the_fit_plus_log_steps(self):
        self.assertAlmostEqual(19.9 + 7.4757, scale.cost_bits(178, 19.9, 1), places=3)

    def test_largest_group_does_not_depend_much_on_scale(self):
        for bits in scale.BITS_PER_FIT:
            small = scale.largest_group(23, bits, 129.6)
            large = scale.largest_group(178, bits, 129.6)
            self.assertLessEqual(small - large, 1, bits)

    def test_largest_group_is_the_boundary(self):
        for bits in scale.BITS_PER_FIT:
            g = scale.largest_group(178, bits, 129.6)
            self.assertLessEqual(scale.cost_bits(178, bits, g), 129.6)
            self.assertGreater(scale.cost_bits(178, bits, g + 1), 129.6)

    def test_nothing_fits_a_tiny_limit(self):
        self.assertEqual(0, scale.largest_group(178, 19.9, 10))

    def test_main(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            scale.main()
        self.assertIn('no intermediates', buf.getvalue())


if __name__ == '__main__':
    unittest.main()
