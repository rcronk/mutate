""" test_patches.py - tests for the pond geometry.

The two headline claims are invariances, so they are tested as invariances:
the concentration does not depend on how many puddles the water is divided
into, and it does not depend on what fraction of the floor a puddle covers.
Both are asserted over wide ranges rather than at a single point.

The cross-check against reactive.py is the important one. Two routes to the
same depth - evaporating a uniform film, and re-wetting a dry deposit - must
agree exactly, because they are the same fact.
"""

import io
import unittest
import unittest.mock

from bitrate import patches, reactive


class TestSubdivisionChangesNothing(unittest.TestCase):
    """Concentration is intensive. This is the whole answer to the objection."""

    def test_splitting_the_pond_does_not_concentrate_it(self):
        baseline = patches.subdivided_concentration(1)
        for puddles in (2, 10, 1000, 10 ** 6, 10 ** 12, 10 ** 20):
            self.assertAlmostEqual(
                patches.subdivided_concentration(puddles) / baseline,
                1.0, places=9,
                msg=f'{puddles} puddles changed the concentration')

    def test_one_puddle_is_the_whole_pond(self):
        self.assertAlmostEqual(patches.subdivided_concentration(1),
                               reactive.concentration(), places=20)

    def test_the_shortfall_survives_any_subdivision(self):
        for puddles in (1, 10 ** 9, 10 ** 18):
            shortfall = (reactive.CAIMI_MOLAR
                         / patches.subdivided_concentration(puddles))
            self.assertAlmostEqual(shortfall / reactive.shortfall(), 1.0,
                                   places=9)

    def test_zero_puddles_is_rejected(self):
        with self.assertRaises(ValueError):
            patches.subdivided_concentration(0)


class TestRewettingChangesNothing(unittest.TestCase):
    """The covered fraction cancels out of the algebra."""

    def test_the_covered_fraction_does_not_appear_in_the_answer(self):
        baseline = patches.redissolved_concentration(1e-3)
        for covered in (1.0, 0.5, 1e-3, 1e-9, 1e-18):
            self.assertAlmostEqual(
                patches.redissolved_concentration(
                    1e-3, covered_fraction=covered) / baseline,
                1.0, places=9,
                msg=f'covered fraction {covered} changed the concentration')

    def test_only_the_depth_matters(self):
        shallow = patches.redissolved_concentration(1e-6)
        deep = patches.redissolved_concentration(1e-3)
        self.assertAlmostEqual(shallow / deep, 1000.0, places=6)

    def test_a_pond_deep_puddle_returns_the_original_concentration(self):
        self.assertAlmostEqual(
            patches.redissolved_concentration(reactive.POND_DEPTH_M),
            reactive.concentration(), places=20)

    def test_sweeping_from_outside_is_the_only_thing_that_raises_it(self):
        plain = patches.redissolved_concentration(1e-3)
        swept = patches.redissolved_concentration(1e-3, sweep=1000.0)
        self.assertAlmostEqual(swept / plain, 1000.0, places=6)

    def test_an_impossible_covered_fraction_is_rejected(self):
        for covered in (0.0, -0.1, 1.5):
            with self.assertRaises(ValueError):
                patches.redissolved_concentration(1e-3,
                                                  covered_fraction=covered)


class TestAgreesWithReactive(unittest.TestCase):
    """Two routes to the same film depth must give the same number."""

    def test_the_critical_depth_is_the_drying_depth(self):
        _, depth = reactive.drying_needed()
        self.assertAlmostEqual(patches.critical_depth() / depth, 1.0,
                               places=12)

    def test_the_deposit_is_the_monolayer_coverage(self):
        self.assertAlmostEqual(
            patches.monolayer_fraction_of_deposit() / reactive.monolayers(),
            1.0, places=12)

    def test_the_critical_depth_is_about_two_thirds_of_a_nanometre(self):
        self.assertAlmostEqual(patches.critical_depth() * 1e9, 0.651,
                               places=3)

    def test_areal_density_times_area_recovers_the_feedstock(self):
        total = patches.areal_density() * reactive.pond_area_m2()
        self.assertAlmostEqual(total / reactive.TOTANI_BASELINE, 1.0,
                               places=9)


class TestSweep(unittest.TestCase):
    """The shortfall, restated as a transport factor."""

    def test_sweep_is_exactly_depth_over_critical_depth(self):
        for depth in (1.0, 1e-3, 1e-6, 1e-9):
            self.assertAlmostEqual(
                patches.sweep_ratio(depth) * patches.critical_depth() / depth,
                1.0, places=9)

    def test_no_sweep_is_needed_at_the_critical_depth(self):
        self.assertAlmostEqual(
            patches.sweep_ratio(patches.critical_depth()), 1.0, places=9)

    def test_a_millimetre_puddle_needs_a_million_fold_sweep(self):
        self.assertAlmostEqual(patches.sweep_ratio(1e-3) / 1e6, 1.536,
                               places=3)

    def test_a_pond_deep_sweep_is_the_reactive_shortfall(self):
        self.assertAlmostEqual(
            patches.sweep_ratio(reactive.POND_DEPTH_M) / reactive.shortfall(),
            1.0, places=9)

    def test_the_wet_fraction_is_the_reciprocal_of_the_sweep(self):
        for depth in (1e-2, 1e-3, 1e-6):
            self.assertAlmostEqual(
                patches.max_wet_fraction(depth) * patches.sweep_ratio(depth),
                1.0, places=9)

    def test_the_whole_planets_feedstock_in_a_few_hundred_square_metres(self):
        area = patches.max_wet_area_m2(1e-3)
        self.assertAlmostEqual(area, 332.0, delta=1.0)

    def test_losing_most_of_the_catchment_multiplies_the_sweep(self):
        self.assertAlmostEqual(
            patches.sweep_with_loss(1e-3, 0.1) / patches.sweep_ratio(1e-3),
            10.0, places=9)

    def test_an_impossible_efficiency_is_rejected(self):
        for efficiency in (0.0, -1.0, 2.0):
            with self.assertRaises(ValueError):
                patches.sweep_with_loss(1e-3, efficiency)

    def test_catchment_scales_with_the_puddle(self):
        small = patches.catchment_area_m2(1e-3, puddle_area=1e-4)
        large = patches.catchment_area_m2(1e-3, puddle_area=1e-2)
        self.assertAlmostEqual(large / small, 100.0, places=6)

    def test_the_example_catchment_is_about_150_square_metres(self):
        self.assertAlmostEqual(
            patches.catchment_area_m2(patches.EXAMPLE_PUDDLE_DEPTH_M),
            153.6, delta=0.5)


class TestTransportHasAClock(unittest.TestCase):
    """Distance costs time, and the time is the result."""

    def test_diffusion_goes_as_distance_squared(self):
        self.assertAlmostEqual(
            patches.diffusion_time_years(2.0)
            / patches.diffusion_time_years(1.0), 4.0, places=9)

    def test_diffusion_cannot_cross_the_catchment_in_a_cycle(self):
        radius = patches.catchment_radius_m(patches.EXAMPLE_PUDDLE_DEPTH_M)
        self.assertGreater(patches.diffusion_time_years(radius), 1000.0)

    def test_diffusion_crosses_a_millimetre_easily(self):
        """Pore-scale transport is not the problem; metre-scale is."""
        self.assertLess(patches.diffusion_time_years(1e-3), 1e-3)

    def test_the_conclusion_survives_a_ten_fold_error_in_diffusivity(self):
        radius = patches.catchment_radius_m(patches.EXAMPLE_PUDDLE_DEPTH_M)
        fast = patches.diffusion_time_years(
            radius, diffusivity=10.0 * patches.NUCLEOTIDE_DIFFUSIVITY_M2_S)
        self.assertGreater(fast, 100.0)

    def test_flow_speed_is_distance_over_time(self):
        self.assertAlmostEqual(
            patches.flow_speed_needed_m_s(patches.SECONDS_PER_DAY), 1.0,
            places=9)

    def test_the_required_flow_speed_is_not_itself_extreme(self):
        """Reported honestly: 7 m a day is a gentle trickle, not a barrier."""
        radius = patches.catchment_radius_m(patches.EXAMPLE_PUDDLE_DEPTH_M)
        self.assertLess(patches.flow_speed_needed_m_s(radius), 1e-3)


class TestTerminalPuddle(unittest.TestCase):
    """The mechanism that works, and the time it costs."""

    def test_the_duty_is_linear_in_depth(self):
        self.assertAlmostEqual(
            patches.evaporative_sweep_days(depth=1e-2)
            / patches.evaporative_sweep_days(depth=1e-3), 10.0, places=6)

    def test_the_duty_is_inverse_in_evaporation_rate(self):
        self.assertAlmostEqual(
            patches.evaporative_sweep_days(rate=1e-3)
            / patches.evaporative_sweep_days(rate=1e-2), 10.0, places=6)

    def test_a_millimetre_puddle_needs_hundreds_of_thousands_of_years(self):
        self.assertAlmostEqual(patches.evaporative_sweep_years() / 1e5, 4.2,
                               places=1)

    def test_the_duty_is_the_shortfall_in_disguise(self):
        days = patches.evaporative_sweep_days(depth=1e-3, rate=1e-2)
        self.assertAlmostEqual(
            (days * 1e-2 / 1e-3) / reactive.shortfall(), 1.0, places=9)

    def test_even_a_micron_film_needs_centuries(self):
        self.assertGreater(patches.evaporative_sweep_years(depth=1e-6), 100.0)

    def test_the_duty_outruns_the_feedstock_lifetime(self):
        """Totani destroys the raw material yearly; this needs far longer."""
        self.assertGreater(patches.evaporative_sweep_years(), 1.0)

    def test_a_thin_enough_film_clears_it(self):
        """Honest: at ten nanometres the duty is years, not aeons."""
        self.assertLess(patches.evaporative_sweep_years(depth=1e-8), 100.0)


class TestWhatItDoesNotSettle(unittest.TestCase):
    """Where the geometry stops being decisive."""

    def test_very_thin_films_need_only_a_modest_sweep(self):
        """At ten nanometres the sweep is fifteen-fold, which is easy."""
        self.assertLess(patches.sweep_ratio(1e-8), 100.0)

    def test_but_ten_nanometres_is_barely_bulk_water(self):
        molecules = 1e-8 / reactive.WATER_DIAMETER_M
        self.assertLess(molecules, 40.0)

    def test_the_diffusivity_is_the_published_amp_figure(self):
        """0.75e-5 cm2/s, converted to SI. Secondary source, no temperature."""
        self.assertAlmostEqual(
            patches.NUCLEOTIDE_DIFFUSIVITY_M2_S, 0.75e-5 * 1e-4, places=14)


class TestMain(unittest.TestCase):
    """The printed audit runs and says the load-bearing things."""

    def test_main_runs(self):
        buffer = io.StringIO()
        with unittest.mock.patch('sys.stdout', buffer):
            patches.main()
        text = buffer.getvalue()
        self.assertIn('Same fact.', text)
        self.assertIn('sweep needed', text)
        self.assertIn('Puddle geometry is not the variable.', text)


if __name__ == '__main__':
    unittest.main()
