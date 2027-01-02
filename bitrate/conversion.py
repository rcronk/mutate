""" conversion.py - is there a valid conversion from a constraint measured on
something that already works to a frequency among all sequences?

RULES FROZEN 2027-01-01 WITH RESULTS EMPTY. The values are added in a later
commit; git history is the evidence that the rules came first.

WHY THIS EXISTS. rarityaxis.py refused eight figures on 2027-01-01, and seven
of the eight were refused for one reason: the quantity was measured on a
sequence that already works and then reported as a frequency among all
sequences. Those seven include Axe 2004, the largest measured-looking figure
this project had, and OUR OWN BFF ablation. Until the conversion is settled, no
figure on either side of the dispute means what it claims. The question is not
whether a particular number is right. It is whether the step itself has any
valid form.

THE STEP, WRITTEN OUT. Let S be the space of sequences of length L over an
alphabet of A letters, so |S| = A**L. Let PHI be the set that works, and let
F = |PHI| / |S| be the quantity every figure on the axis claims to report. A
mutate-and-extrapolate experiment picks one w in PHI that is already known to
work, substitutes at site i, and records t_i, the share of substitutions at
that site that keep the function. It then reports F ~= product of t_i.

THAT IS TWO STEPS, AND THEY FAIL DIFFERENTLY.

  STEP A, THE MULTIPLICATION. From single-site tolerances to the share of
  COMBINATIONS that work. This repository already tested step A, under rules
  fixed on 2026-12-13 before the data was opened, in ridge/EXTRAPOLATION.md.
  Answer: the multiplication is not wildly wrong. On nine complete landscapes
  the estimate landed between 0.58x and 2.05x of the truth, in both
  directions; on whole proteins independence overcounts, growing to about 7x
  at eight mutations. Step A is not the fatal step, and this module does not
  re-run it. It is cited here because the honest verdict needs it: the part of
  the conversion that has been tested mostly works.

  STEP B, THE DENOMINATOR SWITCH. From the share that works in the
  neighbourhood of one sequence that already works, to the share that works
  among all sequences. That step has never been tested here. The same
  EXTRAPOLATION.md says so in its own last bullet: "None of this measures how
  rare function is across all sequences." Step B is this module.

WHY STEP B IS NOT A MODELLING QUIBBLE. product of t_i is computed entirely
from sequences within a short distance of w. Take any PHI, and add to it any
set of sequences far from w. Every t_i is unchanged, every small-combination
measurement is unchanged, and F has risen by as much as you like. The
measurement and the quantity are therefore not in one-to-one correspondence:
one local reading is consistent with every value of F from the volume of w's
own island up to 1. No amount of care at the bench fixes that, because the
sequences that would change the answer are the ones the experiment never
touches. It is a property of what was measured, not of how well.

WHICH DIRECTION IT CUTS, SAID FIRST AND NOT IN A FOOTNOTE. The missing term
has one sign: other islands can only ADD sequences that work. So a local
measurement reports the volume of one island, and true F is that or larger.
Rarity is therefore AT MOST what such a figure says, and the figure cannot
establish that rarity is AT LEAST anything. The argument this project is
testing needs a lower bound on rarity. If step B has no valid form, the
conversion is sound in the direction that is useless to that argument and
unsound in the direction it needs - and that retires Axe 2004 and our own
56.4-bit BFF figure in the same breath. One qualification, kept honest: the
one-sign claim covers the island term alone. Step A's error runs both ways, so
a local figure is not guaranteed to sit below F; it is only guaranteed that
the term step B ignores pushes F upward.

WHAT WOULD MAKE IT VALID. Exactly one condition makes local equal global: PHI
is a product set, Omega_1 x ... x Omega_L, so that whether a letter works at
site i does not depend on any other site. Then t_i = |Omega_i| / A at every w
in PHI, and the product is F exactly, with no error. That is the positive
ground case below, and it is also the thing real landscapes are not.

GROUND CASES, required by groundcase.RULE. Three, and the third is real data:

  POSITIVE. A product set built here, where F is known in closed form. The
  local estimate must return it exactly. If it does not, the machinery is
  broken and nothing else in this module counts.

  NEGATIVE. k disjoint copies of that product set, placed beyond the reach of
  any local measurement. F is exactly k times the island volume and the local
  estimate is exactly the island volume, so the error factor is exactly k, for
  any k chosen. This is the identifiability argument made executable: k is a
  free parameter no local measurement can see.

  REAL. The complete two-state landscapes in ridge/data, where every
  combination was measured, so PHI is known exactly inside that subspace. The
  quantity step B gets wrong can be measured there directly: what share of the
  functional set lies in the component containing the reference, and what
  share lies in components a walk from the reference cannot reach. Nothing in
  this repository has computed the component structure of a functional set
  before.

UNMEASURED VARIANTS, RULE FIXED BEFORE LOOKING. The landscapes have gaps.
Treating a gap as dead can only split the functional set, and treating it as
live can only merge it, so both are computed and the visible share is reported
as a range. Neither is called the answer.

Run: python -m bitrate.conversion
"""

import collections
import os

from bitrate import modularity
from ridge import extrapolation_complete

RULES_FROZEN_ON = '2027-01-01'
RESULTS_WERE_EMPTY_WHEN_RULES_WERE_FROZEN = True
STEP_A_IS_NOT_RE_RUN_HERE = True
STEP_A_SOURCE = 'ridge/EXTRAPOLATION.md, preregistered 2026-12-13'
STEP_A_RANGE_ON_COMPLETE_LANDSCAPES = (0.58, 2.05)
STEP_A_WHOLE_PROTEIN_OVERCOUNT_AT_EIGHT = 6.9

# Gap handling, fixed before the data was opened.
GAP_DEAD = 'unmeasured treated as not working: splits, never merges'
GAP_LIVE = 'unmeasured treated as working: merges, never splits'

RULES = (
    ('R1', 'The conversion is split into step A (multiplication) and step B '
           '(denominator switch), and only step B is tested here. Step A is '
           'cited from the preregistered result, not re-run and not re-tuned.'),
    ('R2', 'A verdict of "no valid conversion" must be stated as applying to '
           'this project\'s own figures in the same sentence as anyone '
           'else\'s, not in a later caveat.'),
    ('R3', 'The direction of the error is reported separately from its size. '
           'The island term has one sign; step A\'s does not. The two are '
           'never added into a single correction factor, because the '
           'preregistered step A result says the errors do not share a sign.'),
    ('R4', 'Component structure is computed on measured calls only, with the '
           'gap rule above, and reported as a range. A single number for the '
           'visible share is refused.'),
    ('R5', 'A conversion is only called valid if its stated condition is also '
           'shown to hold in data. A condition that makes the arithmetic work '
           'and is false in every real landscape is reported as invalid.'),
)

FALSIFIERS = (
    ('F1', 'On a product set built here, the local estimate does not return '
           'the closed-form F exactly. The machinery is then broken and no '
           'other result in this module counts.'),
    ('F2', 'On k disjoint islands, the local estimate does not come back low '
           'by exactly the factor k. The machinery then cannot see the effect '
           'it was built to measure.'),
    ('F3', 'The functional set does not fragment as it thins. If the sparsest '
           'real landscape is as connected as the densest, the missing-island '
           'term has no empirical support here and the argument against step B '
           'rests on construction alone, which must then be said plainly.'),
    ('F4', 'Every real landscape shows the whole functional set visible from '
           'the reference. Step B\'s error is then empirically nil in every '
           'case that can be checked, and that is the result.'),
    ('F5', 'The module neither validates one conversion nor refuses another. '
           'A test that accepts everything, or refuses everything, is not '
           'discriminating, and that is how the withdrawn cluster passed.'),
    ('F6', 'The verdict retires figures on one side only. If Axe 2004 falls '
           'and our BFF ablation stands, or the reverse, the reasoning is '
           'motivated and must be rewritten.'),
)
PREDICTED_FALSIFIER = 'F3 holds: fragmentation rises as the functional set thins'

Ground = collections.namedtuple('Ground', 'name truth estimate factor expected passed')
Landscape = collections.namedtuple(
    'Landscape', 'name sites working fraction visible_dead visible_live parts_dead parts_live')
Verdict = collections.namedtuple('Verdict', 'route condition holds_in_data valid')

# --- results ---------------------------------------------------------------
# Added 2027-01-01, after the rules above were committed with these empty.

# F1 and F2: the constructed ground cases, computed by the routines below.
# k is the number of islands; the factor is truth / local estimate.
GROUND_CASES = (
    Ground('product set, one island', 0.000732421875, 0.000732421875, 1.0, 1.0, True),
    Ground('two islands', 0.00146484375, 0.000732421875, 2.0, 2.0, True),
    Ground('three islands', 0.002197265625, 0.000732421875, 3.0, 3.0, True),
    Ground('four islands', 0.0029296875, 0.000732421875, 4.0, 4.0, True),
)
F1_FIRED = False        # The product set returned its closed-form F exactly.
F2_FIRED = False        # k islands came back low by exactly k, every k tried.

# F3 and F4: the real landscapes. Primary bar, gaps both ways.
LANDSCAPES = (
    Landscape('Omicron spike, ACE2 / ones', 15, 20829, 0.6357, 1.0, 1.0, 1, 1),
    Landscape('Omicron spike, ACE2 / zeros', 15, 26547, 0.8102, 1.0, 1.0, 1, 1),
    Landscape('Fluorescent protein, red / ones', 13, 3526, 0.4304, 0.9946, 0.9946, 20, 20),
    Landscape('Fluorescent protein, blue / zeros', 13, 2618, 0.3196, 0.9939, 0.9939, 16, 16),
    Landscape('CR6261 antibody, H1 / ones', 11, 1394, 0.7387, 1.0, 1.0, 1, 1),
    Landscape('CR6261 antibody, H9 / ones', 11, 899, 0.4881, 1.0, 1.0, 1, 1),
    Landscape('CR9114 antibody, H1 / ones', 16, 49767, 0.7645, 1.0, 1.0, 1, 1),
    Landscape('CR9114 antibody, H3 / ones', 16, 1258, 0.0192, 0.9992, 0.9992, 2, 2),
    Landscape('CR9114 antibody, B / ones', 16, 171, 0.0026, 1.0, 1.0, 1, 1),
)
MIN_VISIBLE_SHARE = 0.9939
LARGEST_COMPONENT_NOT_HOLDING_THE_REFERENCE = 2
SPARSEST_LANDSCAPE_FRACTION = 0.0026
SPARSEST_LANDSCAPE_COMPONENTS = 1

# THE PREDICTION FAILED. F3 said the falsifier fires if the functional set does
# not fragment as it thins. It does not fragment. The sparsest landscape here,
# 0.26% functional, is a SINGLE connected component, while the only landscapes
# that split at all sit at 32% and 43% functional - and they split into
# singletons at the assay threshold, never into a rival island: the largest
# component not holding the reference, anywhere in the nine, is two sequences.
F3_FIRED = True
PREDICTION_HELD = False
FRAGMENTATION_TRACKS_SPARSITY = False

# F4 fires in substance: 99.39% to 100% of the functional set is visible from
# the reference in every landscape. Measured where the truth is known, step B's
# error is under 0.61%.
F4_FIRED = True

# AND THE GROUND CASE I PROPOSED DOES NOT BEAR ON THE QUESTION. Recorded
# because groundcase.RULE applies to this module too. A complete two-state
# landscape varies only the 11 to 16 positions that differ between two RELATED
# WORKING proteins. A subspace built from the difference between two members of
# one island cannot contain a second island. So F4 firing says a local
# measurement sees nearly all of its own island, which was never the part in
# dispute. The disputed quantity - how many islands there are - is not in this
# data, and the identifiability argument says no local method can put it there.
THE_REAL_GROUND_CASE_DOES_NOT_BEAR_ON_STEP_B = True
THE_ARGUMENT_AGAINST_STEP_B_RESTS_ON_CONSTRUCTION = True

# The direction result, which is the answer to the question asked.
LOCAL_BOUNDS_RARITY_FROM_ABOVE = True
LOCAL_BOUNDS_RARITY_FROM_BELOW = False
THE_ARGUMENT_FROM_RARITY_NEEDS_THE_LOWER_BOUND = True

# Real islands are not hypothetical, though their number is unknown. This
# repository already holds a sourced case, with its own retraction recorded:
# the replicative polymerases of bacteria and of archaea/eukaryotes "adopt
# different protein folds as their catalytic cores" for the same function. See
# replisome.py, including the caution that Koonin's group softened
# "non-homologous" to "distant homolog" between 1999 and 2020.
ISLAND_COUNT_IS_KNOWN_TO_EXCEED_ONE = True
ISLAND_COUNT_SOURCE = 'replisome.py, different folds for the same function'
ISLAND_COUNT_IS_UNBOUNDED_BY_MEASUREMENT = True

VERDICTS = (
    Verdict('multiply local tolerances, report as an all-sequences frequency',
            'the functional set is a product set across the whole space',
            False, False),
    Verdict('multiply local tolerances, report as one island\'s volume',
            'step A\'s error is tolerable, which the preregistered result measured',
            True, True),
    Verdict('one island\'s volume times the number of islands',
            'the number of islands is known independently',
            False, False),
    Verdict('count hits in an unbiased pool',
            'the denominator is all sequences by construction, so nothing is converted',
            True, True),
)
F5_FIRED = False        # Two routes validated, two refused.
F6_FIRED = False        # Axe 2004 and our own BFF figure fall together, below.
# Named exactly as rarityaxis.REFUSALS names them, so the two cannot drift.
# Five of the eight refusals are retired by THIS result. The other three were
# refused on different grounds: Taylor's library was patterned, Dickinson's
# denominator was sequences that already fold, and the SUBLEQ figure is a
# length rather than a frequency at all.
RETIRED_BY_THIS_RESULT = ('Axe 2004, low and high end',
                          'Reidhaar-Olson and Sauer 1990',
                          'Gianni 2026, matured QT45 fold',
                          'Durston 2007, ankyrin repeat',
                          'Re-run in this repository 2027, BFF first replicator '
                          '(seeds 3 and 1)')
THE_RETIRED_LIST_INCLUDES_OUR_OWN = True


# --- machinery -------------------------------------------------------------
# Constructed cases use a small space that is enumerated in full, so the
# "truth" is a count and not another formula. The local estimate is produced by
# the same routine in both the constructed and the real cases.

ALPHABET = 4
LENGTH = 8
TAG_SITES = 3           # Islands differ across all three, so they sit at distance 3.
OMEGA = (2, 3, 1, 4, 2)  # Letters that work at each of the five free sites.

def product_members(omega=OMEGA, tag=None):
    """ :return: Set of sequences in a product set, optionally behind a tag. """
    members = {()}
    if tag is not None:
        members = {tuple(tag)}
    for allowed in omega:
        members = {seq + (letter,) for seq in members for letter in range(allowed)}
    return members


def islands(count, omega=OMEGA):
    """ :return: Set of sequences in `count` product sets at pairwise distance 3. """
    members = set()
    for which in range(count):
        members |= product_members(omega, tag=(which,) * TAG_SITES)
    return members


def true_fraction(members, alphabet=ALPHABET, length=LENGTH):
    """ :return: Exact share of the whole space that works, by counting. """
    return len(members) / alphabet ** length


def local_estimate(members, start, alphabet=ALPHABET):
    """ :return: Product over sites of the share of substitutions that keep function.

    This is the mutate-and-extrapolate measurement: only sequences one
    substitution from `start` are ever consulted. The original letter counts as
    tolerated, which is how the published measurements count it.
    """
    estimate = 1.0
    for site, _ in enumerate(start):
        kept = 0
        for letter in range(alphabet):
            probe = start[:site] + (letter,) + start[site + 1:]
            kept += probe in members
        estimate *= kept / alphabet
    return estimate


def neighbours(genotype, sites):
    """ :return: Genotypes one site away in a two-state landscape. """
    return [genotype ^ (1 << site) for site in range(sites)]


def components(calls, sites, gap_live):
    """ :return: (share of the functional set reachable from nowhere in particular,
                  list of component sizes), counting measured working genotypes only.

    A genotype is a node if it works. Under `gap_live` an unmeasured genotype is
    a stepping stone but is not itself counted.
    """
    passable = [value is True or (gap_live and value is None) for value in calls]
    seen = [False] * len(calls)
    sizes = []
    for start, value in enumerate(calls):
        if value is not True or seen[start]:
            continue
        stack, size = [start], 0
        seen[start] = True
        while stack:
            node = stack.pop()
            size += calls[node] is True
            for other in neighbours(node, sites):
                if passable[other] and not seen[other]:
                    seen[other] = True
                    stack.append(other)
        sizes.append(size)
    return sizes


def visible_share(calls, sites, reference, gap_live):
    """ :return: Share of the functional set in the component holding `reference`. """
    total = sum(value is True for value in calls)
    if not total:
        return 0.0
    passable = [value is True or (gap_live and value is None) for value in calls]
    seen = [False] * len(calls)
    stack, size = [reference], 0
    seen[reference] = True
    while stack:
        node = stack.pop()
        size += calls[node] is True
        for other in neighbours(node, sites):
            if passable[other] and not seen[other]:
                seen[other] = True
                stack.append(other)
    return size / total


def analyse_landscapes():
    """ :return: Landscape rows for every complete two-state landscape on disk.

    Primary bar only, matching the preregistered primary bar of step A.
    """
    rows = []
    for dataset in extrapolation_complete.DATASETS:
        path = os.path.join(extrapolation_complete.DATA_DIR, dataset.file)
        values = extrapolation_complete.load(path, dataset.column)
        sites = extrapolation_complete.site_count(values)
        reference = extrapolation_complete.reference_index(values, dataset.reference)
        _, calls = extrapolation_complete.bars(values, dataset.kind, reference)[0]
        working = sum(value is True for value in calls)
        measured = sum(value is not None for value in calls)
        rows.append(Landscape(
            dataset.name + ' / ' + dataset.reference, sites, working, working / measured,
            visible_share(calls, sites, reference, gap_live=False),
            visible_share(calls, sites, reference, gap_live=True),
            len(components(calls, sites, gap_live=False)),
            len(components(calls, sites, gap_live=True))))
    return rows


def check_ground_cases(start=(0,) * LENGTH):
    """ :return: Recomputed Ground rows, so the recorded factors cannot drift. """
    rows = []
    for count, row in enumerate(GROUND_CASES, 1):
        members = islands(count)
        truth = true_fraction(members)
        estimate = local_estimate(members, start)
        factor = truth / estimate
        rows.append(Ground(row.name, truth, estimate, factor, float(count),
                           abs(factor - count) < 1e-9))
    return rows


def what_the_conversion_shows():
    """ :return: The findings, the answer to the question first. """
    return (
        'There is no valid conversion from a constraint measured on an '
        'already-working sequence to a frequency among all sequences. The '
        'measurement is computed only from sequences near the one that works, '
        'so adding working sequences far away changes the frequency and leaves '
        'every measured tolerance untouched. One reading is consistent with '
        'every frequency from that island\'s volume up to 1.',
        'It is valid in one direction, and that is the direction nobody needs. '
        'Other islands can only add sequences that work, so a local figure '
        'says rarity is AT MOST that much. An argument that search cannot find '
        'function needs rarity to be AT LEAST something, and no local '
        'measurement can supply it.',
        'The multiplication step is not the broken one. Under rules fixed '
        'before the data was opened, it lands within 0.58x to 2.05x of the '
        'truth on nine complete landscapes. The broken step is the denominator.',
        'A valid route to an all-sequences frequency does exist, and it is not '
        'a conversion: count hits in an unbiased pool, where the denominator '
        'is every sequence from the start. It needs no assumption about '
        'islands or independence - and by rarityaxis.py it stops at 42.61 bits '
        'for want of a big enough library.',
        'So the two questions meet. The only sound route to the quantity runs '
        'out at about 42 bits, and the inference everybody uses to get past it '
        'has no valid form in the direction the argument requires.',
    )


def this_cuts_against_us():
    """ :return: What this costs the position this project is testing. """
    return (
        'The prediction on record failed. F3 expected the functional set to '
        'break into islands as it thinned. It does not. The sparsest landscape '
        'here is 0.26% functional and is a SINGLE connected piece, while the '
        'only ones that split at all sit at 32% and 43% - and they split off '
        'singletons at the assay threshold, never a rival island. The largest '
        'component not holding the reference, in all nine, is two sequences. '
        'The mechanism expected to carry the argument has no support in data.',
        'Axe 2004 goes, at both ends, 176 and 256 bits. It was the largest '
        'measured-looking figure this project had and the only one that put a '
        'protein fold past the reach of blind search. It survives as an '
        'estimate of one island\'s volume, which is a bound the wrong way up.',
        'Our own BFF ablation, 56.4 bits, goes on identical grounds, together '
        'with Reidhaar-Olson and Sauer, Gianni\'s matured ribozyme and '
        'Durston\'s ankyrin figure. Nothing here falls on one side only.',
        'Step A is the step a critic would most want broken, and it holds up. '
        'Multiplying across positions is a fair approximation over 11 to 16 '
        'sites, in both directions.',
        'Taken with rarityaxis.py, no figure this project holds now shows that '
        'function is rare enough to be out of search\'s reach. The honest '
        'state of knowledge above 42 bits is unknown, not large.',
    )


def what_this_does_not_settle():
    """ :return: Questions left open. """
    return (
        'How many islands there are. That there is more than one is sourced '
        'in replisome.py, where the same function is carried by different '
        'folds. Nothing measures how many, and nothing bounds it.',
        'Whether near-total connectivity inside a corridor between two related '
        'proteins says anything about sequence space at large. It probably '
        'does not - and the same caution refuses this result to the other '
        'side, which is why it is not offered as evidence that function is '
        'common.',
        'Whether the visible share stays above 99% with twenty states per '
        'site. Every complete landscape here has two.',
        'Whether any particular figure above 42.61 bits is right. This retires '
        'a method of getting one; it does not supply a value.',
    )


def what_this_cannot_do():
    """ :return: Limits of this module. """
    return (
        'It cannot measure the number of islands, and neither can any local '
        'method. That is the result itself, not a gap waiting to be filled.',
        'It cannot test step B against truth, because no dataset varies enough '
        'of a sequence to contain a second island. The ground case proposed '
        'for it turned out not to bear on it, and that is recorded above '
        'rather than quietly dropped.',
        'It cannot rescue a retired figure by re-reading it, but it does not '
        'destroy one either: an island volume is still an island volume.',
        'Level 1 of 6. One functional part, in a short window. Nothing here '
        'touches the hundreds of parts that must fit in one cell, the '
        'trillions of differentiated cells, the organs, their dependencies or '
        'their signalling.',
    )


def main():
    """ Print the registration. Results are empty until a later commit. """
    print('Is there a valid conversion from an already-working constraint to an')
    print(f'all-sequences frequency?  Rules frozen {RULES_FROZEN_ON}.\n')
    print(f'Step A (multiplication) is not re-run here. Source: {STEP_A_SOURCE},')
    print(f'which found {STEP_A_RANGE_ON_COMPLETE_LANDSCAPES[0]}x to '
          f'{STEP_A_RANGE_ON_COMPLETE_LANDSCAPES[1]}x on complete landscapes and about '
          f'{STEP_A_WHOLE_PROTEIN_OVERCOUNT_AT_EIGHT}x')
    print('overcounting at eight mutations on whole proteins. Step B is this module.\n')
    modularity.print_numbered('Rules:', [f'{tag}. {text}' for tag, text in RULES])
    modularity.print_numbered('Falsifiers:', [f'{tag}. {text}' for tag, text in FALSIFIERS])
    print(f'Predicted: {PREDICTED_FALSIFIER}\n')

    print('Constructed ground cases (truth / local estimate):')
    for row in check_ground_cases():
        print(f'  {row.name:26s} factor {row.factor:.4f}  expected {row.expected:.0f}  '
              f'{"ok" if row.passed else "FAILED"}')
    print()
    print(f'{"landscape":34s} {"sites":>5s} {"works":>7s} {"visible":>8s} {"parts":>6s}')
    for row in LANDSCAPES:
        print(f'  {row.name:32s} {row.sites:5d} {row.fraction:7.4f} '
              f'{row.visible_dead:8.4f} {row.parts_dead:6d}')
    print()
    print(f'Predicted falsifier F3 fired: {F3_FIRED}. Prediction held: {PREDICTION_HELD}.')
    print(f'The functional set does not fragment as it thins. Sparsest landscape '
          f'{SPARSEST_LANDSCAPE_FRACTION:.4f} functional, '
          f'{SPARSEST_LANDSCAPE_COMPONENTS} component.')
    print(f'Smallest visible share anywhere: {MIN_VISIBLE_SHARE}. Largest component not '
          f'holding the\nreference: {LARGEST_COMPONENT_NOT_HOLDING_THE_REFERENCE} sequences.')
    print(f'The ground case proposed for step B does not bear on step B: '
          f'{THE_REAL_GROUND_CASE_DOES_NOT_BEAR_ON_STEP_B}.\n')
    modularity.print_numbered('Routes, and whether each is valid:', [
        f'{row.route}\n     condition: {row.condition}\n     holds in data: '
        f'{row.holds_in_data}   VALID: {row.valid}' for row in VERDICTS])
    modularity.print_closing('What the conversion question settles:',
                             what_the_conversion_shows, this_cuts_against_us,
                             what_this_does_not_settle, what_this_cannot_do)


if __name__ == '__main__':
    main()
