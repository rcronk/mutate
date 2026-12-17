""" test_dryphase.py - tests for the suppression bound and the retraction.

The two retracted claims are pinned as assertions, so that if a later change
makes decay.py block growth again, or makes the vise close again, the suite
fails rather than quietly reverting to a conclusion that was withdrawn.

The important structural test is that charging for a full cycle of water
reproduces decay.py exactly: the correction here is to the immersion time and
to nothing else.
"""

import io
import unittest
import unittest.mock

from bitrate import decay, dryphase, reactive


class TestAgreesWithDecay(unittest.TestCase):
    """The only change is the immersion time."""

    def test_a_fully_wet_cycle_reproduces_decay_exactly(self):
        for ph in (8.0, 10.0, 11.0):
            for length in (8, 10, 45):
                corrected = dryphase.expected_losses(
                    ph, length, wet_minutes=dryphase.CYCLE_MINUTES,
                    cycles=dryphase.CYCLES)
                original = decay.expected_losses(
                    length, float(dryphase.CYCLES), ph)
                self.assertAlmostEqual(corrected / original, 1.0, places=9)

    def test_losses_are_linear_in_the_wet_window(self):
        single = dryphase.expected_losses(11.0, 8, wet_minutes=10.0)
        double = dryphase.expected_losses(11.0, 8, wet_minutes=20.0)
        self.assertAlmostEqual(double / single, 2.0, places=9)

    def test_losses_follow_the_same_length_law(self):
        """l(l-1), as in decay."""
        eight = dryphase.expected_losses(11.0, 8)
        sixteen = dryphase.expected_losses(11.0, 16)
        self.assertAlmostEqual(sixteen / eight, (16.0 * 15.0) / (8.0 * 7.0),
                               places=9)

    def test_wet_days_counts_cycles(self):
        self.assertAlmostEqual(dryphase.wet_days(10.0, 10), 10.0 * 10.0 / 1440.0,
                               places=12)

    def test_the_dry_rate_is_decay_isomerization_floor(self):
        floor = decay.bond_loss_rate(ph=decay.HYDROXIDE_ONSET_PH)
        self.assertLess(dryphase.dry_rate(), floor)
        self.assertAlmostEqual(dryphase.dry_linkage_half_life()
                               / decay.DAYS_PER_YEAR,
                               decay.NEUTRAL_HALF_LIFE_YEARS, places=6)


class TestTheContradictionDisappears(unittest.TestCase):
    """With the real exposure, Caimi fit the model."""

    def test_the_optimum_fits(self):
        self.assertTrue(dryphase.tail_explains(11.0, 8, 6e-4))

    def test_every_observation_up_to_the_optimum_fits(self):
        for ph, length, observed in dryphase.OBSERVED:
            if ph > dryphase.OPTIMUM_PH:
                continue
            self.assertTrue(dryphase.tail_explains(ph, length, observed),
                            msg=f'pH {ph} did not fit')

    def test_ph_twelve_still_does_not_fit(self):
        """Recorded rather than hidden: the band statement is not covered."""
        self.assertFalse(dryphase.tail_explains(12.0, 8, 6e-4))
        self.assertGreater(dryphase.tail_shortfall(12.0, 8, 6e-4), 10.0)

    def test_charging_the_full_cycle_breaks_the_optimum(self):
        """This is the error that produced Result 6."""
        self.assertFalse(dryphase.tail_explains(
            11.0, 8, 6e-4, wet_minutes=dryphase.CYCLE_MINUTES))

    def test_survival_falls_as_the_window_opens(self):
        previous = 1.1
        for minutes in dryphase.WET_WINDOW_SWEEP:
            current = dryphase.survival_fraction(11.0, 8, wet_minutes=minutes)
            self.assertLess(current, previous)
            previous = current

    def test_an_hour_of_water_already_fails(self):
        self.assertFalse(dryphase.tail_explains(11.0, 8, 6e-4,
                                                wet_minutes=60.0))


class TestAllowance(unittest.TestCase):
    """How much water the reported lengths permit."""

    def test_the_allowance_inverts_the_survival_model(self):
        """Round trip: at the allowance, survival equals the detected fraction."""
        for ph, length, observed in dryphase.OBSERVED:
            minutes = dryphase.max_wet_minutes(ph, length, observed)
            self.assertAlmostEqual(
                dryphase.survival_fraction(ph, length, wet_minutes=minutes),
                observed, places=9)

    def test_the_optimum_allowance_is_about_twenty_minutes(self):
        self.assertAlmostEqual(
            dryphase.max_wet_minutes(11.0, 8, 6e-4), 20.1, delta=0.5)

    def test_the_allowance_tightens_with_alkalinity(self):
        rows = dryphase.allowance_table()
        minutes = [row[2] for row in rows]
        self.assertEqual(minutes, sorted(minutes, reverse=True))

    def test_the_protocol_fits_its_own_allowance(self):
        self.assertTrue(dryphase.protocol_fits_its_allowance())

    def test_at_ph_eight_there_is_no_constraint(self):
        rows = dryphase.allowance_table()
        self.assertGreater(rows[0][2], dryphase.CYCLE_MINUTES)


class TestSuppressionBound(unittest.TestCase):
    """The number the slice was built to derive."""

    def test_the_bound_is_twenty_four_to_thirty(self):
        low, high = dryphase.suppression_lower_bound()
        self.assertAlmostEqual(low, 23.9, delta=0.5)
        self.assertAlmostEqual(high, 29.9, delta=0.5)

    def test_it_is_the_evaporation_over_the_allowance(self):
        low, _ = dryphase.suppression_lower_bound()
        allowance = dryphase.max_wet_minutes(11.0, 8, 6e-4)
        self.assertAlmostEqual(
            low, dryphase.EVAPORATION_MINUTES[0] / allowance, places=9)

    def test_it_is_small_next_to_every_other_unmeasured_factor(self):
        """Thirty, against reactive.py's billion. Reported as such."""
        _, high = dryphase.suppression_lower_bound()
        self.assertLess(high, reactive.shortfall() / 1e6)

    def test_the_bound_moves_with_the_evaporation_window(self):
        allowance = dryphase.max_wet_minutes(11.0, 8, 6e-4)
        self.assertAlmostEqual(
            dryphase.EVAPORATION_MINUTES[1] / allowance,
            dryphase.suppression_lower_bound()[1], places=9)


class TestTheRetraction(unittest.TestCase):
    """Pinned so a withdrawn claim cannot quietly return."""

    def test_growth_is_not_the_barrier(self):
        self.assertFalse(dryphase.growth_is_the_barrier())

    def test_the_dry_ceiling_clears_the_target_with_room(self):
        self.assertGreater(dryphase.dry_ceiling(), 2.0 * decay.TARGET_LENGTH)

    def test_the_dry_ceiling_is_about_a_hundred(self):
        self.assertAlmostEqual(dryphase.dry_ceiling(), 103.2, delta=0.5)

    def test_some_ph_both_builds_and_keeps_the_chain(self):
        self.assertTrue(dryphase.build_and_use_agree())

    def test_that_ph_is_eight(self):
        self.assertEqual(dryphase.workable_ph(), (8.0,))

    def test_a_45_mer_lasts_a_week_at_ph_eight(self):
        self.assertAlmostEqual(
            dryphase.functional_window(decay.TARGET_LENGTH, 8.0), 7.5,
            delta=0.1)

    def test_the_retraction_would_reverse_if_the_anchor_were_far_wrong(self):
        """Falsifiable: a hundredfold faster anchor blocks growth again."""
        original = decay.NEUTRAL_HALF_LIFE_YEARS
        try:
            decay.NEUTRAL_HALF_LIFE_YEARS = original / 10000.0
            self.assertTrue(dryphase.growth_is_the_barrier())
        finally:
            decay.NEUTRAL_HALF_LIFE_YEARS = original
        self.assertFalse(dryphase.growth_is_the_barrier())


class TestTradeOff(unittest.TestCase):
    """What replaces the wall."""

    def test_the_product_lasts_minutes_at_the_yield_optimum(self):
        minutes = dryphase.functional_window(decay.TARGET_LENGTH, 11.0) * 1440.0
        self.assertAlmostEqual(minutes, 12.0, delta=0.5)

    def test_lifetime_and_yield_pull_opposite_ways(self):
        """More alkaline is better for yield and worse for the product."""
        alkaline = dryphase.functional_window(decay.TARGET_LENGTH, 11.0)
        milder = dryphase.functional_window(decay.TARGET_LENGTH, 8.0)
        self.assertLess(alkaline, milder)

    def test_the_early_ocean_keeps_it_for_weeks(self):
        self.assertGreater(
            dryphase.functional_window(decay.TARGET_LENGTH,
                                       decay.OCEAN_PH_4GA), 30.0)

    def test_but_the_early_ocean_polymerizes_nothing(self):
        """Caimi: negligible oligomerization at pH 6."""
        self.assertLess(decay.OCEAN_PH_4GA, min(ph for ph, _, _
                                                in dryphase.OBSERVED))


class TestMain(unittest.TestCase):
    """The printed audit runs and states the retraction."""

    def test_main_runs(self):
        buffer = io.StringIO()
        with unittest.mock.patch('sys.stdout', buffer):
            dryphase.main()
        text = buffer.getvalue()
        self.assertIn('WHAT IS LEFT OF RESULT 6', text)
        self.assertIn('LOWER bound', text)
        self.assertIn('against the argument', text)


if __name__ == '__main__':
    unittest.main()
