""" Tests for rarityaxis.py. Written against the frozen rules, before values. """

import unittest

from bitrate import rarityaxis


class FreezeTest(unittest.TestCase):
    """ The rules were frozen before any value existed. """

    def test_the_freeze_is_recorded(self):
        self.assertEqual('2027-01-01', rarityaxis.RULES_FROZEN_ON)
        self.assertTrue(rarityaxis.RESULTS_WERE_EMPTY_WHEN_RULES_WERE_FROZEN)

    def test_five_rules_and_five_falsifiers(self):
        self.assertEqual(5, len(rarityaxis.RULES))
        self.assertEqual(5, len(rarityaxis.FALSIFIERS))

    def test_a_falsifier_is_predicted_before_the_values_exist(self):
        """ Being wrong about this has to be visible afterwards. """
        self.assertEqual('F4', rarityaxis.PREDICTED_FALSIFIER)
        self.assertIn('substrate', rarityaxis.PREDICTION_REASON)

    def test_both_ground_cases_are_named(self):
        """ groundcase.RULE requires a case whose answer is known
        independently; this module carries one of each sign. """
        self.assertIn('914', rarityaxis.POSITIVE_GROUND_CASE)
        self.assertIn('refused', rarityaxis.NEGATIVE_GROUND_CASE)

    def test_a_falsifier_fires_if_the_axis_refuses_nothing(self):
        """ The F5 inversion. A ledger that accepts everything is useless. """
        self.assertIn('refuses none', ' '.join(rarityaxis.FALSIFIERS))


class UnitTest(unittest.TestCase):
    """ The conversion itself, which everything else depends on. """

    def test_bits_of_a_half_is_one(self):
        self.assertAlmostEqual(1.0, rarityaxis.bits(0.5))

    def test_bits_of_certainty_is_zero(self):
        self.assertAlmostEqual(0.0, rarityaxis.bits(1.0))

    def test_an_impossible_fraction_is_refused(self):
        for bad in (0.0, -1.0, 1.5):
            with self.assertRaises(ValueError):
                rarityaxis.bits(bad)

    def test_the_two_units_agree_by_construction(self):
        """ bits and mers must be the same number in different bases, or the
        ground case cannot test anything. """
        fraction = 914 / 26 ** 8
        self.assertAlmostEqual(rarityaxis.bits(fraction),
                               rarityaxis.mers(fraction) * 4.70043971814,
                               places=4)


class DenominatorTest(unittest.TestCase):
    """ The trap that withdrew fitfraction.py, guarded in code. """

    @staticmethod
    def _entry(denominator):
        return rarityaxis.Entry('x', 1.0, rarityaxis.COUNTED_IN_POOL, 's',
                                denominator, 'nothing', 'none')

    def test_same_denominator_compares(self):
        one = self._entry(rarityaxis.ALL_SEQUENCES)
        self.assertTrue(rarityaxis.comparable(one, one))

    def test_different_denominators_are_refused(self):
        self.assertFalse(rarityaxis.comparable(
            self._entry(rarityaxis.ALL_SEQUENCES),
            self._entry(rarityaxis.ALREADY_FOLDED)))


class LimitsTest(unittest.TestCase):
    """ What the axis says it cannot do. """

    def test_four_limits_are_recorded(self):
        self.assertEqual(4, len(rarityaxis.what_this_cannot_do()))

    def test_the_level_one_limit_is_stated(self):
        """ Every figure here is one part. The write-up rule requires this. """
        self.assertIn('level 1', ' '.join(rarityaxis.what_this_cannot_do()))


if __name__ == '__main__':
    unittest.main()
