""" Tests for modularity.py. """

import contextlib
import io
import unittest

from bitrate import modularity as m


class TopologyTest(unittest.TestCase):
    """ Interface counts per contact-graph shape. """

    def test_a_lone_part_has_no_interfaces(self):
        for topology in m.TOPOLOGIES:
            self.assertEqual(m.interfaces(1, topology), 0)
            self.assertEqual(m.interfaces(0, topology), 0)

    def test_a_chain_has_one_fewer_interface_than_parts(self):
        self.assertEqual(m.interfaces(12, m.CHAIN), 11)
        self.assertEqual(m.interfaces(m.ENGINE_TRAIN_PARTS, m.CHAIN), 2)

    def test_a_ring_has_one_interface_per_part(self):
        self.assertEqual(m.interfaces(12, m.RING), 12)

    def test_a_clique_grows_quadratically(self):
        self.assertEqual(m.interfaces(3, m.CLIQUE), 3)
        self.assertEqual(m.interfaces(5, m.CLIQUE), 10)
        self.assertEqual(m.interfaces(24, m.CLIQUE), 276)

    def test_an_unknown_topology_is_refused(self):
        with self.assertRaises(ValueError):
            m.interfaces(5, 'lattice')


class PartitionTest(unittest.TestCase):
    """ Splitting a part's specification. """

    def test_the_two_portions_sum_to_the_whole(self):
        for fraction in m.FIT_FRACTIONS:
            autonomous, interface = m.partition(256.0, fraction)
            self.assertAlmostEqual(autonomous + interface, 256.0)

    def test_all_autonomous_at_zero_and_all_interface_at_one(self):
        self.assertEqual(m.partition(100.0, 0.0), (100.0, 0.0))
        self.assertEqual(m.partition(100.0, 1.0), (0.0, 100.0))

    def test_a_fraction_outside_zero_to_one_is_refused(self):
        for bad in (-0.1, 1.1):
            with self.assertRaises(ValueError):
                m.partition(100.0, bad)


class JointBlockTest(unittest.TestCase):
    """ The largest block that must be crossed without an intermediate. """

    def test_the_block_is_the_larger_of_the_two_terms(self):
        self.assertEqual(m.joint_block(100.0, 0.5, 11), 550.0)
        self.assertEqual(m.joint_block(100.0, 0.1, 3), 90.0)

    def test_with_no_untestable_interfaces_only_one_part_is_in_flight(self):
        self.assertEqual(m.joint_block(100.0, 0.5, 0), 50.0)

    def test_the_monolithic_block_is_every_part_at_once(self):
        self.assertEqual(m.monolithic_block(24, 100.0), 2400.0)


class SpeedupTest(unittest.TestCase):
    """ What building separately actually buys. """

    def test_at_zero_fit_the_speedup_is_the_part_count(self):
        for parts in (3, 12, 24):
            links = m.interfaces(parts, m.CHAIN)
            self.assertAlmostEqual(m.speedup(parts, 100.0, 0.0, links), parts)

    def test_on_a_chain_at_full_fit_the_speedup_collapses_to_almost_nothing(self):
        parts = 12
        gain = m.speedup(parts, 100.0, 1.0, m.interfaces(parts, m.CHAIN))
        self.assertAlmostEqual(gain, parts / (parts - 1))
        self.assertLess(gain, 1.1)

    def test_the_users_three_part_train_keeps_a_factor_of_one_and_a_half(self):
        gain = m.speedup(m.ENGINE_TRAIN_PARTS, 100.0, 1.0,
                         m.interfaces(m.ENGINE_TRAIN_PARTS, m.CHAIN))
        self.assertAlmostEqual(gain, 1.5)

    def test_on_a_dense_clique_building_separately_is_worse_than_together(self):
        parts = 5
        gain = m.speedup(parts, 100.0, 1.0, m.interfaces(parts, m.CLIQUE))
        self.assertLess(gain, 1.0)
        self.assertAlmostEqual(gain, 0.5)

    def test_the_chain_endpoints_are_reported_by_the_helper(self):
        at_zero, at_one = m.the_speedup_vanishes_on_a_chain(m.FLAGELLUM_CORE_PARTS)
        self.assertAlmostEqual(at_zero, m.FLAGELLUM_CORE_PARTS)
        self.assertLess(at_one, 1.05)
        self.assertGreater(at_one, 1.0)

    def test_a_free_part_is_infinitely_faster(self):
        self.assertEqual(m.speedup(12, 0.0, 0.5, 11), float('inf'))


class CollapseTest(unittest.TestCase):
    """ Where modular meets monolithic. """

    def test_a_chain_never_quite_reaches_parity(self):
        self.assertIsNone(m.collapse_fraction(12, m.interfaces(12, m.CHAIN)))

    def test_a_ring_reaches_parity_exactly_at_full_fit(self):
        self.assertAlmostEqual(m.collapse_fraction(12, m.interfaces(12, m.RING)), 1.0)

    def test_a_clique_reaches_parity_before_full_fit(self):
        fraction = m.collapse_fraction(5, m.interfaces(5, m.CLIQUE))
        self.assertAlmostEqual(fraction, 0.5)

    def test_no_interfaces_means_no_collapse(self):
        self.assertIsNone(m.collapse_fraction(12, 0))


class OptimumTest(unittest.TestCase):
    """ The cheapest fit fraction, which is not zero. """

    def test_the_optimum_is_one_over_one_plus_the_interfaces(self):
        self.assertAlmostEqual(m.best_fit_fraction(3), 0.25)
        self.assertAlmostEqual(m.best_fit_fraction(11), 1.0 / 12.0)

    def test_some_fit_specificity_beats_none(self):
        for parts, topology in ((12, m.CHAIN), (3, m.CLIQUE)):
            links = m.interfaces(parts, topology)
            self.assertGreater(m.best_case_speedup(parts, links),
                               m.speedup(parts, 100.0, 0.0, links))

    def test_with_no_untestable_interfaces_everything_can_be_interface(self):
        self.assertEqual(m.best_fit_fraction(0), 1.0)


class BandTest(unittest.TestCase):
    """ Which fit fractions stay inside the blind-trial limit. """

    def test_a_cheap_part_admits_a_band_starting_at_zero(self):
        band = m.feasible_fit_band(37.0, 11, 133.0)
        self.assertIsNotNone(band)
        self.assertEqual(band[0], 0.0)
        self.assertLess(band[1], 1.0)

    def test_an_expensive_part_is_out_of_reach_at_every_fraction(self):
        self.assertIsNone(m.feasible_fit_band(256.0, 11, 133.0))

    def test_a_free_part_admits_everything(self):
        self.assertEqual(m.feasible_fit_band(0.0, 11, 133.0), (0.0, 1.0))

    def test_with_no_untestable_interfaces_the_band_runs_to_one(self):
        band = m.feasible_fit_band(100.0, 0, 133.0)
        self.assertEqual(band[1], 1.0)


class HonestyTest(unittest.TestCase):
    """ The module must state what it has not measured. """

    def test_nothing_is_claimed_to_be_measured(self):
        self.assertIsNone(m.MEASURED_F)
        self.assertIsNone(m.MEASURED_UNTESTABLE)

    def test_our_own_contrary_measurement_is_named_first(self):
        first = m.this_cuts_against_us()[0]
        self.assertIn('DOES NOT DISCRIMINATE', first)
        self.assertIn('complementarity.py', first)
        self.assertIn('0.69', first)

    def test_coevolution_is_granted_as_a_real_answer(self):
        joined = ' '.join(m.this_cuts_against_us())
        self.assertIn('CO-EVOLUTION IS A REAL ANSWER', joined)
        self.assertIn('not an evasion', joined.lower())

    def test_the_cheapest_real_join_is_kept_in_view(self):
        joined = ' '.join(m.this_cuts_against_us())
        self.assertIn('RQ135', joined)
        self.assertIn('rq135.py', joined)

    def test_the_partition_is_admitted_to_be_a_modelling_choice(self):
        joined = ' '.join(m.this_cuts_against_us())
        self.assertIn('THE PARTITION ITSELF IS AN ASSUMPTION', joined)

    def test_the_unmeasured_quantities_are_named(self):
        joined = ' '.join(m.what_this_does_not_settle())
        self.assertIn('NEVER BEEN MEASURED', joined)
        self.assertIn('UNTESTABLE INTERFACE COUNT', joined)
        self.assertIn('both', joined)

    def test_the_level_one_of_six_caveat_is_present(self):
        joined = ' '.join(m.what_this_does_not_settle())
        self.assertIn('LEVEL 1 OF 6', joined)

    def test_the_watchmaker_attribution_is_marked_unverified_and_not_cited(self):
        joined = ' '.join(m.what_to_verify())
        self.assertIn('UNVERIFIED', joined)
        self.assertIn('does NOT cite it', joined)
        self.assertIn('not been fetched', joined)

    def test_our_own_other_module_is_flagged_as_making_an_assumption(self):
        self.assertIn('machine.py', m.__doc__)
        self.assertIn('generous to modularity', m.__doc__)


class MainTest(unittest.TestCase):
    """ The printer runs. """

    def test_main_returns_zero(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(m.main(), 0)


if __name__ == '__main__':
    unittest.main()
