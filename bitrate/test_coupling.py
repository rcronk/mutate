""" Tests for coupling.py. """

import contextlib
import io
import math
import unittest

from bitrate import coupling as cp


class DefinitionTest(unittest.TestCase):
    """ The definition, frozen before the values. """

    def test_the_definition_predates_the_values(self):
        self.assertFalse(cp.VALUES_SEEN_BEFORE_DEFINITION)
        self.assertEqual(cp.DEFINITION_FROZEN_ON, '2026-12-29')

    def test_a_panel_of_one_gives_nothing(self):
        self.assertIsNone(cp.mutual_information([5], 20))
        self.assertIsNone(cp.f_coupled([5], 20))
        self.assertTrue(cp.UNDEFINED_FOR_A_SINGLE_PARTNER)

    def test_identical_partners_carry_no_information(self):
        self.assertAlmostEqual(cp.mutual_information([8, 8, 8], 20), 0.0)

    def test_differing_partners_carry_information(self):
        self.assertGreater(cp.mutual_information([16, 4], 20), 0.0)

    def test_entropy_floors_at_one_accepted_residue(self):
        self.assertEqual(cp.tolerance_entropy(0, 20), 0.0)
        self.assertEqual(cp.tolerance_entropy(1, 20), 0.0)

    def test_constraint_is_the_complement_of_tolerance(self):
        self.assertAlmostEqual(cp.constraint_bits(20, 20), 0.0)
        self.assertAlmostEqual(cp.constraint_bits(1, 20), math.log2(20))

    def test_an_empty_assay_is_refused(self):
        with self.assertRaises(ValueError):
            cp.tolerance_entropy(1, 0)

    def test_a_fully_tolerant_position_has_no_denominator(self):
        self.assertIsNone(cp.f_coupled([20, 20], 20))


class NullTest(unittest.TestCase):
    """ The bias that was not among the five frozen falsifiers. """

    def test_most_of_the_raw_figure_is_artifact(self):
        self.assertGreater(cp.SHARE_OF_RAW_THAT_IS_ARTIFACT, 0.70)
        self.assertAlmostEqual(cp.NULL_MEAN / cp.F_COUPLED_RAW,
                               cp.SHARE_OF_RAW_THAT_IS_ARTIFACT)

    def test_the_observed_value_still_beats_its_null(self):
        self.assertEqual(cp.NULLS_AT_OR_ABOVE_OBSERVED, 0)
        self.assertGreater(cp.F_COUPLED_RAW, cp.NULL_MAX_OF_300)

    def test_the_excess_is_what_should_be_quoted(self):
        self.assertAlmostEqual(cp.EXCESS_ABOVE_NULL,
                               cp.F_COUPLED_RAW - cp.NULL_MEAN)
        self.assertLess(cp.NORMALISED_EXCESS, cp.F_COUPLED_RAW / 2)

    def test_the_stringency_spread_is_recorded(self):
        rates = [rate for _, rate in cp.PARTNER_ACCEPTANCE_RATES]
        self.assertEqual(len(rates), 6)
        self.assertAlmostEqual(max(rates) / min(rates), cp.STRINGENCY_SPREAD,
                               places=2)

    def test_the_sixth_falsifier_is_recorded_as_found_after_freezing(self):
        items = cp.what_would_count_against_it()
        self.assertEqual(len(items), 6)
        self.assertIn('FOUND AFTER FREEZING', items[5])
        self.assertIn('0.361', items[5])
        self.assertIn('must report its null', items[5])


class VerdictTest(unittest.TestCase):
    """ Both halves of the verdict, neither suppressed. """

    def test_the_advance_prediction_failed_on_the_raw_number(self):
        self.assertTrue(cp.the_prediction_was_wrong())
        self.assertFalse(cp.REDUCES_TO_F_PREDICTED)

    def test_the_prediction_holds_once_the_floor_is_removed(self):
        self.assertTrue(cp.the_prediction_survives_the_null())
        self.assertGreaterEqual(cp.NORMALISED_EXCESS,
                                min(cp.F_FOR_THE_SAME_SIX))
        self.assertLessEqual(cp.NORMALISED_EXCESS, max(cp.F_FOR_THE_SAME_SIX))

    def test_both_halves_are_stated_not_just_the_flattering_one(self):
        doc = cp.the_prediction_survives_the_null.__doc__
        self.assertIn('Both halves are reported', doc)
        self.assertIn('would be a choice, not a finding', doc)

    def test_the_frozen_falsifier_was_not_escaped(self):
        self.assertTrue(cp.falsifier_one_was_not_escaped())
        doc = cp.falsifier_one_was_not_escaped.__doc__
        self.assertIn('moved, not filled', doc)
        self.assertIn('original question not at all', doc)

    def test_the_results_record_f_alongside_f_coupled(self):
        self.assertEqual(len(cp.RESULTS), 2)
        for item in cp.RESULTS:
            self.assertEqual(len(item.partners), 6)
            self.assertGreater(item.f_coupled, item.f_for_comparison)

    def test_the_underpowered_variant_is_flagged(self):
        weak = [i for i in cp.RESULTS if i.sites == 43][0]
        self.assertIn('underpowered', weak.note)
        self.assertIn('no null was run', weak.note)


class MainTest(unittest.TestCase):
    """ The printer runs. """

    def test_main_returns_zero(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(cp.main(), 0)


if __name__ == '__main__':
    unittest.main()
