"""Tests for devolve.py: the two forms of the claim get opposite verdicts."""

import unittest

from bitrate import devolve
from bitrate import scaling


class LadderTest(unittest.TestCase):
    """The scale itself is well formed."""

    def test_every_row_sits_on_a_rung_of_the_stated_ladder(self):
        for row in devolve.LEDGER:
            self.assertIn(row.rung, devolve.RUNGS, row.case)

    def test_every_row_names_its_source_and_says_something_substantive(self):
        for row in devolve.LEDGER:
            self.assertGreater(len(row.source), 15, row.case)
            self.assertGreater(len(row.note), 80, row.case)

    def test_rungs_are_ordered_from_breakage_to_system(self):
        self.assertEqual(devolve.RUNGS[0], devolve.LOSS)
        self.assertEqual(devolve.RUNGS[-1], devolve.NEW_SYSTEM)

    def test_tally_covers_every_rung_and_sums_to_the_ledger(self):
        counts = devolve.tally()
        self.assertEqual(tuple(counts), devolve.RUNGS)
        self.assertEqual(sum(counts.values()), len(devolve.LEDGER))

    def test_rows_filters_by_rung(self):
        for row in devolve.rows(devolve.LOSS):
            self.assertEqual(row.rung, devolve.LOSS)


class VerdictTest(unittest.TestCase):
    """The point of the module: the two claims come apart."""

    def test_the_direction_form_does_not_survive(self):
        self.assertFalse(devolve.direction_form_survives())

    def test_the_ceiling_form_does_survive(self):
        self.assertTrue(devolve.ceiling_form_survives())

    def test_no_case_of_a_built_multi_part_system_exists(self):
        system = devolve.rows(devolve.NEW_SYSTEM)
        self.assertTrue(system)
        for row in system:
            self.assertIn('no case', row.source, row.case)

    def test_the_highest_rung_reached_is_a_site_not_a_part(self):
        self.assertEqual(devolve.highest_rung_reached(), devolve.NEW_SITE)

    def test_the_best_built_case_is_the_promoter_result(self):
        best = devolve.best_built_case()
        self.assertIsNotNone(best)
        self.assertEqual(best.rung, devolve.NEW_SITE)
        self.assertAlmostEqual(best.bits, 3.3, places=1)


class CeilingTest(unittest.TestCase):
    """This ledger lands in the same place levels.py did."""

    def test_everything_ever_observed_to_arise_is_under_the_library_ceiling(self):
        self.assertTrue(devolve.everything_built_is_under_the_ceiling())

    def test_the_best_built_case_is_far_under_the_ceiling(self):
        best = devolve.best_built_case()
        self.assertLess(best.bits, scaling.measurement_ceiling() / 10.0)

    def test_breakage_dominance_is_recorded_as_an_artefact_with_its_control(self):
        artefact, control = devolve.loss_dominance_is_an_artefact()
        self.assertTrue(artefact)
        self.assertIn('constant environment', control)


class HonestyTest(unittest.TestCase):
    """Rows that were not verified at source are marked and not leaned on."""

    def test_unverified_rows_are_marked_as_summary_or_not_re_verified(self):
        for row in devolve.LEDGER:
            if 'crystallin' in row.case.lower():
                self.assertIn('[summary]', row.source)

    def test_the_mainstream_meta_analysis_is_the_source_for_breakage_not_behe(self):
        losses = devolve.rows(devolve.LOSS)
        sources = ' '.join(row.source for row in losses)
        self.assertIn('Klim', sources)
        self.assertNotIn('Behe', sources)

    def test_the_contested_tuning_row_states_that_it_cuts_both_ways(self):
        tuning = devolve.rows(devolve.TUNING)
        self.assertTrue(tuning)
        for row in tuning:
            self.assertIn('contested', row.source)


if __name__ == '__main__':
    unittest.main()


class MultiPartAssemblyTest(unittest.TestCase):
    """The best multi-part case anyone offers is assembly from existing parts."""

    def test_the_pesticide_pathway_is_scored_as_redeployment(self):
        pcp = [r for r in devolve.LEDGER if 'pesticide pathway' in r.case]
        self.assertEqual(len(pcp), 1)
        self.assertEqual(pcp[0].rung, devolve.REDEPLOY)
        self.assertIn('horizontal gene transfer', pcp[0].note)

    def test_the_top_rung_is_still_empty_of_cases(self):
        self.assertTrue(devolve.ceiling_form_survives())

    def test_nasvall_is_redeploy_here_though_it_clears_behes_bar(self):
        nas = [r for r in devolve.LEDGER if 'bifunctional gene' in r.case]
        self.assertEqual(len(nas), 1)
        self.assertEqual(nas[0].rung, devolve.REDEPLOY)
        self.assertIn('fct.py', nas[0].note)


class RungStateTest(unittest.TestCase):
    """What the top occupied rung actually holds, after the AUA1 demotion."""

    def test_the_new_part_rung_holds_no_protein(self):
        no_protein, reason = devolve.new_part_rung_contains_no_protein()
        self.assertTrue(no_protein)
        self.assertIn('promoter', reason)

    def test_no_protein_coding_case_has_passed_the_ancestral_test(self):
        _, reason = devolve.new_part_rung_contains_no_protein()
        self.assertIn('no protein-coding sequence', reason)

    def test_the_surviving_case_has_a_common_target(self):
        unmutated, one_step, what = devolve.the_easiest_possible_target()
        self.assertGreater(unmutated, 0.05)
        self.assertGreater(one_step, unmutated)
        self.assertIn('consensus match', what)

    def test_the_yona_row_records_what_was_supplied(self):
        rows = [r for r in devolve.rows() if 'Random 103-bp' in r.case]
        self.assertEqual(len(rows), 1)
        self.assertIn('WHAT WAS SUPPLIED', rows[0].note)
        self.assertIn('lacI', rows[0].note)

    def test_the_yona_row_names_the_machinery_already_present(self):
        rows = [r for r in devolve.rows() if 'Random 103-bp' in r.case]
        self.assertIn('sigma-70', rows[0].note)


class ComplementarityTest(unittest.TestCase):
    """The split between a site that is found and a part that must dock."""

    def test_the_ladder_has_six_rungs_with_site_below_part(self):
        self.assertEqual(len(devolve.RUNGS), 6)
        self.assertLess(devolve.RUNGS.index(devolve.NEW_SITE),
                        devolve.RUNGS.index(devolve.NEW_PART))

    def test_the_criterion_is_stated_as_a_question_about_fitting(self):
        said = devolve.complementarity_test()
        self.assertIn('complementary', said)
        self.assertIn('cannot be redesigned', said)

    def test_the_promoter_case_sits_on_the_site_rung(self):
        rows = [r for r in devolve.rows() if 'Random 103-bp' in r.case]
        self.assertEqual(rows[0].rung, devolve.NEW_SITE)

    def test_two_rungs_require_complementarity(self):
        self.assertEqual(devolve.rungs_requiring_complementarity(),
                         (devolve.NEW_PART, devolve.NEW_SYSTEM))

    def test_no_verified_case_requires_complementarity(self):
        empty, reason = devolve.no_verified_case_requires_complementarity()
        self.assertTrue(empty)
        self.assertIn('nothing in the ledger', reason)

    def test_the_flagged_rows_stay_visible_without_counting_as_cases(self):
        flagged = devolve.flagged_rows()
        self.assertEqual(len(flagged), 3)
        cases = ' '.join(row.case for row in flagged)
        self.assertIn('BSC4', cases)
        self.assertIn('creating mutations named', cases)
        self.assertIn('none left', cases)

    def test_a_flagged_row_does_not_raise_the_highest_rung(self):
        for row in devolve.flagged_rows():
            self.assertEqual(row.rung, devolve.NEW_PART)
        self.assertEqual(devolve.highest_rung_reached(), devolve.NEW_SITE)

    def test_the_direction_claim_still_dies_on_the_site_rung(self):
        self.assertFalse(devolve.direction_form_survives())
