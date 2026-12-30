""" Tests for advantage.py, the frozen search rules. """

import contextlib
import io
import unittest

from bitrate import advantage as ad


class FreezeTest(unittest.TestCase):
    """ The rules precede the search. """

    def test_the_rules_were_committed_before_the_search(self):
        """The rules went in as one commit with RESULTS empty and the values
        as a second. The commit history is what actually shows it; this guards
        the declarations that made the freeze meaningful."""
        self.assertFalse(ad.SEARCH_RUN_BEFORE_RULES)
        self.assertEqual(ad.PREDICTED_FALSIFIER, 'F3')
        self.assertTrue(ad.SEARCH_IS_NOT_A_PROOF_OF_ABSENCE)
        self.assertTrue(ad.NOT_FOUND_IS_A_VALID_RESULT)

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

    def test_main_reports_the_rules_and_the_bounds(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(ad.main(), 0)
        out = buf.getvalue()
        self.assertIn('before any search was run', out)
        self.assertIn('WHAT THIS CANNOT DO', out)
        self.assertIn(str(ad.MAX_RECORDS_EXAMINED), out)
        self.assertIn('NOT USED', out)


class SearchTest(unittest.TestCase):
    """ Section 2 as it actually ran, bounds broken and all. """

    def test_the_search_ran(self):
        self.assertTrue(ad.SEARCH_COMPLETED)
        self.assertGreater(ad.RECORDS_EXAMINED, 0)
        self.assertTrue(ad.RESULTS)

    def test_every_declared_source_has_a_status(self):
        self.assertEqual(len(ad.SOURCE_STATUS), len(ad.SOURCES))
        self.assertEqual(tuple(name for name, _ in ad.SOURCE_STATUS),
                         ad.SOURCES)

    def test_the_blocked_source_is_named_as_blocked(self):
        """One of four sources contributed nothing because its polite pool
        wants a contact email, which this project does not send out. The
        bound on the search is weaker than the bound that was frozen, and the
        module has to say so rather than quietly report four sources."""
        status = dict(ad.SOURCE_STATUS)
        self.assertIn('NOT USED', status['OpenAlex'])
        self.assertIn('by choice', status['OpenAlex'])
        self.assertLess(ad.SOURCES_THAT_CONTRIBUTED, len(ad.SOURCES))

    def test_the_withheld_address_is_not_filed_as_a_failure(self):
        """Withholding the author's private address from an outside service
        is a decision, not an oversight, and the record must not let a later
        reader 'fix' it. The weaker bound is the cost of the decision."""
        joined = ' '.join(' '.join(f.split())
                          for f in ad.what_the_search_found())
        with open(ad.__file__, encoding='utf-8') as handle:
            source = handle.read()
        self.assertIn('NOT AN OVERSIGHT', source)
        self.assertIn('is not filed here as a process failure', source)
        self.assertIn('should not be filed together', joined)
        self.assertIn('that is the right trade', joined)
        self.assertIn('a real process failure', joined)

    def test_the_cap_overrun_is_reported_not_rounded_down(self):
        self.assertTrue(ad.CAP_EXCEEDED)
        self.assertGreater(ad.RECORDS_EXAMINED, ad.MAX_RECORDS_EXAMINED)
        self.assertIn('re-run', ad.CAP_OVERRUN_REASON)
        self.assertTrue(ad.BOTH_TIER_CANDIDATES_FOUND_WITHIN_THE_CAP)

    def test_the_overrun_cannot_have_manufactured_the_finding(self):
        """The reason the overrun is tolerable is that it added nothing: both
        reported records came from inside the cap. If that stops being true
        the overrun stops being defensible."""
        self.assertIn('cannot have biased the result', ad.CAP_OVERRUN_REASON)

    def test_a_null_would_have_been_reportable_at_this_size(self):
        self.assertTrue(ad.null_is_reportable(ad.RECORDS_EXAMINED))


class FindingTest(unittest.TestCase):
    """ What came back, and what it costs the project. """

    def test_every_record_names_its_tier_and_its_reason(self):
        for record in ad.RESULTS:
            self.assertIn(record.tier, ad.TIERS, record.citation)
            self.assertTrue(record.note, record.citation)
            self.assertTrue(record.citation)

    def test_the_tier_counts_match_the_records(self):
        counted = {}
        for record in ad.RESULTS:
            counted[record.tier] = counted.get(record.tier, 0) + 1
        for tier in ad.TIERS:
            self.assertEqual(ad.TIER_COUNTS_STRICT.get(tier, 0),
                             counted.get(tier, 0), tier)
        self.assertEqual(sum(ad.TIER_COUNTS_LENIENT.values()),
                         sum(ad.TIER_COUNTS_STRICT.values()))

    def test_the_contested_record_is_counted_both_ways(self):
        """The tier of the random-sequence record turns on one clause of rule
        1 - whether the function has to be NAMED - so the module records the
        count under both readings rather than letting one call decide."""
        self.assertEqual(ad.TIER_COUNTS_LENIENT[1],
                         ad.TIER_COUNTS_STRICT[1] + 1)
        contested = [r for r in ad.RESULTS if 'evag159' in r.doi]
        self.assertEqual(len(contested), 1)
        self.assertIn('TIER 2 UNDER THE RULE AS WRITTEN', contested[0].note)
        self.assertIn('TIER 1 UNDER ITS INTENT', contested[0].note)

    def test_the_verdict_is_the_same_under_both_readings(self):
        strict = ad.verdict_for(ad.TIER_COUNTS_STRICT, False)
        lenient = ad.verdict_for(ad.TIER_COUNTS_LENIENT, False)
        self.assertTrue(strict.startswith(ad.FALSIFIER_FIRED))
        self.assertTrue(lenient.startswith(ad.FALSIFIER_FIRED))

    def test_the_prediction_failed_and_says_so(self):
        """It was committed before the search and it was wrong, in the place
        the prediction itself named as most likely to be wrong."""
        self.assertFalse(ad.PREDICTION_HELD)
        self.assertNotEqual(ad.FALSIFIER_FIRED, ad.PREDICTED_FALSIFIER)
        self.assertIn('long-term experimental evolution', ad.PREDICTION_REASON)
        joined = ' '.join(' '.join(f.split())
                          for f in ad.what_the_search_found())
        self.assertIn('IS WRONG', joined)
        self.assertIn('failed exactly where it predicted it might', joined)

    def test_the_claim_being_retracted_is_stated_plainly(self):
        self.assertTrue(ad.S_IS_MEASURED_FOR_NEW_FUNCTION)
        against = ' '.join(' '.join(a.split())
                           for a in ad.this_cuts_against_us())
        self.assertIn('is retracted here', against)

    def test_the_frozen_f4_wording_is_kept_and_its_deviation_flagged(self):
        """F4 was frozen expecting a few LARGE values. The values found are
        small. The frozen wording is left as frozen and the deviation is
        recorded beside it rather than edited into agreement."""
        self.assertTrue(ad.F4_VALUES_ARE_SMALL_NOT_LARGE)
        self.assertIn('FEW AND LARGE', ad.__doc__)
        self.assertIn('a few large tier-1 measurements',
                      ad.verdict_for({1: 2}, False))

    def test_the_tier_one_record_has_a_named_function(self):
        tier_one = [r for r in ad.RESULTS if r.tier == 1]
        self.assertEqual(len(tier_one), 1)
        self.assertIn('citrate', tier_one[0].change)
        self.assertIn('absent in the ancestor', tier_one[0].change)

    def test_the_tier_one_measurement_has_no_extractable_value(self):
        """The measurement exists with its confidence limits; the number is in
        a figure. Recording it with value None is weaker than a quotable
        number and stronger than pretending it was not measured."""
        tier_one = [r for r in ad.RESULTS if r.tier == 1][0]
        self.assertIsNone(tier_one.value)
        self.assertFalse(ad.qualifies(tier_one))
        self.assertIn('Figure 4C', tier_one.note)
        self.assertIn('six replicate assays', tier_one.note)

    def test_the_measured_arrival_step_is_reported_as_zero_at_best(self):
        """This is the part that cuts for the project, so it is held to the
        same standard: the quote is in the record, not a paraphrase."""
        tier_one = [r for r in ad.RESULTS if r.tier == 1][0]
        self.assertIn('highly deleterious to fitness', tier_one.note)
        self.assertIn('neutral or possibly slightly beneficial',
                      tier_one.note)
        joined = ' '.join(' '.join(f.split())
                          for f in ad.what_the_search_found())
        self.assertIn('ZERO AT BEST', joined)

    def test_both_directions_are_in_the_findings(self):
        joined = ' '.join(' '.join(f.split())
                          for f in ad.what_the_search_found())
        self.assertIn('CUTS FOR THE PROJECT', joined)
        self.assertIn('they point opposite ways', joined)

    def test_a_cited_value_is_recorded_but_not_admitted(self):
        """Rule 5: a number quoted inside another paper is a pointer, not a
        measurement, however good it looks."""
        cited = [r for r in ad.RESULTS if 'cited inside' in r.citation]
        self.assertEqual(len(cited), 1)
        self.assertIn('NOT ADMITTED AS A MEASUREMENT', cited[0].note)
        self.assertFalse(ad.qualifies(cited[0]))

    def test_an_abstract_only_record_is_marked_as_a_summary(self):
        summary = [r for r in ad.RESULTS if 'ABSTRACT ONLY' in r.note]
        self.assertEqual(len(summary), 1)
        self.assertIn('not verified in the body', summary[0].note.lower())
        self.assertFalse(ad.qualifies(summary[0]))

    def test_every_inadmissible_record_says_why(self):
        for record in ad.RESULTS:
            if ad.qualifies(record):
                continue
            self.assertTrue(
                any(marker in record.note for marker in
                    ('NOT ADMITTED', 'ABSTRACT ONLY', 'NOT IN THE TEXT')),
                record.citation)

    def test_the_open_questions_keep_u_separate_from_s(self):
        joined = ' '.join(' '.join(o.split())
                          for o in ad.what_this_does_not_settle())
        self.assertIn('still says nothing about how many interfaces', joined)
        self.assertIn('OpenAlex, which refused every query', joined)
        self.assertIn('level 1 of 6', joined)

    def test_main_prints_the_result_and_the_overrun(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(ad.main(), 0)
        out = buf.getvalue()
        self.assertIn('WHAT THE SEARCH FOUND', out)
        self.assertIn('THIS CUTS AGAINST US', out)
        self.assertIn('cap exceeded True', out)
        self.assertIn('prediction held: False', out)
        self.assertNotIn('RESULTS is empty', out)
