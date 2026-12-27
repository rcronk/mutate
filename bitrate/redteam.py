""" redteam.py - this repository's numbers, attacked by this repository.

Step 2 of three the user asked for on 2026-12-27. Every other module here
audits somebody else's figures. After four days spent dismantling the evidence
for sixty claimed human genes, the honest counterpart is to turn the same
treatment on the two numbers every conclusion in `bitrate/` leans on:

  - the MEASUREMENT CEILING, about 47 bits as it stood, from the largest
    library anyone builds;
  - the BLIND-JUMP LIMIT, about 130 to 133 bits, from every cell that has ever
    lived.

Six findings. Two were defects and are fixed in place; the fixes make this
repository's argument weaker, which is the point. Two are unstated assumptions
now stated. One is a mislabelling. One was already documented honestly and is
recorded here only so the audit is complete.

WHAT AN OPPONENT WOULD ATTACK FIRST, and they would be right to: the empirical
hole. It is the centrepiece, and it converts an absence of measurement into the
headline. Finding 1 shows the claim was overstated in this repository's own
favour, and finding 2 shows part of the hole is reachable by instruments that
already exist. Neither kills the argument. Both shrink it.

WHAT THIS AUDIT DOES NOT DO. It does not re-derive the figures in the ledger
from their papers; that is threshold.py's job and those entries carry their own
provenance labels. It checks the two numbers this repository built itself, the
arithmetic that joins them, and the words used to report them.
"""

import collections

from bitrate import scaling
from bitrate import threshold

Finding = collections.namedtuple('Finding', 'number target problem status effect')

# ---------------------------------------------------------------------------
# FINDING 1. The empirical hole was overstated, in our favour, in our own words.
#
# scaling.py said "no measurement of any kind exists" between 42 and 176 bits,
# and its printed summary said the same. Its own table contradicts that three
# lines above, and four entries sit inside the interval: Durston 2007 at 46
# (alignment), Gianni 2026 at 53 (landscape), Taylor 2001 at 76 (patterned),
# Tian and Best 2017 at 80 (computed). The true claim is that nothing has been
# COUNTED IN A POOL there. FIXED, and `scaling.what_is_inside_the_hole` now
# reports the four so the overstatement cannot return.
HOLE_CLAIMED_EMPTY_OF = 'measurement of any kind'
HOLE_ACTUALLY_EMPTY_OF = 'frequencies counted in a pool'
HOLE_ENTRIES_OVERLOOKED = 4

# ---------------------------------------------------------------------------
# FINDING 2. The measurement ceiling rested on an unverified constant, and the
# constant was an order of magnitude low.
#
# LARGEST_DNA_LIBRARY was 1e14 and carried this repository's own [summary]
# marker - surveyed, never read at source - while the whole ceiling, and the
# claim that the hole is unreachable, rested on it. Checked at source: 1e15 is
# standard practice and "relatively simple to obtain". FIXED; the ceiling moved
# from 46.5 to 49.8 bits.
#
# The consequence is the uncomfortable part. At 50 bits there is an 8-bit band,
# 42 to 50, that existing libraries CAN reach and in which nothing has been
# counted anyway. The instrument limit does not explain that part of the hole.
CEILING_WAS = 46.5
CEILING_NOW = 49.8
LIBRARY_WAS = 1e14
LIBRARY_NOW = 1e15
BAND_REACHABLE_BUT_UNCOUNTED = (42.0, 49.8)

# ---------------------------------------------------------------------------
# FINDING 3. An unexplained slack term in the module's defining predicate.
#
# scaling.hole_is_unreachable() tests `largest_counted <= ceiling + 5.0`. The
# 5.0 has no stated justification. NOT REMOVED: the predicate passes without it
# (42 <= 50), so it is not load-bearing, and deleting it quietly would hide
# that it was ever there. Documented in place instead.
UNJUSTIFIED_SLACK_BITS = 5.0
SLACK_IS_LOAD_BEARING = False

# ---------------------------------------------------------------------------
# FINDING 4. The blind-jump limit assumes exactly one trial per cell, and never
# says so.
#
# threshold.jump_limit(cells) is log2(cells). That is one draw per cell, for one
# target. It cuts BOTH ways and this repository has bounded neither direction:
#
#   - UPWARD: a cell replicates its genome and presents mutations at many loci,
#     so one cell can offer many trials. Every factor of 1,000 in trials per
#     cell adds about 10 bits to the limit.
#   - DOWNWARD: cells in a lineage share ancestry, so a clonal population of
#     1e12 is nowhere near 1e12 independent draws at one locus. This can remove
#     far more orders than the first consideration adds.
#
# window.py already makes the larger correction - which cells can count at all,
# taking 1e40 down to 1e35-1e38 for the flagellum - so the limit is not used
# naively. The per-cell trial count is simply never addressed.
#
# BOUNDED 2026-12-27 in trials.py, and the answer goes against this repository.
# At ONE locus a cell holds ONE allele, so there is no upward multiplier at all;
# the multiplier appears only if any locus may supply the function, and then the
# loci term (+log2 L) cancels exactly against the dilution of a genome-wide
# mutation supply across those loci (-log2 L). What survives is
# `variants <= mu * divisions`, so the correction is log2(mu): NEGATIVE whenever
# mu < 1, meaning log2(cells) OVER-counts the real search. Bounded -10 to +6.6
# bits over a wide range of mu, against the ~133 bits it corrects.
TRIALS_PER_CELL_ASSUMED = 1
BITS_PER_THOUSANDFOLD_IN_TRIALS = 10.0
TRIALS_NOW_BOUNDED_IN = 'trials.py'
TRIALS_CORRECTION_IS_DOWNWARD_WHEN_MU_BELOW_ONE = True

# ---------------------------------------------------------------------------
# FINDING 5. The 3.3-bit headline measures the target, not the building.
#
# devolve.py reports "best measured case of building ... at 3.3 bits". The
# figure comes from Yona 2018: 4 of 40 random 103-base sequences were active
# promoters WITH NO MUTATION AT ALL, so F = 0.1 and I = 3.3 bits.
#
# That is the information content of being a promoter - correct for levels.py,
# which asks what each level of function costs. It is NOT the information
# evolution supplied. For 4 of the 40, evolution supplied none.
#
# The accurate statement is stronger for this repository's thesis than the
# loose one, not weaker: the most expensive thing anyone has watched evolution
# build is a function so common that a tenth of random sequence already has it.
YONA_ACTIVE_WITHOUT_MUTATION = 4
YONA_SEQUENCES = 40
YONA_BITS = 3.3
BITS_EVOLUTION_SUPPLIED_IN_THOSE_FOUR = 0.0

# ---------------------------------------------------------------------------
# FINDING 6. Cells-ever is an abstract-only figure with an inferred conversion.
#
# Already documented honestly in window.py: Crockford et al. 2023 give 1e11 to
# 1e12 Gt of carbon and 1e39 to 1e40 cells in the abstract, and this repository
# inferred 1e28 cells per Gt from those two ranges because the full text was
# unavailable. No defect; recorded so the audit is complete, and so the 133-bit
# figure is known never to have been checked against the paper's own arithmetic.
CELLS_EVER_SOURCE_READ = 'abstract only'
CELLS_PER_GT_INFERRED = True

FINDINGS = (
    Finding(1, 'scaling.empirical_hole', 'claimed emptier than it is',
            'fixed', 'the hole is in counting only; 4 figures sit inside it'),
    Finding(2, 'scaling.LARGEST_DNA_LIBRARY', 'unverified and 10x low',
            'fixed', 'ceiling 46.5 -> 49.8 bits; an 8-bit reachable band opens'),
    Finding(3, 'scaling.hole_is_unreachable', 'unexplained +5 bit slack',
            'documented', 'not load-bearing; left visible rather than deleted'),
    Finding(4, 'threshold.jump_limit', 'one trial per cell, unstated',
            'bounded', 'trials.py: both directions bounded by log2(mu), '
            '-10 to +6.6 bits, and the assumption is GENEROUS when mu < 1'),
    Finding(5, 'devolve best-measured-building', 'measures target not building',
            'stated', 'evolution supplied 0 bits in 4 of Yona 2018 40'),
    Finding(6, 'window cells-ever', 'abstract only, conversion inferred',
            'already honest', 'the 133-bit figure never checked against source'),
)


def findings():
    """ :return: Every finding of the self-audit, worst first. """
    return FINDINGS


def defects_fixed():
    """ :return: The findings that were genuine defects and were corrected. """
    return tuple(f for f in FINDINGS if f.status == 'fixed')


def the_hole_is_not_empty():
    """ :return: (claimed_empty_of, actually_empty_of, entries_inside).

    The headline correction. Checked live against scaling, not pinned.
    """
    return (HOLE_CLAIMED_EMPTY_OF, HOLE_ACTUALLY_EMPTY_OF,
            scaling.what_is_inside_the_hole())


def the_ceiling_moved_against_us():
    """ :return: (was, now, reachable_but_uncounted_band).

    Raising a constant we had never verified made our own argument weaker.
    """
    return CEILING_WAS, round(scaling.measurement_ceiling(), 1), \
        BAND_REACHABLE_BUT_UNCOUNTED


def the_reachable_band_is_unexplained():
    """ :return: Width in bits that libraries can reach and nobody has counted. """
    low, high = BAND_REACHABLE_BUT_UNCOUNTED
    return high - low


def one_trial_per_cell_is_an_assumption():
    """ :return: (assumed, bits_per_thousandfold, bounded_in_either_direction). """
    return TRIALS_PER_CELL_ASSUMED, BITS_PER_THOUSANDFOLD_IN_TRIALS, False


def the_building_figure_measures_the_target():
    """ :return: (active_without_mutation, of_n, bits, bits_evolution_supplied). """
    return (YONA_ACTIVE_WITHOUT_MUTATION, YONA_SEQUENCES, YONA_BITS,
            BITS_EVOLUTION_SUPPLIED_IN_THOSE_FOUR)


def what_survives_the_audit():
    """ :return: (claim, survives, why) for the load-bearing conclusions.

    None of the six findings overturns a conclusion. Two shrink one.
    """
    ceiling = scaling.measurement_ceiling()
    counted = scaling.largest_counted()[1]
    return (
        ('nothing has been counted above about 42 bits', True,
         'unchanged; finding 1 only corrects what the hole is empty OF'),
        ('the hole is beyond reach of any experiment', False,
         f'42 to {ceiling:.0f} bits is reachable and uncounted'),
        ('the blind-jump limit caps a single simultaneous draw near 130 bits',
         True, 'unchanged, but it bounds all-at-once only, which nobody claims'),
        ('measured construction tops out far below the hard cases', True,
         f'largest counted {counted:.0f} bits against 176 at the low end of the claims'),
    )


def _print_finding_table():
    """ Prints one row per finding. """
    print('  #  target                            problem                        status')
    for item in FINDINGS:
        print(f'  {item.number}  {item.target:33} {item.problem:30} {item.status}')


def _print_hole():
    """ Prints finding 1, with what actually sits inside the hole. """
    claimed, actual, inside = the_hole_is_not_empty()
    print(f'Finding 1. The hole was said to be empty of {claimed};')
    print(f'           it is empty of {actual}. Inside it:')
    for name, bits, kind in inside:
        print(f'             {bits:5.1f}  {kind:<11} {name}')


def _print_ceiling():
    """ Prints finding 2 and the band it opens. """
    was, now, _ = the_ceiling_moved_against_us()
    print(f'Finding 2. Ceiling {was} -> {now} bits after verifying a constant we '
          f'had marked [summary].')
    print(f'           That opens {the_reachable_band_is_unexplained():.0f} bits '
          f'libraries can reach and nobody has counted.')


def _print_assumptions():
    """ Prints findings 4 and 5. """
    trials, per_thousand, bounded = one_trial_per_cell_is_an_assumption()
    print(f'  Finding 4 is now BOUNDED in {TRIALS_NOW_BOUNDED_IN}: the '
          f'correction is log2(mu), downward when mu < 1')
    print(f'Finding 4. jump_limit assumes {trials} trial per cell; '
          f'{per_thousand:.0f} bits per 1000x. Bounded here: {bounded}')
    four, of_n, bits, supplied = the_building_figure_measures_the_target()
    print(f"Finding 5. The {bits} bits is the target's content: {four} of {of_n} "
          f'worked with no mutation, so evolution supplied {supplied:.0f} bits there.')


def _print_survival():
    """ Prints what the audit leaves standing. """
    print('What survives:')
    for claim, survives, why in what_survives_the_audit():
        mark = 'HOLDS' if survives else 'SHRINKS'
        print(f'  [{mark:7}] {claim}')
        print(f'              {why}')


def _print_audit():
    """ Prints the audit of this repository's own numbers. """
    print('RED TEAM: this repository against itself')
    print()
    _print_finding_table()
    print()
    _print_hole()
    _print_ceiling()
    _print_assumptions()
    print()
    _print_survival()
    return 0


def main():
    """ Prints the self-audit. """
    print(f'Blind-jump limit audited: {threshold.jump_limit(1e40):.0f} bits at 1e40 cells')
    print()
    return _print_audit()


if __name__ == '__main__':
    main()
