""" Tests for fitreplication.py. """

import contextlib
import io
import statistics
import unittest

from bitrate import fitreplication as fr


class RuleTest(unittest.TestCase):
    """ The inclusion rules, and that they were frozen first. """

    def test_the_rules_were_frozen_before_values_were_seen(self):
        self.assertFalse(fr.VALUES_SEEN_BEFORE_RULES)
        self.assertEqual(fr.RULES_FROZEN_ON, '2026-12-29')

    def test_the_rule_seven_amendment_predates_the_values(self):
        self.assertTrue(fr.RULE_7_AMENDED)
        self.assertTrue(fr.AMENDMENT_BEFORE_VALUES)

    def test_the_amendment_says_why_the_inflating_option_was_refused(self):
        source = fr.__file__
        with open(source, encoding='utf-8') as handle:
            text = handle.read()
        self.assertIn('INFLATES f in this project', text)
        self.assertIn('ONE tolerance is applied to BOTH readouts', text)

    def test_a_candidate_needs_every_rule(self):
        self.assertTrue(fr.qualifies(50, True, True, True))
        self.assertFalse(fr.qualifies(10, True, True, True))
        self.assertFalse(fr.qualifies(50, False, True, True))
        self.assertFalse(fr.qualifies(50, True, False, True))
        self.assertFalse(fr.qualifies(50, True, True, False))

    def test_the_position_floor_matches_fitfraction(self):
        self.assertEqual(fr.MIN_SUBSTITUTIONS_PER_SITE, 10)
        self.assertEqual(fr.MIN_POSITIONS, 20)


class SpreadTest(unittest.TestCase):
    """ The spread helper. """

    def test_spread_reports_low_median_high_and_ratio(self):
        low, median, high, ratio = fr.spread([0.1, 0.2, 0.4])
        self.assertEqual((low, median, high), (0.1, 0.2, 0.4))
        self.assertAlmostEqual(ratio, 4.0)

    def test_an_even_count_takes_the_midpoint(self):
        self.assertAlmostEqual(fr.spread([0.1, 0.2, 0.3, 0.4])[1], 0.25)

    def test_no_values_gives_nothing(self):
        self.assertIsNone(fr.spread([]))
        self.assertFalse(fr.a_single_number_is_defensible([]))

    def test_a_tight_spread_is_defensible_and_a_wide_one_is_not(self):
        self.assertTrue(fr.a_single_number_is_defensible([0.10, 0.12, 0.15]))
        self.assertFalse(fr.a_single_number_is_defensible([0.07, 0.33]))


class ResultTest(unittest.TestCase):
    """ The measured values. """

    def test_eleven_datasets_qualified(self):
        self.assertEqual(len(fr.RESULTS), 11)

    def test_every_dataset_carries_its_provenance(self):
        for item in fr.RESULTS:
            self.assertTrue(item.url.startswith('https://'))
            self.assertIn(item.interface_type, fr.INTERFACE_TYPES)
            self.assertGreaterEqual(item.sites, fr.MIN_POSITIONS)
            self.assertGreater(item.f, 0.0)
            self.assertLess(item.f, 1.0)

    def test_each_f_matches_its_own_bit_counts(self):
        for item in fr.RESULTS:
            total = item.fold_bits + item.partner_bits
            self.assertAlmostEqual(item.partner_bits / total, item.f, places=2)

    def test_the_original_measurement_sits_third_from_the_bottom(self):
        values = sorted(item.f for item in fr.RESULTS)
        rbd = [i.f for i in fr.RESULTS if i.name == 'RBD-ACE2'][0]
        self.assertEqual(values.index(rbd), 2)

    def test_the_median_is_well_above_the_first_measurement(self):
        values = [item.f for item in fr.RESULTS]
        self.assertGreater(statistics.median(values), 0.16)

    def test_no_dataset_was_dropped_after_its_value_was_seen(self):
        for _, reason in fr.EXCLUDED:
            self.assertTrue(reason.startswith('rule '))


class VerdictTest(unittest.TestCase):
    """ The verdict frozen in advance. """

    def test_the_falsifier_fired(self):
        self.assertTrue(fr.the_falsifier_fired())

    def test_the_spread_exceeds_the_frozen_threshold(self):
        values = [item.f for item in fr.RESULTS]
        self.assertGreater(fr.spread(values)[3],
                           fr.SPREAD_THAT_WOULD_FALSIFY_A_SINGLE_NUMBER)

    def test_the_verdict_is_not_softened_in_the_printed_output(self):
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            fr.main()
        self.assertIn('NOT defensible', buffer.getvalue())


class HonestyTest(unittest.TestCase):
    """ What the module says against its own earlier claim. """

    def test_the_first_measurement_is_named_at_its_true_rank(self):
        first = fr.what_the_first_measurement_got_wrong()[0]
        self.assertIn('THIRD-LOWEST OF ELEVEN', first)
        self.assertIn('eight are higher', first)
        self.assertIn('two', first)
        self.assertIn('0.071', first)
        self.assertIn('0.108', first)
        self.assertIn('CORRECTED TWICE', first)

    def test_the_prose_rank_agrees_with_the_data(self):
        values = sorted(item.f for item in fr.RESULTS)
        rbd = [i.f for i in fr.RESULTS if i.name == 'RBD-ACE2'][0]
        self.assertEqual(values.index(rbd) + 1, 3)
        self.assertEqual(sum(1 for v in values if v > rbd), 8)
        self.assertEqual(sum(1 for v in values if v < rbd), 2)
        self.assertIn('THIRD-LOWEST OF ELEVEN',
                      fr.what_the_first_measurement_got_wrong()[0])

    def test_the_lucky_direction_is_admitted(self):
        joined = ' '.join(fr.what_the_first_measurement_got_wrong())
        self.assertIn('AGAINST the user', joined)
        self.assertIn('not this session', joined)

    def test_the_untested_prediction_is_recorded_as_untested(self):
        self.assertFalse(fr.OBLIGATE_TESTED)
        self.assertEqual(fr.by_interface_type()[fr.OBLIGATE], [])
        joined = ' '.join(fr.what_this_does_not_settle())
        self.assertIn('NO OBLIGATE COMPLEX WAS TESTED', joined)
        self.assertIn('failure to test, not a null result', joined)

    def test_the_within_pair_spread_leads_the_limits(self):
        first = fr.what_this_does_not_settle()[0]
        self.assertIn('NOT CONSTANT EVEN WITHIN ONE', first)
        self.assertIn('strongest single argument against quoting any f', first)

    def test_the_search_is_not_claimed_to_be_a_census(self):
        joined = ' '.join(fr.what_this_does_not_settle())
        self.assertIn('NOT EXHAUSTIVE', joined)
        self.assertIn('Nothing here is a census', joined)

    def test_the_overlap_between_groups_is_admitted(self):
        joined = ' '.join(fr.what_this_does_not_settle())
        self.assertIn('OVERLAP HEAVILY', joined)
        self.assertIn('No claim that', joined)

    def test_the_mechanical_and_testable_limits_still_stand(self):
        joined = ' '.join(fr.what_this_does_not_settle())
        self.assertIn('STILL NOT MECHANICAL FIT', joined)
        self.assertIn('STILL THE TESTABLE CASE', joined)

    def test_the_unstable_dataset_is_flagged_and_not_hidden(self):
        joined = ' '.join(fr.what_this_does_not_settle())
        self.assertIn('UNSTABLE UNDER ITS OWN SWEEP', joined)
        unstable = [i for i in fr.RESULTS if i.name == 'INSR-insulin'][0]
        self.assertIn('unstable', unstable.note)

    def test_the_six_kras_values_are_not_called_independent(self):
        joined = ' '.join(fr.what_this_does_not_settle())
        self.assertIn('THREE PROTEINS, NOT TEN', joined)

    def test_the_cohesin_loss_is_named_as_the_one_that_hurts(self):
        reasons = ' '.join(reason for _, reason in fr.EXCLUDED)
        self.assertIn('OBLIGATE', reasons)
        self.assertIn('hurts most', reasons)

    def test_the_level_one_of_six_caveat_is_present(self):
        self.assertIn('LEVEL 1 OF 6', ' '.join(fr.what_this_does_not_settle()))


class ObligateSearchTest(unittest.TestCase):
    """ The search for the missing interface type, and its empty result. """

    def test_the_search_found_nothing_qualifying(self):
        self.assertEqual(fr.OBLIGATE_QUALIFYING, 0)
        self.assertFalse(fr.OBLIGATE_TESTED)
        self.assertEqual(fr.EXPERIMENTS_SEARCHED, 2167)
        self.assertGreater(fr.OBLIGATE_CANDIDATES_EXAMINED, 0)

    def test_every_near_miss_says_why_it_failed(self):
        self.assertGreaterEqual(len(fr.OBLIGATE_NEAR_MISSES), 5)
        for name, reason in fr.OBLIGATE_NEAR_MISSES:
            self.assertTrue(name)
            self.assertTrue(reason)

    def test_the_best_candidate_is_named_and_its_failure_is_rule_one(self):
        best = fr.OBLIGATE_NEAR_MISSES[0]
        self.assertIn('BRCA1', best[0])
        self.assertIn('obligate heterodimer', best[1])
        self.assertIn('rule 1', best[1])

    def test_the_ribosomal_scans_are_recorded_as_failing_the_other_side(self):
        joined = ' '.join(reason for _, reason in fr.OBLIGATE_NEAR_MISSES)
        self.assertIn('only stability', joined.lower())

    def test_the_wrongly_excluded_dataset_is_now_counted_and_says_so(self):
        joined = ' '.join(f'{n} {r}' for n, r in fr.OBLIGATE_NEAR_MISSES)
        self.assertIn('WRONGLY SET ASIDE, NOW COUNTED', joined)
        self.assertIn('NOT one of the frozen rules', joined)
        self.assertIn('happened anyway', joined)
        self.assertIn('PYL1-ABI1', [i.name for i in fr.RESULTS])

    def test_every_near_miss_and_exclusion_now_cites_a_rule(self):
        for _, reason in fr.EXCLUDED:
            self.assertTrue(reason.strip().startswith('rule '))
        for name, reason in fr.OBLIGATE_NEAR_MISSES:
            if 'NOW COUNTED' in name:
                continue
            self.assertIn('rule 1', reason.lower())

    def test_the_high_f_direction_is_labelled_inference_not_observation(self):
        self.assertTrue(fr.HIGH_F_FOR_MATCHED_PARTS_IS_INFERENCE)
        self.assertFalse(fr.HIGH_F_FOR_MATCHED_PARTS_IS_OBSERVED)

    def test_f_is_not_constant_even_within_one_pair(self):
        values = [f for _, f in fr.PYL1_DOSE_CURVE]
        self.assertEqual(len(fr.PYL1_DOSE_CURVE), 12)
        self.assertGreater(fr.PYL1_WITHIN_SYSTEM_SPREAD, 3.0)
        self.assertAlmostEqual(max(values) / min(values),
                               fr.PYL1_WITHIN_SYSTEM_SPREAD, places=2)

    def test_the_gap_is_recorded_as_structural_not_accidental(self):
        self.assertTrue(fr.OBLIGATE_MAY_BE_UNDEFINED)
        source = fr.__file__
        with open(source, encoding='utf-8') as handle:
            text = handle.read()
        self.assertIn('may be UNDEFINED', text)
        self.assertIn('FOLDED\n# BUT NOT NECESSARILY BOUND', text)

    def test_the_sampling_bias_is_declared_and_runs_against_us(self):
        self.assertTrue(fr.the_sample_is_biased_towards_low_f())
        doc = fr.the_sample_is_biased_towards_low_f.__doc__
        self.assertIn('BY CONSTRUCTION', doc)
        self.assertIn("favours the user's side", doc)
        self.assertIn('only one it can declare', doc)


class GroupTest(unittest.TestCase):
    """ Grouping by interface type. """

    def test_every_type_has_a_bucket_even_when_empty(self):
        grouped = fr.by_interface_type()
        self.assertEqual(sorted(grouped), sorted(fr.INTERFACE_TYPES))

    def test_transient_has_the_highest_median_of_those_tested(self):
        grouped = fr.by_interface_type()
        medians = {k: statistics.median(v) for k, v in grouped.items() if v}
        self.assertEqual(max(medians, key=medians.get), fr.TRANSIENT)

    def test_grouping_accepts_an_explicit_list(self):
        self.assertEqual(fr.by_interface_type(fr.RESULTS[:1])[fr.RECEPTOR],
                         [fr.RESULTS[0].f])


if __name__ == '__main__':
    unittest.main()
