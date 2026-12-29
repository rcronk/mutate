""" Tests for advantage.py, the frozen search rules. """

import contextlib
import io
import unittest

from bitrate import advantage as ad


class FreezeTest(unittest.TestCase):
    """ The rules precede the search. """

    def test_the_search_has_not_been_run_yet(self):
        self.assertEqual(ad.RESULTS, ())
        self.assertEqual(ad.RECORDS_EXAMINED, 0)
        self.assertEqual(ad.TIER_COUNTS, {})
        self.assertFalse(ad.SEARCH_COMPLETED)
        self.assertIsNone(ad.FALSIFIER_FIRED)
        self.assertIsNone(ad.S_IS_MEASURED_FOR_NEW_FUNCTION)

    def test_the_freeze_is_dated_and_declared(self):
        self.assertEqual(ad.RULES_FROZEN_ON, '2026-12-29')
        self.assertFalse(ad.SEARCH_RUN_BEFORE_RULES)

    def test_the_prediction_is_committed_with_its_reason(self):
        self.assertEqual(ad.PREDICTED_FALSIFIER, 'F3')
        self.assertIn('in vitro', ad.PREDICTION_REASON)
        self.assertIn('most likely to be wrong',
                      ' '.join(ad.PREDICTION_REASON.split()).lower())

    def test_the_trap_in_this_topic_is_named_before_the_rules(self):
        """A literature search cannot fail on its own data the way the first
        three topics could, and the module has to say so first."""
        normalised = ' '.join(ad.__doc__.split())
        self.assertIn('THE TRAP THIS TIME IS THE SEARCH ITSELF', normalised)
        self.assertIn('"we did not find it" is not "it does not exist"',
                      normalised)
        self.assertTrue(ad.SEARCH_IS_NOT_A_PROOF_OF_ABSENCE)

    def test_the_question_is_stated_in_plain_words(self):
        """The user is not a biologist, and s is the quantity everything else
        rests on, so the module explains it before using it."""
        normalised = ' '.join(ad.__doc__.split())
        self.assertIn('In plain words', normalised)
        self.assertIn('how much better does it do than its siblings',
                      normalised)

    def test_a_null_result_is_declared_acceptable_in_advance(self):
        self.assertTrue(ad.NOT_FOUND_IS_A_VALID_RESULT)


class TierTest(unittest.TestCase):
    """ Section 1: the tiers cannot be moved after the search. """

    def test_all_three_tiers_have_a_meaning_on_record(self):
        self.assertEqual(ad.TIERS, (1, 2, 3))
        for tier in ad.TIERS:
            self.assertIn(tier, ad.TIER_MEANING)
            self.assertTrue(ad.TIER_MEANING[tier])

    def test_a_new_function_measured_against_its_ancestor_is_tier_one(self):
        self.assertEqual(ad.tier_for(True, True, True), 1)

    def test_an_existing_function_improved_is_tier_two(self):
        """Resistance by one substitution, gene loss, a regulatory switch: all
        measured well, none of them the arrival of anything."""
        self.assertEqual(ad.tier_for(False, True, True), 2)

    def test_anything_not_measured_in_a_population_is_tier_three(self):
        self.assertEqual(ad.tier_for(True, False, True), 3)
        self.assertEqual(ad.tier_for(True, True, False), 3)
        self.assertEqual(ad.tier_for(False, False, False), 3)

    def test_the_tier_rule_ignores_what_the_paper_concludes(self):
        """Only the three reported facts decide the tier, which is the point:
        a paper arguing for or against anything cannot change its own tier."""
        for new in (True, False):
            for pop in (True, False):
                for anc in (True, False):
                    self.assertIn(ad.tier_for(new, pop, anc), ad.TIERS)

    def test_tier_two_is_recorded_rather_than_discarded(self):
        normalised = ' '.join(ad.__doc__.split())
        self.assertIn('survival of the fittest, not arrival of the fittest',
                      normalised)
        self.assertIn('it is recorded, with its value', normalised)

    def test_inferred_values_are_excluded_by_name(self):
        """Admitting a model-fitted coefficient as a measurement is the exact
        circularity this project keeps finding in other people's work."""
        normalised = ' '.join(ad.__doc__.split())
        self.assertIn('dN/dS', normalised)
        self.assertIn('exact circularity', normalised)


class BoundsTest(unittest.TestCase):
    """ Section 2: the search has a stated size. """

    def test_the_queries_and_sources_are_fixed_and_counted(self):
        self.assertGreaterEqual(len(ad.QUERIES), 8)
        self.assertGreaterEqual(len(ad.SOURCES), 4)
        self.assertEqual(len(set(ad.QUERIES)), len(ad.QUERIES))

    def test_no_query_asks_for_the_conclusion(self):
        """A query containing the project's position would find what it was
        pointed at, which is the failure mode this topic has to avoid."""
        loaded = ('impossible', 'cannot', 'irreducible', 'design',
                  'disprove', 'refute', 'unlikely', 'improbable')
        for query in ad.QUERIES:
            for word in loaded:
                self.assertNotIn(word, query.lower(), query)

    def test_the_cap_and_the_null_floor_are_both_set(self):
        self.assertGreater(ad.MAX_RECORDS_EXAMINED, ad.MIN_RECORDS_BEFORE_A_NULL)
        self.assertGreater(ad.MIN_RECORDS_BEFORE_A_NULL, 0)

    def test_a_null_below_the_floor_is_not_reportable(self):
        self.assertFalse(ad.null_is_reportable(0))
        self.assertFalse(ad.null_is_reportable(ad.MIN_RECORDS_BEFORE_A_NULL - 1))
        self.assertTrue(ad.null_is_reportable(ad.MIN_RECORDS_BEFORE_A_NULL))
        self.assertTrue(ad.null_is_reportable(ad.MAX_RECORDS_EXAMINED))

    def test_the_stopping_rule_is_symmetric(self):
        """It has to stop the search being extended until it finds something
        AND being cut short once it has."""
        normalised = ' '.join(ad.STOPPING_RULE.split())
        self.assertIn('whichever way the answer comes out', normalised)
        doc = ' '.join(ad.__doc__.split())
        self.assertIn('cannot be quietly extended until it finds something',
                      doc)
        self.assertIn('cannot be quietly cut short once it has', doc)


class FalsifierTest(unittest.TestCase):
    """ Section 3: every outcome is priced in advance. """

    def test_an_empty_search_blames_the_search(self):
        self.assertIn('suspect the search', ad.verdict_for({}, False))
        self.assertIn('suspect the search', ad.verdict_for({1: 0, 2: 0}, False))

    def test_the_predicted_outcome_is_tier_two_and_three_only(self):
        fired = ad.verdict_for({2: 40, 3: 25}, False)
        self.assertTrue(fired.startswith('F3'))
        self.assertIn('THE PREDICTED OUTCOME', fired)
        self.assertEqual(ad.PREDICTED_FALSIFIER, fired.split(':', maxsplit=1)[0])

    def test_many_tier_one_measurements_refute_the_project(self):
        fired = ad.verdict_for({1: 12, 2: 40}, False)
        self.assertTrue(fired.startswith('F2'))
        self.assertIn('CLAIM IS WRONG', fired)

    def test_a_few_large_ones_are_reported_as_cutting_both_ways(self):
        fired = ad.verdict_for({1: 3, 2: 40}, False)
        self.assertTrue(fired.startswith('F4'))
        self.assertIn('CUTS BOTH WAYS', fired)

    def test_a_wide_spread_disqualifies_s_for_everyone_including_us(self):
        """The sigma lesson from errorthreshold.py, applied in advance: a
        quantity that moves with the conditions it is measured in cannot be
        carried into the model by either side."""
        fired = ad.verdict_for({1: 9, 2: 40}, True)
        self.assertTrue(fired.startswith('F5'))
        self.assertIn('including by us', fired)

    def test_f4_is_declared_double_edged_in_the_rules_too(self):
        normalised = ' '.join(ad.__doc__.split())
        self.assertIn('This cuts BOTH ways and must be reported as cutting '
                      'both ways', normalised)

    def test_the_record_admission_rule_is_mechanical(self):
        good = ad.Record('Smith 2020', '10.0/x', 'E. coli', 'new function', 1,
                         0.05, (0.04, 0.06), 'glucose', False, '')
        self.assertTrue(ad.qualifies(good))
        self.assertFalse(ad.qualifies(good._replace(value=None)))
        self.assertFalse(ad.qualifies(good._replace(tier=4)))
        self.assertFalse(ad.qualifies(good._replace(doi='')))
        self.assertFalse(ad.qualifies(good._replace(citation='')))


class LimitsTest(unittest.TestCase):
    """ What a search cannot do, fixed before it is run. """

    def test_the_limits_lead_with_the_one_that_matters(self):
        limits = ad.what_this_cannot_do()
        self.assertGreaterEqual(len(limits), 5)
        self.assertIn('A SEARCH CANNOT PROVE ABSENCE', limits[0])

    def test_the_separation_of_s_from_u_is_stated_up_front(self):
        """A large advantage for a finished part says nothing about how many
        steps were invisible, and that is the actual question."""
        joined = ' '.join(' '.join(limit.split())
                          for limit in ad.what_this_cannot_do())
        self.assertIn('A MEASURED s IS NOT u', joined)
        self.assertIn('fully consistent with every intermediate being '
                      'invisible', joined)
        self.assertIn('LEVEL 1 OF 6', joined)

    def test_the_bounds_in_the_limits_recompute(self):
        limit = ad.what_this_cannot_do()[0]
        self.assertIn(f'{len(ad.QUERIES)} queries', limit)
        self.assertIn(f'{len(ad.SOURCES)} sources', limit)
        self.assertIn(str(ad.MAX_RECORDS_EXAMINED), limit)


class MainTest(unittest.TestCase):
    """ The module runs and says which state it is in. """

    def test_main_reports_the_empty_state(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(ad.main(), 0)
        out = buf.getvalue()
        self.assertIn('RESULTS is empty', out)
        self.assertIn('before any search was run', out)
        self.assertIn('WHAT THIS CANNOT DO', out)
        self.assertIn(str(ad.MAX_RECORDS_EXAMINED), out)
