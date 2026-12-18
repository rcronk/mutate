""" binderdensity.py - how often does a random variant of a folded scaffold bind?

Dickinson et al. (bioRxiv 10.1101/2025.10.14.682342, posted 2025-10-14, NOT
certified by peer review; licence "cc_no", so nothing here is copied beyond
the counts and short quotes) ran "more than 1,300 independent selections against
96 protein targets". The scaffold was the affibody, "a small (58 amino acid),
highly stable three-helix bundle (a PPI motif found in nature)", with 10-15
chosen positions randomized. The selection was a phage-assisted split-RNA-
polymerase system in E. coli. They call the quantity measured "binder density":
"the probability that a random protein variant binds a target".

Counts of the 96 targets, as the paper's Results give them:

  high density        hits for 22 targets at 10^6 variants sampled
  moderate density    hits for 27 targets at 10^8 but not 10^6
  low density         hits for 5 targets only at 10^10
  undetectable        no hits for 42 targets at 10^10

Also read in the paper: a fully random 30-mer with no scaffold (Design J,
"~2 x 10^35 theoretical variants") was sampled at about 10^8 and "produced
three hits", where the scaffold design gave 49 hits at that sampling. The most
heavily mutated hydrophobic-core designs "performed almost as poorly as" it.

What this is not. The scaffold is a working, natural-derived fold; the
randomized positions and codon sets were chosen by the experimenters; the
targets were chosen by them; the readout is an engineered circuit. So these
densities measure how often a variant of a PRE-FOLDED protein binds, with the
fold, the positions and the readout supplied. They are not the chance that a
random sequence finds a first interface. The paper itself says its easy targets
"are generally known to bind many proteins in nature".

Run: python -m bitrate.binderdensity
"""

import collections
import math
import sys

CELLS_EVER = (1e39, 1e40)
PANEL = 96

Category = collections.namedtuple('Category', 'name targets sampled_hit sampled_miss')

# sampled_hit: the smallest sampling that gave hits; sampled_miss: the largest
# that did not (None where nothing smaller was tried).
CATEGORIES = (
    Category('high', 22, 1e6, None),
    Category('moderate', 27, 1e8, 1e6),
    Category('low', 5, 1e10, 1e8),
    Category('undetectable', 42, None, 1e10),
)

SCAFFOLD_HITS_AT_1E8 = 49
RANDOM_30MER_HITS_AT_1E8 = 3


def targets_total():
    """ :return: Targets across the four categories. """
    return sum(c.targets for c in CATEGORIES)


def hit_at_1e8():
    """ :return: Targets that gave hits at 10^8 variants sampled. """
    return sum(c.targets for c in CATEGORIES[:2])


def density_ceiling(category):
    """ :return: Density no larger than this, or None if not bounded.

    A category with hits at sampling n has density of order 1/n or more, and
    one with misses at sampling m has density below order 1/m. The ceiling
    is the miss side, the floor the hit side.
    """
    return None if category.sampled_miss is None else 1.0 / category.sampled_miss


def density_floor(category):
    """ :return: Density at least of order this, or None if not bounded. """
    return None if category.sampled_hit is None else 1.0 / category.sampled_hit


def bits(density):
    """ :return: Functional information of a target that rare, in bits. """
    return -math.log2(density)


def rule_of_three(trials):
    """ :return: The 95% upper bound on a rate after zero successes in `trials`. """
    return 3.0 / trials


def fraction_above(density):
    """ :return: Fraction of targets whose density is at least of order `density`. """
    count = sum(c.targets for c in CATEGORIES
                if density_floor(c) is not None and density_floor(c) >= density)
    return count / targets_total()


def jump_limit(cells):
    """ :return: Largest blind jump, in bits, that many trials can find once. """
    return math.log2(cells)


def main():
    """ Prints the counts, what they imply in bits, and what they leave out. """
    print('Binder density of an affibody scaffold, 96 targets (preprint, not peer reviewed)')
    print()
    for c in CATEGORIES:
        floor, ceiling = density_floor(c), density_ceiling(c)
        text = []
        if floor is not None:
            text.append(f'density >~ {floor:.0e} (<= {bits(floor):.1f} bits)')
        if ceiling is not None:
            text.append(f'density <~ {ceiling:.0e} (>= {bits(ceiling):.1f} bits)')
        print(f'  {c.name:<13}{c.targets:>3} targets   ' + ';  '.join(text))
    print(f'  total {targets_total()} of {PANEL}')
    print()
    print(f'  hits at 1e8 variants: scaffold design {SCAFFOLD_HITS_AT_1E8} targets, '
          f'random 30-mer {RANDOM_30MER_HITS_AT_1E8}')
    print(f'  zero hits in 1e10 trials bounds the density below '
          f'{rule_of_three(1e10):.0e} (rule of three)')
    print()
    low, high = CELLS_EVER
    print(f'  blind-jump limit: {jump_limit(low):.0f}-{jump_limit(high):.0f} bits. '
          'Every bound here is far inside it;')
    print('  the 42 undetectable targets are bounded on one side only.')
    print('  That is the point to be careful about: these are variants of a folded,')
    print('  natural-derived scaffold with chosen positions and an engineered readout.')
    print('  They do not price a first interface from nothing.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
