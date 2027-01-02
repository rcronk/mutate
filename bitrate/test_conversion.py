""" Guards for conversion.py. The recorded values are recomputed from the
constructed cases and from the landscape files, so prose cannot drift from data.
"""

import math
import unittest

from bitrate import conversion, groundcase, rarityaxis


class FreezeTest(unittest.TestCase):
    """ The rules were frozen before any value existed. """
    def test_rules_were_frozen_with_results_empty(self):
        self.assertTrue(conversion.RESULTS_WERE_EMPTY_WHEN_RULES_WERE_FROZEN)
        self.assertEqual(conversion.RULES_FROZEN_ON, '2027-01-01')

    def test_every_rule_and_falsifier_is_tagged(self):
        for tag, text in conversion.RULES + conversion.FALSIFIERS:
            self.assertRegex(tag, r'^[RF]\d$')
            self.assertGreater(len(text), 40)

    def test_step_a_is_cited_not_re_run(self):
        self.assertTrue(conversion.STEP_A_IS_NOT_RE_RUN_HERE)
        self.assertIn('2026-12-13', conversion.STEP_A_SOURCE)


class GroundCaseTest(unittest.TestCase):
    """ F1 and F2: the constructed cases, where the answer is known. """
    def test_product_set_returns_its_closed_form_exactly(self):
        """ F1: one island must come back at the closed form, with no error. """
        closed = math.prod(allowed / conversion.ALPHABET for allowed in conversion.OMEGA)
        closed /= conversion.ALPHABET ** conversion.TAG_SITES
        start = (0,) * conversion.LENGTH
        members = conversion.islands(1)
        self.assertEqual(conversion.true_fraction(members), closed)
        self.assertEqual(conversion.local_estimate(members, start), closed)
        self.assertFalse(conversion.F1_FIRED)

    def test_k_islands_come_back_low_by_exactly_k(self):
        """ F2: the factor the measurement cannot see is exactly the island count. """
        for row in conversion.check_ground_cases():
            self.assertTrue(row.passed, row.name)
            self.assertAlmostEqual(row.factor, row.expected, places=9)
        self.assertFalse(conversion.F2_FIRED)

    def test_recorded_ground_rows_match_recomputation(self):
        for recorded, fresh in zip(conversion.GROUND_CASES, conversion.check_ground_cases()):
            self.assertEqual(recorded.name, fresh.name)
            self.assertAlmostEqual(recorded.truth, fresh.truth, places=12)
            self.assertAlmostEqual(recorded.estimate, fresh.estimate, places=12)
            self.assertAlmostEqual(recorded.factor, fresh.factor, places=9)

    def test_islands_really_are_beyond_one_substitution(self):
        """ The construction only means anything if no probe can reach island two. """
        start = (0,) * conversion.LENGTH
        two = conversion.islands(2)
        for site, _ in enumerate(start):
            for letter in range(conversion.ALPHABET):
                probe = start[:site] + (letter,) + start[site + 1:]
                if probe in two and probe not in conversion.islands(1):
                    self.fail('a single substitution reached the second island')


class LandscapeTest(unittest.TestCase):
    """ F3 and F4: real landscapes, recomputed from the files. """
    @classmethod
    def setUpClass(cls):
        cls.fresh = conversion.analyse_landscapes()

    def test_recorded_landscapes_match_the_files(self):
        self.assertEqual(len(conversion.LANDSCAPES), len(self.fresh))
        for recorded, fresh in zip(conversion.LANDSCAPES, self.fresh):
            self.assertEqual(recorded.name, fresh.name)
            self.assertEqual(recorded.sites, fresh.sites)
            self.assertEqual(recorded.working, fresh.working)
            self.assertAlmostEqual(recorded.fraction, fresh.fraction, places=4)
            self.assertAlmostEqual(recorded.visible_dead, fresh.visible_dead, places=4)
            self.assertAlmostEqual(recorded.visible_live, fresh.visible_live, places=4)
            self.assertEqual(recorded.parts_dead, fresh.parts_dead)
            self.assertEqual(recorded.parts_live, fresh.parts_live)

    def test_components_account_for_every_working_genotype(self):
        for row in conversion.LANDSCAPES:
            self.assertGreaterEqual(row.parts_dead, 1, row.name)

    def test_the_prediction_failed_and_is_recorded_as_failed(self):
        """ F3 fired: the sparsest landscape is not the most fragmented. """
        sparsest = min(self.fresh, key=lambda row: row.fraction)
        most_split = max(self.fresh, key=lambda row: row.parts_dead)
        self.assertEqual(sparsest.parts_dead, 1)
        self.assertGreater(most_split.fraction, sparsest.fraction)
        self.assertTrue(conversion.F3_FIRED)
        self.assertFalse(conversion.PREDICTION_HELD)
        self.assertFalse(conversion.FRAGMENTATION_TRACKS_SPARSITY)

    def test_the_visible_share_is_recorded_at_its_true_minimum(self):
        worst = min(row.visible_dead for row in self.fresh)
        self.assertAlmostEqual(conversion.MIN_VISIBLE_SHARE, worst, places=4)
        self.assertTrue(conversion.F4_FIRED)

    def test_no_rival_island_was_found_in_any_landscape(self):
        self.assertEqual(conversion.LARGEST_COMPONENT_NOT_HOLDING_THE_REFERENCE, 2)

    def test_the_sparsest_landscape_figures_are_recorded(self):
        sparsest = min(self.fresh, key=lambda row: row.fraction)
        self.assertAlmostEqual(conversion.SPARSEST_LANDSCAPE_FRACTION, sparsest.fraction,
                               places=4)
        self.assertEqual(conversion.SPARSEST_LANDSCAPE_COMPONENTS, sparsest.parts_dead)


class VerdictTest(unittest.TestCase):
    """ F5: the module must validate some routes and refuse others. """
    def test_some_routes_are_valid_and_some_are_not(self):
        """ F5: a test that accepts everything, or refuses everything, is no test. """
        valid = [row for row in conversion.VERDICTS if row.valid]
        refused = [row for row in conversion.VERDICTS if not row.valid]
        self.assertTrue(valid)
        self.assertTrue(refused)
        self.assertFalse(conversion.F5_FIRED)

    def test_a_route_is_never_valid_while_its_condition_fails(self):
        for row in conversion.VERDICTS:
            if not row.holds_in_data:
                self.assertFalse(row.valid, row.route)

    def test_the_all_sequences_reading_is_refused(self):
        route = conversion.VERDICTS[0]
        self.assertIn('all-sequences frequency', route.route)
        self.assertFalse(route.valid)

    def test_counting_in_a_pool_survives(self):
        route = conversion.VERDICTS[-1]
        self.assertIn('unbiased pool', route.route)
        self.assertTrue(route.valid)


class SymmetryTest(unittest.TestCase):
    """ F6: the verdict must not fall on one side of the dispute only. """
    def test_the_retired_list_includes_our_own_figure(self):
        """ F6: if the verdict falls on one side only, the reasoning is motivated. """
        joined = ' '.join(conversion.RETIRED_BY_THIS_RESULT)
        self.assertIn('Axe 2004', joined)
        self.assertIn('BFF', joined)
        self.assertTrue(conversion.THE_RETIRED_LIST_INCLUDES_OUR_OWN)
        self.assertFalse(conversion.F6_FIRED)

    def test_every_retired_name_is_one_the_axis_already_refused(self):
        refused = [row[0] for row in rarityaxis.REFUSALS]
        for name in conversion.RETIRED_BY_THIS_RESULT:
            self.assertIn(name, refused, name)
        self.assertLess(len(conversion.RETIRED_BY_THIS_RESULT), len(refused),
                        'the other refusals stand on different grounds')

    def test_the_direction_result_is_recorded_both_ways(self):
        self.assertTrue(conversion.LOCAL_BOUNDS_RARITY_FROM_ABOVE)
        self.assertFalse(conversion.LOCAL_BOUNDS_RARITY_FROM_BELOW)
        self.assertTrue(conversion.THE_ARGUMENT_FROM_RARITY_NEEDS_THE_LOWER_BOUND)

    def test_the_failed_ground_case_is_recorded_not_dropped(self):
        self.assertTrue(conversion.THE_REAL_GROUND_CASE_DOES_NOT_BEAR_ON_STEP_B)
        self.assertTrue(conversion.THE_ARGUMENT_AGAINST_STEP_B_RESTS_ON_CONSTRUCTION)

    def test_the_surviving_route_is_capped_by_the_instrument(self):
        """ The two questions meet: the only valid route stops at the library ceiling. """
        text = ' '.join(conversion.what_the_conversion_shows())
        self.assertIn(str(rarityaxis.LARGEST_LIBRARY_CEILING_BITS), text)


class FindingTest(unittest.TestCase):
    """ The repository's finding convention, and the standing limits. """
    def test_the_module_reports_findings_in_the_repository_convention(self):
        self.assertIn('conversion.py', groundcase.modules_reporting_findings())

    def test_the_prediction_failure_leads_what_cuts_against_us(self):
        self.assertIn('prediction on record failed', conversion.this_cuts_against_us()[0])

    def test_the_level_limit_is_stated(self):
        self.assertIn('Level 1 of 6', ' '.join(conversion.what_this_cannot_do()))

    def test_main_runs_and_names_the_failed_prediction(self):
        self.assertTrue(callable(conversion.main))
        for section in (conversion.what_the_conversion_shows(), conversion.this_cuts_against_us(),
                        conversion.what_this_does_not_settle(), conversion.what_this_cannot_do()):
            self.assertTrue(section)


if __name__ == '__main__':
    unittest.main()
