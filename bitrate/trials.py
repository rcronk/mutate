""" trials.py - how many trials a cell actually offers, and in which direction.

Red team finding 4, closed. `threshold.jump_limit(cells)` is log2(cells): one
trial per cell, for one target, and the assumption was never stated. The red
team recorded that it cuts both ways and that NEITHER DIRECTION HAD BEEN
BOUNDED. This module bounds both, and the answer is not the one this repository
would have picked: the assumption is GENEROUS, not conservative.

THE STRUCTURAL ARGUMENT, which needs no measured constant.

  A cell carries ONE allele of any given locus. So at one locus, one cell is one
  trial, and the count of trials cannot exceed the count of divisions, which is
  the count of cells. Mutations elsewhere in the genome are not trials at this
  locus. The upward correction the red team worried about - "a cell presents
  mutations at many loci, so one cell is many trials" - does not apply to a
  specific-locus target at all.

  It applies only if the function may arise at ANY locus. Then trials multiply
  by L, the number of loci. But the moment you say "any locus", the mutation
  rate that governs the supply of new variants is the WHOLE-GENOME rate, not the
  per-locus rate, and the per-locus rate is the genome rate divided by the same
  L. THE TWO TERMS CANCEL EXACTLY when the loci tile the genome.

  What is left is a single bound that does not mention loci at all:

      distinct variants ever tried  <=  mu * divisions

  where mu is mutations per genome per generation. And 1 cell is 1 division.

WHY THIS IS A DOWNWARD CORRECTION. Cells-ever counts CELLS, not GENOTYPES.
Sibling cells carry their parent's sequence. A new variant appears only in the
division where a mutation occurs, so the number of distinct things ever tried is
smaller than the number of cells by exactly the factor mu - whenever mu < 1.

  correction in bits = log2(mu)

mu < 1 makes that negative: log2(cells) OVER-counts. The repository's standing
blind-jump limit of about 130 bits is therefore an upper bound that is already
too kind to unguided search, and this module says by how much.

WHAT IS NOT SETTLED. mu is a measured biological quantity and no source for it
has been read at source in this repository, so no point value is asserted here.
The module takes mu as a parameter and reports the correction across a range, so
the CONCLUSION - that the correction is small and bounded in both directions -
does not depend on picking a value. The range's endpoints are flagged
[unsourced] and are listed as an open item in TRACKING.md.

ONE CASE GOES THE OTHER WAY and it is included rather than hidden: an organism
with mu > 1 - more than one mutation per genome per generation - gets a positive
correction. Large-genome eukaryotes are usually said to be in that regime. The
correction is still only log2(mu) bits, so it stays small.

Per the standing framing note in TRACKING.md: this is level 1 bookkeeping. It
adjusts the size of the search, not the number of parts that must be found.
"""

import math

from bitrate import threshold


# The parameter, not a claim. Both endpoints are [unsourced]: no paper was read
# at source for either, so they are used only to show the correction's SHAPE.
MU_RANGE = (1e-3, 1e2)  # [unsourced] mutations per genome per generation
MU_RANGE_NOTE = 'endpoints unsourced; used for sensitivity, not as a value'

# The cancellation is exact when the loci tile the genome. Kept as a constant so
# a test can pin it, because it is the whole argument.
LOCI_TERM_CANCELS_DILUTION = True

# What the red team recorded as unbounded.
REDTEAM_FINDING = 4
DIRECTION_BEFORE = 'unbounded both ways'
DIRECTION_AFTER = 'downward whenever mu < 1, and bounded by log2(mu) either way'


def trials_at_one_locus(cells):
    """ :return: The most trials `cells` cells can offer at ONE locus.

    One allele per cell, so this is the cell count itself. The point of the
    function is that there is no multiplier here, however many loci the genome
    has.
    """
    return cells


def loci_multiplier_bits(loci):
    """ :return: Bits added by letting the function arise at any of `loci` loci. """
    return math.log2(loci)


def per_locus_dilution_bits(loci):
    """ :return: Bits removed because a genome-wide mutation rate, spread over
    `loci` loci, supplies each one at 1/loci of that rate.
    """
    return -math.log2(loci)


def the_two_terms_cancel(loci):
    """ :return: (sum_of_the_two_terms, they_cancel).

    The structural result. Widening the target to any locus buys exactly as much
    as diluting the mutation supply across those loci costs.
    """
    total = loci_multiplier_bits(loci) + per_locus_dilution_bits(loci)
    return total, abs(total) < 1e-9


def distinct_variants(cells, mu):
    """ :return: The most DISTINCT variants `cells` divisions can ever present.

    A new variant needs a mutation. mu mutations per genome per generation over
    `cells` divisions supplies mu * cells of them, whatever the locus count.
    """
    return mu * cells


def correction_bits(mu):
    """ :return: Bits to add to log2(cells) to get log2(distinct variants). """
    return math.log2(mu)


def corrected_jump_limit(cells, mu):
    """ :return: The blind-jump limit in bits, counting genotypes not cells. """
    return threshold.jump_limit(distinct_variants(cells, mu))


def the_assumption_is_generous(mu):
    """ :return: True when one-trial-per-cell over-counts the real search. """
    return mu < 1.0


def bounded_both_ways(mu_range=None):
    """ :return: (worst_downward_bits, worst_upward_bits) over the range.

    This is the answer to the red team: the correction is not unbounded. It is
    log2(mu), and over any range of mu anyone would propose it is small compared
    with the 130-bit limit it corrects.
    """
    low, high = mu_range or MU_RANGE
    return correction_bits(low), correction_bits(high)


def table(cells=None, mu_range=None):
    """ :return: ((mu, correction_bits, corrected_limit, generous), ...). """
    cells = cells or threshold.CELLS_EVER[1]
    low, high = mu_range or MU_RANGE
    rows = []
    mu = low
    while mu <= high * 1.0000001:
        rows.append((mu, correction_bits(mu), corrected_jump_limit(cells, mu),
                     the_assumption_is_generous(mu)))
        mu *= 10
    return tuple(rows)


def what_this_does_not_touch():
    """ :return: The reasons this is bookkeeping, not an argument. """
    return (
        'it resizes the search, it does not say what is being searched for',
        'it assumes every division is an independent draw, which clonal '
        'interference and selective sweeps both violate',
        'it says nothing about whether the trials are reachable from each '
        'other - that is paths.py, and accessibility is a separate cut',
        'mu has no source read at source in this repository',
    )


def _print_argument():
    """ Prints the structural result. """
    print('Red team finding 4, closed.')
    print(f'  before: {DIRECTION_BEFORE}')
    print(f'  after:  {DIRECTION_AFTER}')
    print()
    print('The cancellation, which is the whole argument:')
    for loci in (64, 4000, 4000000):
        total, cancels = the_two_terms_cancel(loci)
        print(f'  {loci:>9} loci: +{loci_multiplier_bits(loci):5.1f} bits for a '
              f'wider target, {per_locus_dilution_bits(loci):6.1f} bits for a '
              f'diluted mutation supply, net {total:+.1f} ({cancels})')
    print('  so the bound mentions no locus count at all: variants <= mu * divisions')


def _print_table():
    """ Prints the correction against the standing limit. """
    cells = threshold.CELLS_EVER[1]
    print(f'Blind-jump limit at {cells:.0e} cells, uncorrected: '
          f'{threshold.jump_limit(cells):.1f} bits')
    print('     mu   correction   corrected limit   assumption generous?')
    for mu, bits, limit, generous in table():
        print(f'  {mu:7.0e}   {bits:+8.1f}   {limit:15.1f}   {str(generous):>19}')
    down, up = bounded_both_ways()
    print(f'  bounded: {down:+.1f} to {up:+.1f} bits. Not unbounded, and small '
          f'beside the {threshold.jump_limit(cells):.0f} it corrects.')
    print(f'  range note: {MU_RANGE_NOTE}')


def _print_caveats():
    """ Prints what this module does not settle. """
    print('What this does not touch:')
    for item in what_this_does_not_touch():
        print(f'  - {item}')


def main():
    """ Prints the trial-count audit. """
    _print_argument()
    print()
    _print_table()
    print()
    _print_caveats()


if __name__ == '__main__':
    main()
