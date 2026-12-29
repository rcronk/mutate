""" Tests for contactgraph.py, the frozen rules. """

import contextlib
import io
import unittest

from bitrate import contactgraph as cg


class FreezeTest(unittest.TestCase):
    """ The rules precede the structures. """

    def test_no_structure_was_opened_first(self):
        self.assertFalse(cg.STRUCTURES_SEEN_BEFORE_RULES)
        self.assertEqual(cg.RULES_FROZEN_ON, '2026-12-29')

    def test_results_are_empty_in_the_committing_state(self):
        self.assertEqual(cg.RESULTS, ())
        self.assertIsNone(cg.BETA_FITTED)
        self.assertIsNone(cg.CONTACT_GRAPH_IS_INFORMATIVE)


class SelectionTest(unittest.TestCase):
    """ How machines are chosen. """

    def test_the_rule_is_mechanical_not_editorial(self):
        self.assertTrue(cg.qualifies(5, 2.0, True, True))
        self.assertFalse(cg.qualifies(2, 2.0, True, True))
        self.assertFalse(cg.qualifies(5, 4.0, True, True))
        self.assertFalse(cg.qualifies(5, None, True, True))
        self.assertFalse(cg.qualifies(5, 2.0, False, True))
        self.assertFalse(cg.qualifies(5, 2.0, True, False))

    def test_the_bins_cover_a_range_without_gaps(self):
        for low, high in cg.BINS:
            self.assertEqual(cg.bin_for(low), (low, high))
            self.assertEqual(cg.bin_for(high), (low, high))
        self.assertIsNone(cg.bin_for(2))
        self.assertEqual(len(cg.BINS), 5)

    def test_the_bins_are_contiguous(self):
        for (_, high), (low, _) in zip(cg.BINS, cg.BINS[1:]):
            self.assertEqual(low, high + 1)

    def test_the_within_bin_order_is_deterministic(self):
        self.assertIn('lowest PDB id', cg.BIN_ORDER_RULE)

    def test_the_hand_picked_population_is_declared_and_kept_apart(self):
        self.assertTrue(cg.POPULATION_B_IS_HAND_PICKED)
        self.assertTrue(cg.POPULATIONS_MAY_NOT_BE_POOLED)
        self.assertEqual(len(cg.CANONICAL_MACHINES), 5)

    def test_the_superset_problem_is_registered(self):
        joined = ' '.join(cg.what_this_cannot_do())
        self.assertIn('COMPLEXES, NOT MACHINES', joined)
        self.assertIn('may not be pooled', joined)
        self.assertIn('after the fact', joined)


class ContactTest(unittest.TestCase):
    """ What counts as a contact. """

    def test_both_thresholds_are_swept(self):
        self.assertEqual(len(cg.DISTANCE_SWEEP), 5)
        self.assertEqual(len(cg.MIN_ATOM_PAIRS_SWEEP), 3)
        self.assertIn(cg.PRIMARY_DISTANCE, cg.DISTANCE_SWEEP)
        self.assertIn(cg.PRIMARY_MIN_PAIRS, cg.MIN_ATOM_PAIRS_SWEEP)

    def test_a_single_atom_brush_can_be_excluded(self):
        self.assertGreater(max(cg.MIN_ATOM_PAIRS_SWEEP), 1)


class PartTest(unittest.TestCase):
    """ What counts as one part. """

    def test_the_entity_is_primary_for_a_specification_argument(self):
        self.assertEqual(cg.PRIMARY_UNIT, cg.BY_ENTITY)
        self.assertIn('the entity is the unit', cg.__doc__)
        self.assertIn('copies share one sequence', cg.__doc__)
        self.assertIn('the search has to find it once', cg.__doc__)

    def test_the_chain_count_is_kept_as_a_bound(self):
        self.assertIn('REPORTED AS A BOUND', cg.__doc__)
        self.assertNotEqual(cg.BY_CHAIN, cg.BY_ENTITY)

    def test_the_symmetric_ring_risk_is_named_in_advance(self):
        self.assertIn('thirty-four identical subunits', cg.__doc__)


class VerdictBandTest(unittest.TestCase):
    """ Which outcome counts for which side. """

    def test_the_bands_are_set_before_any_measurement(self):
        self.assertEqual(cg.verdict_for_beta(0.1), 'sparse: counts AGAINST the user')
        self.assertEqual(cg.verdict_for_beta(0.9), 'densifying: counts FOR the user')
        self.assertEqual(cg.verdict_for_beta(0.35),
                         'intermediate: helps neither argument much')
        self.assertEqual(cg.verdict_for_beta(None), 'not fitted')

    def test_the_intermediate_band_is_not_rounded_toward_a_side(self):
        for beta in (0.2, 0.3, 0.4, 0.5):
            self.assertIn('intermediate', cg.verdict_for_beta(beta))

    def test_the_verdict_is_phrased_as_scaling_not_as_a_binary_choice(self):
        self.assertIn('Not chain versus clique', cg.__doc__)
        self.assertIn('HOW CONTACTS PER PART CHANGE WITH PART COUNT', cg.__doc__)

    def test_absolute_degree_is_reported_beside_the_exponent(self):
        self.assertIn('a constant k of 2 and', cg.__doc__)


class DegreeTest(unittest.TestCase):
    """ The degree helpers. """

    def test_mean_degree_counts_each_edge_twice(self):
        self.assertAlmostEqual(cg.mean_degree(6, 4), 3.0)

    def test_a_chain_has_mean_degree_approaching_two(self):
        self.assertAlmostEqual(cg.chain_degree(2), 1.0)
        self.assertLess(cg.chain_degree(100), 2.0)
        self.assertGreater(cg.chain_degree(100), 1.9)

    def test_a_clique_degree_grows_with_parts(self):
        self.assertEqual(cg.clique_degree(5), 4.0)
        self.assertGreater(cg.clique_degree(50), cg.clique_degree(5))

    def test_no_parts_is_refused(self):
        with self.assertRaises(ValueError):
            cg.mean_degree(0, 0)


class NullTest(unittest.TestCase):
    """ The null, registered in advance this time. """

    def test_the_packing_null_is_described_before_any_value(self):
        self.assertIn('THE NULL: for each structure, generate random packings',
                      cg.__doc__)
        self.assertEqual(cg.NULL_RESULTS, ())

    def test_the_null_swallowing_the_result_is_registered_as_possible(self):
        self.assertIn('CARRIES NO INFORMATION', cg.__doc__)
        joined = ' '.join(cg.what_this_cannot_do())
        self.assertIn('MAY SWALLOW THE WHOLE RESULT', joined)
        self.assertIn('registered in advance as a real possibility', joined)

    def test_the_reason_for_registering_a_null_cites_the_last_one(self):
        self.assertIn('manufactured 72% of its own value', cg.__doc__)


class LimitTest(unittest.TestCase):
    """ The limits that survive this module too. """

    def test_force_transmission_and_assembly_order_are_excluded(self):
        self.assertFalse(cg.MEASURES_FORCE_TRANSMISSION)
        self.assertFalse(cg.MEASURES_ASSEMBLY_ORDER)
        joined = ' '.join(cg.what_this_cannot_do())
        self.assertIn('NOT A FORCE TRANSMISSION', joined)
        self.assertIn('ALREADY WORKS', joined)

    def test_the_download_cap_is_recorded(self):
        self.assertEqual(cg.DOWNLOAD_CAP_MB, 500)


class MainTest(unittest.TestCase):
    """ The printer runs. """

    def test_main_returns_zero(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(cg.main(), 0)


if __name__ == '__main__':
    unittest.main()
