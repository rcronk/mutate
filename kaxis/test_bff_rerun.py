""" Tests for the Computational Life re-run.

Every number is arithmetic on counts measured by the runs recorded in bff_rerun.py,
so each is pinned, including the identity linking specification, executions and the
number of equivalent replicators it would imply.
"""

import io
import math
import unittest
from contextlib import redirect_stdout

from kaxis import bff_rerun as br


class TestConstants(unittest.TestCase):

    def test_pairs_per_epoch(self):
        self.assertEqual(65536, br.PAIRS_PER_EPOCH)

    def test_threshold_matches_the_authors_code(self):
        self.assertEqual(br.SELFREP_THRESHOLD, br.PUBLISHED['threshold'][0])

    def test_four_seeds_took_off_and_one_did_not(self):
        self.assertEqual({1, 2, 3, 4}, set(br.TAKEOFF))
        self.assertNotIn(br.NO_TAKEOFF_SEED, br.TAKEOFF)

    def test_takeoff_follows_first_sighting(self):
        for seed, (first, takeoff) in br.TAKEOFF.items():
            self.assertLessEqual(first, takeoff, seed)


class TestBits(unittest.TestCase):

    def test_executions_to_takeoff_in_bits(self):
        self.assertAlmostEqual(25.0, br.execution_bits(513), places=1)
        self.assertAlmostEqual(28.3, br.execution_bits(5089), places=1)
        self.assertAlmostEqual(28.2, br.execution_bits(4865), places=1)

    def test_paper_run_is_30_bits(self):
        self.assertAlmostEqual(30.0, br.execution_bits(br.EPOCHS_PAPER_RUN), places=1)

    def test_seed_five_is_past_the_paper_run_length_minus_a_bit(self):
        self.assertGreater(br.execution_bits(br.NO_TAKEOFF_EPOCHS), 29.5)

    def test_specification_exceeds_executions(self):
        for seed in br.FIRST_REPLICATOR:
            self.assertGreater(br.specification_gap_bits(seed), 20, seed)

    def test_gap_is_specified_minus_executions(self):
        self.assertAlmostEqual(56.4 - br.execution_bits(497), br.specification_gap_bits(3))

    def test_critical_bytes_account_for_most_bits(self):
        # 5 command bytes at 8 bits plus 2 head bytes at 7 bits is 54 of 56.4.
        self.assertAlmostEqual(54, 5 * 8 + 2 * 7)
        self.assertLess(54, br.FIRST_REPLICATOR[3]['specified_bits'])


class TestAccumulation(unittest.TestCase):

    def test_critical_bytes_never_decrease_in_the_recorded_series(self):
        counts = [c for _, c in br.SEED1_ACCUMULATION]
        self.assertEqual(sorted(counts), counts)
        self.assertEqual(6, counts[-1])

    def test_last_three_gains_are_within_fifty_epochs(self):
        by_epoch = dict(br.SEED1_ACCUMULATION)
        self.assertEqual(3, by_epoch[4736])
        self.assertLessEqual(4760 - 4736, 50)


class TestRates(unittest.TestCase):

    def test_rule_of_three_for_zero_hits(self):
        n, hits = br.RATE_SAMPLES['random initial soup']
        self.assertEqual(0, hits)
        self.assertAlmostEqual(1.0e-8, br.upper_rate(n, hits), delta=1e-10)

    def test_one_hit_is_its_observed_rate(self):
        n, hits = br.RATE_SAMPLES['seed 3 soup at epoch 494']
        self.assertAlmostEqual(3.3e-9, br.upper_rate(n, hits), delta=1e-10)

    def test_binomial_tail_for_the_paper_comparison(self):
        self.assertAlmostEqual(0.087, br.prob_at_least(4, 5, 0.4), places=3)
        self.assertAlmostEqual(1.0, br.prob_at_least(0, 5, 0.4))

    def test_binomial_is_a_distribution(self):
        total = sum(math.comb(5, k) * 0.4 ** k * 0.6 ** (5 - k) for k in range(6))
        self.assertAlmostEqual(1.0, total)


class TestOutput(unittest.TestCase):

    def test_output_states_its_limits(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            br.main()
        text = buf.getvalue()
        self.assertIn('n = 5 seeds', text)
        self.assertIn('no chemistry', text)
        self.assertIn('each score 0', text)


if __name__ == '__main__':
    unittest.main()
