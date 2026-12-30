""" test_sourceaudit.py - the audit's rules, frozen before it was run. """
import contextlib
import io
import os
import unittest

from bitrate import contactgraph
from bitrate import errorthreshold
from bitrate import sourceaudit as sa


class FreezeTest(unittest.TestCase):
    """ The rules exist before the results, and the history proves it. """

    def test_the_rules_were_committed_before_the_values(self):
        """The empty state was asserted in commit c71df80, before any registry
        was queried; this replaces that assertion in the same commit as the
        values, so the diff shows which came first."""
        self.assertTrue(sa.RESULTS)
        self.assertEqual(len(sa.REGISTRIES_QUERIED), 4)
        self.assertEqual(sa.CHECKED_ON, ('2026-12-30',))
        self.assertEqual(sa.FALSIFIER_FIRED, ('F2', 'F3'))
        self.assertTrue(sa.PREDICTION_HELD)

    def test_the_prediction_held_but_understated_what_was_found(self):
        """F3 was predicted and fired. F2 fired too and is worse, and saying
        so is the difference between a prediction and a boast."""
        self.assertIn(sa.PREDICTED_FALSIFIER, sa.FALSIFIER_FIRED)
        self.assertTrue(sa.PREDICTION_UNDERSTATED_THE_RESULT)
        self.assertIn('F2', sa.FALSIFIER_FIRED)

    def test_the_audits_own_scan_defect_is_recorded(self):
        """The scan undercounted because its regex truncated old-style DOIs.
        The frozen number is left alone and the defect is named."""
        self.assertTrue(sa.SCAN_UNDERCOUNTED)
        self.assertEqual(sa.SOURCES_EXPECTED['papers'], 43)
        self.assertEqual(len(sa.DOI_STATUS), 44)
        self.assertIn('truncated', sa.SCAN_DEFECT)
        # The DOIs the first pass would have lost are in the table now.
        parenthesised = [doi for doi, _e, _n in sa.DOI_STATUS if '(' in doi]
        self.assertEqual(len(parenthesised), 3)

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

    def test_the_control_was_redetected_blind(self):
        """This is the sentence the clean results rest on: the check found the
        known defect without being pointed at it."""
        self.assertTrue(sa.CONTROL_WAS_REDETECTED)
        self.assertTrue(sa.AUDIT_IS_SENSITIVE_ENOUGH)
        table, column, _defect = sa.POSITIVE_CONTROL
        found = [r for r in sa.RESULTS if r.identifier == table]
        self.assertEqual(len(found), 1)
        self.assertIn('442', found[0].note)
        self.assertIn(column, found[0].note)
        self.assertIn('POSITIVE CONTROL', found[0].note)

    def test_the_known_defect_is_the_one_the_other_module_recorded(self):
        """The control is only a control if it is the same defect, stated the
        same way, as the module that found it first."""
        self.assertIn('442', errorthreshold.CR9114_H1_EXCLUDED)



class ResultTest(unittest.TestCase):
    """ The findings, and the nulls the control licenses. """

    def test_every_cited_doi_is_in_the_status_table(self):
        """All 44, including the ones holding up findings that cut against
        this project. A source dropped after the scan is an audit defect."""
        self.assertEqual(len(sa.DOI_STATUS), 44)
        self.assertEqual(len({doi for doi, _e, _n in sa.DOI_STATUS}), 44)
        for _doi, existence, _notices in sa.DOI_STATUS:
            self.assertIn(existence, ('pass', 'datacite', 'FAIL'))

    def test_no_retraction_was_found_and_that_is_not_a_clean_bill(self):
        """Reporting zero retractions as "the literature is clean" is the
        error this flag exists to prevent."""
        self.assertEqual(sa.RETRACTIONS_FOUND, 0)
        self.assertEqual(sa.WITHDRAWALS_FOUND, 0)
        self.assertEqual(sa.EXPRESSIONS_OF_CONCERN_FOUND, 0)
        self.assertTrue(sa.NO_RETRACTION_IS_NOT_A_CLEAN_BILL)
        self.assertFalse(sa.F1_FIRED)

    def test_every_notice_was_run_down_individually(self):
        """A count of "has a comment" hides the difference between a published
        rebuttal and a synopsis of the paper itself."""
        flagged = {doi for doi, _e, notices in sa.DOI_STATUS
                   if notices != 'none'}
        identified = {doi for doi, _what, _bears in sa.NOTICES_IDENTIFIED}
        self.assertEqual(flagged, identified)
        self.assertEqual(len(flagged), 5)
        # Two of the five bear on how we use the paper; three do not, and
        # saying which is the point of running them down.
        bears = [b for _d, _w, b in sa.NOTICES_IDENTIFIED]
        self.assertEqual((bears.count(True), bears.count(False)), (2, 3))

    def test_the_only_unresolving_citation_is_the_malformed_one(self):
        failures = [doi for doi, existence, _n in sa.DOI_STATUS
                    if existence == 'FAIL']
        self.assertEqual(failures, ['10.1101/2023.05.28.542624v2.full'])
        row = [r for r in sa.RESULTS if r.identifier == failures[0]]
        self.assertEqual(len(row), 1)
        self.assertEqual(row[0].existence, 'fail')
        self.assertIn('resolves nowhere as written', row[0].note)

    def test_the_data_deposits_resolve_at_the_right_registry(self):
        """Four DOIs are data deposits and are not in Crossref at all. That is
        the registry's division of labour, not a broken citation."""
        datacite = [doi for doi, existence, _n in sa.DOI_STATUS
                    if existence == 'datacite']
        self.assertEqual(len(datacite), 4)
        for doi in datacite:
            self.assertTrue(doi.startswith(('10.22002/', '10.5281/',
                                            '10.6084/')), doi)

    def test_the_structures_came_back_clean_and_matching(self):
        """Not just that they exist: the numbers this repository recorded are
        the PDB's own, for all 30."""
        self.assertEqual(sa.STRUCTURES_RESOLVING, sa.STRUCTURES_CHECKED)
        self.assertEqual(sa.STRUCTURES_OBSOLETE_OR_SUPERSEDED, 0)
        self.assertEqual(sa.STRUCTURE_METADATA_MISMATCHES, 0)
        self.assertFalse(sa.F4_FIRED)
        self.assertTrue(contactgraph.PART_COUNT_AGREES_WITH_PDB)

    def test_the_audit_did_not_come_back_empty(self):
        """F5 is the falsifier that fires on a clean sweep. It did not fire,
        which is the only reason the nulls above are reportable."""
        self.assertFalse(sa.F5_FIRED)
        self.assertGreaterEqual(len(sa.RESULTS), 5)
        kinds = {r.kind for r in sa.RESULTS}
        self.assertEqual(kinds, {'dataset', 'paper'})

    def test_every_finding_names_what_depends_on_it(self):
        """A failure has to point at what it undermines, or tracing it later
        costs more than finding it did."""
        for row in sa.RESULTS:
            self.assertTrue(row.depends_on, row.identifier)
            for dependent in row.depends_on:
                self.assertGreater(len(dependent), 10, row.identifier)

    def test_no_finding_claims_more_than_a_check_can_support(self):
        """Nothing in the findings may call a paper fraudulent or wrong; the
        checks are arithmetic and status, and cannot support that."""
        joined = ' '.join(row.note for row in sa.RESULTS).lower()
        for word in ('fraud', 'fabricat', 'falsif', 'misconduct'):
            self.assertNotIn(word, joined)


class ResolutionTest(unittest.TestCase):
    """ F2's cause, settled by reading the paper. """

    def test_the_expected_cause_was_refuted_and_says_so(self):
        """Both this audit and its reviewer expected the significance
        hypothesis. Recording that it was wrong is the point."""
        self.assertTrue(sa.F2_CAUSE_IS_RESOLVED)
        self.assertTrue(sa.SIGNIFICANCE_HYPOTHESIS_WAS_WRONG)
        self.assertTrue(sa.OUR_GLOSS_OF_THE_CRITERION_WAS_CORRECT)
        self.assertIn('means', sa.F2_CAUSE)
        self.assertIn('medians', sa.F2_CAUSE)

    def test_the_papers_table_reproduces_the_published_figure(self):
        self.assertEqual(sa.PAPER_TABLE_STRICT, 18)
        self.assertEqual(sa.PAPER_TABLE_NON_DECREASING, 76)
        self.assertTrue(sa.DRIFT_FIGURE_IS_UNAFFECTED)

    def test_six_cells_differ_and_each_is_a_mean(self):
        self.assertEqual(len(sa.CELLS_THAT_DIFFER), 6)
        self.assertTrue(sa.TOLERANCE_HID_A_SIXTH_CELL)
        for genotype, median, mean in sa.CELLS_THAT_DIFFER:
            self.assertEqual(len(genotype), 5)
            self.assertEqual(set(genotype) - set('01'), set())
            self.assertNotEqual(median, mean)
        self.assertTrue(sa.MEAN_VERSUS_MEDIAN_IS_ARITHMETIC)

    def test_the_paywall_was_a_misdiagnosis(self):
        """A source filed as unobtainable was on the machine all along. The
        lesson is in the module because it will repeat otherwise."""
        self.assertTrue(sa.WAS_NOT_PAYWALLED_BUT_UNLOCATED)
        with open(sa.__file__, encoding='utf-8') as handle:
            self.assertIn('UNLOCATED', handle.read())

    def test_the_table_was_replaced_only_after_it_was_asked_for(self):
        """An audit may report that a dataset should change. It may not change
        one on its own authority, because that changes a result. This one was
        left open until it was approved, and the module records both states."""
        self.assertFalse(sa.REPLACING_THE_TABLE_IS_AN_OPEN_DECISION)
        self.assertEqual(sa.TABLE_WAS_REPLACED_ON, '2026-12-30')

class LimitsTest(unittest.TestCase):
    """ What the audit cannot do, written before it was run. """

    def test_six_limits_are_recorded(self):
        self.assertEqual(len(sa.what_this_cannot_do()), 6)

    def test_the_audit_names_the_class_of_thing_it_cannot_find(self):
        """The two defects that were ours were both claims disagreeing with
        each other, and this audit found them while looking at data. Saying
        that plainly is what makes the next item worth doing."""
        self.assertTrue(sa.REPOSITORY_ALREADY_HELD_THE_DIAGNOSIS)
        self.assertTrue(sa.NOTHING_COMPARED_THEM)
        self.assertTrue(sa.TAUTOLOGICAL_TEST_IS_THE_SAME_FAILURE)
        self.assertTrue(sa.THIS_AUDIT_DID_NOT_CHECK_CLAIM_AGREEMENT)
        self.assertEqual(len(sa.FILES_THAT_DISAGREED), 3)
        joined = ' '.join(sa.what_this_cannot_do())
        self.assertIn('agree with each other', joined)
        self.assertIn('cannot find that class of thing on purpose', joined)

    def test_the_files_that_disagreed_all_exist(self):
        """A claim about which files held which number is checkable, so it is
        checked rather than asserted."""
        root = os.path.dirname(os.path.dirname(os.path.abspath(sa.__file__)))
        for name in sa.FILES_THAT_DISAGREED:
            self.assertTrue(os.path.exists(os.path.join(root, name)), name)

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

    def test_main_reports_the_findings(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(sa.main(), 0)
        out = buf.getvalue()
        self.assertNotIn('RESULTS is empty', out)
        self.assertIn('WHAT THE AUDIT FOUND', out)
        self.assertIn('WHAT THIS CANNOT DO', out)
        self.assertIn('re-detected blind = True', out)
        self.assertIn('retractions found:   0', out)
        self.assertTrue(sa.REPORT_A_BREAK_IMMEDIATELY)


if __name__ == '__main__':
    unittest.main()
