""" Tests for levels.py: functional information by level of organisation."""

import unittest

from bitrate import levels, scaling


class TestLevels(unittest.TestCase):
    """Where counting stops, and what that does to both sides of the argument."""

    def test_every_level_is_recorded_with_a_status_and_a_source(self):
        for level, value, status, note in levels.LEVELS:
            self.assertIn(status, (levels.MEASURED, levels.NO_ASSAY), level)
            self.assertGreater(len(note), 40, level)
            if status == levels.MEASURED:
                self.assertGreater(value, 0.0, level)
            else:
                self.assertIsNone(value, level)

    def test_measured_levels_are_listed_cheapest_first(self):
        values = [row[1] for row in levels.measured_levels()]
        self.assertEqual(values, sorted(values))

    def test_nothing_has_been_counted_above_the_library_ceiling(self):
        """The central finding: levels are ordered by assay reach, not by difficulty."""
        self.assertTrue(levels.all_measured_below_ceiling())
        _, dearest = levels.dearest_measured()
        self.assertLess(dearest, scaling.measurement_ceiling())

    def test_the_cheapest_measured_level_is_regulation(self):
        """Counter-intuitive and it counts against the argument being tested."""
        self.assertTrue(levels.cheapest_is_regulation())
        self.assertLess(levels.measured_levels()[0][1], 5.0)

    def test_the_levels_the_analogy_is_about_have_no_number(self):
        unmeasured = levels.unmeasured_levels()
        self.assertGreaterEqual(len(unmeasured), 3)
        for level, value, _, _ in unmeasured:
            self.assertIsNone(value, level)

    def test_promoter_cost_is_about_three_bits(self):
        """4 of 40 random sequences, read at source in Yona 2018."""
        promoter = levels.measured_levels()[0][1]
        self.assertAlmostEqual(promoter, 3.3, delta=0.3)
        self.assertIn('Yona', levels.LEVELS[0][3])

    def test_the_interface_row_records_the_targets_with_no_binder(self):
        """Nearly half of 96 targets were already past the measurable range."""
        note = [row[3] for row in levels.LEVELS if row[0] == 'an interface to a given target'][0]
        self.assertIn('42', note)

    def test_main_runs(self):
        self.assertEqual(levels.main(), 0)


if __name__ == '__main__':
    unittest.main()
