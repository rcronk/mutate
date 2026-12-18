""" Tests for binderdensity.py: the counts add up and the bounds are honest. """

import contextlib
import io
import unittest

from bitrate import binderdensity as bd


class TestCounts(unittest.TestCase):
    def test_categories_cover_the_panel(self):
        self.assertEqual(bd.targets_total(), bd.PANEL)

    def test_hits_at_1e8_match_the_papers_49(self):
        self.assertEqual(bd.hit_at_1e8(), bd.SCAFFOLD_HITS_AT_1E8)

    def test_half_the_targets_are_above_1e8(self):
        self.assertAlmostEqual(bd.fraction_above(1e-8), 49 / 96)

    def test_fraction_above_is_monotone(self):
        self.assertLessEqual(bd.fraction_above(1e-6), bd.fraction_above(1e-8))
        self.assertLessEqual(bd.fraction_above(1e-8), bd.fraction_above(1e-10))


class TestBounds(unittest.TestCase):
    def test_bits(self):
        self.assertAlmostEqual(bd.bits(0.5), 1.0)
        self.assertAlmostEqual(bd.bits(2.0 ** -20), 20.0)

    def test_undetectable_has_only_a_ceiling(self):
        undetectable = bd.CATEGORIES[-1]
        self.assertIsNone(bd.density_floor(undetectable))
        self.assertEqual(bd.density_ceiling(undetectable), 1e-10)

    def test_high_has_only_a_floor(self):
        high = bd.CATEGORIES[0]
        self.assertIsNone(bd.density_ceiling(high))
        self.assertEqual(bd.density_floor(high), 1e-6)

    def test_rule_of_three(self):
        self.assertAlmostEqual(bd.rule_of_three(1e10), 3e-10)

    def test_floor_never_exceeds_ceiling_where_both_exist(self):
        for c in bd.CATEGORIES:
            floor, ceiling = bd.density_floor(c), bd.density_ceiling(c)
            if floor is not None and ceiling is not None:
                self.assertLess(floor, ceiling)

    def test_every_measured_density_is_far_inside_the_blind_jump_limit(self):
        limit = bd.jump_limit(bd.CELLS_EVER[0])
        for c in bd.CATEGORIES:
            for density in (bd.density_floor(c), bd.density_ceiling(c)):
                if density is not None:
                    self.assertLess(bd.bits(density), limit / 2)


class TestMain(unittest.TestCase):
    def test_main_states_what_it_leaves_out(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(bd.main(), 0)
        self.assertIn('do not price a first interface', out.getvalue())


if __name__ == '__main__':
    unittest.main()
