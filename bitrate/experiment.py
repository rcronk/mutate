""" experiment.py - the measured width of the selection pipe.

For each setting, a population starts with zero information and evolves on the
easiest possible landscape (see engine.py). Two numbers are read off:

  - PEAK RATE: the fastest the genome gained information, in bits per
    generation (best average over a 10-generation window).
  - HELD: the information the genome ends up holding once mutation and
    selection balance, in bits, out of `length` possible.

The reference line is log2(1/survive_fraction), the information in one act of
selection: picking the best 1/S of a population is a choice worth log2(S) bits.
Worden (1995) argued that this caps the gain per generation. MacKay (2003)
argued recombination beats it. The table reports which the engine shows.

Run: python -m bitrate.experiment
"""

import math
import sys

from bitrate import engine, information

POP_SIZE = 1000
LENGTH = 1000
GENERATIONS = 3000
WINDOW = 10
SURVIVE_FRACTIONS = (0.9, 0.5, 0.1)
MUTATIONS_PER_GENOME = (0.1, 1.0)


def summarise(history, scale):
    """ :return: (peak_rate, held_bits, still_climbing) for one run's history. """
    bits = [scale.bits(matches) for matches in history]
    peak = max((bits[start + WINDOW] - bits[start]) / WINDOW
               for start in range(len(bits) - WINDOW))
    tail = len(bits) // 10
    held = sum(bits[-tail:]) / tail
    earlier = sum(bits[-2 * tail:-tail]) / tail
    still_climbing = (held - earlier) > 0.01 * (held - bits[0])
    return peak, held - bits[0], still_climbing


def measure(survive_fraction, mutations_per_genome, sexual, *, pop_size=POP_SIZE,
            length=LENGTH, generations=GENERATIONS, seed=0):
    # Every keyword is a reported experiment parameter.
    # pylint: disable=too-many-arguments
    """ :return: (peak_rate, held_bits, still_climbing) for one setting. """
    history = engine.run(pop_size, length, survive_fraction,
                         mutations_per_genome / length, sexual, generations, seed)
    return summarise(history, information.Scale(length))


def main():
    """ Prints the rate table. """
    print(f'Information gained under selection. N={POP_SIZE}, genome={LENGTH} sites')
    print(f'(so {LENGTH} bits is a fully specified genome), {GENERATIONS} generations,')
    print('perfect gradient, truncation selection, random start.')
    print()
    print('  survive  one-choice  mut/genome  mode      peak bits/gen   held bits')
    for survive in SURVIVE_FRACTIONS:
        for load in MUTATIONS_PER_GENOME:
            for sexual in (False, True):
                peak, held, climbing = measure(survive, load, sexual)
                note = '  (still climbing)' if climbing else ''
                print(f'  {survive:7.0%}  {math.log2(1 / survive):10.2f}  {load:10.1f}'
                      f'  {"sexual" if sexual else "asexual":8}  {peak:13.2f}'
                      f'  {held:10.0f}{note}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
