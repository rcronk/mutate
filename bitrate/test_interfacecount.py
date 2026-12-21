""" Tests for the several-bindings arithmetic. """

import io
import unittest
from contextlib import redirect_stdout

from bitrate import interfacecount as ic


class TestInterfaceCount(unittest.TestCase):

    def test_cumulative_hits(self):
        self.assertEqual([22, 49, 54], [ic.targets_hit(b) for b in ic.BUDGETS])

    def test_coverage_of_one_is_the_fraction(self):
        self.assertAlmostEqual(54 / 96, ic.coverage(1e10, 1)[0])

    def test_coverage_is_a_power(self):
        self.assertAlmostEqual((49 / 96) ** 6, ic.coverage(1e8, 6)[0])

    def test_interval_brackets_estimate(self):
        for budget in ic.BUDGETS:
            for k in ic.PARTS:
                est, low, high = ic.coverage(budget, k)
                self.assertTrue(low <= est <= high, (budget, k))

    def test_bindings_at_once(self):
        self.assertEqual([6, 4, 3], [ic.bindings_at_once(b, 129.6) for b in ic.BUDGETS])

    def test_main(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            ic.main()
        self.assertIn('Coverage', buf.getvalue())


if __name__ == '__main__':
    unittest.main()
