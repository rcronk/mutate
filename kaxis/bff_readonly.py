""" bff_readonly.py - slice 17: a control on the authors' Computational Life code.

Slice 16 found both traced first replicators were completed by another program's execution
writing into the tape. The harness joins two tapes, runs the first, and splits them back,
keeping everything either half has become. This slice asks whether that persisted write into
the PARTNER's tape is what the takeoff needs.

The control (bff_rerun_tools/readonly_partner.patch, built with -DREADONLY_PARTNER, one
added block in the authors' MutateAndRunPrograms): after the first tape runs, the second
half is restored to what it was before the run. The first program can still READ the
partner, can still write its own half, and mutation still hits both. Nothing else differs.
The authors' replicator test (CheckSelfRep, unmodified, full rule) still counts, so the
count is of tapes that WOULD replicate under the full rule: 'latent' replicators.

Five seeds (numbered 1-5 as in slice 16), 17,153 to 19,713 epochs each (2^30.1 to 2^30.3 pair
executions), against slice 16's 4 of 5 seeds with at least 100 replicators by epoch 5089.

Findings (n = 5 seeds each, one language):

  1. THE EXPLOSIVE TAKEOFF DID NOT HAPPEN. Normal rule: 4 of 5 seeds reached 1,000 or more
     replicators (at epochs 529 to 5137, peaks 2,109 to 9,545 of 131,072 tapes). Control: 0 of
     5 reached 1,000, peaks 11 to 154. One-sided exact test (all 4 'takeoffs' in the normal
     arm): p = 5/210 = 0.024. One control seed (1) drifted from about 30 (epoch 8,753) to 154 (epoch
     17,153) and crossed 100 at epoch 14,609: gradual, not the normal rule's jump from 35 to
     411 in 16 epochs.

  2. THIS IS NOT A PURE 2x SLOWDOWN. Only the first tape is updated per pair, so the control
     updates half as many tapes. A 2x slowdown puts the latest normal takeoff (epoch 5089)
     at about 10,200; seeds 2-5 ran to 19,377-19,713 epochs (about 1.9x that) with no
     takeoff. A 4x slowdown is not excluded for seeds 1 and 4.

  3. STRUCTURE STILL ACCUMULATES WITHOUT SPREADING. Counting tapes that match themselves at
     a shift of 8, 16 or 32 bytes in more than 90% of positions (my crude measure of a
     self-copying tandem repeat): 2 in the random initial soup; 73 to 766 per 131,072 in the
     control (checkpoints 4,096 and 8,192); 57 to 81 in the normal rule's seed 1 before its
     takeoff. So within-tape copying loops form from mutation and self-modification alone,
     more of them when nothing overwrites them. What the control removes is the spread.

What this does NOT show. It does not show the language alone cannot do it: the first
program can still copy the partner into its own half, and seed 1 drifted upward. It does
not say replication in chemistry needs a writable partner. It is one language and five
seeds per arm; the seed numbers match slice 16's but the trajectories do not (so arms
are not paired). The test is the authors'
full-rule test applied to evolved tapes, not a count of copies that spread. The point is
narrow: in this system the spread comes from the harness letting a running program leave
its write in another tape, which is a rule the designers chose, not a property of the
language alone.
"""

import math
import sys

TAPES = 131072
PAIRS_PER_EPOCH = TAPES // 2

# slice 16, normal rule: first logged epoch with >= 1000 replicators, and the peak count
NORMAL_PEAK = {1: 4859, 2: 2109, 3: 9545, 4: 3043, 5: 3}
NORMAL_1000 = {1: 4833, 2: 4881, 3: 529, 4: 5137}
NORMAL_LATEST_TAKEOFF_EPOCH = 5089   # >= 100 replicators (slice 16)

# control, read-only partner: epochs reached, peak count, and first epoch with >= 100
CONTROL = {
    1: {'epochs': 17153, 'peak': 154, 'first_100': 14609},
    2: {'epochs': 19665, 'peak': 22, 'first_100': None},
    3: {'epochs': 19713, 'peak': 11, 'first_100': None},
    4: {'epochs': 19489, 'peak': 61, 'first_100': None},
    5: {'epochs': 19377, 'peak': 29, 'first_100': None},
}

# tapes (of 131,072) with a shift-8/16/32 self-match above 90%:
# (count, distinct 16-byte heads)
PERIODIC = {
    'random initial soup': (2, 2),
    'control seed 1, epoch 4096': (561, 374),
    'control seed 2, epoch 4096': (129, 92),
    'control seed 3, epoch 4096': (309, 218),
    'control seed 4, epoch 4096': (766, 489),
    'control seed 5, epoch 4096': (73, 49),
    'normal seed 1, epoch 1024': (73, 54),
    'normal seed 1, epoch 4736': (57, 48),
}

SEED1_JUMP = ((16, 35, 4801), (16, 411, 4817))   # normal seed 1: (epochs, count after, at epoch)


def pair_executions(epoch):
    """ Pair executions up to `epoch`. """
    return epoch * PAIRS_PER_EPOCH


def execution_bits(epoch):
    """ log2 of the pair executions up to `epoch`. """
    return math.log2(pair_executions(epoch))


def takeoffs_normal():
    """ Number of normal-rule seeds that reached 1,000 replicators. """
    return len(NORMAL_1000)


def takeoffs_control(threshold=1000):
    """ Number of control seeds whose peak reached `threshold`. """
    return sum(1 for d in CONTROL.values() if d['peak'] >= threshold)


def fisher_one_sided(a_hits, a_n, b_hits, b_n):
    """ P(arm A has at least a_hits of the pooled hits), hypergeometric. """
    total, hits = a_n + b_n, a_hits + b_hits
    return sum(math.comb(a_n, k) * math.comb(b_n, hits - k)
               for k in range(a_hits, min(a_n, hits) + 1)) / math.comb(total, hits)


def slowdown_horizon(factor):
    """ Epoch of the latest normal takeoff if the control were `factor`x slower. """
    return factor * NORMAL_LATEST_TAKEOFF_EPOCH


def fraction_slowdown_covered(seed, factor=2):
    """ Control epochs reached for `seed`, as a multiple of the factor-slowed latest takeoff. """
    return CONTROL[seed]['epochs'] / slowdown_horizon(factor)


def main():
    """ Print the findings. """
    out = sys.stdout
    out.write('Computational Life control: partner tape read-only (writes discarded)\n\n')
    out.write('1. Seeds reaching 1,000 replicators: normal '
              f'{takeoffs_normal()} of 5, control {takeoffs_control()} of 5; '
              f'one-sided p = {fisher_one_sided(4, 5, 0, 5):.3f}\n')
    for seed, d in sorted(CONTROL.items()):
        out.write(f'   control seed {seed}: {d["epochs"]:,} epochs '
                  f'(2^{execution_bits(d["epochs"]):.1f} executions), peak {d["peak"]}, '
                  f'first >= 100: {d["first_100"]}\n')
    out.write('2. Slowdown check: latest normal takeoff epoch '
              f'{NORMAL_LATEST_TAKEOFF_EPOCH}; at 2x = {slowdown_horizon(2):,}; '
              'control seeds 2-5 reached '
              f'{min(fraction_slowdown_covered(s) for s in (2, 3, 4, 5)):.2f}x to '
              f'{max(fraction_slowdown_covered(s) for s in (2, 3, 4, 5)):.2f}x of that\n')
    out.write('3. Self-matching tandem-repeat tapes per 131,072:\n')
    for name, (n, heads) in PERIODIC.items():
        out.write(f'   {name}: {n} ({heads} distinct heads)\n')
    out.write('Limits: one language, 5 seeds per arm, full-rule test on evolved tapes, '
              'reads from the partner still allowed.\n')


if __name__ == '__main__':
    main()
