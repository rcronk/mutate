""" Tests for contactgraph.py, the frozen rules. """

import collections
import contextlib
import io
import unittest

from bitrate import contactgraph as cg
from bitrate import fverdict
from bitrate import machine
from bitrate import modularity


class FreezeTest(unittest.TestCase):
    """ The rules precede the structures. """

    def test_no_structure_was_opened_first(self):
        self.assertFalse(cg.STRUCTURES_SEEN_BEFORE_RULES)
        self.assertEqual(cg.RULES_FROZEN_ON, '2026-12-29')

    def test_the_rules_were_committed_before_the_values(self):
        """This file first asserted RESULTS == (), BETA_FITTED is None and
        CONTACT_GRAPH_IS_INFORMATIVE is None, and the rules were pushed in that
        state.  The values arrived in a later commit, so the evidence that the
        rules came first is the git history, not this assertion.  What is still
        checkable here is that the declarations have not been edited since.
        """
        self.assertFalse(cg.STRUCTURES_SEEN_BEFORE_RULES)
        self.assertEqual(cg.RULES_FROZEN_ON, '2026-12-29')
        self.assertEqual(cg.PRIMARY_UNIT, cg.BY_ENTITY)
        self.assertEqual(cg.PRIMARY_DISTANCE, 5.0)
        self.assertEqual(cg.PRIMARY_MIN_PAIRS, 5)
        self.assertEqual(cg.BETA_SPARSE_BELOW, 0.2)
        self.assertEqual(cg.BETA_DENSE_ABOVE, 0.5)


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
        # That null was run and then withdrawn: it was computed over all chains
        # including ions, and a solid ball over-packs a hollow shell.  The
        # withdrawal must stay declared, and no packing figure may be reported.
        self.assertTrue(cg.PACK_NULL_WITHDRAWN)
        self.assertNotIn('packing', [n for n, _u, _d, _t in cg.NULL_RESULTS])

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


class ThirtyStructures(unittest.TestCase):
    """The measured results, with a guard tying each prose claim to the data."""

    def test_thirty_structures_were_measured(self):
        self.assertEqual(len(cg.RESULTS), 30)
        self.assertEqual(len(cg.LABEL_NULL), 30)

    def test_every_structure_qualifies_under_the_frozen_rules(self):
        for s in cg.RESULTS:
            self.assertTrue(cg.qualifies(s.entities, s.resolution, True, True),
                            s.pdb_id)

    def test_every_bin_got_its_six(self):
        counts = collections.Counter(
            cg.bin_for(s.entities) for s in cg.RESULTS)
        for low, high in cg.BINS:
            self.assertEqual(counts[(low, high)], cg.PER_BIN,
                             f'bin {low}-{high}')
        self.assertTrue(cg.BINNING_SURVIVED_THE_CORRECTION)

    def test_both_exponents_are_intermediate(self):
        self.assertIn('intermediate', cg.verdict_for_beta(cg.BETA_FITTED))
        self.assertIn('intermediate', cg.verdict_for_beta(cg.BETA_FITTED_CHAIN))
        self.assertFalse(cg.UNIT_DECIDES_THE_VERDICT)

    def test_the_entity_sweep_never_leaves_the_intermediate_band(self):
        lo, hi = cg.BETA_ENTITY_SWEEP
        self.assertGreaterEqual(lo, cg.BETA_SPARSE_BELOW)
        self.assertLessEqual(hi, cg.BETA_DENSE_ABOVE)
        self.assertTrue(cg.VERDICT_IS_ROBUST_TO_THRESHOLDS)

    def test_the_chain_sweep_dip_below_the_cutoff_is_declared(self):
        """The prose admits one cell dips under 0.2; the band must show it."""
        lo, hi = cg.BETA_CHAIN_SWEEP
        self.assertLess(lo, cg.BETA_SPARSE_BELOW)
        self.assertLessEqual(hi, cg.BETA_DENSE_ABOVE)
        with open(cg.__file__, encoding='utf-8') as fh:
            src = fh.read()
        self.assertIn('dips just under the sparse cutoff', src)

    def test_the_fitted_exponents_lie_inside_their_own_sweeps(self):
        lo, hi = cg.BETA_ENTITY_SWEEP
        self.assertTrue(lo <= cg.BETA_FITTED <= hi)
        clo, chi = cg.BETA_CHAIN_SWEEP
        self.assertTrue(clo <= cg.BETA_FITTED_CHAIN <= chi)

    def test_the_recorded_degrees_recompute_from_the_edge_counts(self):
        for s in cg.RESULTS:
            self.assertAlmostEqual(s.degree_entity,
                                   cg.mean_degree(s.edges_entity, s.entities),
                                   places=2, msg=s.pdb_id)
            self.assertAlmostEqual(s.degree_chain,
                                   cg.mean_degree(s.edges_chain, s.chains),
                                   places=2, msg=s.pdb_id)

    def test_no_structure_exceeds_its_label_null(self):
        zs = [d.z for d in cg.LABEL_NULL if d.z is not None]
        self.assertEqual(max(zs), cg.LABEL_NULL_MAX_Z)
        self.assertLess(cg.LABEL_NULL_MAX_Z, 3.0)
        self.assertEqual(cg.LABEL_NULL_STRUCTURES_ABOVE_NULL, ())
        self.assertFalse(cg.SPECIFIC_PARTNERING_EXCEEDS_THE_NULL)

    def test_the_named_low_structures_really_are_three_sd_below(self):
        by_id = {d.pdb_id: d for d in cg.LABEL_NULL}
        for pdb_id in cg.LABEL_NULL_BELOW_NULL_BY_3_SD:
            self.assertLess(by_id[pdb_id].z, -3.0, pdb_id)
        found = {d.pdb_id for d in cg.LABEL_NULL
                 if d.z is not None and d.z < -3.0}
        self.assertEqual(found, set(cg.LABEL_NULL_BELOW_NULL_BY_3_SD))

    def test_the_degenerate_count_matches_the_single_copy_structures(self):
        undefined = [d.pdb_id for d in cg.LABEL_NULL if d.z is None]
        self.assertEqual(len(undefined), cg.LABEL_NULL_DEGENERATE_FOR)
        self.assertEqual(len(cg.LABEL_NULL) - len(undefined),
                         cg.LABEL_NULL_DEFINED_FOR)
        by_id = {s.pdb_id: s for s in cg.RESULTS}
        for pdb_id in undefined:
            s = by_id[pdb_id]
            self.assertEqual(s.chains, s.entities, pdb_id)

    def test_degenerate_is_the_majority_of_the_sample(self):
        """The write-up leans on this; it must stay true if the data changes."""
        self.assertGreater(cg.LABEL_NULL_DEGENERATE_FOR, 15)

    def test_the_packing_null_is_withdrawn_not_reported(self):
        self.assertTrue(cg.PACK_NULL_WITHDRAWN)
        self.assertEqual(len(cg.NULL_RESULTS), 1)
        self.assertEqual(cg.NULL_RESULTS[0][0], 'label shuffle')

    def test_the_reference_brackets_recompute(self):
        chain = [s.edges_entity/(s.entities-1) for s in cg.RESULTS]
        clique = [s.edges_entity/(s.entities*(s.entities-1)/2)
                  for s in cg.RESULTS]
        lo, hi = cg.EDGES_OVER_CHAIN_REFERENCE
        self.assertAlmostEqual(min(chain), lo, places=3)
        self.assertAlmostEqual(max(chain), hi, places=3)
        lo, hi = cg.EDGES_OVER_CLIQUE_REFERENCE
        self.assertAlmostEqual(min(clique), lo, places=3)
        self.assertAlmostEqual(max(clique), hi, places=3)

    def test_no_real_structure_is_clique_like(self):
        self.assertFalse(cg.REAL_GRAPHS_ARE_CLIQUE_LIKE)
        past = [s.edges_entity/(s.entities*(s.entities-1)/2)
                for s in cg.RESULTS if s.entities > 20]
        self.assertEqual(len(past), 12)
        self.assertLess(max(past), 0.18)


class FeedingTheModel(unittest.TestCase):
    """The real graphs run through modularity.py across the measured f band."""

    def test_the_speedup_formula_ignores_part_size(self):
        """The ratio must come out identical for every sourced part size."""
        self.assertTrue(cg.SPEEDUP_IS_INDEPENDENT_OF_PART_SIZE)
        sizes = [bits for _name, bits in machine.PART_BITS]
        for s in cg.RESULTS:
            got = {round(modularity.speedup(s.entities, bits, 0.167,
                                            s.degree_entity), 6)
                   for bits in sizes}
            self.assertEqual(len(got), 1, s.pdb_id)

    def test_the_recorded_speedup_spread_reproduces_from_the_graphs(self):
        for f, low, median, high in cg.SPEEDUP_AT_MEASURED_F:
            vals = sorted(modularity.speedup(s.entities, 256, f,
                                             s.degree_entity)
                          for s in cg.RESULTS)
            self.assertAlmostEqual(vals[0], low, places=1, msg=f'f={f} min')
            self.assertAlmostEqual(vals[len(vals)//2], median, places=1,
                                   msg=f'f={f} median')
            self.assertAlmostEqual(vals[-1], high, places=1, msg=f'f={f} max')

    def test_the_measured_f_band_matches_the_verdict_module(self):
        band = [f for f, _lo, _med, _hi in cg.SPEEDUP_AT_MEASURED_F]
        self.assertEqual(band[0], fverdict.MEASURED_LOW)
        self.assertEqual(band[1], fverdict.MEASURED_MEDIAN)
        self.assertEqual(band[2], fverdict.MEASURED_HIGH)

    def test_below_parity_needs_both_the_top_f_and_the_whole_graph(self):
        """Exactly the two named structures, and only under both conditions."""
        top_f = max(f for f, _lo, _med, _hi in cg.SPEEDUP_AT_MEASURED_F)
        below = {s.pdb_id for s in cg.RESULTS
                 if modularity.speedup(s.entities, 256, top_f,
                                       s.edges_entity) < 1.0}
        self.assertEqual(below, set(cg.STRUCTURES_WORSE_THAN_MONOLITHIC))
        for s in cg.RESULTS:
            for f, _lo, _med, _hi in cg.SPEEDUP_AT_MEASURED_F:
                for u in (1, s.degree_entity):
                    self.assertGreaterEqual(
                        modularity.speedup(s.entities, 256, f, u), 1.0,
                        f'{s.pdb_id} f={f} u={u}')
                if f < top_f:
                    self.assertGreaterEqual(
                        modularity.speedup(s.entities, 256, f,
                                           s.edges_entity), 1.0,
                        f'{s.pdb_id} f={f} u=E')

    def test_nothing_falls_below_parity_at_the_median_f(self):
        self.assertEqual(cg.WORSE_AT_MEDIAN_F, ())
        for s in cg.RESULTS:
            self.assertGreaterEqual(
                modularity.speedup(s.entities, 256, fverdict.MEASURED_MEDIAN,
                                   s.edges_entity), 1.0, s.pdb_id)

    def test_both_conditions_for_falling_below_parity_are_recorded(self):
        self.assertEqual(len(cg.WORSE_THAN_MONOLITHIC_REQUIRES), 2)

    def test_the_all_at_once_assumption_still_shrinks_the_advantage(self):
        by_u = dict(cg.SPEEDUP_MEDIAN_BY_UNTESTABLE)
        self.assertGreater(by_u[1], 10.0)
        self.assertGreater(by_u['k'], 10.0)
        self.assertLess(by_u['E'], 5.0)
        vals = sorted(modularity.speedup(s.entities, 256, 0.167, s.edges_entity)
                      for s in cg.RESULTS)
        self.assertAlmostEqual(vals[len(vals)//2], by_u['E'], places=1)

    def test_the_findings_and_the_corrections_are_present(self):
        self.assertEqual(len(cg.what_the_graphs_show()), 6)
        self.assertEqual(len(cg.this_corrects_our_earlier_claim()), 4)

    def test_the_correction_names_what_it_withdraws(self):
        joined = ' '.join(cg.this_corrects_our_earlier_claim())
        self.assertIn('magnesium', joined)
        self.assertIn('fverdict.py', joined)
        self.assertIn('withdrawn', joined)
        self.assertIn('17.9', joined)

    def test_the_withdrawn_number_appears_nowhere_as_a_live_result(self):
        """17.9 may appear only inside the correction, never as a finding."""
        self.assertNotIn('17.9', ' '.join(cg.what_the_graphs_show()))
        for _name, _unit, _draws, text in cg.NULL_RESULTS:
            self.assertNotIn('17.9', text)

    def test_parts_are_polymers_only(self):
        self.assertTrue(cg.PART_COUNT_AGREES_WITH_PDB)
        self.assertIn('non-polymer', cg.NON_POLYMER_EXCLUDED)
        self.assertIn('water', cg.NON_POLYMER_EXCLUDED)
        self.assertIn('branched', cg.NON_POLYMER_EXCLUDED)

    def test_the_notes_account_for_every_excluded_entity(self):
        for s in cg.RESULTS:
            self.assertTrue(
                'non-polymer entities excluded' in s.note
                or s.note == 'all entities are polymers', s.pdb_id)

    def test_the_primary_unit_is_still_the_pre_registered_one(self):
        self.assertEqual(cg.PRIMARY_UNIT, cg.BY_ENTITY)
        self.assertFalse(cg.STRUCTURES_SEEN_BEFORE_RULES)

    def test_every_structure_is_inside_the_frozen_resolution_cap(self):
        for s in cg.RESULTS:
            self.assertLessEqual(s.resolution, cg.MAX_RESOLUTION, s.pdb_id)

    def test_every_structure_is_from_the_rule_selected_population(self):
        self.assertEqual({s.population for s in cg.RESULTS}, {'A'})

    def test_the_findings_do_not_overstate_the_parity_result(self):
        """Finding 5 must name the two structures, not deny they exist."""
        joined = ' '.join(cg.what_the_graphs_show())
        self.assertNotIn('no structure falls below parity', joined)
        for pdb_id in cg.STRUCTURES_WORSE_THAN_MONOLITHIC:
            self.assertIn(pdb_id, joined)
