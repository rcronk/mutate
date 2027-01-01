""" Tests for groundcase.py - the rule, and the guards that keep it in force. """

import contextlib
import importlib
import io
import os
import unittest

from bitrate import contactgraph, fverdict, groundcase


class RuleTest(unittest.TestCase):
    """ The rule itself, and the order it was frozen in. """

    def test_the_rule_names_both_halves(self):
        """ A rule that only forbids reporting, without saying what to do
        instead, gets satisfied by silence rather than by a ground case. """
        self.assertIn('known independently', groundcase.RULE)
        self.assertIn('report the measure as untested', groundcase.RULE)

    def test_the_rule_was_frozen_before_anything_was_classified(self):
        self.assertTrue(groundcase.RULE_WAS_FROZEN_BEFORE_ANY_MODULE_WAS_CLASSIFIED)
        self.assertEqual('2027-01-01', groundcase.RULE_FROZEN_ON)

    def test_the_failure_that_prompted_it_is_named(self):
        module, what = groundcase.RULE_PROMPTED_BY
        self.assertEqual('modularity.py', module)
        self.assertIn('fit specificity', what)


class EnforcementTest(unittest.TestCase):
    """ The guards that make the rule cost something. """

    def test_no_measure_is_reported_without_a_passing_ground_case(self):
        """ The whole rule, as one assertion. """
        self.assertEqual((), groundcase.violations())

    def test_every_finding_reporting_module_has_a_position_recorded(self):
        """ Scans for the convention rather than trusting the registry, so a
        module added later cannot escape classification by omission. """
        self.assertEqual((), groundcase.unclassified())

    def test_the_unreviewed_count_is_pinned(self):
        """ Pinned so the backlog can only shrink by a deliberate edit, and so
        that adding a module to it fails loudly rather than passing quietly. """
        self.assertEqual(groundcase.UNREVIEWED_COUNT,
                         len(groundcase.UNREVIEWED_MODULES))

    def test_a_module_cannot_be_both_classified_and_unreviewed(self):
        classified = [m.module for m in groundcase.MEASURES]
        overlap = set(classified) & set(groundcase.UNREVIEWED_MODULES)
        self.assertEqual(set(), overlap)
        self.assertEqual(len(classified), len(set(classified)))

    def test_an_invented_measure_with_no_ground_case_cannot_be_reported(self):
        """ The rule's teeth, checked against a constructed case rather than
        against the registry, so it holds for measures added later. """
        bad = groundcase.Measure('later.py', 'something', groundcase.INVENTED,
                                 'none', groundcase.NO_CASE,
                                 groundcase.REPORTED)
        self.assertFalse(groundcase.reportable(bad))

    def test_a_refuted_external_model_is_not_reportable_either(self):
        """ Applying somebody else's model excuses the ground case, not a
        ground case that came back refuted. """
        bad = groundcase.Measure('later.py', 'something', groundcase.EXTERNAL,
                                 'a case', groundcase.REFUTED,
                                 groundcase.REPORTED)
        self.assertFalse(groundcase.reportable(bad))

    def test_the_scanner_does_not_match_itself(self):
        """ It holds the marker strings as literals, so an unguarded scan
        reports the rule module as an unclassified finding module. """
        self.assertNotIn('groundcase.py', groundcase.modules_reporting_findings())

    def test_the_scanner_finds_the_modules_it_is_pointed_at(self):
        """ A scanner that found nothing would pass every other test here. """
        found = groundcase.modules_reporting_findings()
        self.assertGreaterEqual(len(found), 20)
        for name in ('modularity.py', 'sourceaudit.py', 'errorthreshold.py'):
            self.assertIn(name, found)


class LimitsTest(unittest.TestCase):
    """ What the rule says it cannot do. """

    def test_five_limits_are_recorded(self):
        self.assertEqual(5, len(groundcase.what_this_rule_cannot_do()))

    def test_the_rule_admits_it_did_not_generate_its_own_case(self):
        """ The turbofan case came from the user. A rule that implied the
        repository would have found it is the same overclaim again. """
        text = ' '.join(groundcase.what_this_rule_cannot_do())
        self.assertIn('came from', text)
        self.assertIn('not from this repository', text)

    def test_the_rule_does_not_claim_to_reach_prose(self):
        text = ' '.join(groundcase.what_this_rule_cannot_do())
        self.assertIn('prose', text)

    def test_the_backlog_is_not_described_as_a_pass(self):
        text = ' '.join(groundcase.what_this_rule_cannot_do())
        self.assertIn('backlog, not a pass', text)


class MainTest(unittest.TestCase):
    """ The module runs. """

    def test_main_runs(self):
        groundcase.main()


if __name__ == '__main__':
    unittest.main()


class WithdrawalTest(unittest.TestCase):
    """ The f cluster is withdrawn, and cannot be un-withdrawn quietly. """

    CLUSTER = ('modularity', 'fitfraction', 'fitreplication', 'coupling',
               'fverdict')

    def test_every_cluster_module_carries_the_withdrawal(self):
        """ Checked on the modules themselves, not on the registry, so editing
        the registry alone does not make a module citable again. """
        for name in self.CLUSTER:
            module = importlib.import_module(f'bitrate.{name}')
            self.assertEqual('2027-01-01', module.WITHDRAWN_ON, name)
            self.assertEqual('groundcase.RULE', module.WITHDRAWN_UNDER, name)
            self.assertFalse(module.MAY_BE_CITED_AS_A_FINDING, name)
            self.assertTrue(
                module.MEASURE_WAS_NEVER_TESTED_ON_A_KNOWN_ANSWER_CASE, name)

    def test_the_registry_and_the_modules_agree(self):
        """ The failure this whole rule came out of was three files holding two
        numbers with nothing comparing them. This compares them. """
        registered = {m.module for m in groundcase.withdrawn()}
        self.assertEqual({f'{name}.py' for name in self.CLUSTER}, registered)

    def test_never_tested_is_not_recorded_as_tried_and_failed(self):
        """ Two different claims. The wording was asked for specifically. """
        for name in self.CLUSTER:
            module = importlib.import_module(f'bitrate.{name}')
            self.assertFalse(module.MEASURE_WAS_TRIED_AND_FAILED, name)

    def test_the_withdrawal_does_not_reverse_the_negative_results(self):
        """ Withdrawing f does not establish that f is constant, and it does
        not restore the clique result that fverdict.py retired. """
        for name in self.CLUSTER:
            module = importlib.import_module(f'bitrate.{name}')
            self.assertFalse(module.WITHDRAWAL_REVERSES_THE_NEGATIVE_RESULTS,
                             name)
        self.assertFalse(fverdict.the_worse_than_together_claim_is_not_robust()
                         is None)

    def test_running_a_withdrawn_module_announces_it_first(self):
        """ So that running the code cannot present old findings as live. """
        for name in self.CLUSTER:
            module = importlib.import_module(f'bitrate.{name}')
            captured = io.StringIO()
            with contextlib.redirect_stdout(captured):
                module.main()
            head = captured.getvalue()[:400]
            self.assertIn('WITHDRAWN', head, name)
            self.assertIn('never tested', head, name)

    def test_the_dependent_sections_are_marked_not_deleted(self):
        """ contactgraph.py's graphs survive; what was computed through the
        withdrawn model does not. Both halves are asserted. """
        self.assertTrue(contactgraph.SECTION_IS_WITHDRAWN_WITH_MODULARITY)
        self.assertFalse(contactgraph.SPEEDUP_FIGURES_MAY_BE_CITED)
        self.assertTrue(contactgraph.GRAPH_MEASUREMENTS_STAND)
        self.assertEqual(2, len(groundcase.DEPENDENT_SECTIONS))

    def test_the_write_ups_carry_the_withdrawal(self):
        """ The cluster reached the user as prose, so prose is where the
        withdrawal has to be visible. """
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        for name, needle in (
                ('FIT_IN_PLAIN_ENGLISH.md', 'WITHDRAWN'),
                (os.path.join('bitrate', 'FOUR_TOPICS_PLAIN_ENGLISH.md'),
                 'WITHDRAWN 2027-01-01')):
            with open(os.path.join(root, name), encoding='utf-8') as handle:
                text = handle.read()
            self.assertIn(needle, text, name)
            self.assertIn('never tested', text, name)

    def test_the_placeholder_defect_is_named_in_the_write_up(self):
        """ That part size cancels was printed as a reassurance. It is the
        defect, and the write-up now has to say so. """
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        with open(os.path.join(root, 'bitrate',
                               'FOUR_TOPICS_PLAIN_ENGLISH.md'),
                  encoding='utf-8') as handle:
            text = handle.read()
        self.assertIn('cancels out exactly', text)
        self.assertIn('not a model of', text)
