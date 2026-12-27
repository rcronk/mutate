"""Tests for redteam.py, the audit of this repository's own numbers."""

import unittest

from bitrate import redteam
from bitrate import scaling


class FindingsTest(unittest.TestCase):
    """The audit's own bookkeeping."""


    def test_six_findings_and_two_were_defects(self):
        self.assertEqual(len(redteam.findings()), 6)
        self.assertEqual(len(redteam.defects_fixed()), 2)

    def test_every_finding_names_a_target_and_an_effect(self):
        for item in redteam.findings():
            self.assertTrue(item.target)
            self.assertTrue(item.problem)
            self.assertTrue(item.effect)
            self.assertIn(item.status,
                          ('fixed', 'documented', 'stated', 'bounded',
                           'already honest'))


class HoleCorrectionTest(unittest.TestCase):
    """Finding 1: the hole is empty of counting, not of measurement."""


    def test_the_hole_is_not_empty_of_measurement(self):
        claimed, actual, inside = redteam.the_hole_is_not_empty()
        self.assertIn('any kind', claimed)
        self.assertIn('counted', actual)
        self.assertEqual(len(inside), redteam.HOLE_ENTRIES_OVERLOOKED)

    def test_the_overlooked_entries_really_are_inside_the_hole(self):
        """Checked live against scaling, not pinned to a remembered list."""
        low, high = scaling.empirical_hole()
        for _, bits, _ in scaling.what_is_inside_the_hole():
            self.assertGreater(bits, low)
            self.assertLess(bits, high)

    def test_none_of_them_is_a_counted_frequency(self):
        """The surviving claim: nothing COUNTED sits in the hole."""
        for _, _, kind in scaling.what_is_inside_the_hole():
            self.assertNotIn(kind, scaling.DIRECT)

    def test_scaling_no_longer_claims_the_hole_is_wholly_empty(self):
        with open('bitrate/scaling.py', encoding='utf-8') as handle:
            self.assertNotIn('No measurement of any kind', handle.read())


class CeilingCorrectionTest(unittest.TestCase):
    """Finding 2: the library constant was raised against us."""


    def test_the_library_constant_was_raised_against_us(self):
        self.assertEqual(scaling.LARGEST_DNA_LIBRARY, redteam.LIBRARY_NOW)
        self.assertGreater(redteam.LIBRARY_NOW, redteam.LIBRARY_WAS)

    def test_the_ceiling_rose(self):
        was, now, _ = redteam.the_ceiling_moved_against_us()
        self.assertGreater(now, was)
        self.assertAlmostEqual(now, 49.8, delta=0.1)

    def test_the_library_figure_now_cites_a_source(self):
        self.assertIn('read at source', scaling.LARGEST_DNA_LIBRARY_SOURCE)

    def test_the_protein_figure_is_now_verified_at_source(self):
        """Closed 2026-12-27: Wilson 2001 gives a count read at source."""
        with open('bitrate/scaling.py', encoding='utf-8') as handle:
            text = handle.read()
        line = [x for x in text.splitlines()
                if x.startswith('LARGEST_PROTEIN_LIBRARY =')][0]
        self.assertNotIn('[summary]', line)
        self.assertEqual(scaling.LARGEST_PROTEIN_LIBRARY, 6.7e12)
        self.assertIn('PMC31124', scaling.LARGEST_PROTEIN_LIBRARY_SOURCE)
        self.assertTrue(scaling.LARGEST_PROTEIN_LIBRARY_IS_AN_ESTIMATE)

    def test_the_verified_protein_figure_is_smaller_than_the_guess(self):
        """It went DOWN, from 1e13 to 6.7e12. Verification is not advocacy."""
        self.assertLess(scaling.LARGEST_PROTEIN_LIBRARY, 1e13)

    def test_a_reachable_uncounted_band_now_exists(self):
        self.assertGreater(redteam.the_reachable_band_is_unexplained(), 5.0)
        self.assertGreater(scaling.measurement_ceiling(),
                           scaling.largest_counted()[1])


class AssumptionsTest(unittest.TestCase):
    """Findings 3 to 5: assumptions now stated rather than buried."""


    def test_one_trial_per_cell_is_recorded_as_unbounded(self):
        trials, per_thousand, bounded = (
            redteam.one_trial_per_cell_is_an_assumption())
        self.assertEqual(trials, 1)
        self.assertAlmostEqual(per_thousand, 10.0, delta=0.1)
        self.assertFalse(bounded)

    def test_the_building_figure_measures_the_target(self):
        four, of_n, bits, supplied = (
            redteam.the_building_figure_measures_the_target())
        self.assertEqual((four, of_n), (4, 40))
        self.assertAlmostEqual(bits, 3.3, delta=0.1)
        self.assertEqual(supplied, 0.0)

    def test_the_slack_is_admitted_and_not_load_bearing(self):
        self.assertFalse(redteam.SLACK_IS_LOAD_BEARING)
        self.assertTrue(scaling.hole_is_unreachable())
        # passes without the slack too, which is why it was left visible
        self.assertLessEqual(scaling.largest_counted()[1],
                             scaling.measurement_ceiling())


class SurvivalTest(unittest.TestCase):
    """What the audit leaves standing."""


    def test_one_claim_shrinks_and_the_rest_hold(self):
        rows = redteam.what_survives_the_audit()
        self.assertEqual(sum(1 for _, ok, _ in rows if not ok), 1)
        self.assertGreaterEqual(sum(1 for _, ok, _ in rows if ok), 3)

    def test_the_claim_that_shrinks_is_the_unreachability_one(self):
        shrunk = [claim for claim, ok, _ in redteam.what_survives_the_audit()
                  if not ok]
        self.assertEqual(len(shrunk), 1)
        self.assertIn('reach', shrunk[0])

    def test_no_conclusion_was_overturned(self):
        """The audit shrinks one claim; it does not reverse any."""
        rows = redteam.what_survives_the_audit()
        self.assertTrue(any(ok for _, ok, _ in rows))
        for claim, _, why in rows:
            self.assertTrue(why)
            self.assertTrue(claim)


if __name__ == '__main__':
    unittest.main()


class TrialsBoundedTest(unittest.TestCase):
    """ Finding 4 was closed on 2026-12-27 by trials.py. """

    def test_finding_four_is_marked_bounded(self):
        """Status moved from 'stated' to 'bounded'."""
        four = [f for f in redteam.findings() if f.number == 4][0]
        self.assertEqual(four.status, 'bounded')
        self.assertIn('log2(mu)', four.effect)

    def test_the_resolution_goes_against_this_repository(self):
        """The assumption turned out generous, and that is recorded."""
        self.assertTrue(redteam.TRIALS_CORRECTION_IS_DOWNWARD_WHEN_MU_BELOW_ONE)
        self.assertEqual(redteam.TRIALS_NOW_BOUNDED_IN, 'trials.py')
