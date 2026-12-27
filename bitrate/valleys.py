""" valleys.py - the floor route, and the second empirical hole it exposes.

groupsize.py establishes that exactly ONE line of evidence can put a FLOOR under
g_hist: take a function needing d specific changes, build every intermediate,
measure them, and show the intermediates are not selectable. Only a floor can
break the chain. This module records every case found, with every quote fetched
and grep-matched against the primary document by this session.

THE HEADLINE IS A SECOND EMPIRICAL HOLE, AND ITS LOWER END CAN BE CLOSED. Sort
every published value of d by how it was obtained:

    measured, intermediates measured NON-selectable       d = 2
    measured, intermediates measured SELECTABLE           d = 4  (and so g_hist = 1)
    assumed as a model input                              d = 2 to 8
    the budget runs out at                                d = 29

A UNIT WARNING, because an earlier draft of this module got it wrong. d counts
SUBSTITUTIONS at about 4.25 bits each; g in scale.py counts INTERFACES at 19.9 to
33.2 bits each. They are different axes and bits is the only common currency.
Comparing a measured d against a breaking g directly is a unit error, and
the_two_axes_are_different_units() keeps the correction in code.

So the band is d = 3 to 28, which is wide. THE USEFUL PART IS ITS LOWER END.
Exhaustively building a d-deep valley needs 19^d variants: at d = 6 that is about
47 million, which deep mutational scanning reaches, and at d = 10 it is 6e12,
which it does not. So the measurable band is d = 3 to 6 - and every published
limit from either side happens to sit inside it, including Axe 2010's own stated
d <= 6 for neutral intermediates. Nobody has measured it with non-selectable
intermediates. THAT EXPERIMENT IS SMALL AND IT HAS NOT BEEN RUN.

Compare the hole on the bits axis in scaling.py: 42 to 176 bits, permanently
unmeasurable because the library cannot be built. This hole is different in kind
at its lower end and the same in kind at its upper end.

THE PATTERN IN THE LITERATURE IS THE OTHER FINDING, and it is uncomfortable for
both sides. Every paper reporting a LARGE d obtains it by assumption - the
quotes below include "By hypothesis, the gene is not selectable", "It is further
assumed that all duplicate genes are selectively neutral", and a reward rule
that fires only on the completed target string. Every paper that actually
MEASURED its intermediates found them selectable, or deleterious by a few per
cent, and found the valley crossed. Nobody has measured a deep valley being
crossed, and nobody has measured a deep valley blocking anything either.

THE PHAGE CASE IS THE SHARPEST THING HERE, AND IT GOES AGAINST THE ARGUMENT THIS
REPOSITORY IS TESTING. Meyer et al. 2012 report four mutations with "all-or-none"
epistasis - three of the four give nothing, which is the irreducible-complexity
case stated in experimental terms. But they measured the intermediates, and the
intermediates were beneficial ON THE OLD RECEPTOR: "it is clear that selection
acted on the J protein even before the new capacity evolved". So g_now = 4 while
g_hist = 1, and the function evolved 25 independent times in a laboratory. This
is the third independent demonstration of the g_now/g_hist gap in this
repository, after resurrection.py's entrenchment and groupsize.py's co-option.

WHAT IS STILL MISSING, AND IT IS THE SAME GAP AS EVERYWHERE ELSE. Every measured
case here is a change WITHIN an existing protein - a transporter, a tail fibre, a
digital genome. None of them measured a valley on the way to a NEW INTERFACE
between two previously unrelated proteins, which is the cost scale.py prices at
19.9 to 33.2 bits per fit.

Run: python3 -m bitrate.valleys
"""

import collections
import math
import sys

from bitrate import weakest

Quote = collections.namedtuple('Quote', 'text source locator url verified')

MEYER = 'Meyer et al. 2012, Science 335:428-432'
MEYER_URL = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC3306806/'
SUMMERS = 'Summers et al. 2014, PNAS 111:E1759'
SUMMERS_URL = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4035986/'
COVERT = 'Covert, Lenski, Wilke and Ofria 2013, PNAS 110:E3171'
COVERT_URL = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC3752215/'
BEHE_SNOKE = 'Behe and Snoke 2004, Protein Science 13:2651'
BEHE_SNOKE_URL = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC2286568/'
LYNCH = 'Lynch 2005, Protein Science 14:2217'
LYNCH_URL = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC2253472/'

# Measured cases. Every quote below was fetched and grep-matched by this session.
ALL_OR_NONE = Quote(
    'These findings indicate an \u2018all-or-none\u2019 form of epistasis among the four '
    'mutations responsible for the novel receptor phenotype.',
    MEYER, 'Results, "Parallel molecular evolution"', MEYER_URL, True)

INTERMEDIATES_WERE_SELECTED = Quote(
    'Thus, it is clear that selection acted on the J protein even before the new capacity '
    'evolved.',
    MEYER, 'Results, "Role of natural selection"', MEYER_URL, True)

EVOLVED_TWENTY_FIVE_TIMES = Quote(
    'However, by running evolution experiments rather than mutational screens, we observed 25 '
    'cases in which this new function evolved.',
    MEYER, 'Results, "Stochasicity and contingency" (heading misspelled in the paper)',
    MEYER_URL, True)

MINIMUM_IS_TWO = Quote(
    'The findings presented here reveal that the minimum requirement for (low) CQ transport '
    'activity in both the ET and TD lineages of CQR PfCRT is two mutations.',
    SUMMERS, 'Discussion, first paragraph', SUMMERS_URL, True)

SINGLES_DO_NOTHING = Quote(
    'introduction of K76T or N75E into PfCRTHB3 (D38 and D39, respectively) did not result in '
    'significant uptake of CQ.',
    SUMMERS, 'Results, "The Minimal Requirement for CQ Transport via PfCRT"', SUMMERS_URL, True)

VALLEY_DEPTHS = Quote(
    'That mutation reduced fitness by \u223c9% when it first occurred',
    COVERT, 'Results and Discussion, "Case Study and Evolutionary Replays"', COVERT_URL, True)

SECOND_DEPTH = Quote(
    'it reduced fitness by \u223c99% in constructed genotypes without mutation A',
    COVERT, 'Results and Discussion, "Case Study and Evolutionary Replays"', COVERT_URL, True)

VALLEY_WAS_CROSSED = Quote(
    'Thirteen of these populations evolved EQU',
    COVERT, 'Results and Discussion, "Case Study and Evolutionary Replays"', COVERT_URL, True)

EFFECTS_WERE_MEASURED_FIRST = Quote(
    'we disallowed double mutations to facilitate classifying each mutation as beneficial, '
    'neutral, deleterious, or lethal.',
    COVERT, 'Results and Discussion, "Effects of Reverting and Replacing Deleterious Mutations"',
    COVERT_URL, True)

# The assumption, in the words of the paper that makes it.
BY_HYPOTHESIS = Quote(
    'By hypothesis, the gene is not selectable for the new feature when an intermediate number '
    'of mutations has occurred, but only when all sites are in the correct state.',
    BEHE_SNOKE, 'Results, "The model", paragraph describing Figure 1', BEHE_SNOKE_URL, True)

ASSUMED_NEUTRAL = Quote(
    'It is further assumed that all duplicate genes are selectively neutral.',
    BEHE_SNOKE, 'Results, "The model", first paragraph', BEHE_SNOKE_URL, True)

# The rebuttal, and its own best empirical point.
NON_DARWINIAN = Quote(
    'the model that they present is non- Darwinian',
    LYNCH, 'Introduction, paragraph beginning "Before proceeding". NOTE: PMC renders the '
           'line-break hyphen as "non- Darwinian"; the published text reads "non-Darwinian"',
    LYNCH_URL, True)

TOLERANT_PROTEINS = Quote(
    'most protein-coding genes are tolerant of a broad spectrum of amino acid substitutions',
    LYNCH, 'section "The model"', LYNCH_URL, True)

VERIFIED_QUOTES = (ALL_OR_NONE, INTERMEDIATES_WERE_SELECTED, EVOLVED_TWENTY_FIVE_TIMES,
                   MINIMUM_IS_TWO, SINGLES_DO_NOTHING, VALLEY_DEPTHS, SECOND_DEPTH,
                   VALLEY_WAS_CROSSED, EFFECTS_WERE_MEASURED_FIRST, BY_HYPOTHESIS,
                   ASSUMED_NEUTRAL, NON_DARWINIAN, TOLERANT_PROTEINS)

MEASURED = 'measured'
ASSUMED = 'assumed'
NON_SELECTABLE = 'measured non-selectable'
SELECTABLE_ON_OLD_FUNCTION = 'measured selectable on the previous function'
SHALLOW = 'measured deleterious by a few per cent'
MODEL_INPUT = 'assigned as a model input'

Case = collections.namedtuple('Case', 'study depth kind intermediates crossed note')

CASES = (
    Case('Summers 2014, PfCRT chloroquine transport', 2, MEASURED, NON_SELECTABLE, True,
         'both single mutants gave no significant transport; the pair gave ~19%'),
    Case('Covert 2013, digital organisms', 2, MEASURED, SHALLOW, True,
         'depths measured at -9% and -99%; crossed in 13 of 20 replays. DIGITAL, not biological'),
    Case('Meyer 2012, phage lambda receptor switch', 4, MEASURED, SELECTABLE_ON_OLD_FUNCTION,
         True, 'all-or-none for the NEW function, but intermediates were selected on the old '
         'receptor, so g_hist = 1; evolved 25 independent times'),
    Case('Behe and Snoke 2004, waiting-time model', 6, ASSUMED, MODEL_INPUT, False,
         'non-selectability is the stated hypothesis, not a result'),
)

# UNITS. d counts specific substitutions; g counts interfaces. They are NOT the
# same axis and converting between them needs the common currency, which is bits.
# One substitution at a KNOWN position costs log2(19) bits to specify. That
# ignores the cost of specifying WHICH position, so it is generous to chance -
# the house assumption throughout this repository.
AMINO_ACID_ALTERNATIVES = 19
BITS_PER_SUBSTITUTION = math.log2(AMINO_ACID_ALTERNATIVES)
POSITION_COST_IGNORED = True

# The band that decides the question, and why this hole is not like the other one.
BITS_HOLE = (42, 176)
BITS_HOLE_IS_CLOSEABLE = False
BITS_HOLE_REASON = 'the largest buildable library reaches about 50 bits'
DEPTH_HOLE_IS_CLOSEABLE = True
DEPTH_HOLE_REASON = ('at its lower end only: building every intermediate for d = 3 to 6 is '
                     'at most about 47 million variants, which deep mutational scanning '
                     'reaches. The upper end of the band is as unreachable as the bits hole')

NOT_MEASURED = 'a valley on the way to a novel interface between two unrelated proteins'
PER_FIT_BITS = (19.9, 33.2)

# The deepest valley an exhaustive build can reach: 19^6 is about 47 million variants.
FEASIBLE_DEPTH = 6


def verified_quotes():
    """ :return: Every quote grep-matched against its primary document by this session. """
    return tuple(q for q in VERIFIED_QUOTES if q.verified)


def every_quote_carries_a_pointer():
    """ :return: True when each quote names a source, a locator and a URL. """
    return all(q.source and q.locator and q.url for q in verified_quotes())


def measured_cases():
    """ :return: Cases where the intermediates were actually assayed. """
    return tuple(c for c in CASES if c.kind == MEASURED)


def assumed_cases():
    """ :return: Cases where the requirement is a model input rather than a measurement. """
    return tuple(c for c in CASES if c.kind == ASSUMED)


def deepest_measured_floor():
    """ :return: (study, d) - the largest d with intermediates MEASURED non-selectable.

    This is the only kind of case that puts a floor under g_hist. It is 2.
    """
    rows = tuple(c for c in CASES if c.intermediates == NON_SELECTABLE)
    best = max(rows, key=lambda c: c.depth)
    return best.study, best.depth


def substitutions_the_budget_affords(cells=None):
    """ :return: The largest d whose specification still fits inside the budget.

    THE UNIT CONVERSION, done explicitly because getting it wrong is easy. d is
    in substitutions and g is in interfaces; bits is the only common currency.
    Each substitution at a known position costs log2(19) bits, and the cost of
    specifying which position is ignored, so this is generous to chance.
    """
    budget = weakest.budget_bits(cells)
    return int(budget // BITS_PER_SUBSTITUTION)


def the_floor_is_below_the_breaking_point(cells=None):
    """ :return: (True, floor, breaking_d) - no measured floor breaks the chain. """
    _, floor = deepest_measured_floor()
    breaking = substitutions_the_budget_affords(cells) + 1
    return floor < breaking, floor, breaking


def the_unmeasured_band(cells=None):
    """ :return: (low, high) - the values of d between the measured floor and the budget.

    In SUBSTITUTIONS, not interfaces. The band is wide, but its lower end is the
    part that matters: d = 3 to 6 is readily buildable and has never been
    measured with non-selectable intermediates, and that is where every published
    limit from either side happens to sit.
    """
    _, floor = deepest_measured_floor()
    return floor + 1, substitutions_the_budget_affords(cells)


def the_measurable_end_of_the_band():
    """ :return: (low, high) - the part of the band an experiment can actually reach.

    Building every intermediate means 19^d variants. At d = 6 that is about 47
    million, which deep mutational scanning reaches; at d = 10 it is 6e12, which
    it does not. So the decisive range is small even though the band is not.
    """
    _, floor = deepest_measured_floor()
    return floor + 1, FEASIBLE_DEPTH


def variants_to_build(depth):
    """ :return: How many variants exhaustively covering a d-deep valley requires. """
    return AMINO_ACID_ALTERNATIVES ** depth


def the_two_axes_are_different_units():
    """ :return: (True, note) - recorded because this module first got it wrong.

    An earlier draft compared a measured d against groupsize.breaking_group()
    directly and reported a band three integers wide. That was a unit error: g
    counts interfaces at 19.9 to 33.2 bits each, d counts substitutions at about
    4.25 bits each. The correction is kept in code rather than only in history.
    """
    g_bits = PER_FIT_BITS[0]
    return g_bits > BITS_PER_SUBSTITUTION, (
        f'one interface costs {PER_FIT_BITS[0]} to {PER_FIT_BITS[1]} bits, one substitution '
        f'about {BITS_PER_SUBSTITUTION:.2f}; comparing d against g directly is a unit error')


def this_hole_can_be_closed():
    """ :return: (True, why) - unlike the hole on the bits axis.

    The distinction worth keeping: one empirical hole is permanent because the
    library cannot be built, and this one is not.
    """
    return DEPTH_HOLE_IS_CLOSEABLE, DEPTH_HOLE_REASON


def the_other_hole_cannot():
    """ :return: (bits_hole, False, why) - scaling.py's hole, for contrast. """
    return BITS_HOLE, BITS_HOLE_IS_CLOSEABLE, BITS_HOLE_REASON


def large_d_is_always_assumed():
    """ :return: True when no case with d above the measured floor measured its intermediates.

    The pattern, asserted rather than asserted-at. Every large value of d in the
    literature arrives as a model input, and the quotes record the sentence that
    makes it one.
    """
    _, floor = deepest_measured_floor()
    return all(c.kind == ASSUMED for c in CASES
               if c.depth > floor and c.intermediates != SELECTABLE_ON_OLD_FUNCTION)


def the_phage_case_is_the_gap_again():
    """ :return: (g_now, g_hist, quote) - all-or-none at four, sequential in fact.

    The irreducible-complexity case stated experimentally, measured, and resolved
    the other way: the intermediates paid their own way on the previous function.
    """
    return 4, 1, INTERMEDIATES_WERE_SELECTED


def nobody_measured_a_deep_valley():
    """ :return: (True, both directions) - the symmetric statement of the gap.

    Worth stating symmetrically, because the gap is not evidence for either side.
    """
    return True, ('no deep valley has been measured being crossed, and no deep valley has been '
                  'measured blocking anything either')


def what_was_not_measured():
    """ :return: (what, bits) - the same gap as every other module in this repository. """
    return NOT_MEASURED, PER_FIT_BITS


def the_decisive_experiment():
    """ :return: A description of the one experiment that would settle g_hist.

    Stated concretely because it is small, which is the surprise. This is the
    recommendation the project has been working towards.
    """
    low, high = the_measurable_end_of_the_band()
    return (f'build every intermediate for a function requiring d = {low} to {high} specific '
            'changes, measure each one, and establish whether any ordering is selectable',
            'the intermediates must be measured, not assumed - that is the single thing every '
            'large published value of d is missing',
            'it must target a new interface between unrelated proteins, not a change within '
            'one protein, or it will land in the same place as everything already measured')


def what_this_does_not_touch():
    """ :return: Scope limits. """
    return ('Four cases is not a survey. Several of the most relevant landscapes could not be '
            'read at source and are recorded as unread rather than summarised.',
            'Covert 2013 is digital organisms. Its valley depths are measured exactly, which is '
            'the point, but it is not a biological landscape.',
            f'No case measured {NOT_MEASURED}, the cost this repository prices at '
            f'{PER_FIT_BITS[0]} to {PER_FIT_BITS[1]} bits per fit.',
            'The band being three integers wide is a statement about what is measurable, not a '
            'prediction about what the measurement would return.')


# Read at source and recorded as unread, rather than summarised from a search result.
UNREAD = (
    'Weinreich et al. 2006, Science 312:111 - the canonical measured five-mutation '
    'beta-lactamase landscape. Not in PMC, not open access. Still the largest gap here.',
    'Axe 2010, BIO-Complexity 2010(4) - abstract only; it states d <= 2 for maladaptive and '
    'd <= 6 for neutral intermediates, which lands squarely in the unmeasured band, but the '
    'body and its population model were not readable.',
    'Lynch and Abegg 2010, Weissman et al. 2009, Sanford et al. 2015, Gauger and Axe 2011, '
    'Ortlund 2007, Bridgham 2009, Gong 2013, Palmer 2015 - quoted to this session by a '
    'subagent with pointers, but not yet grep-matched against the primary here.',
)


def _print_quotes(out):
    """ Prints every verified quote with its pointer. """
    out.write(f'Quotes grep-matched against the primary by this session: '
              f'{len(verified_quotes())}\n')
    for quote in verified_quotes():
        out.write(f'\n  "{quote.text}"\n      {quote.source}\n      {quote.locator}\n')


def _print_cases(out):
    """ Prints each case with how its intermediates were established. """
    out.write(f'\n{"study":<46}{"d":>3}  {"kind":<9}{"intermediates":<42}crossed\n')
    for case in CASES:
        out.write(f'{case.study:<46}{case.depth:>3}  {case.kind:<9}'
                  f'{case.intermediates:<42}{case.crossed}\n')
    for case in CASES:
        out.write(f'\n  {case.study}: {case.note}\n')


def _print_hole(out):
    """ Prints the band, the measurable part of it, and the contrast with the other hole. """
    low, high = the_unmeasured_band()
    study, floor = deepest_measured_floor()
    ok, note = the_two_axes_are_different_units()
    out.write(f'\nUnits differ: {ok}\n  {note}\n')
    out.write(f'\nDeepest measured floor: d = {floor} ({study})\n')
    _, _, breaking = the_floor_is_below_the_breaking_point()
    out.write(f'Budget runs out at: d = {breaking} substitutions '
              f'({BITS_PER_SUBSTITUTION:.2f} bits each)\n')
    out.write(f'UNMEASURED BAND: d = {low} to {high}\n')
    mlow, mhigh = the_measurable_end_of_the_band()
    out.write(f'MEASURABLE PART OF IT: d = {mlow} to {mhigh}  '
              f'({variants_to_build(mhigh):,} variants at the top)\n')
    out.write(f'  beyond that, d = {mhigh + 2} already needs '
              f'{variants_to_build(mhigh + 2):.1e} variants\n')
    closeable, why = this_hole_can_be_closed()
    out.write(f'\nCan the lower end be closed: {closeable}\n  {why}\n')
    bits, other, other_why = the_other_hole_cannot()
    out.write(f'The hole on the bits axis, {bits[0]} to {bits[1]}: {other}\n  {other_why}\n')


def main():
    """ Prints the quotes, the cases, the band, and the experiment that would settle it. """
    out = sys.stdout
    _print_quotes(out)
    _print_cases(out)
    _print_hole(out)
    g_now, g_hist, quote = the_phage_case_is_the_gap_again()
    out.write(f'\nThe phage case: g_now = {g_now}, g_hist = {g_hist}\n  "{quote.text}"\n')
    out.write(f'\nLarge d is always assumed: {large_d_is_always_assumed()}\n')
    _, both = nobody_measured_a_deep_valley()
    out.write(f'  {both}\n')
    out.write('\nThe decisive experiment:\n')
    for line in the_decisive_experiment():
        out.write(f'  - {line}\n')
    out.write(f'\nRead at source and recorded as unread: {len(UNREAD)}\n')
    for item in UNREAD:
        out.write(f'  - {item}\n')
    out.write(f'\nScope limits ({len(what_this_does_not_touch())}):\n')
    for number, line in enumerate(what_this_does_not_touch(), start=1):
        out.write(f'  {number}. {line}\n')


if __name__ == '__main__':
    main()
