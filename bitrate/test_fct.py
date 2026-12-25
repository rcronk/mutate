"""Tests for fct.py: Behe's own categories, and the corrections reading them forced."""

import unittest

from bitrate import devolve
from bitrate import fct
from bitrate import tally


class DefinitionTest(unittest.TestCase):
    """Each placement is backed by a quotation from the paper."""

    def test_every_placement_quotes_the_paper(self):
        for placed in fct.placements():
            self.assertGreater(len(placed.quote), 60, placed.event)

    def test_every_placement_sits_in_a_stated_category(self):
        for placed in fct.placements():
            self.assertIn(placed.category, fct.CATEGORIES, placed.event)

    def test_promoter_construction_is_a_gain_by_his_definition(self):
        gains = [p.event for p in fct.placements(fct.GAIN)]
        self.assertTrue(any('promoter' in e for e in gains))

    def test_duplication_without_divergence_is_modification_not_gain(self):
        mods = [p.event for p in fct.placements(fct.MODIFICATION)]
        self.assertTrue(any('without divergence' in e for e in mods))

    def test_divergence_after_duplication_is_a_gain_by_his_definition(self):
        gains = [p.event for p in fct.placements(fct.GAIN)]
        self.assertTrue(any('divergence' in e for e in gains))


class TallyTest(unittest.TestCase):
    """His count, and the exclusion attached to it."""

    def test_his_count_is_two_with_the_exclusion_recorded(self):
        count, exclusion = fct.gain_count()
        self.assertEqual(count, 2)
        self.assertIn('intentionally', exclusion)

    def test_both_named_gain_events_are_listed(self):
        self.assertEqual(len(fct.GAIN_EVENTS), fct.GAIN_COUNT)
        for event in fct.GAIN_EVENTS:
            self.assertRegex(event, r'\d{4}')

    def test_tally_module_records_the_same_number(self):
        self.assertEqual(tally.BEHE_TALLY, fct.GAIN_COUNT)


class CorrectionTest(unittest.TestCase):
    """The repository was wrong about his bar, and says so now."""

    def test_the_bar_is_satisfiable_on_both_grounds(self):
        self.assertTrue(fct.bar_is_satisfiable())

    def test_he_named_falsification_conditions_in_advance(self):
        conditions = fct.stated_falsification_conditions()
        self.assertGreaterEqual(len(conditions), 3)

    def test_devolve_no_longer_concedes_the_unsatisfiable_bar(self):
        doc = devolve.__doc__
        self.assertIn('CORRECTION', doc)
        self.assertIn('That was WRONG', doc)
        # The old wording survives only inside the correction that retracts it.
        self.assertEqual(doc.count('no observable event can satisfy'), 1)
        self.assertGreater(doc.index('no observable event can satisfy'),
                           doc.index('CORRECTION'))

    def test_yona_clears_his_own_bar(self):
        clears, case = fct.yona_is_a_gain_under_his_own_rule()
        self.assertTrue(clears)
        self.assertIn('Yona', case)


class StrengthTest(unittest.TestCase):
    """What he actually claimed, against how the rule travels."""

    def test_the_rule_is_stated_as_a_rule_of_thumb(self):
        self.assertIn('rule of thumb', fct.RULE_STRENGTH)
        self.assertIn('rather than a strict', fct.RULE_STRENGTH)

    def test_the_rate_argument_is_about_target_sizes(self):
        self.assertIn('targets', fct.rate_argument())


if __name__ == '__main__':
    unittest.main()


class LaterCaseTest(unittest.TestCase):
    """Cases published after the rule that his own categories admit."""

    def test_two_post_rule_cases_clear_his_bar(self):
        his, _ = fct.cases_clearing_his_bar_after_the_rule()
        self.assertEqual(his, 2)

    def test_our_ladder_is_stricter_on_at_least_one_of_them(self):
        his, ours = fct.cases_clearing_his_bar_after_the_rule()
        self.assertLess(ours, his)

    def test_every_later_case_is_dated_after_the_rule(self):
        for later in fct.later_cases():
            self.assertGreater(later.year, 2010, later.case)

    def test_the_nasvall_case_records_that_our_rule_is_stricter(self):
        nasvall = [c for c in fct.later_cases() if 'Nasvall' in c.case]
        self.assertEqual(len(nasvall), 1)
        self.assertIn('STRICTER', nasvall[0].note)
