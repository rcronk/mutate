"""Tests for tally.py: the independent count, and what it is not."""

import unittest

from bitrate import tally


class InclusionTest(unittest.TestCase):
    """The rule stated in the docstring is actually enforced by the rows."""

    def test_every_screen_states_its_scope_as_something_countable(self):
        for screen in tally.screens():
            self.assertRegex(screen.scope, r'\d', screen.study)

    def test_every_screen_names_a_source_and_says_something_substantive(self):
        for screen in tally.screens():
            self.assertGreater(len(screen.source), 20, screen.study)
            self.assertGreater(len(screen.note), 80, screen.study)

    def test_second_hand_rows_are_separated_from_first_hand_ones(self):
        self.assertEqual(len(tally.first_hand()), len(tally.screens()) - 1)
        for screen in tally.first_hand():
            self.assertIn('read at source', screen.source)

    def test_the_one_second_hand_row_says_so_in_its_source(self):
        second = [s for s in tally.screens() if s not in tally.first_hand()]
        self.assertEqual(len(second), 1)
        self.assertIn('second hand', second[0].source)


class CountTest(unittest.TestCase):
    """The breakage result, and that it does not depend on Behe."""

    def test_hottes_count_is_recorded_as_139_of_144(self):
        self.assertEqual(tally.conditions_with_adaptive_breakage(), (139, 144))

    def test_the_frequency_claim_stands_without_behe(self):
        self.assertTrue(tally.breakage_is_confirmed_without_behe())

    def test_at_least_three_screens_were_read_at_source(self):
        self.assertGreaterEqual(len(tally.first_hand()), 3)


class CounterweightTest(unittest.TestCase):
    """The same screens limit what the count can be used for."""

    def test_there_are_counterweights_and_each_cites_its_screen(self):
        weights = tally.counterweights()
        self.assertGreaterEqual(len(weights), 3)
        for weight in weights:
            self.assertIn('read at source', weight.source)
            self.assertGreater(len(weight.evidence), 60, weight.point)

    def test_the_scope_counterweight_is_the_authors_own_control(self):
        scopes = [w for w in tally.counterweights() if 'property of the experiment' in w.point]
        self.assertEqual(len(scopes), 1)
        self.assertIn('own control', scopes[0].source)

    def test_amplification_is_recorded_as_winning_one_condition(self):
        amps = [w for w in tally.counterweights() if 'copying' in w.point]
        self.assertEqual(len(amps), 1)
        self.assertIn('amplification', amps[0].evidence)


class AbsenceTest(unittest.TestCase):
    """What could not be obtained is recorded as absent, not estimated."""

    def test_behe_tally_is_his_own_stated_count_not_a_guess(self):
        self.assertEqual(tally.BEHE_TALLY, 2)
        self.assertIn('obtained', tally.BEHE_STATUS)
        self.assertIn('read at source', tally.BEHE_STATUS)

    def test_the_obtained_review_is_still_excluded_from_the_screens(self):
        self.assertIn('narrative review', tally.BEHE_STATUS)
        for screen in tally.screens():
            self.assertNotIn('Behe', screen.study)

    def test_no_gain_of_function_rate_is_offered(self):
        self.assertIsNone(tally.gain_of_function_denominator())


if __name__ == '__main__':
    unittest.main()
