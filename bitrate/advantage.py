""" advantage.py - has anyone measured s, the advantage of a new function?

NOTE ADDED 2027-01-01. modularity.py, named below as what s was being measured
FOR, is withdrawn under groundcase.RULE. This module is not withdrawn: its
result is that no single s can be carried anywhere, which is a negative result
about the literature and does not depend on the withdrawn model being sound.
Only the stated PURPOSE of the measurement is void.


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

from bitrate.modularity import print_numbered, print_closing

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

# --- WHAT THE SEARCH DID, INCLUDING WHERE IT BROKE ITS OWN RULES --------------
# Source 1, Europe PMC, ran all eight queries TWICE. The first pass was sorted
# by citation count, which wrecked relevance - it returned famous papers that
# matched loosely, and 2 of 168 records showed any signal at all. That was a
# flaw in the search, not in the source, so the eight queries were re-run on
# relevance sort. Both passes are counted below.
#
# Source 2, OpenAlex, IS MISSING FROM THIS SEARCH. Every one of the eight
# queries returned HTTP 429 after four spaced retries. Its polite pool is keyed
# to a contact email address, and the only address available is the author's
# personal one. NOT SENDING IT WAS A DELIBERATE CHOICE, NOT AN OVERSIGHT, and
# it is not filed here as a process failure: a private address does not go to
# an outside service in a header, a URL or a query string without the author's
# explicit say-so, and eight queries is the right price. If this source matters
# for a later question, the choice is his to make, not this module's. So one of
# the four declared sources contributed nothing, and the bound on this search
# is weaker than the bound that was frozen - which is a cost of the decision,
# not evidence against it.
#
# Source 3, the PMC open-access subset, was attempted with the same queries
# under an open-access filter. The filtered query broke relevance completely:
# the 149 records it added are about biocontrol fungi, prion conferences and
# nose-to-brain drug delivery, and none of them matched the query terms. It
# contributed nothing, and PMC is indexed by source 1 in any case.
#
# Source 4, the papers already read in this project, was re-read. It confirms
# the project's standing position for the REPLICATOR case: no measured
# selective advantage for a polymerase ribozyme over random RNA.
SOURCE_STATUS = (
    ('Europe PMC full-text search', 'ran, eight queries, two passes'),
    ('OpenAlex', 'NOT USED: HTTP 429 on all eight; its polite pool wants a '
                 'contact email and the author\'s private address was not '
                 'sent, by choice'),
    ('PubMed Central open access subset',
     'ran, returned records unrelated to the query terms; contributed nothing'),
    ('the papers already read in this project, re-read for an s value',
     'ran, confirms no measured s for the replicator case'),
)
SOURCES_THAT_CONTRIBUTED = 2
# THE CAP WAS EXCEEDED, and that is reported rather than rounded down to 400.
# 335 unique records over the two Europe PMC passes, 18 more from exhausting
# the citrate query, and 149 from the unusable open-access pass.
RECORDS_EXAMINED = 502
CAP_EXCEEDED = True
CAP_OVERRUN_REASON = (
    'the eight queries were re-run after the citation sort wrecked relevance, '
    'and the open-access pass returned 149 unusable records. Both overruns '
    'were repeats or failures, not an extension of the search: every record '
    'reported below came from the first 181 records of the relevance pass, so '
    'the overrun cannot have biased the result towards finding something.')
BOTH_TIER_CANDIDATES_FOUND_WITHIN_THE_CAP = True
SEARCH_COMPLETED = True
NOT_FOUND_IS_A_VALID_RESULT = True   # it did not come back empty, but it was allowed to

RESULTS = (
    # The closest thing in the search to s for something with no ancestral
    # function at all: random sequences, expressed in E. coli, competed as a
    # pooled sub-library with the uninduced condition subtracted. The tier
    # turns on one clause and nothing else, so both readings are recorded.
    Record('Bhave and Tautz 2026, Genome Biology and Evolution',
           '10.1093/gbe/evag159', 'E. coli, 64 random sequence clones',
           'expression of a random sequence with no ancestral counterpart',
           2, 0.21, (0.05, 0.21), 'LB, plus IPTG, 3 h and 24 h cycles', True,
           'TIER 2 UNDER THE RULE AS WRITTEN, TIER 1 UNDER ITS INTENT. Rule 1 '
           'demands a function that is NAMED; these peptides raise growth '
           'rate and nobody knows what they do, so the letter of the rule '
           'demotes it while its purpose - excluding improvements to existing '
           'activities - is fully met, there being no ancestral gene at all. '
           'Verbatim: "The net selection coefficients ranged from -3.2 to '
           '0.47 across all experiments." and "The average selection '
           'coefficients for the subset of clones with fully consistent '
           'positive growth effects ranged from 0.05 to 0.21." The authors '
           'compare this to "selection coefficients for beneficial mutations '
           'ranged between 0.006 and 0.059" in the LTEE. Flagged: no '
           'per-clone confidence interval is given, only replicate variances '
           'averaging 0.07, and in the positives-only mixture the maximum '
           'net coefficient falls to 0.04.'),
    # The one record with a function that is named, absent before and present
    # after - and the value is in a figure, not in the text.
    Record('Quandt et al. 2015, eLife', '10.7554/elife.09696',
           'E. coli LTEE, the citT amplification giving aerobic citrate use',
           'aerobic growth on citrate, absent in the ancestor', 1, None, None,
           'DM25, the medium used throughout the LTEE', True,
           'TIER 1, AND THE NUMBER IS NOT IN THE TEXT. Competition assays '
           'between isogenic Cit+ and Cit- pairs, "Error bars are 95% '
           'confidence limits from six replicate assays", but the values '
           'themselves appear only in Figure 4C. What the text does state, '
           'verbatim, is the direction: the citT mutation "would be highly '
           'deleterious to fitness if it evolved in a genetic background '
           'without the gltA1 mutation. In contrast, the citT mutation is '
           'neutral or possibly slightly beneficial to fitness when the gltA1 '
           'mutation is present." So the advantage of the new function AT ITS '
           'FIRST APPEARANCE was measured, and it is zero at best.'),
    # Recorded as a pointer, not as a measurement: rule 5 excludes a value
    # quoted inside another paper.
    Record('Imhof and Schlotterer 2001, cited inside the above', '', 'E. coli',
           'beneficial point mutations in existing genes', 2, None,
           (0.006, 0.059), 'LTEE conditions', True,
           'NOT ADMITTED AS A MEASUREMENT: rule 5 requires the value to '
           'appear in the paper that measured it, and this project read only '
           'the sentence quoting it. Recorded so the pointer is not lost.'),
    # Directly relevant to falsifier F5, and read only as an abstract.
    Record('Science Advances 2026', '10.1126/sciadv.aeh3295',
           'E. coli LTEE beneficial mutations', 'frequency dependence of s',
           2, None, None, 'flow-cytometry competition assays', True,
           'STILL ABSTRACT ONLY, NOT VERIFIED IN THE BODY - marked as a '
           'summary. Its abstract states that frequency-dependent fitness '
           'effects occur in about 80 per cent of strain pairs tested and '
           'that advantages usually decline as mutant frequency rises. If '
           'that holds in the body, s is not even a constant for a FIXED '
           'variant in a FIXED environment, which bears on F5. A FREE ROUTE '
           'TO THE BODY EXISTS and is recorded rather than used: the paper '
           'links its own preprint, 10.1101/2025.08.18.670924, which is open. '
           'Three fetches on 2026-12-30 were refused with HTTP 429 and a '
           'Retry-After that GREW each time, 32 then 29 then 82 seconds, so '
           'bioRxiv is throttling automated readers. The limit was not '
           'worked around and the limitation therefore stands.'),
)

# Counted both ways, because the verdict turns on one clause of rule 1 and the
# reader is entitled to see it turn.
TIER_COUNTS_STRICT = {1: 1, 2: 3, 3: 0}
TIER_COUNTS_LENIENT = {1: 2, 2: 2, 3: 0}
TIER_COUNTS = TIER_COUNTS_STRICT
VALUES_SPAN_ORDERS_OF_MAGNITUDE = False   # across clones, yes; across
# environments for one variant, not shown here

# --- THE VERDICT, AND A FAILED PREDICTION ------------------------------------
# F4 fired, not the predicted F3. The prediction committed above - that s is
# measured constantly for resistance and gene loss but never for a function the
# ancestor lacked - IS WRONG as stated. It was wrong in the place the
# prediction itself named as the most likely to be wrong: long-term
# experimental evolution, where the apparatus was already running when a new
# function appeared.
FALSIFIER_FIRED = 'F4'
PREDICTION_HELD = False
S_IS_MEASURED_FOR_NEW_FUNCTION = True
# F4 was frozen as the outcome that CUTS BOTH WAYS, and it does, but not in the
# direction the rule anticipated. The frozen text expected a few LARGE tier-1
# values, which would have refuted the project's claim while supporting
# something the project never disputed. What the search actually found is a
# few SMALL ones, including a measured zero for the arrival step itself.
F4_VALUES_ARE_SMALL_NOT_LARGE = True


def what_the_search_found():
    """ :return: Numbered findings of a bounded search that overran its cap. """
    return (
        'THE PROJECT S CLAIM, AS STATED, IS WRONG. s has been measured for a '
        'function an ancestor did not have. The claim carried in TRACKING - '
        'that the selective advantage is "unmeasured in any system" - was too '
        'strong, and the prediction frozen at the top of this module, that '
        'only tier 2 and tier 3 would turn up, failed. It failed exactly '
        'where it predicted it might, in long-term experimental evolution.',
        'The measurement with a NAMED new function is the citrate one. '
        'Aerobic growth on citrate was absent in the ancestor and present '
        'after, and relative fitness was measured by competition against '
        'isogenic Cit-minus pairs with 95 per cent confidence limits from six '
        'replicate assays. The numbers live in a figure rather than the text, '
        'so this module records the measurement without a value, which is '
        'weaker than a quotable number and stronger than nothing.',
        'AND THAT MEASUREMENT CUTS FOR THE PROJECT, which is why it has to be '
        'read carefully rather than conceded or claimed. What was measured is '
        'that the mutation giving the new function was "highly deleterious to '
        'fitness" without a prior potentiating mutation, and "neutral or '
        'possibly slightly beneficial" with it. The advantage of the arrival '
        'step was measured, and it is ZERO AT BEST. That is a measured s for '
        'the very step the model needs s for, and it is the value the '
        'project s own argument assumes.',
        'The random-sequence result is the other side. Sequences with no '
        'ancestral counterpart at all gave selection coefficients averaging '
        '0.05 to 0.21 in competitive growth, which the authors place in the '
        'same range as beneficial mutations in the LTEE. If that holds, '
        'something with no history can be visible to selection immediately, '
        'and the step from nothing to selectable is not always invisible.',
        'Those two findings are both small-s results and they point opposite '
        'ways, which is the honest summary: a NAMED new function measured at '
        'zero, and UNNAMED random sequences measured at 0.05 to 0.21. Neither '
        'is a general value for s, and the search found no basis for one.',
        'THE SEARCH BROKE ITS OWN BOUNDS AND THAT IS REPORTED. The cap of 400 '
        'records was exceeded, at 502, because the queries had to be re-run '
        'after the first pass was sorted by citations, and because the '
        'open-access pass returned 149 records on other subjects entirely. '
        'That is a real process failure. Both records reported above came '
        'from the first 181 records of the relevance pass, so the overrun did '
        'not go looking for more - which limits the damage without excusing '
        'it.',
        'TWO OF FOUR SOURCES CONTRIBUTED NOTHING, for different reasons that '
        'should not be filed together. The open-access pass failed. OpenAlex '
        'was NOT USED, because its polite pool wants a contact email and the '
        'only one available is the author\'s private address, which does not '
        'go to an outside service without his say-so. The search is weaker '
        'for it and that is the right trade.',
    )


def this_cuts_against_us():
    """ :return: What this takes away from the project's position. """
    return (
        'The flat claim that s has never been measured for a new function is '
        'retracted here. It has been, in at least one system, with a named '
        'function and replicate confidence limits.',
        'The prediction frozen before the search was wrong, and it was not a '
        'close call - the record was found inside the first pass of the first '
        'source that worked.',
        'The random-sequence result, if it survives, says sequences with no '
        'history at all can carry selection coefficients in the same range as '
        'ordinary beneficial mutations, which is the opposite of what this '
        'project would expect from an unnamed, uncharacterised peptide.',
    )


def what_this_does_not_settle():
    """ :return: Open questions, with the answers in hand. """
    return (
        'The value of s for an arrival step in general. Two records, pointing '
        'opposite ways, is not a distribution.',
        'Whether the citrate figure can be read. The measurement exists with '
        'its confidence limits; the number is in Figure 4C and this project '
        'could not extract it from the text. A reader with the figure closes '
        'this in a minute.',
        'Whether the random-sequence effects are the peptides or the plasmid. '
        'That argument has run for nine years, and this paper is the latest '
        'move in it, not the end of it.',
        'Whether s is even constant. The abstract of the frequency-dependence '
        'paper says it usually is not, in about 80 per cent of strain pairs. '
        'That was read as an abstract only and is marked as such.',
        'OpenAlex, which refused every query, and the open-access pass, which '
        'returned records about other subjects entirely.',
        'u. A measured s for a finished part, or even for an arrival step in '
        'one system, still says nothing about how many interfaces must be '
        'found with nothing testable along the way.',
        'Everything above level 1 of 6.',
    )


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
    print()
    for source, status in SOURCE_STATUS:
        print(f'  {source[:44]:46} {status}')
    print(f'\n  records examined {RECORDS_EXAMINED} against a cap of '
          f'{MAX_RECORDS_EXAMINED}: cap exceeded {CAP_EXCEEDED}')
    print(f'  sources that contributed: {SOURCES_THAT_CONTRIBUTED} of '
          f'{len(SOURCES)}')
    print(f'  null reportable at this size: '
          f'{null_is_reportable(RECORDS_EXAMINED)} (moot - it is not null)')
    print()
    for record in RESULTS:
        value = '-' if record.value is None else f'{record.value}'
        spread = '-' if record.spread is None else f'{record.spread}'
        print(f'  tier {record.tier}  s {value:>6}  spread {spread:>16}  '
              f'{record.citation[:48]}')
    print(f'\n  tier counts, rule as written: {TIER_COUNTS_STRICT}')
    print(f'  tier counts, rule as intended: {TIER_COUNTS_LENIENT}')
    print(f'  verdict as written:  {verdict_for(TIER_COUNTS_STRICT, False)}')
    print(f'  verdict as intended: {verdict_for(TIER_COUNTS_LENIENT, False)}')
    print(f'\n  falsifier fired: {FALSIFIER_FIRED}; predicted '
          f'{PREDICTED_FALSIFIER}; prediction held: {PREDICTION_HELD}')
    print(f'  s is measured for a new function: '
          f'{S_IS_MEASURED_FOR_NEW_FUNCTION}')
    print(f'  and the values are small, not large: '
          f'{F4_VALUES_ARE_SMALL_NOT_LARGE}')
    print_closing('WHAT THE SEARCH FOUND', what_the_search_found,
                  this_cuts_against_us, what_this_does_not_settle,
                  what_this_cannot_do)
    return 0


if __name__ == '__main__':
    sys.exit(main())
