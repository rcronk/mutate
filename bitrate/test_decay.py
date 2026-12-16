""" Tests for decay.py. """

import math
import unittest

from bitrate import decay, prebiotic


class TestAnchor(unittest.TestCase):
    """ The published figure the module is built on must come back out. """

    def test_cleavage_alone_reproduces_the_ten_year_half_life(self):
        rate = decay.bond_loss_rate(decay.REFERENCE_PH, isomerization=0.0)
        half_life = math.log(2.0) / rate / decay.DAYS_PER_YEAR
        self.assertAlmostEqual(decay.NEUTRAL_HALF_LIFE_YEARS, half_life, places=6)

    def test_isomerization_parity_doubles_the_loss_at_neutrality(self):
        with_both = decay.bond_loss_rate(decay.REFERENCE_PH, isomerization=1.0)
        cleavage = decay.bond_loss_rate(decay.REFERENCE_PH, isomerization=0.0)
        self.assertAlmostEqual(2.0, with_both / cleavage)

    def test_the_anchor_is_a_single_linkage_not_a_chain(self):
        """ Ten years is quoted for one bond, so a chain must be shorter. """
        self.assertLess(decay.chain_half_life(2), 2.0 * decay.NEUTRAL_HALF_LIFE_YEARS
                        * decay.DAYS_PER_YEAR)


class TestPhLaw(unittest.TestCase):

    def test_cleavage_is_tenfold_per_ph_unit_above_the_onset(self):
        low = decay.bond_loss_rate(8.0, isomerization=0.0)
        high = decay.bond_loss_rate(9.0, isomerization=0.0)
        self.assertAlmostEqual(10.0, high / low)

    def test_rate_is_flat_below_the_onset(self):
        at_onset = decay.bond_loss_rate(decay.HYDROXIDE_ONSET_PH)
        below = decay.bond_loss_rate(decay.HYDROXIDE_ONSET_PH - 2.0)
        self.assertAlmostEqual(at_onset, below)

    def test_isomerization_does_not_scale_with_ph(self):
        """ The pH-independent channel is the same size at pH 7 and pH 10. """
        seven = (decay.bond_loss_rate(7.0, isomerization=1.0)
                 - decay.bond_loss_rate(7.0, isomerization=0.0))
        ten = (decay.bond_loss_rate(10.0, isomerization=1.0)
               - decay.bond_loss_rate(10.0, isomerization=0.0))
        self.assertAlmostEqual(seven, ten)

    def test_cleavage_overwhelms_isomerization_when_alkaline(self):
        cleavage = decay.bond_loss_rate(10.0, isomerization=0.0)
        both = decay.bond_loss_rate(10.0, isomerization=1.0)
        self.assertLess((both - cleavage) / cleavage, 0.01)


class TestChainLifetime(unittest.TestCase):

    def test_a_single_letter_has_no_linkage_to_lose(self):
        self.assertEqual(float('inf'), decay.chain_half_life(1))

    def test_lifetime_falls_with_the_number_of_linkages(self):
        """ A 45-mer has 44 bonds against a dimer's one. """
        ratio = decay.chain_half_life(2) / decay.chain_half_life(45)
        self.assertAlmostEqual(44.0, ratio)

    def test_lower_ph_lengthens_the_band_but_not_tenfold(self):
        """ The pH-independent channel stops a pH unit from buying a decade. """
        middle, _, slow = decay.band()
        self.assertAlmostEqual(1.82, slow / middle, delta=0.02)

    def test_acidity_cannot_push_loss_below_the_isomerization_floor(self):
        floor = decay.bond_loss_rate(0.0)
        neutral = decay.bond_loss_rate(decay.REFERENCE_PH)
        self.assertAlmostEqual(0.505, floor / neutral, delta=0.001)
        self.assertAlmostEqual(floor, decay.bond_loss_rate(-5.0))


class TestCeiling(unittest.TestCase):
    """ The ceiling must actually solve the equation it claims to solve. """

    def test_one_linkage_is_expected_lost_at_the_ceiling(self):
        for ph in decay.PH_SWEEP:
            ceiling = decay.length_ceiling(1.0, ph)
            self.assertAlmostEqual(1.0, decay.expected_losses(ceiling, 1.0, ph))

    def test_required_add_time_and_ceiling_are_inverses(self):
        for length in (10, 45, 100):
            need = decay.required_add_time(length, 9.0)
            self.assertAlmostEqual(float(length), decay.length_ceiling(need, 9.0),
                                   places=6)

    def test_ceiling_falls_as_ph_rises(self):
        ceilings = [decay.length_ceiling(1.0, ph) for ph in decay.PH_SWEEP]
        self.assertEqual(ceilings, sorted(ceilings, reverse=True))

    def test_faster_growth_raises_the_ceiling(self):
        self.assertGreater(decay.length_ceiling(0.1), decay.length_ceiling(1.0))

    def test_the_exact_law_is_l_times_l_minus_one_against_growth_rate(self):
        """ k*t*l*(l-1)/2 = 1 exactly; the square root is only asymptotic. """
        slow = decay.length_ceiling(1.0, 10.0)
        fast = decay.length_ceiling(0.01, 10.0)
        self.assertAlmostEqual(100.0, (fast * (fast - 1.0)) / (slow * (slow - 1.0)),
                               places=6)
        self.assertLess(fast / slow, 10.0)


class TestMeasuredCase(unittest.TestCase):

    def test_growth_anchor_comes_from_the_measured_experiment(self):
        self.assertAlmostEqual(1.0, decay.measured_add_time())

    def test_the_ceiling_at_caimis_ph_is_far_below_their_longest_product(self):
        """ Consistent only because 10-mers were 0.1% by mass, not typical. """
        ceiling = decay.length_ceiling(decay.measured_add_time(), decay.CAIMI_PH)
        self.assertLess(ceiling, decay.CAIMI_LENGTH)

    def test_reaching_the_target_at_caimis_ph_needs_far_faster_growth(self):
        self.assertGreater(decay.shortfall(), 100.0)

    def test_neutral_ph_clears_the_target(self):
        """ The vise: the ceiling is only a problem where chains actually grow. """
        ceiling = decay.length_ceiling(decay.measured_add_time(), decay.REFERENCE_PH)
        self.assertGreater(ceiling, decay.TARGET_LENGTH)
        self.assertLess(decay.shortfall(ph=decay.REFERENCE_PH), 1.0)


class TestCheckedAgainstMeasurement(unittest.TestCase):

    def test_prediction_falls_inside_the_measured_oligomer_range(self):
        self.assertTrue(decay.check_against_kaukinen())

    def test_prediction_sits_slow_as_a_ten_degree_gap_implies(self):
        """ Their 35 C against this module's 25 C: the model should be slow. """
        named_bonds = (5.0, 270.0, 160.0)
        self.assertGreater(decay.predicted_linkage_half_life(), min(named_bonds))

    def test_the_check_fails_if_the_anchor_is_badly_wrong(self):
        """ A guard: a hundredfold error in the anchor leaves the range. """
        saved = decay.NEUTRAL_HALF_LIFE_YEARS
        try:
            decay.NEUTRAL_HALF_LIFE_YEARS = saved * 100.0
            self.assertFalse(decay.check_against_kaukinen())
        finally:
            decay.NEUTRAL_HALF_LIFE_YEARS = saved


class TestAgreesWithPrebiotic(unittest.TestCase):
    """ Both modules describe the same two experiments. """

    def test_target_length_matches(self):
        self.assertEqual(prebiotic.MEASURED_LENGTH, decay.TARGET_LENGTH)

    def test_supply_length_matches(self):
        self.assertEqual(prebiotic.MEASURED_SUPPLY_LENGTH, decay.CAIMI_LENGTH)

    def test_window_matches(self):
        self.assertEqual(prebiotic.CYCLES, decay.TOTANI_YEARS)


class TestWhatItDoesNotSettle(unittest.TestCase):
    """ The results that went against the argument, pinned so they stay. """

    def test_freezing_need_only_slow_loss_a_little(self):
        """ Reported as it came out: this does not rule the experiment out. """
        self.assertLess(decay.required_slowdown(), 3.0)
        self.assertGreater(decay.required_slowdown(), 1.0)

    def test_standing_crop_correction_is_large_but_conditional(self):
        self.assertGreater(decay.standing_crop_ratio(), 1e9)

    def test_standing_crop_shrinks_for_a_sturdier_chain(self):
        self.assertLess(decay.standing_crop_ratio(length=10),
                        decay.standing_crop_ratio(length=45))


class TestMain(unittest.TestCase):

    def test_main_runs(self):
        self.assertEqual(0, decay.main())


if __name__ == '__main__':
    unittest.main()
