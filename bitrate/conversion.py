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

# --- results ---------------------------------------------------------------
# Empty at freeze. Filled in a later commit.
GROUND_CASES = ()
LANDSCAPES = ()
VERDICTS = ()


# --- machinery -------------------------------------------------------------
# Constructed cases use a small space that is enumerated in full, so the
# "truth" is a count and not another formula. The local estimate is produced by
# the same routine in both the constructed and the real cases.

ALPHABET = 4
LENGTH = 8
TAG_SITES = 3           # Islands differ across all three, so they sit at distance 3.
OMEGA = (2, 3, 1, 4, 2)  # Letters that work at each of the five free sites.

Ground = collections.namedtuple('Ground', 'name truth estimate factor expected passed')
Landscape = collections.namedtuple(
    'Landscape', 'name sites working fraction visible_dead visible_live parts_dead parts_live')
Verdict = collections.namedtuple('Verdict', 'route condition holds_in_data valid')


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
    if not GROUND_CASES:
        print('Results are empty. The rules above were committed before any value.')


if __name__ == '__main__':
    main()
