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


# The sensitivity range, deliberately wider than anything measured, kept so the
# conclusion can be shown not to depend on the value.
MU_RANGE = (1e-3, 1e2)  # mutations per genome per generation; a sweep, not a claim
MU_RANGE_NOTE = 'a deliberately wide sweep, not a measured range'

# ---------------------------------------------------------------------------
# THE MEASURED VALUE, read at source 2026-12-27. The abstract came from PMC; the
# user supplied the full PDF when PMC would not serve it, and the body resolves
# the one thing the abstract left open.
#
# Drake JW 1991, "A constant rate of spontaneous mutation in DNA-based
# microbes", PNAS 88:7160-7164, PMC52253.
#
# THE DENOMINATOR, settled. The abstract's "the entire genome (or its
# nonfrivolous fraction)" is a remark about what matters evolutionarily, not a
# description of the calculation. Methods state the calculation outright: the
# rate is "the mutation rate [mu]g of the entire genome (multiplying [mu]bp by
# the number of base pairs per genome)", and the quantity sought is "the
# mutation rate per entire genome per round of DNA replication". So it is the
# WHOLE genome, per ROUND OF REPLICATION. No coding-fraction correction is in it.
DRAKE = 'Drake 1991, PNAS 88:7160-7164, PMC52253, read at source'
DRAKE_BODY_READ = True
DRAKE_MU = 0.0033
DRAKE_DENOMINATOR = 'the entire genome, per round of DNA replication'
DRAKE_DENOMINATOR_IS_AMBIGUOUS = False

# "Thirteen spontaneous genomic mutation rates could be estimated", of which
# "The two value-pairs given in parentheses in Table 1 are outliers by both
# biological and statistical criteria and should be considered to be
# nonrepresentative." One named outlier is the S. cerevisiae SUP4 suppressor
# tRNA, which "resides on a plasmid". The eleven representative rates were read
# out of the body text one at a time.
DRAKE_RATES_ESTIMATED = 13
DRAKE_OUTLIERS_EXCLUDED = 2
DRAKE_RATES = (0.00187, 0.00192, 0.00238, 0.00238, 0.00326, 0.00334, 0.00375,
               0.00381, 0.00417, 0.00432, 0.00463)

# The internal check that says the right eleven were recovered: their mean is
# 0.00326 against Drake's stated 0.0033, and their spread is 2.476-fold against
# his stated "approximately 2.5-fold". Both reproduce, so the set is his.
DRAKE_STATED_FOLD_SPREAD = 2.5
DRAKE_PER_GENOME_FOLD_SPREAD = 2.5
DRAKE_PER_BASE_FOLD_SPREAD = 16000.0
DRAKE_GENOME_SIZE_FOLD_SPREAD = 6500.0
DRAKE_ORGANISMS = ('ssDNA bacteriophages', 'dsDNA bacteriophages', 'a bacterium',
                   'a yeast', 'a filamentous fungus')
DRAKE_COVERS_RNA_VIRUSES = False
DRAKE_COVERS_MULTICELLULAR_EUKARYOTES = False

# A condition caveat the body states and the abstract does not: "The mutation
# rates in Table 1 were obtained by using cells growing in an often rich mixture
# of nutrients in a usually aerobic environment." Rates under starvation or
# stress are not covered by this figure.
DRAKE_CONDITIONS = 'rich nutrients, usually aerobic, growing cells'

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


def the_measured_rate():
    """ :return: (mu, source, body_read, denominator_ambiguous).

    One value, read at source, replacing the [unsourced] marker this module
    carried for a few hours. The caveats travel with it.
    """
    return (DRAKE_MU, DRAKE, DRAKE_BODY_READ, DRAKE_DENOMINATOR_IS_AMBIGUOUS)


def measured_correction():
    """ :return: (bits, low_bits, high_bits) from the eleven measured rates.

    Not a guessed interval: the endpoints are the smallest and largest of the
    eleven representative genomic rates in Drake's Table 1.
    """
    return (correction_bits(DRAKE_MU),
            correction_bits(max(DRAKE_RATES)),
            correction_bits(min(DRAKE_RATES)))


def the_recovered_set_reproduces_drake():
    """ :return: (mean, stated_mean, fold_spread, stated_fold, both_agree).

    The check that the eleven values read out of the body are the right eleven.
    Their mean must land on Drake's 0.0033 and their spread on his 2.5-fold.
    """
    mean = sum(DRAKE_RATES) / len(DRAKE_RATES)
    fold = max(DRAKE_RATES) / min(DRAKE_RATES)
    agree = (abs(mean - DRAKE_MU) < 0.0002
             and abs(fold - DRAKE_STATED_FOLD_SPREAD) < 0.1)
    return (mean, DRAKE_MU, fold, DRAKE_STATED_FOLD_SPREAD, agree)


def sign_flip_factor():
    """ :return: How far mu would have to be wrong, upward, to flip the sign.

    The correction is negative while mu < 1, so the flip factor is 1/mu.
    """
    return 1.0 / DRAKE_MU


def how_wrong_could_it_be():
    """ :return: (survives_hundredfold_error, bits_then, flip_factor, why).

    The denominator question is settled, so this is now only a robustness check:
    mu would have to be about 300-fold higher than Drake's mean before the
    correction turned positive at all.
    """
    hundredfold = DRAKE_MU * 100
    return (hundredfold < 1.0, correction_bits(hundredfold), sign_flip_factor(),
            'the correction turns positive only above '
            f'{sign_flip_factor():.0f}x Drake\'s mean')


def the_constancy_is_the_striking_part():
    """ :return: (genome_fold, per_base_fold, per_genome_fold, bits_of_spread).

    Drake's result is not the value, it is the invariance: genome sizes vary
    6,500-fold and per-base rates 16,000-fold, yet the per-genome rate varies
    2.5-fold. In bits, that is less than a bit and a half of spread across the
    whole set - so this correction is one of the better-pinned numbers in the
    repository, despite the unread body.
    """
    return (DRAKE_GENOME_SIZE_FOLD_SPREAD, DRAKE_PER_BASE_FOLD_SPREAD,
            DRAKE_PER_GENOME_FOLD_SPREAD,
            math.log2(DRAKE_PER_GENOME_FOLD_SPREAD))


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
        'Drake 1991 covers DNA-based microbes only: no RNA virus and no '
        'multicellular eukaryote figure is established here, so the mu > 1 end '
        'of the sweep rests on nothing read at source',
        'Drake\'s rates come from cells in rich nutrients and usually aerobic '
        'conditions; stress-induced and starvation mutagenesis are not in them',
        'per round of DNA REPLICATION is not per GENERATION once a lineage has '
        'more than one replication per division',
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
    _print_measured()
    down, up = bounded_both_ways()
    print(f'  bounded: {down:+.1f} to {up:+.1f} bits. Not unbounded, and small '
          f'beside the {threshold.jump_limit(cells):.0f} it corrects.')
    print(f'  range note: {MU_RANGE_NOTE}')


def _print_measured():
    """ Prints the one value read at source. """
    mu, source, body, ambiguous = the_measured_rate()
    _print_measured_range()
    print(f'  MEASURED: mu = {mu} ({source})')
    print(f'    body read: {body}; denominator settled: {not ambiguous} '
          f'- "{DRAKE_DENOMINATOR}"')
    mean, stated, fold, stated_fold, agree = the_recovered_set_reproduces_drake()
    print(f'    {len(DRAKE_RATES)} representative rates recovered from the body '
          f'({DRAKE_RATES_ESTIMATED} estimated, {DRAKE_OUTLIERS_EXCLUDED} '
          f'outliers excluded)')
    print(f'    check: their mean {mean:.5f} vs stated {stated}, spread '
          f'{fold:.3f}x vs stated {stated_fold}x -> agree = {agree}')
    negative, worst, flip, why = how_wrong_could_it_be()
    print(f'    sign survives a hundredfold error: {negative} '
          f'(still {worst:+.1f} bits); it flips only above {flip:.0f}x')
    print(f'    {why}')
    _print_invariance()


def _print_measured_range():
    """ Prints the correction and how wide it is across Drake's eleven rates. """
    mid, low, high = measured_correction()
    print(f'    correction {mid:+.1f} bits, {high:+.1f} to {low:+.1f} across '
          f'all {len(DRAKE_RATES)} measured rates ({high - low:+.1f} bits wide, '
          f'over {DRAKE_GENOME_SIZE_FOLD_SPREAD:.0f}-fold of genome size)')


def _print_invariance():
    """ Prints the part of Drake's result that is actually remarkable. """
    gsize, perbase, pergenome, spread = the_constancy_is_the_striking_part()
    print(f'    and the invariance is the point: genome size varies '
          f'{gsize:.0f}-fold, per-base rate {perbase:.0f}-fold, per-genome rate '
          f'only {pergenome}-fold ({spread:.1f} bits)')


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
