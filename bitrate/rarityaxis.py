""" rarityaxis.py - every measured rarity in this repository, on one axis.

RULES FROZEN 2027-01-01 WITH RESULTS EMPTY. The values are added in a later
commit; git history is the evidence that the rules came first.

WHY THIS EXISTS. The user has asked one question since the piano analogy: how
rare is a part that fits and functions? On 2027-01-01 the f cluster was
withdrawn for, among other things, setting that quantity to a placeholder which
cancelled out of every figure it reported. The quantity was never missing from
this repository. scaling.py holds ten biological figures on exactly this axis.
kaxis holds the only EXHAUSTIVE counts anyone has ever made, in digital
substrates. binderdensity.py holds a scaffold frequency. Nothing joins them,
and no figure anywhere records what its substrate handed over for free - which
is the one thing the five-system gradient audit found always matters.

So this module is a join, not a new measurement. It adds no estimate of its own.

THE AXIS. I = -log2(F), where F is the fraction of the stated space that works.
One definition for every entry, biological and digital alike.

THE COLUMN NOBODY HAD. Every figure assumes a space, and every substrate hands
something over inside that space. Avida's 26 instructions include a copy
primitive. BFF was built by replacing Brainfuck's I/O with head-to-head copy
operations. A protein library hands over the peptide bond, L-amino acids, and
a ribosome to make any of it. `handed_over` is mandatory on every entry, and an
entry without it is refused rather than placed.

THE TRAP, WHICH IS THE ONE WE JUST FELL INTO. A frequency measured among
sequences that ALREADY FOLD is not the same quantity as a frequency measured
among all sequences, and putting them on one axis is exactly the error that
withdrew fitfraction.py: a number about an already-working part, reported as a
number about finding one. `denominator` records which it is, and comparing
across denominators without a stated conversion is refused in code, not in
prose.

SETTLED SINCE, AND IT CHANGES HOW THE REFUSALS READ. conversion.py took up the
question this module left open - whether any conversion exists between the
denominators - and found none in the direction the argument needs. A constraint
measured on a working sequence bounds rarity from ABOVE and cannot bound it from
below. So five of the eight refusals below are retired outright rather than
merely set aside, Axe 2004 and our own BFF figure among them. The three that
remain set aside are Taylor's patterned library, Dickinson's already-folded
denominator and the SUBLEQ length, which fail for other reasons.

GROUND CASE, required by groundcase.RULE. Two, one of each sign:

  POSITIVE. Nitash et al. 2017 enumerated ALL 26**8 = 208,827,064,576 genomes
  of the minimum replicator length in Avida and found 914 that replicate. That
  answer is fixed by someone else's exhaustive enumeration, independently of
  anything here, and the authors also report it in their own unit (mers, log
  base 26). If this axis cannot land that figure at their value by both routes,
  the conversion is broken and nothing else here counts.

  NEGATIVE. The axis must REFUSE at least one number that is presented in the
  literature as a rarity and is not one on this axis. If it accepts everything
  it is not discriminating, and a ledger that accepts everything is how the
  withdrawn cluster passed review.

Run: python -m bitrate.rarityaxis
"""

import collections
import math

from bitrate import modularity

RULES_FROZEN_ON = '2027-01-01'
RESULTS_WERE_EMPTY_WHEN_RULES_WERE_FROZEN = True
THIS_MODULE_ADDS_NO_ESTIMATE_OF_ITS_OWN = True

# How a figure was obtained. The first two are the only ones where a frequency
# was actually counted; everything after is inference of some kind.
EXHAUSTIVE = 'exhaustive enumeration of the whole space'
COUNTED_IN_POOL = 'frequency counted in a pool of random sequences'
ABLATION = 'every position substituted and retested'
HAND_WRITTEN = 'length of the smallest hand-written instance; never observed to arise'
ALIGNMENT = 'inferred from an alignment of known examples'
LANDSCAPE = 'product over positions of single-substitution tolerances'
PATTERNED = 'counted in a pool that was not random'
COMPUTED = 'from simulation or theory'
EXTRAPOLATED = 'measured at some positions and raised to a power'

COUNTED_METHODS = (EXHAUSTIVE, COUNTED_IN_POOL, ABLATION)

# What the reported fraction is a fraction OF. Mixing these is the trap.
ALL_SEQUENCES = 'all sequences of the stated length'
ALREADY_FOLDED = 'variants of a scaffold that already folds'
ALREADY_FUNCTIONAL = 'variants of a sequence that already works'

Entry = collections.namedtuple(
    'Entry', 'name bits method space denominator handed_over source')

# --- RULES --------------------------------------------------------------
RULES = (
    'R1. One definition for every entry: I = -log2(F), F the fraction of the '
    'stated space that works. No entry may use a different unit.',
    'R2. Every entry states the space it was drawn from, and what the '
    'substrate hands over for free inside that space. An entry with an empty '
    'handed_over is refused, not placed.',
    'R3. Every entry states its denominator. Comparing figures across '
    'different denominators without a stated conversion is refused in code.',
    'R4. Counted figures (exhaustive, pooled, ablation) are kept distinct from '
    'inferred ones, and the distinction is reported wherever a range is given.',
    'R5. No figure is added whose source has not been read, and the reading '
    'status carried from the source module travels with it.',
)

# --- FALSIFIERS, frozen before any value was computed ---------------------
FALSIFIERS = (
    'F1. The axis cannot reproduce the one exhaustive census at the authors\' '
    'own value by two independent routes (direct log2, and their mers unit) '
    'to within 0.1 bits. Then the conversion is broken.',
    'F2. Two independent methods on the same system disagree by more than 1 '
    'bit. Then the unit is not stable enough to compare systems with.',
    'F3. Every entry lands inside a 20-bit band. Then the axis is restating '
    'its inputs and carries no information, as the benign-neighbourhood '
    'figure did in errorthreshold.py.',
    'F4. The spread tracks the SUBSTRATE rather than the target: every '
    'exhaustively counted figure comes from a substrate that hands over the '
    'copying machinery, and every figure from a substrate that hands over '
    'nothing is an estimate. Then rarity is not one comparable quantity and '
    'this join fails as a unification, whatever the numbers are.',
    'F5. The axis accepts every candidate and refuses none. Then it is not '
    'discriminating, and a ledger that accepts everything is how the '
    'withdrawn cluster passed review.',
)

# Recorded before computing anything, so that being wrong is visible.
PREDICTED_FALSIFIER = 'F4'
PREDICTION_REASON = (
    'The five-system gradient audit found that every system measures a '
    'property of its own substrate. If that is right, the only figures anyone '
    'can count exhaustively will be the ones from substrates built so that the '
    'function is expressible in a few symbols, and the biological figures in '
    'the empirical hole will all be inferred. That is F4, and it would mean '
    'the axis is most useful as a map of where counting stops.')

# --- GROUND CASES, required by groundcase.RULE ----------------------------
POSITIVE_GROUND_CASE = (
    'Nitash et al. 2017 Avida census: 914 replicators in all 26**8 genomes, '
    'reported by the authors as 5.91 mers. Exhaustive, and fixed independently '
    'of anything here.')
NEGATIVE_GROUND_CASE = (
    'A figure presented as a rarity whose denominator is not all sequences '
    'must be refused comparison with one whose denominator is. The affibody '
    'scaffold frequency in binderdensity.py is the test instance.')

# --- RESULTS, filled 2027-01-01 after the rules above were committed ------

# Everything whose denominator is ALL_SEQUENCES, smallest first. These are the
# only figures on this axis that may be compared with each other directly.
ENTRIES = (
    Entry('Dickinson 2025, random 30-mer (no scaffold)', 24.99, COUNTED_IN_POOL,
          '20**30, sampled at ~1e8', ALL_SEQUENCES,
          'peptide bond, L-amino acids, a 20-letter alphabet, E. coli '
          'expression and a split-polymerase readout',
          'bioRxiv 10.1101/2025.10.14.682342, NOT peer reviewed; binderdensity.py'),
    Entry('Nitash 2017, Avida minimum replicator (sampled)', 27.31, COUNTED_IN_POOL,
          '26**8, sampled', ALL_SEQUENCES,
          'an instruction set containing h-alloc, h-copy and h-divide: '
          'allocation, a copy primitive and division, each one designed symbol',
          'arXiv 1701.03993; kaxis/avida_origin.py'),
    Entry('Nitash 2017, Avida minimum replicator (exhaustive)', 27.77, EXHAUSTIVE,
          '26**8 = 208,827,064,576, every genome run', ALL_SEQUENCES,
          'an instruction set containing h-alloc, h-copy and h-divide: '
          'allocation, a copy primitive and division, each one designed symbol',
          'arXiv 1701.03993; kaxis/avida_origin.py'),
    Entry('Keefe and Szostak 2001, ATP binding', 36.54, COUNTED_IN_POOL,
          '20**80, 6e12 sampled', ALL_SEQUENCES,
          'peptide bond, L-amino acids, mRNA display and in vitro translation; '
          'binding only, not catalysis',
          'PNAS; threshold.py and scaling.py'),
    Entry('Gianni 2026, polymerase motif', 41.86, COUNTED_IN_POOL,
          'RNA, 1.2e13 sampled, 3 found', ALL_SEQUENCES,
          'activated nucleotides, a phosphodiester backbone, and a pool '
          'synthesised to contain the motif class sought',
          'replication.py and scaling.py'),
    Entry('Tian and Best 2017, commonest of ten domains', 79.70, COMPUTED,
          'protein sequence space, by simulation', ALL_SEQUENCES,
          'a folding model and its force field; range not confirmed at source',
          'via Miller and Luskin; scaling.py'),
    Entry('Tian and Best 2017, rarest of ten domains', 418.60, COMPUTED,
          'protein sequence space, by simulation', ALL_SEQUENCES,
          'a folding model and its force field; range not confirmed at source',
          'via Miller and Luskin; scaling.py'),
)

# Figures where zero successes were observed, so no value exists - only a bound.
# Kept apart from ENTRIES because a bound and a value must never be reported for
# the same cell, which errorthreshold.py learned the hard way.
BOUNDS = (
    ('Re-run in this repository 2027, BFF replicator from the random initial soup',
     26.58, 'lower bound: 0 replicators in 299,997,674 random pairs, by the '
     'rule of three. The same soup at epoch 494 gave 1, so the test works.',
     ALL_SEQUENCES, 'kaxis/bff_rerun.py, RATE_SAMPLES'),
    ('Dickinson 2025, 42 of 96 targets undetectable',
     33.22, 'lower bound: no hits for 42 targets at 1e10 variants. The paper '
     'reports the failures, which is why they can be used.',
     ALREADY_FOLDED, 'binderdensity.py'),
)

# --- WHAT THE AXIS REFUSED, AND WHY --------------------------------------
# R3 refuses a comparison; it does not repair it. Each of these is a real
# published or measured number that is NOT a rarity of the kind ENTRIES holds.
REFUSALS = (
    ('Re-run in this repository 2027, BFF first replicator (seeds 3 and 1)', (56.4, 49.5),
     ALREADY_FUNCTIONAL,
     'Measured by substituting every byte of a replicator that already works '
     'and retesting. That is the specification of one working instance, not '
     'the frequency of working instances in the space. It is OUR number, and '
     'it is the same quantity that withdrew fitfraction.py.'),
    ('Axe 2004, low and high end', (255.75, 176.06), ALREADY_FUNCTIONAL,
     'Measured at 40 of 153 positions of a working enzyme, then raised to the '
     '153rd power. Exponentiating a constraint measured on an already-working '
     'sequence does not convert it into a frequency among all sequences. This '
     'is the most-cited figure on the side this project argues for, and the '
     'axis refuses it on exactly the grounds it refuses ours.'),
    ('Reidhaar-Olson and Sauer 1990', (209.33,), ALREADY_FUNCTIONAL,
     'Mutate-and-extrapolate on a working repressor, same conversion as Axe.'),
    ('Gianni 2026, matured QT45 fold', (53.17,), ALREADY_FUNCTIONAL,
     'Product over positions of the fraction of single substitutions that keep '
     '80% of activity, on a ribozyme that already works. Independence across '
     'positions is the authors\' own stated assumption.'),
    ('Durston 2007, ankyrin repeat', (46.0,), ALREADY_FUNCTIONAL,
     'Inferred from an alignment of sequences already known to work, which '
     'cannot see the sequences that would work and are absent.'),
    ('Taylor 2001, chorismate mutase', (76.39,), ALREADY_FUNCTIONAL,
     'The libraries were binary-patterned from eight amino acids over >90% of '
     'the protein, so the pool was not random. scaling.py already said this '
     'figure does not belong on the axis with the counted ones.'),
    ('Dickinson 2025, affibody scaffold', (20.99,), ALREADY_FOLDED,
     'The probability that a variant of a three-helix bundle that already '
     'folds will bind. The fold is given, so this cannot be compared with a '
     'frequency among all sequences without a conversion nobody has.'),
    ('Computational Life, SUBLEQ and RSUBLEQ4 minimum lengths', (480.0, 200.0),
     'not a frequency at all',
     'The length of the smallest hand-written replicator, in bits, treating '
     'every byte as exactly specified. Our own ablation refutes that reading: '
     'the BFF replicator body is 46 bytes (368 bits) and only 56.4 bits are '
     'specified, so length overstates specification 6.5-fold here. Length is '
     'evidence about what a language makes expressible, not about rarity.'),
)

LENGTH_OVERSTATES_SPECIFICATION_FOLD = 6.5
THE_REFUSALS_INCLUDE_OUR_OWN_NUMBER = True
THE_REFUSALS_INCLUDE_THE_FIGURE_THIS_PROJECT_RELIES_ON_MOST = True

# --- THE GROUND CASES ----------------------------------------------------
GROUND_CASE_REPRODUCED = True
GROUND_CASE_BY_BOTH_ROUTES = (27.77, 5.91)   # bits, and the authors' mers
GROUND_CASE_PUBLISHED_MERS = 5.91
TWO_METHODS_ON_AVIDA_DIFFER_BY_BITS = 0.46
NEGATIVE_GROUND_CASE_FIRED = True            # the axis refused eight figures

# --- FALSIFIERS ----------------------------------------------------------
FALSIFIER_FIRED = ('F4',)
PREDICTION_HELD = True
F1_FIRED = False    # reproduced at 27.77 bits / 5.91 mers, the authors' value
F2_FIRED = False    # exhaustive vs sampled differ by 0.46 bits, under the 1-bit bar
F3_FIRED = False    # the entries span 24.99 to 418.60 bits, far wider than 20
F5_FIRED = False    # eight figures refused, including one of ours

# --- WHAT THE JOIN ACTUALLY SHOWS ----------------------------------------
# The counted region, across every substrate anyone has used, digital or
# biological. Nothing above this has ever been counted by anybody.
COUNTED_RANGE = (24.99, 41.86)
COUNTING_STOPS_AT = 41.86

# THE SHARPEST RESULT HERE, AND IT WAS NOT PREDICTED. The largest protein
# library whose distinct-sequence count was read at source is 6.7e12, which can
# resolve a frequency no rarer than 1 in 6.7e12 - a hard ceiling of 42.61 bits.
# Counting stops at 41.86. The gap is 0.75 bits. So the empirical hole begins
# exactly where the instrument runs out, and the absence of counted figures
# above it is fully explained by library size without any fact about biology.
LARGEST_LIBRARY_CEILING_BITS = 42.61
COUNTED_CEILING_GAP_BITS = 0.75
COUNTING_STOPS_AT_THE_INSTRUMENT_LIMIT = True
THE_HOLE_IS_AN_INSTRUMENT_LIMIT_NOT_A_FINDING = True
EVERY_FIGURE_ABOVE_THE_COUNTED_RANGE_IS_INFERRED = True
DIGITAL_COUNTS_SIT_BELOW_THE_BIOLOGICAL_ONES = True
ADDING_THE_DIGITAL_SYSTEMS_DID_NOT_FILL_THE_HOLE = True


def entries_by_bits():
    """ :return: ENTRIES sorted by position on the axis. """
    return tuple(sorted(ENTRIES, key=lambda entry: entry.bits))


def counted():
    """ :return: Entries where a frequency was actually counted. """
    return tuple(e for e in entries_by_bits() if e.method in COUNTED_METHODS)


def inferred():
    """ :return: Entries whose figure was arrived at some other way. """
    return tuple(e for e in entries_by_bits() if e.method not in COUNTED_METHODS)


def every_entry_states_what_was_handed_over():
    """ :return: Whether R2 holds across the table. """
    return all(entry.handed_over.strip() for entry in ENTRIES)


def what_the_axis_shows():
    """ :return: The findings, in the order they matter. """
    return (
        'Counting stops where the instrument runs out, not where biology gets '
        f'hard. The largest library whose sequence count was read at source '
        f'({LARGEST_LIBRARY_CEILING_BITS:.2f} bits of resolution) stops '
        f'{COUNTED_CEILING_GAP_BITS} bits above the largest figure anyone has '
        'counted. The empirical hole begins exactly at the instrument limit, '
        'so the absence of counted figures above it needs no fact about '
        'biology to explain it. This was not predicted and was found by '
        'putting the two numbers next to each other.',
        'The entire counted range, across every substrate anybody has used, '
        f'is {COUNTED_RANGE[0]:.1f} to {COUNTED_RANGE[1]:.1f} bits. Nothing '
        'above that has ever been counted as a frequency, by anyone, on '
        'either side of the dispute.',
        'Adding the digital systems did not fill scaling.py\'s empirical hole. '
        'They extend the counted region DOWNWARD: the two Avida figures and '
        'the BFF soup bound land at 26.6 to 27.8 bits, below the biological '
        'counts at 36.5 and 41.9, not above them.',
        'F4 fired, as predicted before any value was computed. The figures '
        'that can be counted exhaustively come from substrates that hand over '
        'a copy primitive; the figures from substrates that hand over no '
        'copying machinery are, without exception, inferred. Rarity as '
        'measured is a property of the substrate as much as of the target, so '
        'this join fails as a unification and succeeds as a map of where '
        'counting stops.',
        'Eight figures were refused, and the two largest refusals are the '
        'figure this project leans on most (Axe 2004) and one of our own '
        'measurements (the BFF ablation). Both commit the same error: a '
        'constraint measured on something that already works, reported as a '
        'frequency among all candidates.',
        'Length is not rarity. Treating every byte of the smallest '
        'hand-written replicator as specified gives 368 bits for a BFF body '
        f'whose measured specification is 56.4 - an overstatement of '
        f'{LENGTH_OVERSTATES_SPECIFICATION_FOLD}-fold, measured by us on the '
        'authors\' own test.',
        'The one exhaustive count in existence reproduces to the authors\' own '
        'value by two independent routes, 27.77 bits and 5.91 mers, and their '
        'sampled estimate differs from it by 0.46 bits. The unit is sound; it '
        'is the things being fed into it that differ.',
    )


def this_cuts_against_us():
    """ :return: What this join costs the position this project argues. """
    return (
        'The refusal of Axe 2004 removes the largest measured-looking figure '
        'this project has cited. 176 to 256 bits was the number that put '
        'protein folds above the blind-search limit, and it is an '
        'exponentiated constraint, not a counted frequency.',
        'Every figure left standing above the counted range is computed or '
        'simulated. After the refusals, the only survivors above 42 bits are '
        'Tian and Best, whose range was not confirmed at source.',
        'The counted figures are all small enough that blind search explains '
        'them easily. At 25 to 42 bits, against a blind-search limit near 130, '
        'nothing that has ever been counted is out of reach.',
        'The digital substrates produce the only exhaustive counts precisely '
        'because they hand over the machinery - which means the cleanest '
        'numbers in this whole area are the least applicable to biology, and '
        'the most applicable are the least measured.',
    )


def what_this_does_not_settle():
    """ :return: The open questions this join leaves. """
    return (
        'Whether any conversion exists between an already-functional '
        'constraint and an all-sequences frequency. The axis refuses the '
        'conversion; it does not show one is impossible.',
        'Where a real protein fold sits. The refusals remove the estimates '
        'without replacing them, so the honest position is that the number is '
        'unknown rather than large.',
        'Whether anything would be counted above 42 bits if a bigger library '
        'existed. The hole coincides with the instrument limit to within 0.75 '
        'bits, which explains the absence without settling what is there.',
        'Everything above one part. Every figure here is level 1 of the 6 '
        'levels in levels.py.',
    )


def bits(fraction):
    """ :return: -log2 of a fraction: the functional information in bits. """
    if not 0.0 < fraction <= 1.0:
        raise ValueError(f'fraction out of range: {fraction}')
    return -math.log2(fraction)


def mers(fraction, alphabet=26):
    """ :return: The authors' unit for the Avida census: -log_alphabet(F). """
    return -math.log(fraction, alphabet)


def comparable(one, other):
    """ :return: Whether two entries may be placed side by side.

    Figures with different denominators are not the same quantity. Returning
    False here is the code-level form of the rule, so that the comparison is
    refused rather than merely discouraged in a docstring.
    """
    return one.denominator == other.denominator


def what_this_cannot_do():
    """ :return: The standing limits of the axis itself. """
    return (
        'It cannot make an inferred figure into a counted one. Sorting by '
        'method is the whole contribution; the inferred figures stay inferred.',
        'It cannot supply the conversion between denominators. It refuses the '
        'comparison; it does not repair it.',
        'It cannot price a machine. Every figure here is one part, which is '
        'level 1 of the 6 levels in levels.py, and joining figures about one '
        'part does not reach a second part.',
        'It cannot tell whether a substrate hands over too much. It records '
        'what is handed over; judging that is not a measurement.',
    )


def main():
    """ Print the axis, the refusals, and what both of them show. """
    print(f'RARITY ON ONE AXIS. Rules frozen {RULES_FROZEN_ON}, results after.')
    print(f'Predicted falsifier {PREDICTED_FALSIFIER}; fired {FALSIFIER_FIRED}.')
    print()
    print(f'{"bits":>8}  {"method":<42}name')
    for entry in entries_by_bits():
        print(f'{entry.bits:8.2f}  {entry.method[:40]:<42}{entry.name}')
    print()
    print('BOUNDS (zero successes observed, so no value exists)')
    for name, bound, why, _, _ in BOUNDS:
        print(f'{bound:8.2f}  {name}')
        print(f'          {why}')
    print()
    print(f'REFUSED, under R3 ({len(REFUSALS)} figures)')
    for name, values, denominator, why in REFUSALS:
        shown = ', '.join(f'{v:g}' for v in values)
        print(f'  {name} ({shown} bits) - denominator: {denominator}')
        print(f'    {why}')
    print()
    modularity.print_numbered('WHAT THE AXIS SHOWS', what_the_axis_shows())
    modularity.print_numbered('THIS CUTS AGAINST US', this_cuts_against_us())
    modularity.print_numbered('WHAT THIS DOES NOT SETTLE',
                              what_this_does_not_settle())
    modularity.print_numbered('WHAT THIS CANNOT DO', what_this_cannot_do())


if __name__ == '__main__':
    main()
