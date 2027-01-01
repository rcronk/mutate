""" Tests for rarityaxis.py. Written against the frozen rules, before values. """

import unittest

from bitrate import rarityaxis, scaling


class FreezeTest(unittest.TestCase):
    """ The rules were frozen before any value existed. """

    def test_the_freeze_is_recorded(self):
        self.assertEqual('2027-01-01', rarityaxis.RULES_FROZEN_ON)
        self.assertTrue(rarityaxis.RESULTS_WERE_EMPTY_WHEN_RULES_WERE_FROZEN)

    def test_five_rules_and_five_falsifiers(self):
        self.assertEqual(5, len(rarityaxis.RULES))
        self.assertEqual(5, len(rarityaxis.FALSIFIERS))

    def test_a_falsifier_is_predicted_before_the_values_exist(self):
        """ Being wrong about this has to be visible afterwards. """
        self.assertEqual('F4', rarityaxis.PREDICTED_FALSIFIER)
        self.assertIn('substrate', rarityaxis.PREDICTION_REASON)

    def test_both_ground_cases_are_named(self):
        """ groundcase.RULE requires a case whose answer is known
        independently; this module carries one of each sign. """
        self.assertIn('914', rarityaxis.POSITIVE_GROUND_CASE)
        self.assertIn('refused', rarityaxis.NEGATIVE_GROUND_CASE)

    def test_a_falsifier_fires_if_the_axis_refuses_nothing(self):
        """ The F5 inversion. A ledger that accepts everything is useless. """
        self.assertIn('refuses none', ' '.join(rarityaxis.FALSIFIERS))


class UnitTest(unittest.TestCase):
    """ The conversion itself, which everything else depends on. """

    def test_bits_of_a_half_is_one(self):
        self.assertAlmostEqual(1.0, rarityaxis.bits(0.5))

    def test_bits_of_certainty_is_zero(self):
        self.assertAlmostEqual(0.0, rarityaxis.bits(1.0))

    def test_an_impossible_fraction_is_refused(self):
        for bad in (0.0, -1.0, 1.5):
            with self.assertRaises(ValueError):
                rarityaxis.bits(bad)

    def test_the_two_units_agree_by_construction(self):
        """ bits and mers must be the same number in different bases, or the
        ground case cannot test anything. """
        fraction = 914 / 26 ** 8
        self.assertAlmostEqual(rarityaxis.bits(fraction),
                               rarityaxis.mers(fraction) * 4.70043971814,
                               places=4)


class DenominatorTest(unittest.TestCase):
    """ The trap that withdrew fitfraction.py, guarded in code. """

    @staticmethod
    def _entry(denominator):
        return rarityaxis.Entry('x', 1.0, rarityaxis.COUNTED_IN_POOL, 's',
                                denominator, 'nothing', 'none')

    def test_same_denominator_compares(self):
        one = self._entry(rarityaxis.ALL_SEQUENCES)
        self.assertTrue(rarityaxis.comparable(one, one))

    def test_different_denominators_are_refused(self):
        self.assertFalse(rarityaxis.comparable(
            self._entry(rarityaxis.ALL_SEQUENCES),
            self._entry(rarityaxis.ALREADY_FOLDED)))


class LimitsTest(unittest.TestCase):
    """ What the axis says it cannot do. """

    def test_four_limits_are_recorded(self):
        self.assertEqual(4, len(rarityaxis.what_this_cannot_do()))

    def test_the_level_one_limit_is_stated(self):
        """ Every figure here is one part. The write-up rule requires this. """
        self.assertIn('level 1', ' '.join(rarityaxis.what_this_cannot_do()))


if __name__ == '__main__':
    unittest.main()


class ResultTest(unittest.TestCase):
    """ The values, recomputed rather than quoted. """

    def test_the_positive_ground_case_reproduces_both_ways(self):
        """ 914 of 26**8, at the authors' own value, by two units. The whole
        axis depends on this one conversion being right. """
        fraction = 914 / 26 ** 8
        self.assertTrue(rarityaxis.GROUND_CASE_REPRODUCED)
        recomputed_bits, recomputed_mers = rarityaxis.GROUND_CASE_BY_BOTH_ROUTES
        self.assertAlmostEqual(recomputed_bits, rarityaxis.bits(fraction), 2)
        self.assertAlmostEqual(recomputed_mers, rarityaxis.mers(fraction), 2)
        self.assertAlmostEqual(rarityaxis.GROUND_CASE_PUBLISHED_MERS,
                               rarityaxis.mers(fraction), 2)

    def test_the_two_avida_methods_agree_within_the_frozen_bar(self):
        """ F2's bar was one bit, set before either was computed. """
        gap = abs(rarityaxis.bits(914 / 26 ** 8) - rarityaxis.bits(6 / 1e9))
        self.assertAlmostEqual(rarityaxis.TWO_METHODS_ON_AVIDA_DIFFER_BY_BITS,
                               gap, 2)
        self.assertLess(gap, 1.0)
        self.assertFalse(rarityaxis.F2_FIRED)

    def test_the_counted_range_matches_the_entries(self):
        """ Recomputed from the table, so the headline cannot drift from it. """
        counted = [entry.bits for entry in rarityaxis.counted()]
        self.assertEqual(rarityaxis.COUNTED_RANGE,
                         (round(min(counted), 2), round(max(counted), 2)))
        self.assertEqual(rarityaxis.COUNTING_STOPS_AT, round(max(counted), 2))

    def test_counting_stops_at_the_instrument_limit(self):
        """ The sharpest result here, and it was not predicted: the hole starts
        where the largest library runs out, within a bit. """
        ceiling = scaling.measurement_ceiling(scaling.LARGEST_PROTEIN_LIBRARY)
        self.assertAlmostEqual(rarityaxis.LARGEST_LIBRARY_CEILING_BITS,
                               ceiling, 2)
        gap = ceiling - rarityaxis.COUNTING_STOPS_AT
        self.assertAlmostEqual(rarityaxis.COUNTED_CEILING_GAP_BITS, gap, 2)
        self.assertLess(gap, 1.0)
        self.assertTrue(rarityaxis.COUNTING_STOPS_AT_THE_INSTRUMENT_LIMIT)

    def test_the_digital_counts_sit_below_the_biological_ones(self):
        """ The join did not fill the hole; it extended downward. """
        digital = [e.bits for e in rarityaxis.ENTRIES if 'Avida' in e.name]
        biological = [e.bits for e in rarityaxis.ENTRIES
                      if 'Keefe' in e.name or 'polymerase' in e.name]
        self.assertLess(max(digital), min(biological))
        self.assertTrue(rarityaxis.DIGITAL_COUNTS_SIT_BELOW_THE_BIOLOGICAL_ONES)
        self.assertTrue(rarityaxis.ADDING_THE_DIGITAL_SYSTEMS_DID_NOT_FILL_THE_HOLE)

    def test_every_remaining_figure_above_the_counted_range_is_inferred(self):
        for entry in rarityaxis.ENTRIES:
            if entry.bits > rarityaxis.COUNTING_STOPS_AT:
                self.assertNotIn(entry.method, rarityaxis.COUNTED_METHODS,
                                 entry.name)

    def test_every_entry_shares_one_denominator(self):
        """ ENTRIES is the comparable set. If anything with another
        denominator gets in, the comparison is meaningless. """
        for entry in rarityaxis.ENTRIES:
            self.assertEqual(rarityaxis.ALL_SEQUENCES, entry.denominator,
                             entry.name)
            self.assertTrue(rarityaxis.comparable(rarityaxis.ENTRIES[0], entry))

    def test_r2_holds_across_the_table(self):
        self.assertTrue(rarityaxis.every_entry_states_what_was_handed_over())

    def test_a_bound_and_a_value_are_never_both_reported(self):
        """ errorthreshold.py learned this the hard way. """
        named = {entry.name for entry in rarityaxis.ENTRIES}
        for bound in rarityaxis.BOUNDS:
            self.assertNotIn(bound[0], named)


class RefusalTest(unittest.TestCase):
    """ The negative ground case: the axis must refuse, and refuse ours too. """

    def test_the_axis_refused_something(self):
        self.assertTrue(rarityaxis.NEGATIVE_GROUND_CASE_FIRED)
        self.assertEqual(8, len(rarityaxis.REFUSALS))
        self.assertFalse(rarityaxis.F5_FIRED)

    def test_the_refusals_include_our_own_measurement(self):
        """ An axis that only refuses other people's numbers is not a check. """
        self.assertTrue(rarityaxis.THE_REFUSALS_INCLUDE_OUR_OWN_NUMBER)
        ours = [r for r in rarityaxis.REFUSALS if 'this repository' in r[0]]
        self.assertEqual(1, len(ours))
        self.assertIn('fitfraction', ours[0][3])

    def test_the_refusals_include_the_figure_we_rely_on_most(self):
        self.assertTrue(
            rarityaxis.THE_REFUSALS_INCLUDE_THE_FIGURE_THIS_PROJECT_RELIES_ON_MOST)
        axe = [r for r in rarityaxis.REFUSALS if 'Axe 2004' in r[0]]
        self.assertEqual(1, len(axe))
        self.assertIn(255.75, axe[0][1])

    def test_length_is_not_treated_as_rarity(self):
        """ Refuted with our own ablation, not by assertion. """
        self.assertAlmostEqual(6.5, 46 * 8 / 56.4, 1)
        self.assertEqual(6.5, rarityaxis.LENGTH_OVERSTATES_SPECIFICATION_FOLD)

    def test_no_refused_figure_appears_in_the_entries(self):
        named = {entry.name for entry in rarityaxis.ENTRIES}
        for refusal in rarityaxis.REFUSALS:
            self.assertNotIn(refusal[0], named)


class FindingTest(unittest.TestCase):
    """ The prose findings, checked against the constants they describe. """

    def test_the_predicted_falsifier_is_the_one_that_fired(self):
        self.assertEqual((rarityaxis.PREDICTED_FALSIFIER,),
                         rarityaxis.FALSIFIER_FIRED)
        self.assertTrue(rarityaxis.PREDICTION_HELD)

    def test_the_findings_lead_with_the_instrument_limit(self):
        first = rarityaxis.what_the_axis_shows()[0]
        self.assertIn('instrument runs out', first)
        self.assertIn('not predicted', first)

    def test_the_cost_to_this_project_is_stated(self):
        text = ' '.join(rarityaxis.this_cuts_against_us())
        self.assertIn('Axe 2004', text)
        self.assertIn('nothing that has ever been counted is out of reach',
                      text)

    def test_main_runs(self):
        rarityaxis.main()
