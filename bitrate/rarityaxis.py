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

# --- RESULTS, EMPTY AT FREEZE --------------------------------------------
ENTRIES = ()
GROUND_CASE_REPRODUCED = None
REFUSALS = ()
FALSIFIER_FIRED = ()
PREDICTION_HELD = None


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
