""" bff_partial.py - slice 18: how much of the partner's tape must be writable.

Slice 17 discarded every write into the partner's tape. This slice keeps the writes to its
first N bytes (of 64) and discards the rest (bff_rerun_tools/partial_write.patch,
-DPARTNER_WRITE_BYTES=N). With N = 64 the patched build reproduced the normal rule's seed 3
log exactly. N = 0 is slice 17's control, N = 64 is slice 16's normal rule.

'Takeoff' is the authors' replicator test counting 1,000 or more of 131,072 tapes. Runs for
N = 16, 32, 48 were followed to takeoff or 10,001 epochs. The arithmetic below treats a
run that did not take off as censored at its last epoch.

Findings (5 seeds per N, one language):

  1. TAKEOFFS RISE WITH N. N = 0, 16, 32, 48, 64 gave 0, 0, 2, 5, 4 takeoffs of 5. An exact
     permutation test for trend gives p = 7.6e-05.
  2. THE RATE PER EPOCH, constant-rate model, takeoffs / epochs exposed: see main(). N = 48
     is not slower than N = 64 (5 of 5 against 4 of 5); five seeds cannot separate them.
  3. A ZERO IS A BOUND, NOT ZERO. No takeoff at N = 0 means a rate below about 3.9e-05 per
     epoch (95%, two-sided), and at N = 16 below about 7.4e-05.

Limits: five seeds per arm, one language, and a constant takeoff rate, which is an
approximation (no run can take off in its first epochs). N counts from the start of the
partner tape, so it is where writes land as well as how many. Nothing here is chemistry.
"""

import itertools
import math
import sys

from kaxis import bff_readonly as ro

SEEDS = 5
THRESHOLD = 1000

# last epoch logged; True if the run reached THRESHOLD there
RUNS = {
    16: ((10001, False),) * 5,
    32: ((10001, False), (10001, False), (4353, True), (10001, False), (3793, True)),
    48: ((209, True), (3249, True), (977, True), (3281, True), (3777, True)),
}
RUNS[0] = tuple((ro.CONTROL[s]['epochs'], False) for s in range(1, 6))
RUNS[64] = tuple((ro.NORMAL_1000[s], True) for s in range(1, 5)) + ((14497, False),)


def takeoffs(n_bytes):
    """ Number of seeds that took off. """
    return sum(hit for _, hit in RUNS[n_bytes])


def exposure(n_bytes):
    """ Total epochs run before takeoff or censoring. """
    return sum(epochs for epochs, _ in RUNS[n_bytes])


def rate(n_bytes):
    """ Maximum-likelihood takeoff rate per epoch under a constant rate. """
    return takeoffs(n_bytes) / exposure(n_bytes)


def poisson_cdf(k, mean):
    """ P(X <= k) for X ~ Poisson(mean). """
    return sum(math.exp(-mean) * mean ** i / math.factorial(i) for i in range(k + 1))


def _mean_where_cdf_equals(k, target):
    low, high = 0.0, 100.0
    for _ in range(200):
        mid = (low + high) / 2
        if poisson_cdf(k, mid) > target:
            low = mid
        else:
            high = mid
    return low


def rate_interval(n_bytes, alpha=0.05):
    """ Exact two-sided Poisson interval for the takeoff rate per epoch. """
    k, total = takeoffs(n_bytes), exposure(n_bytes)
    lower = _mean_where_cdf_equals(k - 1, 1 - alpha / 2) if k else 0.0
    upper = _mean_where_cdf_equals(k, alpha / 2)
    return lower / total, upper / total


def trend_p_value():
    """ One-sided exact permutation test: takeoffs increase with N.

    Statistic: sum of N over the runs that took off. Null: the takeoffs are spread over
    all runs at random.
    """
    scores = sorted(RUNS)
    total_hits = sum(takeoffs(n) for n in scores)
    observed = sum(n * takeoffs(n) for n in scores)
    weight = 0
    for hits in itertools.product(range(SEEDS + 1), repeat=len(scores)):
        if sum(hits) == total_hits and sum(n * h for n, h in zip(scores, hits)) >= observed:
            weight += math.prod(math.comb(SEEDS, h) for h in hits)
    return weight / math.comb(SEEDS * len(scores), total_hits)


def main():
    """ Print the findings. """
    out = sys.stdout
    out.write('Computational Life: writes into the partner kept only for its first N bytes\n\n')
    out.write(f'{"N":>3} {"takeoffs":>8} {"epochs":>8} {"rate/epoch":>11}  95% interval\n')
    for n_bytes in sorted(RUNS):
        low, high = rate_interval(n_bytes)
        out.write(f'{n_bytes:>3} {takeoffs(n_bytes):>6}/5 {exposure(n_bytes):>8,} '
                  f'{rate(n_bytes):>11.1e}  {low:.1e} to {high:.1e}\n')
    out.write(f'\nTrend with N, exact one-sided p = {trend_p_value():.1e}\n')
    out.write('Limits: 5 seeds per arm, one language, constant-rate model, no chemistry.\n')


if __name__ == '__main__':
    main()
