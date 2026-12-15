""" Tests for the information scale and the selection engine.

The engine is checked against the breeder's equation, the standard result of
quantitative genetics, before any rate measured on it is trusted.
"""

import math
import random
import unittest

from bitrate import engine, information


class TestScale(unittest.TestCase):

    def test_a_perfect_genome_holds_one_bit_per_site(self):
        self.assertAlmostEqual(200.0, information.Scale(200).bits(200))

    def test_a_random_genome_holds_about_one_bit(self):
        # Half of all sequences match at least half their sites.
        self.assertAlmostEqual(1.0, information.Scale(201).bits(101), places=6)

    def test_tail_counts_cover_the_whole_space(self):
        self.assertEqual(2 ** 12, information.tail_counts(12)[0])
        self.assertEqual(1, information.tail_counts(12)[12])

    def test_bits_rise_with_matches_and_interpolate(self):
        scale = information.Scale(100)
        self.assertLess(scale.bits(60), scale.bits(61))
        self.assertAlmostEqual((scale.bits(60) + scale.bits(61)) / 2, scale.bits(60.5))


class TestEngine(unittest.TestCase):

    def test_is_deterministic_for_a_seed(self):
        first = engine.run(200, 100, 0.5, 0.001, True, 20, seed=4)
        self.assertEqual(first, engine.run(200, 100, 0.5, 0.001, True, 20, seed=4))

    def test_no_selection_and_no_mutation_gains_nothing(self):
        history = engine.run(2000, 400, 1.0, 0.0, True, 30, seed=1)
        self.assertAlmostEqual(200.0, history[-1], delta=3.0)

    def test_mutation_without_selection_destroys_information(self):
        # Start perfect, switch selection off: matches decay toward half.
        rng = random.Random(0)
        population = [(1 << 400) - 1] * 300
        for _ in range(400):
            population = engine.breed(population, 300, 400, 0.01, False, rng)
        self.assertAlmostEqual(200.0, engine.mean_matches(population), delta=15.0)

    def test_first_generation_response_matches_the_breeders_equation(self):
        # R = i * sigma. Keeping the top half of a normal trait is intensity
        # i = sqrt(2/pi) = 0.798; sigma of matches in a random genome is
        # sqrt(length)/2. Clones inherit fully, so the response is i * sigma.
        length = 1000
        predicted = math.sqrt(2.0 / math.pi) * math.sqrt(length) / 2.0
        for sexual in (False, True):
            gains = []
            for seed in range(8):
                history = engine.run(4000, length, 0.5, 0.0, sexual, 1, seed=seed)
                gains.append(history[1] - history[0])
            simulated = sum(gains) / len(gains)
            self.assertLess(abs(simulated / predicted - 1.0), 0.05)


if __name__ == '__main__':
    unittest.main()
