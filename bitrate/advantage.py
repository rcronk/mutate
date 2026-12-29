""" advantage.py - has anyone measured s, the advantage of a new function?

Every model in this line of work needs a number nobody in it has supplied.
modularity.py needs u, how many interfaces must be found with nothing testable
along the way. errorthreshold.py needed sigma, and found that nobody measures
it - it is fixed by choosing what to call fitness. Both of those are, at
bottom, the same missing quantity: s, THE SELECTIVE ADVANTAGE A NEW FUNCTION
GIVES THE ORGANISM THAT CARRIES IT.

In plain words, since this is the quantity the whole argument turns on: if a
cell acquires a new working part, how much better does it do than its siblings
that did not? If the answer is "measurably better", selection can see the part
and keep it, and every intermediate step that gives some advantage is a step
the search does not have to pay for. If the answer is "no difference", the part
is invisible to selection and drifts, and the search must find the whole thing
at once. u is literally the count of steps where s is zero. Nothing in this
project's model is decidable without s, and nothing in the literature this
project has read so far has supplied it for a NEW function.

So this module asks one question and accepts either answer: has s been
measured, for a function that was not there before, in a population?

THE TRAP THIS TIME IS THE SEARCH ITSELF. The previous three topics could fail
on their own data. A literature search cannot: it can always come back empty
because it was too narrow, and "we did not find it" is not "it does not
exist". A search this project runs on a question this project has a position
on is exactly the kind of instrument that finds what it was pointed at. The
defence is the same as before and it is the only one available - the queries,
the sources, the admission rules and the stopping rule are all fixed here,
BEFORE ANY SEARCH IS RUN, with RESULTS empty, and a null result is reported as
a null result of a bounded search rather than as a fact about the world.

THE DISCIPLINE HAS NOW CAUGHT SIX ERRORS in this line of work, four of which
favoured the position this project argues against: an entire headline built on
magnesium ions, a parity claim erased that should not have been, a sharpness
rule no true single peak can satisfy, and a superiority parameter that turned
out to be a units artifact. It is kept.

SCALE. Level 1 of 6: one functional part, or one new function in one
organism. Levels 2 to 6 - hundreds to thousands of parts per cell, trillions
of differentiated cells, organs with distinct functions, dependencies between
organs, and signalling systems - are untouched by anything in this file.

================================================================================
1. WHAT COUNTS AS A MEASUREMENT OF s
================================================================================

The question is deliberately split into THREE TIERS, declared now, so that the
answer cannot be rigged by moving the definition after the search. A tier is
assigned mechanically from what a paper reports, never from what it concludes.

  TIER 1 - s FOR A NEW FUNCTION. The variant does something its ancestor could
  not, the advantage is measured in a population against that ancestor in the
  same environment, and the measurement is empirical rather than fitted to a
  model. This is the quantity the project's argument needs. A tier-1 result
  COUNTS AGAINST THE PROJECT'S CLAIM that s is unmeasured, and the more of
  them there are, the harder it counts.

  TIER 2 - s FOR A CHANGE THAT IS NOT A NEW FUNCTION. The advantage is
  measured the same way, but what changed is the loss of a gene, the level of
  an existing one, a regulatory switch, an antisense or alternative reading of
  sequence already present, resistance by a single substitution in an existing
  target, or the amplification of an existing activity. These are measured
  constantly and well. They are survival of the fittest, not arrival of the
  fittest, and a tier-2 measurement does NOT answer this question - but it is
  recorded, with its value, because the gap between tier 1 and tier 2 is
  itself the finding if the gap is real.

  TIER 3 - s INFERRED, NOT MEASURED. A value obtained by fitting a
  population-genetic model to allele frequencies, by a selection coefficient
  read off a phylogeny or a dN/dS ratio, or by assuming a distribution of
  fitness effects and estimating its parameters. No matter how good the
  statistics, this is a modelled quantity, and admitting it as a measurement
  is the exact circularity this project keeps finding in other people's work.

A record qualifies for TIER 1 only if ALL of these hold:

  1. A FUNCTION THE ANCESTOR LACKED, named, and demonstrated to be absent
     before and present after. Not a quantitative improvement in an existing
     activity, however large.
  2. s MEASURED IN A POPULATION. A competition experiment, a frequency
     trajectory over generations, or a growth-rate difference between the
     variant and the ancestor measured in the same conditions. An in vitro
     activity difference is not s.
  3. THE ANCESTOR AS THE COMPARATOR, in the environment where the variant
     arose or in a stated one. A comparison against an unrelated strain does
     not qualify.
  4. A NUMBER WITH A SPREAD. A point estimate with replicates, a confidence
     interval, or a reported error. A value with no uncertainty at all is
     recorded but flagged, because a single number cannot be checked.
  5. PRIMARY, NOT A CITATION OF A PRIMARY. The value must appear in the paper
     that measured it. A review quoting a number does not qualify, and a
     number this project cannot trace to a measurement is not a measurement.

Failing rule 1 drops a record to tier 2. Failing rule 2 or 3 drops it to tier
3. Failing 4 or 5 keeps the tier and sets the record's flagged field.

================================================================================
2. THE BOUNDED SEARCH, FIXED NOW
================================================================================

A bounded search is declared so that its boundary is visible and so that a
null result has a stated size. The queries, the sources and the cap are below.
The cap exists so the search cannot be quietly extended until it finds
something, and cannot be quietly cut short once it has.

Whatever comes back, the answer is reported as THE RESULT OF THIS SEARCH, with
its bounds attached. A null result from a bounded search is evidence of
absence only in proportion to how well the search covered the space, and that
proportion is not something this project can measure about its own search.

================================================================================
3. FALSIFIERS, FIXED NOW
================================================================================

F1. NOTHING IN ANY TIER. No value for s of any kind inside the bounds. The
    project's claim stands, but weakly: this would more likely mean the search
    was badly designed than that a century of population genetics never
    measured a selection coefficient. If F1 fires, the search is the suspect,
    not the literature.

F2. TIER-1 MEASUREMENTS EXIST, AND MORE THAN A HANDFUL. s has been measured
    for new functions. THE PROJECT'S CLAIM IS WRONG and this module says so
    without qualification. The values are then taken as given and fed to
    modularity.py, which is what they are for.

F3. TIER-2 AND TIER-3 ONLY. s is measured constantly, but for changes that are
    not new functions, and inferred where the function is new. This is the
    outcome the project expects, which is exactly why it must be stated as a
    prediction now rather than discovered as a conclusion later.

F4. TIER-1 MEASUREMENTS EXIST BUT ARE FEW AND LARGE. A small number of real
    measurements, all showing large advantages. This cuts BOTH ways and must be
    reported as cutting both ways: it refutes the claim that s is never
    measured, and it supports the claim that selection can see a new part once
    it exists - which was never the project's dispute.

F5. THE VALUES VARY MORE THAN THE QUESTION. If tier-1 values span orders of
    magnitude depending on the environment they are measured in, then s is
    environment-dependent in the same way sigma turned out to be
    units-dependent, and no single number can be carried into modularity.py.
    This is a falsifier against USING s at all, and it applies to this
    project's use of it as much as to anyone's.

PREDICTION, COMMITTED BEFORE THE SEARCH: F3 fires. Specifically, that
competition-assay measurements of s are abundant for antibiotic resistance,
gene loss and regulatory change, and that for a function the ancestor did not
have, the published numbers are either in vitro activity differences or
model-fitted coefficients. The one place this prediction is most likely to be
wrong is long-term experimental evolution, where a new function did arise in a
population under observation and the apparatus to measure its advantage was
already running.
"""

import collections
import sys

from bitrate.modularity import print_numbered

RULES_FROZEN_ON = '2026-12-29'
SEARCH_RUN_BEFORE_RULES = False
PREDICTED_FALSIFIER = 'F3'
PREDICTION_REASON = (
    's is measured constantly for resistance, gene loss and regulatory change, '
    'and where the function is genuinely new the published numbers are either '
    'in vitro activity or fitted to a model. Most likely to be wrong for '
    'long-term experimental evolution, where the apparatus was already '
    'running when a new function appeared.')

# --- THE BOUNDED SEARCH, FIXED BEFORE IT IS RUN ------------------------------
# Sources, in the order they are to be searched. Open and citable only: a
# number this project cannot point another person at is not usable here.
SOURCES = (
    'Europe PMC full-text search',
    'OpenAlex',
    'PubMed Central open access subset',
    'the papers already read in this project, re-read for an s value',
)
# Queries, fixed now. Written to find the quantity, not the conclusion: none
# of them contains a word about whether evolution can or cannot do something.
QUERIES = (
    'selection coefficient competition assay new function',
    'fitness advantage novel gene experimental evolution',
    'competitive fitness assay de novo gene',
    'selection coefficient measured Lenski citrate',
    'fitness effect new metabolic function competition',
    'selection coefficient horizontally transferred gene measured',
    'fitness advantage antibiotic resistance competition assay',
    'distribution of fitness effects beneficial mutations measured',
)
MAX_RECORDS_EXAMINED = 400      # the cap; the search stops here either way
MIN_RECORDS_BEFORE_A_NULL = 150  # below this a null result is not reportable
SEARCH_IS_NOT_A_PROOF_OF_ABSENCE = True
# The stopping rule, so the search cannot be extended until it finds something
# or cut short once it has: run every query against every source in order,
# stop at MAX_RECORDS_EXAMINED or when the queries are exhausted, whichever
# comes first, and report what was examined either way.
STOPPING_RULE = ('every query against every source in order, stopping at the '
                 'cap or at query exhaustion, and the count is reported '
                 'whichever way the answer comes out')

TIERS = (1, 2, 3)
TIER_MEANING = {
    1: 's for a function the ancestor did not have, measured in a population',
    2: 's measured the same way for a change that is not a new function',
    3: 's inferred from a model, a phylogeny or an allele frequency',
}

Record = collections.namedtuple(
    'Record',
    'citation doi system change tier value spread environment flagged note')
# value is s per generation as the paper reports it; spread is the reported
# interval or replicate range, or None if the paper gives none, which sets
# flagged.

RESULTS = ()
RECORDS_EXAMINED = 0
TIER_COUNTS = {}
SEARCH_COMPLETED = False
FALSIFIER_FIRED = None
S_IS_MEASURED_FOR_NEW_FUNCTION = None
VALUES_SPAN_ORDERS_OF_MAGNITUDE = None
NOT_FOUND_IS_A_VALID_RESULT = True


def tier_for(new_function, measured_in_population, ancestor_comparator):
    """ Assign a tier mechanically, from what a paper reports rather than from
    what it concludes.

    :param new_function: Whether the ancestor lacked the function entirely.
    :param measured_in_population: Whether s came from a competition, a
        frequency trajectory or a growth-rate difference.
    :param ancestor_comparator: Whether the comparator was the ancestor.
    :return: The tier, 1 to 3. """
    if not measured_in_population or not ancestor_comparator:
        return 3
    if not new_function:
        return 2
    return 1


def qualifies(record):
    """ :return: Whether a record is admissible at the tier it claims. """
    if record.tier not in TIERS:
        return False
    if record.value is None:
        return False
    return bool(record.citation and record.doi and record.system)


def null_is_reportable(records_examined):
    """ A null result below the floor says the search was too small to report,
    not that nothing is there.

    :return: Whether a null result may be stated at all. """
    return records_examined >= MIN_RECORDS_BEFORE_A_NULL


def verdict_for(tier_counts, span_orders):
    """ :return: Which frozen falsifier the search fired. """
    if not tier_counts or sum(tier_counts.values()) == 0:
        return 'F1: nothing in any tier; suspect the search, not the field'
    first = tier_counts.get(1, 0)
    if first == 0:
        return ('F3: tier 2 and 3 only, s is measured for changes that are '
                'not new functions; THE PREDICTED OUTCOME')
    if span_orders:
        return ('F5: tier-1 values span orders of magnitude with environment; '
                'no single s can be carried into modularity.py, including by '
                'us')
    if first > 5:
        return ('F2: s has been measured for new functions; THE PROJECT S '
                'CLAIM IS WRONG and the values are taken as given')
    return ('F4: a few large tier-1 measurements; CUTS BOTH WAYS - the claim '
            'that s is never measured is refuted, and selection seeing a '
            'finished part was never the dispute')


def what_this_cannot_do():
    """ :return: The standing limits, fixed before the search. """
    return (
        'A SEARCH CANNOT PROVE ABSENCE. Everything here is bounded by '
        f'{len(QUERIES)} queries against {len(SOURCES)} sources and a cap of '
        f'{MAX_RECORDS_EXAMINED} records. A null result is a null result OF '
        'THIS SEARCH. Saying otherwise would be the same mistake this project '
        'criticises in others.',
        'THE QUERIES ARE OURS. They were fixed before the search and written '
        'without a word about whether evolution can do something, which '
        'reduces but does not remove the risk that they find what they were '
        'pointed at.',
        'A MEASURED s IS NOT u. Knowing the advantage of a finished part says '
        'nothing about how many interfaces had to be found with nothing '
        'testable along the way. A large s for a working part is fully '
        'consistent with every intermediate being invisible, which is the '
        'actual question.',
        'IT IS ONE NUMBER IN ONE ENVIRONMENT. s is not a property of a '
        'sequence. The same variant can be an advantage, neutral and a cost '
        'in three conditions, which is why F5 is a falsifier against using it '
        'at all rather than a complication.',
        'IT IS LEVEL 1 OF 6, as everywhere else in this project.',
    )


def main():
    """ Print the frozen rules, or the search result once there is one. """
    print(__doc__.strip().split('\n', maxsplit=1)[0])
    print(f'Rules frozen {RULES_FROZEN_ON}, before any search was run.')
    print(f'Predicted falsifier: {PREDICTED_FALSIFIER}')
    print()
    for tier in TIERS:
        print(f'  tier {tier}: {TIER_MEANING[tier]}')
    print()
    print(f'  bounded search: {len(QUERIES)} queries, {len(SOURCES)} sources, '
          f'cap {MAX_RECORDS_EXAMINED}, null floor {MIN_RECORDS_BEFORE_A_NULL}')
    if not RESULTS:
        print('\n  RESULTS is empty: the rules above are committed first, and '
              'the search has not been run.')
        print_numbered('WHAT THIS CANNOT DO', what_this_cannot_do())
        return 0
    return 0


if __name__ == '__main__':
    sys.exit(main())
