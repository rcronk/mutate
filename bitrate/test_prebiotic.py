""" Tests for prebiotic.py. """

import math
import unittest

from bitrate import prebiotic


class TestTotaniReproduction(unittest.TestCase):

    def test_published_lengths(self):
        self.assertEqual(21, prebiotic.typical_length(0))
        self.assertEqual(27, prebiotic.typical_length(11))
        self.assertEqual(32, prebiotic.typical_length(22))

    def test_published_star_counts(self):
        self.assertAlmostEqual(39, prebiotic.stars_needed(40), delta=0.5)
        self.assertAlmostEqual(167, prebiotic.stars_needed_approximate(100), delta=1.0)

    def test_published_constant(self):
        constant = math.log(prebiotic.PLANETS_PER_STAR * prebiotic.MONOMERS_PER_CYCLE
                            * prebiotic.CYCLES)
        self.assertAlmostEqual(75.3, constant, delta=0.05)


class TestMeasuredCase(unittest.TestCase):

    def test_more_supply_needs_fewer_stars(self):
        chance = math.log10(prebiotic.MEASURED_ABUNDANCE)
        low = prebiotic.stars_needed(45, chance=chance)
        high = prebiotic.stars_needed(45, chance=chance,
                                      monomers=prebiotic.MONOMERS_UPPER_LIMIT)
        self.assertAlmostEqual(math.log10(7e37 / 1e25), low - high)
        self.assertGreater(high, math.log10(prebiotic.STARS_OBSERVABLE))

    def test_supply_dominates_sequence(self):
        split = prebiotic.cost(45, math.log10(prebiotic.MEASURED_ABUNDANCE))
        self.assertAlmostEqual(53, split.sequence, delta=0.5)
        self.assertGreater(split.supply, 3 * split.sequence)

    def test_a_measured_chance_beats_one_sequence(self):
        self.assertGreater(math.log10(prebiotic.MEASURED_ABUNDANCE),
                           prebiotic.sequence_chance(45))


class TestMeasuredSupply(unittest.TestCase):

    def test_measured_decline_is_about_twofold(self):
        self.assertAlmostEqual(2.0, prebiotic.measured_decline(), delta=0.05)

    def test_extrapolation_starts_at_the_measured_yield(self):
        chains = prebiotic.extrapolated_chains(10, 2.0, monomers=10.0, cycles=1.0)
        self.assertAlmostEqual(math.log10(10 * 0.001 / 10), chains)

    def test_the_verdict_depends_on_the_decline(self):
        chance = math.log10(prebiotic.MEASURED_ABUNDANCE)
        self.assertGreater(prebiotic.expected_per_planet(45, 2.0, chance), 0)
        self.assertLess(prebiotic.expected_per_planet(45, 10.0, chance), -20)

    def test_model_supply_is_far_below_any_extrapolation(self):
        for decline in prebiotic.DECLINES:
            self.assertGreater(prebiotic.extrapolated_chains(45, decline),
                               prebiotic.chains_per_planet(45))

    def test_model_undercounts_measured_ten_mers(self):
        self.assertGreater(prebiotic.extrapolated_chains(10, 2.0),
                           prebiotic.chains_per_planet(10))

    def test_critical_decline_gives_exactly_one(self):
        chance = math.log10(prebiotic.MEASURED_ABUNDANCE)
        decline = prebiotic.critical_decline(45, chance)
        self.assertAlmostEqual(0.0, prebiotic.expected_per_planet(45, decline, chance))

    def test_more_planets_tolerate_a_steeper_decline(self):
        chance = math.log10(prebiotic.MEASURED_ABUNDANCE)
        self.assertGreater(prebiotic.critical_decline(45, chance, 21.0),
                           prebiotic.critical_decline(45, chance))

    def test_mean_length_for_a_twofold_decline(self):
        self.assertAlmostEqual(2.0, prebiotic.mean_length(2.0))


class TestPondSupply(unittest.TestCase):

    def test_supply_scales_with_depositions(self):
        self.assertAlmostEqual(1.0, prebiotic.pond_supply(10.0) - prebiotic.pond_supply(1.0))

    def test_pond_supply_is_far_below_the_model(self):
        model = math.log10(prebiotic.MONOMERS_PER_CYCLE * prebiotic.CYCLES)
        self.assertLess(prebiotic.pond_supply(38400.0), model - 7)

    def test_less_supply_needs_a_gentler_decline(self):
        chance = math.log10(prebiotic.MEASURED_ABUNDANCE)
        pond = prebiotic.critical_decline(45, chance, supply=prebiotic.pond_supply(38400.0))
        self.assertLess(pond, prebiotic.critical_decline(45, chance))
        self.assertLess(pond, prebiotic.measured_decline())

    def test_laboratory_is_thousands_of_times_more_concentrated(self):
        self.assertGreater(prebiotic.concentration_gap(), 1000)

    def test_made_on_earth_is_more_dilute_than_meteorite_peak(self):
        peak = prebiotic.LAB_CONCENTRATION / prebiotic.concentration_gap()
        for _, molar in prebiotic.MADE_ON_EARTH:
            self.assertLess(molar, peak)

    def test_standing_stock_scales_with_concentration(self):
        self.assertAlmostEqual(3.0, prebiotic.standing_stock(1e-6)
                               - prebiotic.standing_stock(1e-9))


if __name__ == '__main__':
    unittest.main()
