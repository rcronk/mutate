""" Tests for indirect-path reachability and its run on the real landscapes. """

import unittest

from ridge import gb1, indirect, indirect_experiment, trpb


class TestGeneticCode(unittest.TestCase):

    def test_single_letter_neighbours_match_the_standard_code(self):
        self.assertEqual('CGLRS', indirect.SINGLE_NUCLEOTIDE['W'])
        self.assertEqual('IKLRTV', indirect.SINGLE_NUCLEOTIDE['M'])

    def test_neighbourhood_is_symmetric_and_excludes_self(self):
        for amino, others in indirect.SINGLE_NUCLEOTIDE.items():
            self.assertNotIn(amino, others)
            for other in others:
                self.assertIn(amino, indirect.SINGLE_NUCLEOTIDE[other])

    def test_any_amino_acid_is_the_other_nineteen(self):
        self.assertEqual(19, len(indirect.ANY_AMINO_ACID['A']))


class TestReachable(unittest.TestCase):

    # Two sites. Both direct paths AA->CA->CC and AA->AC->CC dip, but the
    # detour AA->AD->CD->CC never loses fitness.
    VALUES = {'AA': 1.0, 'CA': 0.5, 'AC': 0.5, 'CC': 3.0, 'AD': 1.0, 'CD': 2.0}

    def test_a_detour_reaches_a_target_no_direct_path_can(self):
        steps = indirect.reachable(self.VALUES, 'AA')
        self.assertEqual(3, steps['CC'])
        self.assertNotIn('CA', steps)

    def test_strict_refuses_a_flat_step(self):
        self.assertEqual({'AA': 0}, indirect.reachable(self.VALUES, 'AA', strict=True))

    def test_the_step_rule_limits_which_detours_exist(self):
        # A to D is one DNA letter (GCN to GAY), so AD is still reached. A to C
        # needs two letters, so CD and the target beyond it are cut off.
        steps = indirect.reachable(self.VALUES, 'AA', moves=indirect.SINGLE_NUCLEOTIDE)
        self.assertIn('AD', steps)
        self.assertNotIn('CC', steps)

    def test_allowed_set_replaces_the_fitness_rule(self):
        steps = indirect.reachable(self.VALUES, 'AA', allowed={'CA', 'CC'})
        self.assertEqual(2, steps['CC'])

    def test_unmeasured_variants_are_impassable(self):
        values = {'AA': 1.0, 'CC': 2.0}
        self.assertEqual({'AA': 0}, indirect.reachable(values, 'AA'))


class TestRealLandscapes(unittest.TestCase):

    def test_gb1_detours_open_valleys_but_not_most_of_them_by_single_letters(self):
        rows = indirect_experiment.by_distance(
            gb1.load_gb1_landscape(indirect_experiment.GB1_DATA))
        four = rows[4]
        self.assertEqual(2079, four['direct_targets'])
        self.assertAlmostEqual(0.12, four['direct'] / 2079, places=2)
        self.assertAlmostEqual(0.53, four['direct_any'] / 2079, places=2)
        self.assertAlmostEqual(0.16, four['direct_nucleotide'] / 2079, places=2)
        self.assertLessEqual(four['direct_one_letter'], four['direct'])

    def test_trpb_peak_with_no_direct_path_is_reached_by_a_detour(self):
        land = trpb.load_trpb_landscape(indirect_experiment.TRPB_DATA)
        peak = indirect_experiment.global_peak(land)
        self.assertEqual('AIKG', peak['peak'])
        self.assertEqual(5, peak['nucleotide_steps'])
        self.assertEqual(5, peak['strict_steps'])

    def test_steroid_new_function_is_reachable_without_a_dead_step(self):
        new = indirect_experiment.steroid_new_function()
        self.assertEqual(59, new['any_reached'])
        self.assertEqual(51, new['nucleotide_reached'])


if __name__ == '__main__':
    unittest.main()
