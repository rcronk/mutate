""" Tests for minimal_cell.py. """

import unittest

from bitrate import minimal_cell


class TestMinimalCell(unittest.TestCase):

    def test_census_counts_as_published(self):
        cells = {cell.name: cell for cell in minimal_cell.load()}
        self.assertEqual(452, cells['JCVI-syn3A'].proteins)
        self.assertEqual(91, cells['JCVI-syn3A'].unknown)
        self.assertEqual(271 + 113, cells['JCVI-syn3A essential or quasi-essential'].proteins)
        self.assertEqual(30 + 32, cells['JCVI-syn3A essential or quasi-essential'].unknown)
        self.assertIsNone(cells['Universal ancestor (conservative)'].unknown)

    def test_unknown_never_exceeds_total(self):
        for cell in minimal_cell.load():
            if cell.unknown is not None:
                self.assertLess(cell.unknown, cell.proteins)

    def test_stages_round_up(self):
        self.assertEqual(128, minimal_cell.stages(384, 3))
        self.assertEqual(129, minimal_cell.stages(385, 3))
        self.assertIsNone(minimal_cell.stages(384, 0))

    def test_years_per_stage(self):
        self.assertAlmostEqual(1e6, minimal_cell.years_per_stage(300, 3, 1e8))
        self.assertIsNone(minimal_cell.years_per_stage(300, 0, 1e8))

    def test_main_runs(self):
        self.assertEqual(0, minimal_cell.main())


if __name__ == '__main__':
    unittest.main()
