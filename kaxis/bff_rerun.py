""" bff_rerun.py - the gradient audit, re-run: the authors' own Computational Life code.

Slice 16. Slice 13 audited the Computational Life paper (Agueera y Arcas et al., 2024) at
source and concluded that its replicators are not a blind jump but a ratchet. This slice
RUNS the authors' code (github.com/paradigms-of-intelligence/cubff, BFF with heads, 131,072
tapes of 64 bytes, their defaults) and looks at the first replicator in each run. Build,
patches and analysis tools: kaxis/bff_rerun_tools/ (README.md has the two disclosed changes
to the authors' code: std::thread in place of OpenMP, brotli stubbed). Runs are deterministic
for a seed, which is what lets a run be resumed from a checkpoint and watched epoch by epoch.

What a 'replicator' means here. The authors' own test (CheckSelfRep) runs a program against
random noise through 5 generations and scores 0 to 64, the number of bytes that persist and
are reproduced. Their counter treats a score of 5 or more as a self-replicator
(kSelfrepThreshold = 5). Nothing below is my definition.

Five findings, all measured here, n = 5 seeds and two traced first replicators. Small samples.

  1. THE FIRST REPLICATOR APPEARS FULLY FORMED, NOT AS A GRADED SERIES. In seed 3 no tape
     scored above 1 in any of the 10 checkpoints examined between epoch 1 and 481, then two
     scored 43 at epoch 497. In seed 1, in the 4 checkpoints examined (epochs 2049, 4609,
     4784, and the soup at 4785) no more than two tapes scored 1 to 4 and none scored higher
     than 1, until one scored 61 at epoch 4785. So there is no visible
     run of partial replicators; this is the opposite of the picture where copying improves
     bit by bit once it exists.

  2. THE STEP WAS TAKEN BY ANOTHER PROGRAM EXECUTING OVER IT. Seed 3: a 46-byte replicator
     body, 53 bytes unlike its slot's previous content, was written in one interaction by
     running a pair of tapes that each scored 0 (neither is a replicator). Seed 1: the slot
     had gathered 5 of the replicator's 6 critical bytes over about 50 epochs (3 at epoch
     4736, 4 at 4750, 5 at 4760), and the sixth arrived in one interaction: exactly one
     partner tape, run before it, reproduces the new content. In both, code written by an
     ordinary executing program completes a replicator. Two cases, not a rate.

  3. THE REPLICATOR'S EXACT SPECIFICATION IS FAR ABOVE THE EXECUTIONS THAT FOUND IT.
     Replacing each byte by each of the 255 others and rerunning the authors' test:
     seed 3, 56.4 bits specified (head-start bytes 7 bits each, five command bytes 8 bits
     each); seed 1, 49.5 bits. Both are approximations: positions are treated as
     independent, and only single-byte changes are tried. The executions up to the first
     replicator are 2^25.0 (seed 3) and 2^28.2 (seed 1). If replicators were found by
     blind sampling at these densities, there would have to be about 2^21 to 2^31 of them
     (my arithmetic, the same identity as the Avida census). The cheaper explanation is
     finding 2: execution writes structure.

  4. THE PRICE OF ANY FIRST REPLICATOR IN THIS LANGUAGE IS ABOUT 25 TO 28 BITS OF EXECUTIONS,
     AND IT IS NOT A BLIND DRAW FROM RANDOM TAPES. Takeoff (100 or more tapes) at epochs 513,
     4817, 4865, 5089 in four seeds, which at 65,536 pairs per epoch is 2^25.0 to 2^28.3
     executions; the fifth seed had none in 13,000 epochs (2^29.7 and counting).
     Drawing 3e8 random pairs from the random initial soup produced no replicator that
     scored 5 or more (a necessary-condition prefilter: loop and copy commands present),
     and the same from the evolved seed-3 soup at epoch 494 gave one weak output (score 11).
     At these sample sizes the soups cannot be told apart from the dynamics' own rate.
     So this slice does NOT show that the evolved soup is better at making replicators than
     random draws; it shows both are around 1 in 3e8.

  5. THE PAPER'S OWN FREQUENCY IS NOT REPRODUCED. The paper reports state transitions in 40%
     of runs within 16k epochs at the default mutation rate. Here 4 of 5 seeds took off by
     epoch 5089 and 1 had not by 13,000. With n = 5 and a true rate of 40%, 4 or more of 5
     has probability 0.087, so this is a tension, not a refutation. The criteria differ
     (theirs is a drop in compressed size, mine is the authors' own replicator count).
     CORRECTED 2027-01-02: this finding also offered a differing step limit as an
     explanation - "code default 32768; my pair evaluations used 8192" - and that was
     wrong. The 32,768 is the --run_steps flag, which reaches only the interactive
     one-program runner. The soup's own per-pair execution is a hardcoded 8 * 1024
     (common_language.h), the same as `an` uses, so the two MATCH and this explanation
     of the tension evaporates. The differing criteria stand; the step limit does not.
     Found while reading the same file for nocopy.py.

What this does NOT show. It does not price a replicator in chemistry. It measures a CPU
language with copy heads whose loop and increment commands can write a neighbour's tape.
Both first-replicator traces involve another program writing into the tape, which is
the harness's design (two tapes joined and executed). It does not identify which
precursor commands are the 'pre-replicator'; two traces are too few for that.
"""

import math
import sys

TAPES = 131072
TAPE_BYTES = 64
PAIRS_PER_EPOCH = TAPES // 2
SELFREP_THRESHOLD = 5            # kSelfrepThreshold in the authors' common.h
PAPER_TRANSITION_FRACTION = 0.40  # paper, 16k epochs, default mutation rate
EPOCHS_PAPER_RUN = 16384

# seed -> (first tape scoring >= 5 seen at this logged epoch, epoch with >= 100 such tapes)
TAKEOFF = {
    1: (4785, 4817),
    2: (4849, 4865),   # 20 tapes at first sight, so onset is within the 16 epochs before
    3: (497, 513),     # rerun at one-epoch resolution: first at 496
    4: (3137, 5089),   # a single tape at 3137 was lost; sustained from 5041 (7 tapes)
}
NO_TAKEOFF_SEED = 5
NO_TAKEOFF_EPOCHS = 13000   # seed 5 logged past this with at most 3 such tapes

# Ablation of the first replicator (authors' CheckSelfRep, every byte x 255 substitutions).
FIRST_REPLICATOR = {
    3: {'score': 43, 'specified_bits': 56.4, 'critical_bytes': 7, 'body_bytes': 46},
    1: {'score': 61, 'specified_bits': 49.5, 'critical_bytes': 6, 'body_bytes': 46},
}
# Critical bytes matched by seed 1's slot over time (epoch, matched of 6).
SEED1_ACCUMULATION = ((0, 0), (2944, 1), (4352, 1), (4736, 3), (4750, 4), (4760, 5), (4784, 6))

# Random-pair sampling of replicator formation.
RATE_SAMPLES = {
    'random initial soup': (299997674, 0),
    'seed 3 soup at epoch 494': (299997774, 1),
}

PUBLISHED = {
    'threshold': (5, 'constexpr int kSelfrepThreshold = 5;', "authors' common.h"),
    'forty': (0.40, 'there is a 40% chance of observing it within 16k steps with our default '
              '0.024% mutation rate', 'Computational Life, mutation-rate ablation'),
}


def pair_executions(epoch):
    """ Pair executions up to `epoch` at N/2 pairs per epoch. """
    return epoch * PAIRS_PER_EPOCH


def execution_bits(epoch):
    """ log2 of the pair executions up to `epoch`. """
    return math.log2(pair_executions(epoch))


def specification_gap_bits(seed):
    """ Specified bits of the traced replicator minus the bits of executions that found it. """
    return FIRST_REPLICATOR[seed]['specified_bits'] - execution_bits(TAKEOFF[seed][0])


def implied_replicators_bits(seed):
    """ If blind sampling found it: log2 of how many equivalent replicators that would need. """
    return specification_gap_bits(seed)


def upper_rate(samples, hits):
    """ Rule-of-three style upper rate for zero hits; otherwise the observed rate. """
    return 3.0 / samples if hits == 0 else hits / samples


def prob_at_least(k, n, p):
    """ P(X >= k) for X ~ Binomial(n, p). """
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))


def main():
    """ Print the findings. """
    out = sys.stdout
    out.write("Computational Life re-run with the authors' code (BFF, heads), audited\n\n")
    out.write('1. Takeoff (>= 100 tapes) epoch and bits of pair executions, by seed:\n')
    for seed, (first, takeoff) in sorted(TAKEOFF.items()):
        out.write(f'   seed {seed}: first seen {first}, takeoff {takeoff} '
                  f'= 2^{execution_bits(takeoff):.1f} executions\n')
    out.write(f'   seed {NO_TAKEOFF_SEED}: none through epoch {NO_TAKEOFF_EPOCHS:,} '
              f'(> 2^{execution_bits(NO_TAKEOFF_EPOCHS):.1f})\n')
    out.write('2. First replicator, exact specification vs executions that found it:\n')
    for seed, d in sorted(FIRST_REPLICATOR.items()):
        out.write(f'   seed {seed}: {d["specified_bits"]} bits specified, '
                  f'2^{execution_bits(TAKEOFF[seed][0]):.1f} executions; '
                  f'gap {specification_gap_bits(seed):.1f} bits\n')
    out.write('   seed 3: written in one interaction by two tapes that each score 0\n')
    out.write('   seed 1: critical bytes by epoch (epoch, of 6): '
              f'{SEED1_ACCUMULATION}\n')
    out.write('3. Random pairs from a fixed soup:\n')
    for name, (n, hits) in RATE_SAMPLES.items():
        out.write(f'   {name}: {hits} in {n:,} (rate <= {upper_rate(n, hits):.1e})\n')
    out.write(f'4. Paper: {PAPER_TRANSITION_FRACTION:.0%} of runs in {EPOCHS_PAPER_RUN:,} epochs; '
              f'here 4 of 5 by epoch 5089; P(>=4 of 5 | 40%) = '
              f'{prob_at_least(4, 5, PAPER_TRANSITION_FRACTION):.3f}\n')
    out.write('Limits: n = 5 seeds, two traces; one CPU language; no chemistry.\n')


if __name__ == '__main__':
    main()
