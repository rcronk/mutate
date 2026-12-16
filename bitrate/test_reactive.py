""" Tests for reactive.py. """

import math
import unittest

from bitrate import prebiotic, reactive


class TestVenue(unittest.TestCase):
    """ Totani's stated venue must come back out of the arithmetic. """

    def test_pond_area_is_a_millionth_of_the_surface(self):
        self.assertAlmostEqual(reactive.EARTH_AREA_M2 * 1e-6,
                               reactive.pond_area_m2())

    def test_pond_area_is_about_five_hundred_square_kilometres(self):
        self.assertAlmostEqual(510.0, reactive.pond_area_m2() / 1e6, delta=1.0)

    def test_volume_follows_from_area_and_depth(self):
        expected = reactive.pond_area_m2() * reactive.POND_DEPTH_M * 1000.0
        self.assertAlmostEqual(expected, reactive.pond_volume_litres())

    def test_a_deeper_pond_holds_more(self):
        self.assertAlmostEqual(2.0, reactive.pond_volume_litres(depth=2.0)
                               / reactive.pond_volume_litres())


class TestConcentration(unittest.TestCase):

    def test_baseline_is_tens_of_picomolar(self):
        molar = reactive.concentration()
        self.assertGreater(molar, 1e-11)
        self.assertLess(molar, 1e-10)

    def test_baseline_is_a_billion_fold_below_the_laboratory(self):
        self.assertAlmostEqual(1.5e9, reactive.shortfall(), delta=0.1e9)

    def test_concentration_is_linear_in_supply(self):
        self.assertAlmostEqual(100.0, reactive.concentration(1e27)
                               / reactive.concentration(1e25))

    def test_the_upper_limit_is_not_a_scenario(self):
        """ 7e37 is all the nucleic acid in today's biosphere; in 510 km2 of
        pond it exceeds any solubility, which marks it as a bound not a case. """
        self.assertGreater(reactive.concentration(reactive.TOTANI_UPPER_LIMIT), 1.0)


class TestDrying(unittest.TestCase):

    def test_reduction_equals_the_shortfall(self):
        """ Evaporation removes water and adds no monomers. """
        reduction, _ = reactive.drying_needed()
        self.assertAlmostEqual(reactive.shortfall(), reduction)

    def test_remaining_film_is_a_couple_of_molecules_thick(self):
        self.assertAlmostEqual(2.3, reactive.film_molecules_thick(), delta=0.2)

    def test_the_target_is_not_reached_as_a_bulk_solution(self):
        self.assertFalse(reactive.is_bulk_solution())

    def test_a_richer_supply_does_reach_a_bulk_solution(self):
        self.assertTrue(reactive.is_bulk_solution(reactive.TOTANI_EARTH_MADE))

    def test_drying_and_coverage_are_the_same_fact(self):
        """ The film that reaches 50 mM holds exactly the dried coverage.

        Coverage = molarity * Avogadro * depth, so the two independent routes
        must agree; if they ever disagree one of them is wrong.
        """
        _, depth = reactive.drying_needed()
        per_m2 = (reactive.CAIMI_MOLAR * reactive.AVOGADRO
                  * depth * reactive.LITRES_PER_M3)
        self.assertAlmostEqual(reactive.monolayers(),
                               per_m2 / reactive.MONOLAYER_PER_M2, places=6)

    def test_dried_coverage_is_a_few_percent_of_a_layer(self):
        self.assertAlmostEqual(0.0196, reactive.monolayers(), delta=0.001)

    def test_coverage_reaches_a_layer_only_at_the_earth_made_figure(self):
        self.assertLess(reactive.monolayers(reactive.TOTANI_BASELINE), 1.0)
        self.assertGreater(reactive.monolayers(reactive.TOTANI_EARTH_MADE), 1.0)


class TestRetention(unittest.TestCase):
    """ The parameter Totani sets to unity, and its leverage. """

    def test_unity_costs_nothing(self):
        self.assertAlmostEqual(1.0, reactive.retention_cost(1.0))
        self.assertAlmostEqual(0.0, reactive.retention_bits(1.0))

    def test_one_half_costs_one_bit_per_letter(self):
        self.assertAlmostEqual(float(reactive.TARGET_LENGTH),
                               reactive.retention_bits(0.5))

    def test_a_tenth_costs_forty_five_orders_of_magnitude(self):
        self.assertAlmostEqual(45.0, math.log10(reactive.retention_cost(0.1)),
                               places=6)

    def test_cost_and_bits_agree(self):
        for retention in (0.9, 0.5, 0.1, 0.01):
            self.assertAlmostEqual(reactive.retention_bits(retention),
                                   math.log2(reactive.retention_cost(retention)),
                                   places=6)

    def test_zero_retention_does_not_raise(self):
        self.assertEqual(float('inf'), reactive.retention_cost(0.0))
        self.assertEqual(float('inf'), reactive.retention_bits(0.0))

    def test_a_small_shortfall_is_already_large_at_this_length(self):
        """ Even p_r = 0.9, which looks harmless, costs over a hundredfold. """
        self.assertGreater(reactive.retention_cost(0.9), 100.0)


class TestFilters(unittest.TestCase):

    def test_four_of_six_factors_have_no_measurement(self):
        self.assertEqual(4, len(reactive.unmeasured()))
        self.assertEqual(6, len(reactive.FILTERS))

    def test_every_filter_is_assumed_to_be_one_or_is_the_pond_fraction(self):
        for item in reactive.FILTERS:
            self.assertIn(item.assumed, (1.0, reactive.POND_FRACTION))

    def test_the_measured_filters_are_the_pond_fraction_and_renewal(self):
        product = reactive.measured_product()
        self.assertAlmostEqual(reactive.POND_FRACTION, product)

    def test_every_filter_carries_a_note(self):
        for item in reactive.FILTERS:
            self.assertTrue(item.note)


class TestAgreesWithPrebiotic(unittest.TestCase):
    """ Both modules describe the same model. """

    def test_baseline_supply_matches(self):
        self.assertEqual(prebiotic.MONOMERS_PER_CYCLE, reactive.TOTANI_BASELINE)

    def test_upper_limit_matches(self):
        self.assertEqual(prebiotic.MONOMERS_UPPER_LIMIT,
                         reactive.TOTANI_UPPER_LIMIT)

    def test_target_length_matches(self):
        self.assertEqual(prebiotic.MEASURED_LENGTH, reactive.TARGET_LENGTH)

    def test_laboratory_concentration_matches(self):
        """ prebiotic.LAB_CONCENTRATION is Pearce's 0.05 mM floor, in molar. """
        self.assertAlmostEqual(prebiotic.LAB_CONCENTRATION, 0.05)


class TestSupplyRoutes(unittest.TestCase):

    def test_import_buys_less_than_the_shortfall(self):
        """ The point: import helps, and not nearly enough. """
        gain = reactive.METEORITE_PEAK_MOLAR / reactive.EARTH_MADE_MOLAR
        remaining = reactive.LAB_RANGE_MOLAR[0] / reactive.METEORITE_PEAK_MOLAR
        self.assertGreater(gain, 1000.0)
        self.assertGreater(remaining, 1.0)

    def test_neither_route_reaches_the_weakest_laboratory_condition(self):
        for molar in (reactive.EARTH_MADE_MOLAR, reactive.METEORITE_PEAK_MOLAR):
            self.assertLess(molar, reactive.LAB_RANGE_MOLAR[0])


class TestMain(unittest.TestCase):

    def test_main_runs(self):
        self.assertEqual(0, reactive.main())


if __name__ == '__main__':
    unittest.main()
