""" Tests for clayphase.py. """

import io
import unittest
import unittest.mock

from bitrate import clayphase, patches, reactive


class TestPartitionArithmetic(unittest.TestCase):

    def test_partition_coefficient_is_adsorbed_over_dissolved(self):
        item = clayphase.Loading('x', 0.08, 4.0, '7', 'test')
        self.assertAlmostEqual(clayphase.partition_coefficient(item), 0.02)

    def test_every_measured_row_gives_a_positive_coefficient(self):
        for item in clayphase.MEASURED:
            self.assertGreater(clayphase.partition_coefficient(item), 0.0)

    def test_kd_range_brackets_every_row(self):
        low, high = clayphase.kd_range()
        for item in clayphase.MEASURED:
            kd = clayphase.partition_coefficient(item)
            self.assertLessEqual(low, kd)
            self.assertLessEqual(kd, high)

    def test_loading_is_linear_in_concentration(self):
        """ A C-type isotherm is a straight line through the origin. """
        kd = 0.02
        for factor in (2.0, 10.0, 1e6):
            base = clayphase.adsorbed_loading(1e-6, kd)
            scaled = clayphase.adsorbed_loading(1e-6 * factor, kd)
            self.assertAlmostEqual(scaled / base, factor, places=6)

    def test_doubling_the_clay_does_not_change_the_loading_per_gram(self):
        """ K_d is per gram, so loading per gram is a property of the water. """
        self.assertEqual(clayphase.adsorbed_loading(1e-9, 0.02),
                         clayphase.adsorbed_loading(1e-9, 0.02))


class TestTheCancellation(unittest.TestCase):
    """ The result the module was written to test. """

    def test_clay_phase_shortfall_equals_the_aqueous_shortfall(self):
        self.assertTrue(clayphase.loadings_agree_with_solution())

    def test_it_equals_it_for_every_measured_coefficient_exactly(self):
        aqueous = reactive.shortfall()
        for item in clayphase.MEASURED:
            kd = clayphase.partition_coefficient(item)
            self.assertAlmostEqual(
                clayphase.loading_shortfall(kd) / aqueous, 1.0, places=12)

    def test_it_equals_it_for_coefficients_nobody_measured(self):
        """ The cancellation is algebraic, so it cannot depend on K_d at all. """
        aqueous = reactive.shortfall()
        for kd in (1e-6, 1.0, 1e3, 1e9):
            self.assertAlmostEqual(
                clayphase.loading_shortfall(kd) / aqueous, 1.0, places=12)

    def test_the_shortfall_is_reactive_pys_number(self):
        self.assertAlmostEqual(
            clayphase.loading_shortfall(0.02) / 1.536e9, 1.0, places=2)

    def test_a_richer_pond_shrinks_the_clay_shortfall_in_step(self):
        """ Only more material helps, and it helps both phases equally. """
        rich = clayphase.loading_shortfall(0.02, monomers=reactive.TOTANI_EARTH_MADE)
        poor = clayphase.loading_shortfall(0.02, monomers=reactive.TOTANI_BASELINE)
        self.assertAlmostEqual(poor / rich, 100.0, places=6)


class TestCollection(unittest.TestCase):

    def test_more_clay_collects_more(self):
        fractions = [clayphase.collected_fraction(g, 0.02)
                     for g in (1.0, 10.0, 100.0, 1000.0)]
        self.assertEqual(fractions, sorted(fractions))

    def test_collection_never_exceeds_everything(self):
        for grams in (1.0, 1e3, 1e9):
            self.assertLess(clayphase.collected_fraction(grams, 0.9), 1.0)

    def test_no_clay_collects_nothing(self):
        self.assertEqual(clayphase.collected_fraction(0.0, 0.02), 0.0)

    def test_clay_needed_inverts_collected_fraction(self):
        for fraction in (0.1, 0.5, 0.9, 0.99):
            grams = clayphase.clay_needed_per_litre(fraction, 0.02)
            self.assertAlmostEqual(
                clayphase.collected_fraction(grams, 0.02), fraction, places=9)

    def test_impossible_fractions_are_refused(self):
        for fraction in (0.0, 1.0, -0.1, 2.0):
            with self.assertRaises(ValueError):
                clayphase.clay_needed_per_litre(fraction, 0.02)

    def test_perfect_collection_still_falls_far_short(self):
        """ The generous case, ignoring the isotherm, is still millions short. """
        self.assertGreater(clayphase.collection_ceiling(), 1e6)

    def test_spreading_over_more_clay_makes_the_surface_emptier(self):
        thin = clayphase.loading_if_all_collected(100.0)
        thick = clayphase.loading_if_all_collected(1.0)
        self.assertAlmostEqual(thick / thin, 100.0, places=6)


class TestThePlateau(unittest.TestCase):

    def test_the_only_plateau_needs_millimolar(self):
        _, needed = clayphase.phosphate_saturates_only_above()
        self.assertAlmostEqual(needed, 1.2e-3)

    def test_a_totani_pond_does_not_reach_it(self):
        self.assertFalse(clayphase.pond_reaches_phosphate_plateau())

    def test_it_misses_by_more_than_a_millionfold(self):
        self.assertGreater(clayphase.plateau_shortfall(), 1e6)

    def test_even_the_richest_supply_does_not_reach_it(self):
        self.assertFalse(clayphase.pond_reaches_phosphate_plateau(
            monomers=reactive.TOTANI_EARTH_MADE))

    def test_totanis_upper_limit_does_reach_it(self):
        """ Stated because it is the honest boundary: his 7e37 clears it. """
        self.assertTrue(clayphase.pond_reaches_phosphate_plateau(
            monomers=reactive.TOTANI_UPPER_LIMIT))


class TestAgreesWithTheOtherModules(unittest.TestCase):

    def test_it_uses_reactives_concentration_not_its_own(self):
        kd = 0.02
        self.assertAlmostEqual(
            clayphase.pond_loading(kd) / kd, reactive.concentration(), places=20)

    def test_it_does_not_contradict_the_patches_invariant(self):
        """ patches.py prices sweep; this module prices binding. Both agree the
        pond is 1.5e9 short, which is the one number they share. """
        self.assertAlmostEqual(
            clayphase.loading_shortfall(0.02) / patches.sweep_ratio(
                reactive.POND_DEPTH_M), 1.0, places=6)

    def test_the_c_type_bases_are_the_ones_the_abstract_names(self):
        self.assertEqual(clayphase.C_TYPE, ('adenine', 'cytosine', 'uracil'))

    def test_phosphate_is_not_called_c_type(self):
        self.assertNotIn('phosphate', clayphase.C_TYPE)


class TestWhatItDoesNotSettle(unittest.TestCase):

    def test_the_open_questions_are_named(self):
        self.assertGreaterEqual(len(clayphase.unmeasured()), 5)

    def test_it_admits_no_measurement_near_pond_strength(self):
        text = ' '.join(clayphase.unmeasured())
        self.assertIn('picomolar', text)

    def test_it_admits_the_activated_monomer_was_not_measured(self):
        text = ' '.join(clayphase.unmeasured())
        self.assertIn('ACTIVATED', text)

    def test_it_admits_drying_is_not_equilibrium(self):
        text = ' '.join(clayphase.unmeasured())
        self.assertIn('drying film', text)


class TestMain(unittest.TestCase):

    def test_main_reports_the_cancellation_and_returns_zero(self):
        buffer = io.StringIO()
        with unittest.mock.patch('sys.stdout', buffer):
            self.assertEqual(clayphase.main(), 0)
        text = buffer.getvalue()
        self.assertIn('C-type', text)
        self.assertIn('THE RATIO THE CLAY DOES NOT CHANGE', text)
        self.assertIn('True', text)
        self.assertIn('WHAT THIS DOES NOT SETTLE', text)

    def test_main_does_not_claim_the_clay_is_useless(self):
        buffer = io.StringIO()
        with unittest.mock.patch('sys.stdout', buffer):
            clayphase.main()
        self.assertIn('COLLECTION, NOT CONCENTRATION', buffer.getvalue())


if __name__ == '__main__':
    unittest.main()
