""" recombination.py - does recombining existing parts make the search cheap?

contactgraph.py ended with one free parameter. The speedup of building parts
separately over building them together is

    n / max(1 - f, u * f)

where n is the part count (measured, 3 to 56 in real machines), f is the share
of a part's specification that is interface rather than fold (measured across
eleven systems, 0.071 to 0.326), and u is HOW MANY INTERFACES MUST BE FOUND
WITH NOTHING TESTABLE ALONG THE WAY. Part size cancels exactly. u has never
been measured in any system, and it is now the only free quantity in the model.

Recombination is the standard answer to the cost of building a part: do not
search for a new domain, take one that exists and move it. This module asks
what that actually buys, and whether it bounds u.

AS BEFORE, EVERYTHING BELOW IS COMMITTED BEFORE ANY DATASET IS OPENED, with
RESULTS empty. The discipline has now caught four errors in this line of work,
three of which would have favoured the position this project argues against -
most recently an entire headline built on magnesium ions. It is kept.

SCALE. Everything here is level 1 of 6: one functional part, or one interface
between two parts. Levels 2 to 6 - hundreds to thousands of parts per cell,
trillions of differentiated cells, organs with distinct functions,
dependencies between organs, and signalling systems - are untouched by
anything in this file, and no result here should be read as speaking to them.

================================================================================
1. WHAT A QUALIFYING DATASET IS
================================================================================

A dataset qualifies only if ALL of these hold. The rules are mechanical so
that no dataset can be admitted or excluded on the strength of its answer.

  1. CHIMERAS FROM REAL PARENTS. Individual sequences built by recombining two
     or more natural parent sequences at defined crossover points. Libraries of
     point mutants do not qualify - that is fitfraction.py's question, not
     this one.
  2. A MEASURED FUNCTIONAL READOUT ON INDIVIDUAL CHIMERAS. Per-variant
     function, folding or activity, measured in an assay. A pooled enrichment
     score with no per-variant value does not qualify, and neither does a
     computed or model-fitted stability prediction.
  3. CROSSOVER STRUCTURE RECOVERABLE. For each chimera, which parent each
     block came from, or the number of disrupted contacts, must be reported or
     derivable from what is reported. Without it there is nothing to regress
     against.
  4. AT LEAST 20 CHIMERAS ASSAYED, so a rate has a denominator.
  5. PRIMARY DATA PUBLICLY AVAILABLE without a paywall or a gate, and not
     reconstructed by us from a figure.

Any dataset failing any rule goes in EXCLUDED with the rule number it failed.
No dataset is excluded for any other reason. The last two times this project
wrote an exclusion list, one entry carried an editorial clause on top of a
sound rule failure and one was excluded for a reason that was not a rule at
all; both were caught afterwards. Every entry here cites a rule or it does not
belong on the list.

================================================================================
2. THE STATISTIC
================================================================================

For each dataset, the fraction of chimeras that retain function, as a function
of how much the recombination disrupted. Two forms, both reported:

  RAW RATE. functional chimeras / chimeras assayed. What a naive modularity
  argument assumes is near 1.

  DECAY. Fit log(fraction functional) against the disruption count m, giving a
  per-disruption cost in bits: -log2(P(functional | m)) / m. This is the price
  in specification of moving a part into a new context.

A "functional" call uses the threshold the authors themselves applied, taken
from their paper, never a threshold chosen here after seeing the distribution.
Where the authors give no threshold, the dataset is reported with the raw
score distribution and NO rate, rather than a rate against a threshold of our
choosing.

================================================================================
3. WHAT WOULD FALSIFY WHAT, DECIDED NOW
================================================================================

  F1. If the raw functional rate is high (> 0.5) across qualifying datasets,
      recombination of existing parts is cheap, and the cost of assembling a
      machine from parts that already exist is small. THAT COUNTS AGAINST THIS
      PROJECT and must be reported as plainly as the opposite would be.
  F2. If the rate is low (< 0.1) and falls steeply with disruption count, then
      moving a part into a new context is itself a specification problem, and
      the modularity shortcut does not come free. That counts for the project.
  F3. If the rate depends mostly on parent sequence identity rather than on
      disruption count, then what is being measured is how similar the parents
      were, not anything about modularity, and NEITHER conclusion follows.
  F4. If qualifying datasets disagree with each other by more than 3x in rate,
      no single number is defensible and the spread is the result - the same
      falsifier that fired on f, and it fired at 4.59x.
  F5. If the only qualifying datasets recombine parents doing the SAME job,
      the measurement speaks to shuffling variants of one machine and not to
      building a new one, and that limit must be stated in the headline rather
      than in a footnote.

================================================================================
4. DOES RECOMBINATION BOUND u? PREDICTION MADE BEFORE LOOKING
================================================================================

Predicted: NO, and for a structural reason rather than a contingent one.

In any chimera library, every interface in the product is between two blocks
that BOTH ALREADY EXIST in the parents. The condition "the partner is present
while the interface is searched" holds by construction. So a chimera library
measures the fully-testable regime, u = 0, and can only ever give a LOWER
bound on how well recombination does. It cannot bound u upward, because the
case u is about - an interface searched while its partner does not yet exist -
never occurs in such a library.

If that prediction is right, recombination does not close the gap that
contactgraph.py left open, and this module ends by saying so. It is recorded
here, before any data, so that it cannot be adopted afterwards as though it
had been derived from the result.

WHAT WOULD OVERTURN IT: a dataset in which a chimera's interface has no
counterpart in either parent - a genuinely novel junction - with function
measured. If such data exist, this prediction is wrong and u is bounded.

================================================================================
5. THE NULL
================================================================================

A functional rate means nothing without knowing what random block-swapping
would give. For each dataset:

  BLOCK-SHUFFLE NULL. Re-assign which parent each block comes from at random,
  holding the block boundaries and the number of blocks from each parent fixed,
  and recompute the disruption count. If the observed disruption counts are
  indistinguishable from this null, the library's design carries no
  information and the regression in section 2 is measuring nothing.

REGISTERED IN ADVANCE AS A REAL POSSIBILITY: the null may swallow the whole
result. The last reformulation this project attempted, f_coupled in
coupling.py, manufactured 72% of its own value, and the packing null in
contactgraph.py had to be withdrawn entirely. A null that eats the result is
an outcome, not a failure of the null.

================================================================================
6. WHAT THIS CANNOT DO, WHATEVER IT RETURNS
================================================================================

Listed before the answer is known, so the limits are not chosen to fit it.
"""

import collections
import sys

from bitrate.modularity import print_numbered

RULES_FROZEN_ON = '2026-12-29'
DATASETS_SEEN_BEFORE_RULES = False

# --- Section 1: qualification ------------------------------------------------
MIN_CHIMERAS = 20
REQUIRE_INDIVIDUAL_READOUT = True
REQUIRE_CROSSOVER_STRUCTURE = True
REQUIRE_NATURAL_PARENTS = True
REQUIRE_OPEN_PRIMARY_DATA = True
MIN_PARENTS = 2

# --- Section 2: the statistic ------------------------------------------------
THRESHOLD_SOURCE = "the authors' own, from their paper"
THRESHOLD_CHOSEN_BY_US = False
NO_RATE_WITHOUT_AN_AUTHORS_THRESHOLD = True

# --- Section 3: falsifiers ---------------------------------------------------
RATE_HIGH_AGAINST_US = 0.5
RATE_LOW_FOR_US = 0.1
SPREAD_THAT_WOULD_FALSIFY_A_SINGLE_NUMBER = 3.0

# --- Section 4: the prediction about u ---------------------------------------
RECOMBINATION_BOUNDS_U_PREDICTED = False
PREDICTION_REASON = (
    'every interface in a chimera is between blocks that both already exist, '
    'so the partner is present by construction and the library measures the '
    'u = 0 regime only'
)
WHAT_WOULD_OVERTURN_THE_PREDICTION = (
    'a measured chimera whose junction has no counterpart in either parent'
)

# --- Section 5: the null -----------------------------------------------------
NULL_DRAWS = 300
NULL_MAY_SWALLOW_THE_RESULT = True

# Filled in by a LATER commit. Empty here on purpose.
Dataset = collections.namedtuple(
    'Dataset', 'name parents chimeras assayed functional rate '
               'disruption_range bits_per_disruption source url note')
RESULTS = ()
EXCLUDED = ()
NULL_RESULTS = ()
RATE_SPREAD = None
RECOMBINATION_BOUNDS_U = None


Evidence = collections.namedtuple(
    'Evidence', 'individual_readout crossover_known natural_parents open_data')


def qualifies(parents, chimeras, evidence):
    """ :return: Whether a dataset meets every rule in section 1.

    The four boolean rules arrive as one Evidence record rather than as four
    positional flags, because four bare booleans in a row is how a dataset gets
    admitted against a rule it actually failed.
    """
    if not isinstance(evidence, Evidence):
        raise TypeError('pass an Evidence record, not loose flags')
    return (parents >= MIN_PARENTS
            and chimeras >= MIN_CHIMERAS
            and all(bool(flag) for flag in evidence))


def rate(functional, assayed):
    """ :return: Fraction of assayed chimeras that retained function. """
    if assayed <= 0:
        raise ValueError(f'no chimeras assayed: {assayed}')
    if not 0 <= functional <= assayed:
        raise ValueError(f'{functional} functional of {assayed} assayed')
    return functional / assayed


def verdict_for_rate(observed):
    """ :return: Which side a functional rate counts for, by the frozen bands.
    """
    if observed is None:
        return 'not measured'
    if observed > RATE_HIGH_AGAINST_US:
        return 'high: recombination is cheap, COUNTS AGAINST THE USER'
    if observed < RATE_LOW_FOR_US:
        return 'low: moving a part costs specification, COUNTS FOR THE USER'
    return 'intermediate: helps neither argument much'


def spread(rates):
    """ :return: Ratio of the largest qualifying rate to the smallest. """
    values = [r for r in rates if r is not None and r > 0]
    if len(values) < 2:
        return None
    return max(values) / min(values)


def a_single_rate_is_defensible(rates):
    """ :return: Whether the datasets agree closely enough for one number. """
    observed = spread(rates)
    if observed is None:
        return None
    return observed <= SPREAD_THAT_WOULD_FALSIFY_A_SINGLE_NUMBER


def what_this_cannot_do():
    """ :return: Limits fixed before the answer is known. """
    return (
        'IT CANNOT PRICE A NOVEL PART. Every chimera is built from blocks that '
        'already exist and already work. Nothing here speaks to where the '
        'parents came from, which is the arrival-of-the-fittest question this '
        'project is actually about.',
        'IT CANNOT BOUND u, if the section 4 prediction holds. An interface '
        'between two blocks that both exist is testable by construction, and '
        'u is about interfaces searched while the partner does not yet exist.',
        'IT MEASURES SHUFFLING, NOT BUILDING, wherever the parents do the same '
        'job. Recombining three enzymes that catalyse the same reaction is not '
        'the piano-and-piston case, and a high rate there does not transfer.',
        'IT SAYS NOTHING ABOUT MECHANICAL FIT. Force transmission and register '
        'remain unmeasured for any part, here as everywhere else in this '
        'project.',
        'IT CANNOT RULE OUT SURVIVORSHIP IN THE LIBRARY DESIGN. Chimera '
        'libraries are usually designed to maximise the fraction that folds. '
        'A high rate may be a fact about the design method rather than about '
        'recombination, and the block-shuffle null is the only check on that.',
        'IT IS ONE PART, OR ONE JUNCTION. Level 1 of 6. A machine is hundreds '
        'of parts, a cell is thousands, and a body is trillions of cells in '
        'differentiated tissues with signalling between them. None of that is '
        'addressed by any number in this file.',
    )


def main():
    """ Print the frozen rules, and results once they exist. """
    print('Recombination priced as a region of the modularity space. Rules '
          f'frozen {RULES_FROZEN_ON}, before any dataset was opened.')
    print()
    if not RESULTS:
        print('  RESULTS is empty. This commit holds the rules only.')
        print()
        print(f'  qualifying:  >= {MIN_PARENTS} natural parents, '
              f'>= {MIN_CHIMERAS} chimeras assayed,')
        print('               per-variant measured readout, crossover '
              'structure recoverable,')
        print('               primary data open')
        print(f'  threshold:   {THRESHOLD_SOURCE}')
        print(f'  falsifiers:  rate > {RATE_HIGH_AGAINST_US} against us, '
              f'rate < {RATE_LOW_FOR_US} for us,')
        print(f'               spread > {SPREAD_THAT_WOULD_FALSIFY_A_SINGLE_NUMBER}x '
              'means no single number')
        print(f'  prediction:  recombination bounds u = '
              f'{RECOMBINATION_BOUNDS_U_PREDICTED}, because')
        print(f'               {PREDICTION_REASON}')
        print(f'  overturned by: {WHAT_WOULD_OVERTURN_THE_PREDICTION}')
        print(f'  null:        block-shuffle, {NULL_DRAWS} draws; may swallow '
              'the result')
        print()
        print_numbered('WHAT THIS CANNOT DO', what_this_cannot_do())
        return 0
    return 0


if __name__ == '__main__':
    sys.exit(main())
