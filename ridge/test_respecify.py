""" Tests for respecify.py: the arithmetic on a toy table, and the real counts. """
import contextlib
import io
import unittest

from ridge import fetch_restricted, respecify


def toy():
    """ :return: A tiny table: wild type, a switched variant, and the steps between. """
    data = {'DKE': (1.0, 0.2), 'ILK': (0.1, 1.0)}
    for path in respecify.shortest_paths('DKE', 'ILK'):
        for step in path[1:-1]:
            data[step] = (0.6, 0.5)
    return data


class TestArithmetic(unittest.TestCase):
    def test_distance_counts_differing_positions(self):
        self.assertEqual(respecify.distance('DKE', 'ILK'), 3)
        self.assertEqual(respecify.distance('DKE', 'DKE'), 0)
        self.assertEqual(respecify.distance('DKE', 'DLE'), 1)

    def test_three_changes_give_six_orders(self):
        paths = respecify.shortest_paths('DKE', 'ILK')
        self.assertEqual(len(paths), 6)
        self.assertEqual(len({tuple(p) for p in paths}), 6)
        for path in paths:
            self.assertEqual(path[0], 'DKE')
            self.assertEqual(path[-1], 'ILK')
            self.assertEqual(len(path), 4)

    def test_each_step_is_a_single_substitution(self):
        for path in respecify.shortest_paths('DKE', 'ILK'):
            for first, second in zip(path, path[1:]):
                self.assertEqual(respecify.distance(first, second), 1)

    def test_floor_is_the_worst_step_on_its_better_toxin(self):
        data = toy()
        path = respecify.shortest_paths('DKE', 'ILK')[0]
        self.assertAlmostEqual(respecify.path_floor(data, path), 0.6)

    def test_floor_is_none_when_a_step_is_unmeasured(self):
        data = toy()
        path = respecify.shortest_paths('DKE', 'ILK')[0]
        del data[path[1]]
        self.assertIsNone(respecify.path_floor(data, path))

    def test_specific_variants_are_found_and_counted_by_distance(self):
        data = toy()
        self.assertEqual(respecify.specific_for_e2(data), ['ILK'])
        self.assertEqual(respecify.distances_to_switch(data), {3: 1})

    def test_missing_counts_against_the_full_library(self):
        self.assertEqual(respecify.missing(toy()), 8000 - len(toy()))

    def test_both_requires_both_toxins(self):
        self.assertEqual(len(respecify.both(toy(), 0.5)), 6)


@unittest.skipUnless(fetch_restricted.present(fetch_restricted.LITE),
                     fetch_restricted.SKIP_REASON)
class TestRealData(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = respecify.load()

    def test_size(self):
        self.assertEqual(len(self.data), 7882)
        self.assertEqual(respecify.missing(self.data), 118)

    def test_wild_type_is_specific_for_its_cognate_toxin(self):
        cognate, other = self.data['DKE']
        self.assertEqual(cognate, 1.0)
        self.assertLess(other, 0.3)

    def test_switched_variant_is_specific_for_the_other_toxin(self):
        cognate, other = self.data['ILK']
        self.assertEqual(other, 1.0)
        self.assertLess(cognate, 0.2)

    def test_threshold_counts(self):
        self.assertEqual(len(respecify.functional(self.data, 0.2, 0)), 4845)
        self.assertEqual(len(respecify.functional(self.data, 0.2, 1)), 3029)

    def test_every_switch_needs_all_three_sites(self):
        self.assertEqual(respecify.distances_to_switch(self.data), {3: 167})

    def test_every_shortest_path_stays_functional_on_one_toxin(self):
        for path in respecify.shortest_paths('DKE', 'ILK'):
            self.assertGreaterEqual(respecify.path_floor(self.data, path), 0.7)


class TestMain(unittest.TestCase):
    @unittest.skipUnless(fetch_restricted.present(fetch_restricted.LITE),
                         fetch_restricted.SKIP_REASON)
    def test_main_runs(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(respecify.main(), 0)
        self.assertIn('first interface', out.getvalue())


if __name__ == '__main__':
    unittest.main()
