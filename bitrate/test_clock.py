""" test_clock.py - tests for the early-Earth clock.

The published anchors are cross-checked against each other where they overlap,
the bracket is checked for the monotonicity it rests on, and the results that
help the prebiotic scenario are pinned as firmly as the ones that hurt it.
"""

import io
import math
import unittest
import unittest.mock

from bitrate import clock, decay, reactive


class TestBreakupLimit(unittest.TestCase):
    """The lower bound that needs no model at all."""

    def test_earth_cannot_spin_faster_than_about_84_minutes(self):
        self.assertAlmostEqual(clock.breakup_day_hours(), 1.41, places=2)

    def test_the_limit_is_a_property_of_density_not_size(self):
        """Doubling radius and mass together leaves the limit unchanged."""
        doubled = clock.breakup_day_hours(
            radius=2.0 * clock.EARTH_RADIUS_M,
            gm=8.0 * clock.EARTH_GM)
        self.assertAlmostEqual(doubled, clock.breakup_day_hours(), places=9)

    def test_a_denser_body_can_spin_faster(self):
        self.assertLess(clock.breakup_day_hours(gm=4.0 * clock.EARTH_GM),
                        clock.breakup_day_hours())


class TestAnchorsAgreeWithEachOther(unittest.TestCase):
    """Cross-checks between the published figures and this module's constants."""

    def test_elatina_days_per_year_follows_from_its_day_length(self):
        """Williams: 21.9 h and 400 solar days a year must be consistent."""
        elatina = clock.ANCHORS[0]
        self.assertAlmostEqual(clock.cycles_per_year(elatina.day_hours),
                               elatina.days_per_year, delta=7.0)

    def test_moodies_days_per_year_follows_from_its_day_length(self):
        """Eulenfeld: 12.9 h and 680 solar days a year must be consistent."""
        moodies = clock.ANCHORS[2]
        self.assertAlmostEqual(clock.cycles_per_year(moodies.day_hours),
                               moodies.days_per_year, delta=5.0)

    def test_the_day_lengthens_with_time(self):
        """The monotonicity the bracket rests on, checked in the data."""
        measured = sorted(clock.measured_anchors(), key=lambda a: a.ma)
        lengths = [a.day_hours for a in measured]
        self.assertEqual(lengths, sorted(lengths, reverse=True))

    def test_the_moon_was_closer_further_back(self):
        radii = [a.radius for a in sorted(clock.ANCHORS, key=lambda a: a.ma)]
        self.assertEqual(radii, sorted(radii, reverse=True))

    def test_bounds_bracket_the_central_value(self):
        for anchor in clock.measured_anchors():
            self.assertLessEqual(anchor.day_low, anchor.day_hours)
            self.assertLessEqual(anchor.day_hours, anchor.day_high)


class TestBracket(unittest.TestCase):
    """The pond-era day, bounded without a tidal model."""

    def test_the_pond_era_bracket(self):
        low, high = clock.day_length_bracket()
        self.assertAlmostEqual(low, 1.41, places=2)
        self.assertAlmostEqual(high, 13.9, places=6)

    def test_granting_the_post_impact_figure_raises_the_floor(self):
        low, _ = clock.day_length_bracket(assume_post_impact=True)
        self.assertEqual(low, clock.POST_IMPACT_DAY_HOURS)

    def test_the_whole_bracket_is_shorter_than_the_experiments(self):
        _, high = clock.day_length_bracket()
        self.assertLess(high, clock.HOURS_PER_DAY_NOW)

    def test_the_cap_is_the_strictest_younger_measurement(self):
        _, high = clock.day_length_bracket()
        younger = [a.day_high for a in clock.measured_anchors()
                   if a.ma < clock.POND_ERA_MA]
        self.assertEqual(high, min(younger))

    def test_a_more_recent_date_has_a_looser_cap(self):
        _, old = clock.day_length_bracket(ma=4000.0)
        _, recent = clock.day_length_bracket(ma=1000.0)
        self.assertLess(old, recent)

    def test_there_is_no_cap_without_a_younger_measurement(self):
        with self.assertRaises(ValueError):
            clock.day_length_bracket(ma=0.0)

    def test_the_bracket_moves_if_the_oldest_measurement_is_wrong(self):
        """If Moodies is wrong the cap changes, so the result is falsifiable."""
        original = clock.ANCHORS
        try:
            clock.ANCHORS = tuple(
                a._replace(day_high=30.0, day_hours=28.0, day_low=26.0)
                if a.name.startswith('Moodies') else a
                for a in original)
            _, high = clock.day_length_bracket()
            self.assertAlmostEqual(high, 22.3, places=6)
        finally:
            clock.ANCHORS = original


class TestSeasons(unittest.TestCase):
    """The question the module was built to answer."""

    def test_the_impact_was_over_before_the_pond_era(self):
        self.assertTrue(clock.impact_precedes_pond_era())

    def test_the_obliquity_branches_had_converged(self):
        self.assertTrue(clock.obliquity_settled_before())

    def test_but_not_long_after_the_impact(self):
        """At 4.3 Ga the high-obliquity branch is still open."""
        self.assertFalse(clock.obliquity_settled_before(ma=4300.0))

    def test_seasons_existed(self):
        self.assertTrue(clock.seasons_existed())

    def test_seasons_were_weaker_than_today(self):
        weak, strong = clock.seasonal_strength()
        self.assertLess(strong, 1.0)
        self.assertLess(weak, strong)

    def test_the_lpt_finishes_well_inside_the_gap_to_the_pond_era(self):
        gap = min(clock.MOON_AGE_RANGE_MA) - clock.POND_ERA_MA
        self.assertGreater(gap, clock.LPT_COMPLETE_MYR)


class TestProtocolAgainstThePlanet(unittest.TestCase):
    """The result: the drying phase does not fit in the day."""

    def test_the_drying_phase_fits_in_a_modern_day(self):
        self.assertTrue(clock.evaporation_fits(
            clock.HOURS_PER_DAY_NOW, max(clock.CAIMI_EVAPORATION_HOURS)))

    def test_it_does_not_fit_in_the_longest_possible_pond_era_day(self):
        _, high = clock.day_length_bracket()
        self.assertFalse(clock.evaporation_fits(
            high, max(clock.CAIMI_EVAPORATION_HOURS)))

    def test_it_does_not_fit_at_the_short_end_either(self):
        self.assertFalse(clock.evaporation_fits(
            clock.POST_IMPACT_DAY_HOURS, min(clock.CAIMI_EVAPORATION_HOURS)))

    def test_the_overrun_at_the_most_generous_day(self):
        low, high = clock.protocol_overrun()
        self.assertAlmostEqual(low, 1.15, places=2)
        self.assertAlmostEqual(high, 1.44, places=2)

    def test_the_cap_is_what_sets_the_overrun_not_the_floor(self):
        """Granting the post-impact figure moves the floor, not the verdict."""
        self.assertEqual(clock.protocol_overrun(),
                         clock.protocol_overrun(assume_post_impact=True))

    def test_overrun_scales_inversely_with_day_length(self):
        half = clock.evaporation_overrun(6.0, 8.0)
        full = clock.evaporation_overrun(12.0, 8.0)
        self.assertAlmostEqual(half, 2.0 * full, places=9)

    def test_daylight_is_half_the_day(self):
        self.assertAlmostEqual(clock.daylight_hours(13.9), 6.95, places=9)


class TestWhatTheShorterDayGivesBack(unittest.TestCase):
    """Pinned because these go against the argument, not for it."""

    def test_a_shorter_day_means_more_cycles(self):
        self.assertGreater(clock.cycle_gift(12.9), 1.0)

    def test_the_cycle_gift_at_the_oldest_measured_day(self):
        self.assertAlmostEqual(clock.cycle_gift(12.9), 1.86, places=2)

    def test_the_cycle_gift_is_exactly_the_day_ratio(self):
        self.assertAlmostEqual(clock.cycle_gift(8.0), 3.0, places=9)

    def test_a_shorter_day_means_a_faster_letter(self):
        self.assertLess(clock.add_days_per_letter(12.9),
                        clock.add_days_per_letter(24.0))

    def test_a_modern_day_reproduces_caimi_one_letter_per_day(self):
        self.assertAlmostEqual(
            clock.add_days_per_letter(clock.HOURS_PER_DAY_NOW),
            decay.measured_add_time(), places=9)

    def test_the_ceiling_gift_at_the_oldest_measured_day(self):
        self.assertAlmostEqual(clock.ceiling_gift(12.9), 1.36, places=2)

    def test_the_ceiling_gift_matches_the_decay_law(self):
        """decay's exact law is l(l-1) proportional to 1/t; check against it."""
        slow = decay.length_ceiling(clock.add_days_per_letter(24.0))
        fast = decay.length_ceiling(clock.add_days_per_letter(12.9))
        ratio = (fast * (fast - 1.0)) / (slow * (slow - 1.0))
        self.assertAlmostEqual(math.sqrt(ratio), clock.ceiling_gift(12.9),
                               places=6)

    def test_the_gifts_are_small_against_a_power_of_the_chain_length(self):
        """Both gifts together, against one factor at the real chain length.

        A mere ten per cent loss of monomers over a 45-mer costs more than the
        whole clock correction gives back.
        """
        gifts = clock.cycle_gift(12.9) * clock.ceiling_gift(12.9)
        self.assertLess(gifts, reactive.retention_cost(
            0.9, length=reactive.TARGET_LENGTH))


class TestTides(unittest.TestCase):
    """Computed, reported, and used in no conclusion."""

    def test_the_tide_was_stronger_when_the_moon_was_closer(self):
        self.assertGreater(clock.tidal_amplification(0.703), 1.0)

    def test_the_tidal_law_is_inverse_cube(self):
        self.assertAlmostEqual(clock.tidal_amplification(0.5), 8.0, places=9)

    def test_today_is_unity(self):
        self.assertAlmostEqual(clock.tidal_amplification(1.0), 1.0, places=9)


class TestWhatItDoesNotSettle(unittest.TestCase):
    """The module reports its own gaps."""

    def test_the_pond_era_has_no_clock_measurement(self):
        self.assertIn("Earth's rotation rate", clock.unmeasured_at_pond_era())

    def test_the_oldest_measurement_is_far_younger_than_the_era(self):
        gap = clock.POND_ERA_MA - clock.oldest_measured_day().ma
        self.assertGreater(gap, 700.0)

    def test_the_post_impact_day_is_not_an_anchor(self):
        """5 hours is a model output and is kept out of the measured set."""
        self.assertNotIn(clock.POST_IMPACT_DAY_HOURS,
                         [a.day_hours for a in clock.measured_anchors()])

    def test_obliquity_is_reported_as_a_bound_not_a_value(self):
        self.assertEqual(len(clock.seasonal_strength()), 2)


class TestMain(unittest.TestCase):
    """The printed audit runs and says the load-bearing things."""

    def test_main_runs(self):
        buffer = io.StringIO()
        with unittest.mock.patch('sys.stdout', buffer):
            clock.main()
        text = buffer.getvalue()
        self.assertIn('Moodies', text)
        self.assertIn('too long', text)
        self.assertIn('NO MEASUREMENT', text)


if __name__ == '__main__':
    unittest.main()
