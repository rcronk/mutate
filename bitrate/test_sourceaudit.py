""" test_sourceaudit.py - the audit's rules, frozen before it was run. """
import contextlib
import io
import unittest

from bitrate import contactgraph
from bitrate import errorthreshold
from bitrate import sourceaudit as sa


class FreezeTest(unittest.TestCase):
    """ The rules exist before the results, and the history proves it. """

    def test_the_rules_were_committed_before_the_values(self):
        """This asserts the empty state. When the checks are run, this test is
        replaced in the same commit as the values, so the diff shows which
        came first."""
        self.assertEqual(sa.RESULTS, ())
        self.assertEqual(sa.REGISTRIES_QUERIED, ())
        self.assertIsNone(sa.FALSIFIER_FIRED)
        self.assertIsNone(sa.PREDICTION_HELD)

    def test_the_freeze_is_dated_and_declared(self):
        self.assertEqual(sa.RULES_FROZEN_ON, '2026-12-30')
        self.assertFalse(sa.CHECKS_RUN_BEFORE_RULES)

    def test_the_prediction_is_recorded_with_its_reason(self):
        """Predicting which falsifier fires makes being wrong about it
        visible, which is the only reason to predict at all."""
        self.assertIn(sa.PREDICTED_FALSIFIER,
                      [name for name, _text in sa.FALSIFIERS])
        self.assertGreater(len(sa.PREDICTION_REASON), 150)
        self.assertIn('F1', sa.PREDICTION_REASON)


class InventoryTest(unittest.TestCase):
    """ The list of sources is mechanical, not remembered. """

    def test_the_inventory_is_declared_mechanical_with_its_method(self):
        self.assertTrue(sa.INVENTORY_IS_MECHANICAL)
        for token in ('venv', 'ridge/data', 'contactgraph.RESULTS'):
            self.assertIn(token, sa.INVENTORY_SCAN)

    def test_the_counts_cover_all_three_kinds_of_source(self):
        self.assertEqual(set(sa.SOURCES_EXPECTED),
                         {'papers', 'datasets', 'structures'})
        self.assertEqual(sum(sa.SOURCES_EXPECTED.values()), 84)

    def test_the_structure_count_matches_the_module_it_came_from(self):
        """If contactgraph's table changes, this audit's scope is stale."""
        self.assertEqual(sa.SOURCES_EXPECTED['structures'],
                         len(contactgraph.RESULTS))


class CheckTest(unittest.TestCase):
    """ What is checked, and what a verdict may say. """

    def test_five_checks_are_declared_including_the_dependency_map(self):
        names = [name for name, _text in sa.CHECKS]
        self.assertEqual(names, ['existence', 'status', 'reproduction',
                                 'consistency', 'dependency'])

    def test_a_verdict_outside_the_declared_set_is_refused(self):
        self.assertEqual(sa.verdict_for('pass'), 'pass')
        with self.assertRaises(ValueError):
            sa.verdict_for('probably fine')

    def test_unavailable_never_counts_as_a_pass(self):
        """The cheapest way to fake a clean audit is to call a check that
        could not be run a pass."""
        self.assertTrue(sa.UNAVAILABLE_IS_NOT_A_PASS)
        unproven = sa.Source('paper', 'x', 'y', 'pass', 'unavailable',
                             'not-applicable', 'not-applicable', (), '')
        self.assertFalse(sa.is_clean(unproven))

    def test_a_failure_anywhere_is_not_clean(self):
        broken = sa.Source('paper', 'x', 'y', 'pass', 'fail',
                           'not-applicable', 'pass', (), '')
        self.assertFalse(sa.is_clean(broken))

    def test_a_source_that_passed_everything_is_clean(self):
        fine = sa.Source('paper', 'x', 'y', 'pass', 'pass', 'not-applicable',
                         'pass', (), '')
        self.assertTrue(sa.is_clean(fine))


class FalsifierTest(unittest.TestCase):
    """ Including the one that fires when the audit finds nothing. """

    def test_five_falsifiers_are_written_down(self):
        self.assertEqual(len(sa.FALSIFIERS), 5)
        self.assertEqual([name for name, _t in sa.FALSIFIERS],
                         ['F1', 'F2', 'F3', 'F4', 'F5'])

    def test_a_clean_result_is_itself_a_falsifier(self):
        """An audit that cannot fail is not an audit. F5 is what stops a null
        result being reported as a clean bill of health."""
        text = dict(sa.FALSIFIERS)['F5']
        self.assertIn('nothing wrong', text)
        self.assertIn('blunt', text)

    def test_a_retraction_must_be_marked_where_the_claim_lives(self):
        text = dict(sa.FALSIFIERS)['F1']
        self.assertIn('not only here', text)


class ControlTest(unittest.TestCase):
    """ The positive control, which is what makes a null result mean
    anything. """

    def test_the_control_is_a_known_defect_in_a_source_we_use(self):
        table, column, defect = sa.POSITIVE_CONTROL
        self.assertEqual(table, 'phillips2021_cr9114.csv.gz')
        self.assertEqual(column, 'h1')
        self.assertIn('442', defect)

    def test_the_control_must_be_found_blind(self):
        self.assertTrue(sa.CONTROL_MUST_BE_REDETECTED_BLIND)

    def test_the_control_result_is_empty_before_the_run(self):
        self.assertIsNone(sa.CONTROL_WAS_REDETECTED)
        self.assertIsNone(sa.AUDIT_IS_SENSITIVE_ENOUGH)

    def test_the_known_defect_is_the_one_the_other_module_recorded(self):
        """The control is only a control if it is the same defect, stated the
        same way, as the module that found it first."""
        self.assertIn('442', errorthreshold.CR9114_H1_EXCLUDED)


class LimitsTest(unittest.TestCase):
    """ What the audit cannot do, written before it was run. """

    def test_five_limits_are_recorded(self):
        self.assertEqual(len(sa.what_this_cannot_do()), 5)

    def test_the_limits_refuse_the_word_fraud(self):
        """An arithmetic check cannot support a fraud claim and the module
        says so, because that is the error this kind of work invites."""
        joined = ' '.join(sa.what_this_cannot_do())
        self.assertIn('fabricated data that is internally consistent', joined)
        self.assertIn('image manipulation', joined)
        self.assertIn('fraudulent', sa.__doc__)
        self.assertIn('Nothing here licenses', sa.__doc__)

    def test_the_limits_admit_an_unretracted_paper_is_not_thereby_sound(self):
        joined = ' '.join(sa.what_this_cannot_do())
        self.assertIn('Registries lag', joined)

    def test_the_limits_admit_the_choice_of_sources_is_not_audited(self):
        """Auditing the sources we picked does not make a position built on
        sources we picked sound, and the module has to say so."""
        joined = ' '.join(sa.what_this_cannot_do())
        self.assertIn('sources we chose', joined)


class MainTest(unittest.TestCase):
    """ It runs and says which state it is in. """

    def test_main_reports_the_empty_state(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(sa.main(), 0)
        out = buf.getvalue()
        self.assertIn('RESULTS is empty', out)
        self.assertIn('WHAT THIS CANNOT DO', out)
        self.assertTrue(sa.REPORT_A_BREAK_IMMEDIATELY)


if __name__ == '__main__':
    unittest.main()
