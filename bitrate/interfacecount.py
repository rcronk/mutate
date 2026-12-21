""" interfacecount.py - several bindings at once, from the counts in binderdensity.py.

machine.py used assumed interface costs. This module does the same bookkeeping with the
one set of counts the project holds: of 96 targets, 22 gave hits at 1e6 variants, 49 by
1e8, 54 by 1e10, and 42 gave none at 1e10 (bioRxiv preprint, NOT peer reviewed; the
scaffold fold, randomized positions, targets and readout were all supplied).

Two different questions, for k bindings on k targets drawn independently of each other:

  joint cost   if no binding is useful until all k are present, their bits add, so at most
               floor(limit / bits) can arrive together.
  coverage     the chance that all k targets are among those that gave any hit within a
               sampling budget: f ** k, where f is the fraction of targets that did.

Neither is a probability that a machine evolves. Independence is assumed. 'No hits' is a
result for this scaffold and budget, not impossibility. If each binding is useful alone,
the trials add instead of the bits, and neither product applies.

Run: python3 -m bitrate.interfacecount
"""

import math
import sys

from bitrate import binderdensity as bd
from bitrate import threshold

BUDGETS = (1e6, 1e8, 1e10)
PARTS = (1, 3, 6, 12, 24)


def targets_hit(budget):
    """ Targets with hits at this many variants. """
    return sum(c.targets for c in bd.CATEGORIES
               if c.sampled_hit is not None and c.sampled_hit <= budget)


def wilson_interval(hits, trials, z=1.96):
    """ 95% Wilson interval for a fraction. """
    p = hits / trials
    denom = 1 + z * z / trials
    centre = (p + z * z / (2 * trials)) / denom
    half = z * math.sqrt(p * (1 - p) / trials + z * z / (4 * trials * trials)) / denom
    return centre - half, centre + half


def coverage(budget, k):
    """ (estimate, low, high) that all k targets are hit within the budget. """
    hits, total = targets_hit(budget), bd.targets_total()
    low, high = wilson_interval(hits, total)
    return (hits / total) ** k, low ** k, high ** k


def bindings_at_once(budget, limit_bits):
    """ Bindings, each as rare as one in `budget`, that fit inside limit_bits together. """
    return int(limit_bits // math.log2(budget))


def main():
    """ Print the two tables. """
    out = sys.stdout
    limit = threshold.jump_limit(threshold.CELLS_EVER[0])
    out.write(f'Blind-jump limit used: {limit:.0f} bits\n\n')
    out.write('Joint cost (all must appear together):\n')
    for budget in BUDGETS:
        out.write(f'  one in {budget:.0e} = {math.log2(budget):.1f} bits each: '
                  f'at most {bindings_at_once(budget, limit)} together\n')
    out.write('\nCoverage: all k targets hit within the budget (95% interval)\n')
    for budget in BUDGETS:
        out.write(f'  budget {budget:.0e} ({targets_hit(budget)} of {bd.targets_total()})\n')
        for k in PARTS:
            est, low, high = coverage(budget, k)
            out.write(f'    k={k:<3} {est:.1e}  ({low:.1e} to {high:.1e})\n')
    out.write('\nSupplied by the experimenters: fold, positions, targets, readout.\n')


if __name__ == '__main__':
    main()
