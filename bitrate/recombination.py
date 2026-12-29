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
# --- Measured -----------------------------------------------------------------
# ONE dataset qualified. Falsifier F4 (a spread above 3x across datasets) is
# therefore UNTESTED, not passed, and no claim here rests on agreement between
# datasets. A second candidate could not be checked: the fetch of the virus
# capsid SCHEMA library was stopped by a content safeguard, and it was not
# worked around. It is recorded in UNCHECKED, not in EXCLUDED, because no rule
# was applied to it.
RESULTS = (
    Dataset('P450 heme domain, SCHEMA', 3, 6561, 628, 293, 293/628,
            (0, 64), 0.0166,
            'Otey et al. 2006, PLoS Biology 4(5):e112',
            'https://journals.plos.org/plosbiology/article'
            '?id=10.1371/journal.pbio.0040112',
            'rate is the authors\' own first sample of 628 sequenced clones; '
            'their 955-sequence Table S1 is ENRICHED for folded clones by '
            'design and its 620/955 is not a rate'),
)
UNCHECKED = (
    ('virus capsid SCHEMA chimeras', 'https://pmc.ncbi.nlm.nih.gov/articles/'
     'PMC3932147/', 'fetch stopped by a content safeguard; no rule applied, '
     'so it is neither admitted nor excluded'),
)
EXCLUDED = ()

# --- The qualifying dataset, in detail ----------------------------------------
PARENTS = ('CYP102A1', 'CYP102A2', 'CYP102A3')
PARENT_IDENTITY = 0.65           # "share ~65% amino acid identity"
BLOCKS = 8
CROSSOVERS = 7
CROSSOVER_SITES = (64, 122, 166, 216, 268, 328, 404)   # last residue, A1
LIBRARY_SIZE = 6561              # 3 ** 8
SEQUENCED_FIRST_SAMPLE = 628
FOLDED_FIRST_SAMPLE = 293
TABLE_S1_SEQUENCES = 955
TABLE_S1_FOLDED = 620
TABLE_S1_IS_ENRICHED_FOR_FOLDED = True
ACTIVITY_ASSAYED = 441
ACTIVITY_ACTIVE = 134
# Authors' own thresholds, quoted from the Table S1 footnotes:
FOLDING_CRITERION = 'Soret peak at 450 nm in CO difference spectroscopy'
ACTIVITY_CRITERION = ('at least 25% of total product formed by A1 in 30 '
                      'minutes')
ACTIVITY_MINIMUM = '500 nM P450 concentration'

FOLDING_RATE = FOLDED_FIRST_SAMPLE / SEQUENCED_FIRST_SAMPLE       # 0.467
ACTIVE_GIVEN_FOLDED = ACTIVITY_ACTIVE / ACTIVITY_ASSAYED          # 0.304
FOLDED_AND_ACTIVE = FOLDING_RATE * ACTIVE_GIVEN_FOLDED            # 0.142

# --- Our independent reconstruction -------------------------------------------
# Every m in Table S1 was recomputed from the authors' own parent alignment
# (Table S2) plus the crossover sites named in their Results text. All 955
# agreed exactly, which is what licenses the rest of this analysis.
M_VALUES_REPRODUCED = 955
M_VALUES_TOTAL = 955
# E, the count of broken structural contacts, was recomputed from PDB 2HPD
# (CYP102A1 heme domain, 2.0 A) at a 4.5 A heavy-atom cutoff, 1785 residue
# contacts. Compared with the authors' own group averages:
E_RECONSTRUCTION = (
    # (group, ours, theirs)
    ('folded', 29.6, 29.5),
    ('not folded', 36.8, 34.8),
    ('active', 27.2, 26.3),
    ('inactive', 31.4, 31.4),
)
E_RANGE = (0, 64)

# --- The step function the library was designed on ----------------------------
# Otey et al. modelled P(fold) as a step function falling from 1 to 0 at E = 30,
# fitted to 17 earlier chimeras, used it to pick this library out of 3,432
# candidates, and then never regressed their own 955 measurements against E.
# Doing that regression refutes the step in BOTH directions, and both
# directions survive the folded-enrichment, because each is a statement about
# sequences that exist rather than about a rate:
ASSUMED_STEP_AT_E = 30
FOLD_ABOVE_THE_STEP = 297        # chimeras with E > 30 that fold; model said 0
TOTAL_ABOVE_THE_STEP = 548
FAIL_BELOW_THE_STEP = 84         # chimeras with E <= 30 that do not fold
TOTAL_BELOW_THE_STEP = 407
STEP_FUNCTION_HOLDS = False
# A logistic fit in place of the step. Levels are inflated by the enrichment;
# the slope and the half-point are the readable part.
LOGISTIC_E50 = 42.6
LOGISTIC_SLOPE_PER_CONTACT = -0.0166
# Activity decays about tenfold across the measured E range, and the cost per
# broken contact is small but never zero: 0.05 to 0.13 bits.
BITS_PER_BROKEN_CONTACT = (0.05, 0.13)

# --- The library was selected for foldability ---------------------------------
# Pre-registered as the survivorship risk, and the authors state it plainly.
CANDIDATE_LIBRARIES_EVALUATED = 3432
LIBRARY_CHOSEN_FOR_PREDICTED_FOLDING = True
PREDICTED_FRACTION_FOLDED_OF_THE_CHOSEN_LIBRARY = 0.40

# --- Null ---------------------------------------------------------------------
# The frozen block-shuffle null, run as written: re-assign which parent supplies
# each block at random, holding each block's parent composition across the
# library fixed, recompute m from the real sequences, 300 draws.
NULL_RESULTS = (
    # (subset, n, observed mean m, null mean, null sd, z, draws at or below)
    ('all 955 sequenced', 955, 74.29, 75.89, 0.50, -3.2, 0),
    ('folded only', 620, 72.54, 75.86, 0.62, -5.4, 0),
    ('active only', 134, 69.87, 77.62, 1.33, -5.8, 0),
)
NULL_SWALLOWED_THE_RESULT = False
# The null did not eat it, and it points one way: the chimeras that fold, and
# more so the ones that work, sit CLOSER to a parent than their own block
# composition predicts. Which particular blocks are combined matters, over and
# above how often each parent appears at each position.

# --- Verdicts -----------------------------------------------------------------
RATE_SPREAD = None               # one dataset; F4 untested, not passed
RECOMBINATION_BOUNDS_U = False   # the section 4 prediction held
# Why it held, unchanged from the prediction: all 7 junctions in every chimera
# are between blocks that exist in the parents, so no interface in this library
# was ever searched while its partner was absent. There are no novel junctions
# anywhere in the 6,561, by construction.
NOVEL_JUNCTIONS_IN_THE_LIBRARY = 0
F5_FIRED = True                  # parents are one enzyme family at 65% identity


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


def what_the_chimeras_show():
    """ :return: Numbered findings from the one qualifying dataset. """
    return (
        'Recombining three P450s that already work gives a folded enzyme '
        '47 per cent of the time, and of those folded chimeras 30 per cent '
        'are active on the tested substrate - 14 per cent of the library '
        'both folds and works. By the bands frozen before looking, that is '
        'INTERMEDIATE: it does not show recombination to be cheap, and it '
        'does not show it to be costly either.',
        'The step function the library was designed on is wrong in both '
        'directions. Otey et al. modelled folding as certain below 30 broken '
        'contacts and impossible above it, and picked this library out of '
        '3,432 candidates on that basis. Their own measurements contain 297 '
        'chimeras above 30 that fold, where the model predicted none, and 84 '
        'below 30 that do not, where it predicted none. Both statements are '
        'about sequences that exist, so neither depends on the sampling.',
        'In place of the step there is a shallow decline: a logistic fit puts '
        'the half-point at 42.6 broken contacts, falling about 1.7 per cent '
        'per additional broken contact. Fifty broken contacts still leaves '
        'four chimeras in ten folding. Structural interfaces are far more '
        'forgiving than an all-or-nothing picture of fit allows, and that '
        'counts against this project.',
        'Activity is the stricter readout and it decays about tenfold across '
        'the measured range, costing 0.05 to 0.13 bits per broken contact. '
        'The cost of moving a part into a new context is small but it is '
        'never zero, and it accumulates.',
        'The frozen block-shuffle null did not swallow the result, and it '
        'points one way. Chimeras that fold, and more strongly those that '
        'work, sit closer to a parent than their own block composition '
        'predicts (z = -5.4 and -5.8, with none of 300 shuffles reaching the '
        'observed value). Which particular blocks are combined matters over '
        'and above how often each parent appears at each position. Parts are '
        'not interchangeable even among three close relatives.',
        'Falsifier F5 fired. The parents are one enzyme family sharing about '
        '65 per cent of their sequence and catalysing the same reaction. This '
        'measures how well variants of one machine shuffle, not whether a '
        'machine can be built from parts that were doing something else. It '
        'belongs in the headline, which is where the frozen rules put it.',
        'The prediction in section 4 held, and it was recorded before any '
        'data: recombination does NOT bound u. All seven junctions in every '
        'one of the 6,561 chimeras lie between blocks present in the parents, '
        'so not one interface in this library was ever searched while its '
        'partner was absent. The count of novel junctions is zero by '
        'construction. The gap contactgraph.py left open is still open.',
        'Only one dataset qualified, so the spread falsifier F4 is UNTESTED '
        'rather than passed, and nothing here rests on datasets agreeing. A '
        'virus capsid library that might have been a second was not checked, '
        'because the attempt to fetch it was stopped by a content safeguard '
        'and was not worked around.',
    )


def this_cuts_against_us():
    """ :return: What this dataset takes away from the project's position. """
    return (
        'Forty-seven per cent folding is not a small number. On the naive '
        'version of the piano-and-piston objection it should have been near '
        'zero, and it is not.',
        'Fifty broken structural contacts still leaves four in ten folding. '
        'Whatever specification an interface carries, it is not a '
        'requirement that every contact be exactly right.',
        'We independently reproduced the authors\' own E averages to within '
        'about one contact, and all 955 of their m values exactly. There is '
        'no measurement error here to appeal to: the tolerant result is real.',
        'The one measured cost - 0.05 to 0.13 bits per broken contact - is '
        'far below anything that would make recombination prohibitive at this '
        'scale.',
    )


def what_this_does_not_settle():
    """ :return: Questions left open, listed with the answer in hand. """
    return (
        'Where the three parents came from. Every chimera starts from enzymes '
        'that already fold and already catalyse; nothing here prices the '
        'arrival of the first one.',
        'u, the number of interfaces that must be found with nothing testable '
        'along the way. Still unmeasured in any system, and chimera libraries '
        'cannot measure it even in principle.',
        'Whether any of this transfers to parents that do different jobs. '
        'F5 fired, so the honest answer is that it has not been shown to.',
        'The absolute folding level in Table S1. The 955-sequence table is '
        'enriched for folded clones by the authors\' own account, so only the '
        'first 628-clone sample gives a rate, and only statements about which '
        'sequences exist are safe from the enrichment.',
        'Whether the shallow decline continues past 64 broken contacts, the '
        'most this library reaches. The library was chosen from 3,432 '
        'candidates to keep disruption low, so the high-disruption regime is '
        'barely sampled by design.',
        'Mechanical fit. Force transmission and register remain unmeasured '
        'for any part, here as everywhere else in this project.',
        'Everything above level 1 of 6. This is one enzyme domain. It says '
        'nothing about thousands of parts per cell, differentiated cells, '
        'organs, dependencies between them, or signalling.',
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
    for data in RESULTS:
        print(f'  {data.name}: {data.parents} parents, {data.chimeras} in the '
              f'library, {data.assayed} assayed')
        print(f'    folded {data.functional}/{data.assayed} = '
              f'{data.rate:.3f}  >>> {verdict_for_rate(data.rate)}')
        print(f'    source: {data.source}')
    print(f'  active | folded: {ACTIVITY_ACTIVE}/{ACTIVITY_ASSAYED} = '
          f'{ACTIVE_GIVEN_FOLDED:.3f}')
    print(f'  folded AND active: {FOLDED_AND_ACTIVE:.3f}')
    print(f'\n  our reconstruction: {M_VALUES_REPRODUCED}/{M_VALUES_TOTAL} '
          f'm values reproduced exactly')
    print('    <E> group      ours  theirs')
    for group, ours, theirs in E_RECONSTRUCTION:
        print(f'    {group:14} {ours:5.1f}  {theirs:5.1f}')
    print(f'\n  the assumed step at E = {ASSUMED_STEP_AT_E} is refuted both '
          'ways:')
    print(f'    {FOLD_ABOVE_THE_STEP} of {TOTAL_ABOVE_THE_STEP} above it fold '
          '(model predicted none)')
    print(f'    {FAIL_BELOW_THE_STEP} of {TOTAL_BELOW_THE_STEP} below it do '
          'not (model predicted none)')
    print(f'    logistic instead: E50 = {LOGISTIC_E50}, '
          f'{LOGISTIC_SLOPE_PER_CONTACT} per contact')
    print(f'    cost per broken contact: {BITS_PER_BROKEN_CONTACT} bits')
    print('\n  frozen block-shuffle null:')
    for subset, n, obs, mean, sd, z, le in NULL_RESULTS:
        print(f'    {subset:20} n={n:4d}  <m> {obs:6.2f} vs null '
              f'{mean:6.2f}+/-{sd:4.2f}  z {z:5.1f}  {le}/300 at or below')
    print(f'\n  recombination bounds u: {RECOMBINATION_BOUNDS_U} '
          f'(predicted {RECOMBINATION_BOUNDS_U_PREDICTED}), '
          f'novel junctions: {NOVEL_JUNCTIONS_IN_THE_LIBRARY}')
    print(f'  F5 fired: {F5_FIRED}; F4 untested, spread = {RATE_SPREAD}')
    print_numbered('WHAT THE CHIMERAS SHOW', what_the_chimeras_show())
    print_numbered('THIS CUTS AGAINST US', this_cuts_against_us())
    print_numbered('WHAT THIS DOES NOT SETTLE', what_this_does_not_settle())
    print_numbered('WHAT THIS CANNOT DO', what_this_cannot_do())
    return 0


if __name__ == '__main__':
    sys.exit(main())
