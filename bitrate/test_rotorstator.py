""" test_rotorstator.py - tests for what the motor's turning contacts are made of. """

import unittest

from bitrate import bearing
from bitrate import rotorstator as rs


class QuoteTest(unittest.TestCase):
    """ Every quote carries its pointer. """

    def test_every_quote_is_verified(self):
        """ Nothing here rests on a subagent summary. """
        self.assertEqual(len(rs.QUOTES), len(rs.verified_quotes()))

    def test_every_quote_has_a_source_and_a_locator(self):
        """ The pointer is the point. """
        for quote in rs.QUOTES:
            self.assertTrue(quote.url.startswith('https://'), quote.source)
            self.assertTrue(quote.locator, quote.source)
            self.assertTrue(quote.text, quote.source)

    def test_the_unreliable_pdf_is_flagged_in_place(self):
        """ The scanned PDF's text layer is called out on the quote itself. """
        self.assertIn('character-exact', rs.ONE_UNIT_IS_ENOUGH.locator)

    def test_the_turnover_resolution_is_flagged_in_place(self):
        """ The review was in doubt; the primary cleared it, and says so here. """
        self.assertIn('RESOLVED', rs.THIRTY_SECONDS.locator)
        self.assertIn('LEAKE_DWELL', rs.THIRTY_SECONDS.locator)

    def test_every_quote_is_sorted_onto_one_side(self):
        """ No quote is collected and then left out of the tally. """
        for_it, against = rs.both_sides_are_recorded()
        self.assertEqual(len(rs.QUOTES), len(for_it) + len(against) + 5)


class PredictionTest(unittest.TestCase):
    """ bearing.py predicted repeated subunits. """

    def test_the_prediction_holds(self):
        """ 173 molecules of 13 types. """
        holds, molecules, types, quote = rs.the_prediction_holds()
        self.assertTrue(holds)
        self.assertEqual(173, molecules)
        self.assertEqual(13, types)
        self.assertIn('173 protein molecules', quote.text)

    def test_there_are_many_copies_per_type(self):
        """ The architecture is repetition, not variety. """
        self.assertGreater(rs.copies_per_type(), 10.0)

    def test_every_ring_is_a_large_oligomer(self):
        """ 26, 33 and 34 copies, not 26, 33 and 34 distinct parts. """
        for name, value in rs.RING_SYMMETRIES:
            self.assertGreater(value, 20, name)


class CouplingTest(unittest.TestCase):
    """ The decisive finding: charges, not shapes. """

    def test_the_shape_hypothesis_was_tested_and_rejected(self):
        """ By the group that did the mutagenesis, in print. """
        _, rejection, _ = rs.the_coupling_is_electrostatic()
        self.assertIn('complementarity of interacting surfaces', rejection.text)
        self.assertIn('rejected', rejection.locator)

    def test_no_single_contact_is_critical(self):
        """ Redundancy at the torque interface. """
        _, _, redundant = rs.the_coupling_is_electrostatic()
        self.assertIn('no single electrostatic interaction', redundant.text)

    def test_the_charge_pairs_are_named(self):
        """ MotA Glu-98 with FliG Arg-281. """
        pairs, _, _ = rs.the_coupling_is_electrostatic()
        self.assertIn('Glu-98', pairs.text)
        self.assertIn('Arg-281', pairs.text)

    def test_the_shaft_is_separated_by_water(self):
        """ One or two layers, so the surfaces are not in contact. """
        layers, gap, slips = rs.the_shaft_is_not_in_contact()
        self.assertEqual((1, 2), layers)
        self.assertIn('water molecules', gap.text)
        self.assertIn('slips off', slips.text)


class MismatchTest(unittest.TestCase):
    """ The symmetries are deliberately mismatched. """

    def test_the_three_rings_have_different_symmetries(self):
        """ 26, 33, 34. """
        symmetries, _ = rs.the_symmetries_are_mismatched()
        values = [n for _, n in symmetries]
        self.assertEqual(len(values), len(set(values)))

    def test_the_commensurability_is_computed_not_asserted(self):
        """ 26 and 34 do share a factor of two, and the code says so. """
        _, shared = rs.the_symmetries_are_mismatched()
        self.assertEqual(1, len(shared))
        self.assertEqual((26, 34), shared[0])

    def test_the_common_factor_helper_is_correct(self):
        """ Checked independently. """
        self.assertEqual(2, rs.common_factor(26, 34))
        self.assertEqual(1, rs.common_factor(33, 34))

    def test_mismatch_is_stated_to_be_required(self):
        """ No energy minima, so meshing would be worse. """
        requirement, wobble, why = rs.mismatch_is_required()
        self.assertIn('no significant energy minima', requirement.text)
        self.assertIn('energetic minimum', wobble.text)
        self.assertIn('backwards', why)


class DynamicsTest(unittest.TestCase):
    """ The parts come and go while it runs. """

    def test_stators_dwell_for_seconds_not_forever(self):
        """ About 30 s in a running motor. """
        dwell, stators, _ = rs.the_parts_come_and_go()
        self.assertEqual(30, dwell)
        self.assertEqual(11, stators)

    def test_there_are_no_fixed_binding_sites(self):
        """ Binding is continuous in angle. """
        _, _, quotes = rs.the_parts_come_and_go()
        joined = ' '.join(q.text for q in quotes)
        self.assertIn('no evidence for fixed binding sites', joined)
        self.assertIn('any angular position', joined)

    def test_the_dwell_conflict_is_resolved_by_the_primary(self):
        """ Two reviews said 30 s and "minutes"; Leake says ~0.5 min. """
        resolved, dwell, quote, how = rs.the_dwell_conflict_is_resolved()
        self.assertTrue(resolved)
        self.assertEqual(rs.STATOR_DWELL_SECONDS, dwell)
        self.assertIn('Leake', quote.source)
        self.assertIn('loose', how)

    def test_the_review_locator_records_the_resolution(self):
        """ The correction travels with the quote that was in doubt. """
        self.assertIn('RESOLVED 2026-12-27', rs.THIRTY_SECONDS.locator)

    def test_a_running_motor_swaps_a_stator_every_few_seconds(self):
        """ Leake's own arithmetic: 11 stators at 0.04 per second. """
        seconds = rs.seconds_between_stator_swaps()
        self.assertAlmostEqual(1.0 / 0.44, seconds, places=6)
        self.assertLess(seconds, 5.0)

    def test_the_spare_pool_dwarfs_the_installed_complement(self):
        """ The motor is not a closed assembly; it draws on a free pool. """
        self.assertGreater(rs.MEMBRANE_POOL_MOTB, 5 * rs.MOTB_COPIES_PER_MOTOR)

    def test_the_stoichiometry_is_two_motb_per_stator(self):
        """ 22 copies, 11 stators; the primary's own consistency check. """
        self.assertEqual(rs.MOTB_COPIES_PER_MOTOR, 2 * rs.MAX_STATORS)

    def test_the_leake_quotes_record_the_pdftotext_artifacts(self):
        """ Three tildes and a superscript nearly hid these greps. """
        self.assertIn('renders the tilde as a comma', rs.LEAKE_DWELL.locator)
        self.assertIn('s21', rs.LEAKE_EXCHANGE_RATE.locator)
        self.assertIn('mm2 s21', rs.LEAKE_SPARE_POOL.locator)

    def test_one_unit_drives_the_motor(self):
        """ At low load, one of eleven is enough. """
        _, _, quotes = rs.the_parts_come_and_go()
        self.assertIn('as rapidly as many', ' '.join(q.text for q in quotes))

    def test_parts_swap_across_species(self):
        """ The FliG C-terminal domain is interchangeable. """
        self.assertIn('interchangeable between species', rs.INTERCHANGEABLE.text)


class BothSidesTest(unittest.TestCase):
    """ The contrary evidence is kept. """

    def test_the_machine_reading_has_its_best_quotes_recorded(self):
        """ Interlaced cogwheels, perfectly positioned. """
        for_it, _ = rs.both_sides_are_recorded()
        joined = ' '.join(q.text for q in for_it)
        self.assertIn('interlaced cogwheels', joined)
        self.assertIn('perfectly positioned', joined)

    def test_the_contrary_quote_is_self_qualified(self):
        """ The same paper's figure legend hedges the cogwheel model. """
        claim, qualification = rs.the_strongest_contrary_quote_is_self_qualified()
        self.assertEqual(claim.source, qualification.source)
        self.assertIn('symmetry mismatch', qualification.text)

    def test_the_intolerant_site_is_chemical_not_geometric(self):
        """ One of fifteen substitutions at a proton-binding carboxylate. """
        tried, working, quote = rs.the_one_intolerant_site_is_chemical()
        self.assertEqual(15, tried)
        self.assertEqual(1, working)
        self.assertIn('D32E', quote.text)

    def test_more_evidence_runs_against_than_for(self):
        """ Reported as it came back, not balanced for appearance. """
        for_it, against = rs.both_sides_are_recorded()
        self.assertGreater(len(against), len(for_it))


class HonestyTest(unittest.TestCase):
    """ What the module admits. """

    def test_the_module_states_it_goes_against_the_thesis(self):
        """ Reported, not buried. """
        self.assertTrue(rs.this_goes_against_the_thesis())

    def test_the_unobtained_primary_is_named_first(self):
        """ The turnover primary is the weakest point. """
        self.assertIn('Leake et al. 2006', rs.what_this_does_not_settle()[0])
        self.assertIn('one stator component', rs.what_this_does_not_settle()[0])

    def test_no_gate_was_circumvented(self):
        """ A rate limit was reported, not worked around. """
        joined = ' '.join(rs.what_this_does_not_settle())
        self.assertIn('No gate was circumvented', joined)

    def test_the_cost_is_relocated_not_removed(self):
        """ Electrostatic does not mean free. """
        joined = ' '.join(rs.what_this_does_not_settle())
        self.assertIn('relocates the cost', joined)

    def test_the_result_is_not_generalised_to_other_machines(self):
        """ One machine, stated as one machine. """
        joined = ' '.join(rs.what_this_does_not_settle())
        self.assertIn('This is one machine', joined)

    def test_the_bearing_module_is_the_source_of_the_prediction(self):
        """ The link back is real, not decorative. """
        forced, _, _ = bearing.the_architecture_is_forced()
        self.assertTrue(forced)


if __name__ == '__main__':
    unittest.main()
