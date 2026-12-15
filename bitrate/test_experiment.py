""" Tests for the rate measurement and the budget arithmetic. """

import unittest

from bitrate import budget, experiment, information


class TestSummarise(unittest.TestCase):

    def test_reads_peak_rate_and_plateau_from_a_known_history(self):
        scale = information.Scale(100)
        history = [50.0] * 5 + [50.0 + step for step in range(1, 31)] + [80.0] * 200
        peak, held, climbing = experiment.summarise(history, scale)
        best = max((scale.bits(m + 10) - scale.bits(m)) / 10 for m in range(50, 71))
        self.assertAlmostEqual(best, peak, places=6)
        self.assertAlmostEqual(scale.bits(80) - scale.bits(50), held, places=6)
        self.assertFalse(climbing)


class TestMeasure(unittest.TestCase):

    def test_asexual_rate_is_near_one_selection_choice(self):
        # Keeping half is a one-bit choice; clones gain about that per generation.
        peak, _, _ = experiment.measure(0.5, 0.1, False, pop_size=500, length=400,
                                        generations=300)
        self.assertGreater(peak, 0.5)
        self.assertLess(peak, 2.0)

    def test_recombination_widens_the_pipe_several_fold(self):
        settings = {'pop_size': 500, 'length': 400, 'generations': 300}
        asexual, _, _ = experiment.measure(0.5, 0.1, False, **settings)
        sexual, _, _ = experiment.measure(0.5, 0.1, True, **settings)
        self.assertGreater(sexual, 4.0 * asexual)

    def test_heavier_mutation_lowers_what_can_be_held(self):
        settings = {'pop_size': 500, 'length': 400, 'generations': 600}
        _, light, _ = experiment.measure(0.5, 1.0, False, **settings)
        _, heavy, _ = experiment.measure(0.5, 5.0, False, **settings)
        self.assertLess(heavy, 0.6 * light)


class TestBudget(unittest.TestCase):

    def test_required_bits_is_two_per_base(self):
        self.assertEqual(200.0, budget.required_bits(100))

    def test_bacteria_fit_and_the_human_split_row_is_tight_under_worden(self):
        table = {name: (worden, mackay) for name, _, _, worden, mackay in budget.rows()}
        self.assertGreater(table['bacterium, 1 generation/100 days'][0], 1.0)
        self.assertIsNone(table['bacterium, 1 generation/100 days'][1])
        worden, mackay = table['human lineage since the chimpanzee split']
        self.assertLess(worden, 1.0)
        self.assertGreater(mackay, 1.0)


if __name__ == '__main__':
    unittest.main()
