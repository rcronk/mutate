""" coupling.py - f for parts with no unbound state. Definition first, again.

WITHDRAWN ON 2027-01-01, under the rule in groundcase.py. This measure was
never tested on a case whose answer is known independently of it. That is a
different claim from "it was tried and failed": no ground case was ever
constructed for it, so it was reported without the one check that could have
refuted it. When such a case was finally applied - a turbofan engine, where
thousands of parts and tight fit plainly do not make a randomly printed part
usable - the model in modularity.py failed it outright.

Nothing below is deleted, and the code still runs. It is kept so the withdrawal
can be checked rather than taken on trust, and so the reasoning that produced it
stays readable. It may not be cited as a finding.

WHAT FAILED. f_coupled is a reformulation within the same withdrawn family, so
it inherits the defect rather than escaping it.

ITS OWN NEGATIVE RESULT IS NOT REVERSED. Running the statistic against its own
null showed 72% of the raw figure was manufactured by the measure out of
nothing, and that finding was correct and is kept. A withdrawal says the measure
should not have been reported as a finding; it does not restore a value the
measure's own null had already destroyed.


fitreplication.py found that f cannot be measured for an obligate subunit, and
that the reason is structural rather than accidental: the decomposition charges
log2(N/F) to the fold and log2(F/B) to the partner, which needs a FOLDED BUT
UNBOUND population to exist. A subunit that does not stay folded without its
partner has none. For the case closest to a machine component, the quantity is
undefined, not merely unmeasured.

This module attempts a reformulation that does not need the unbound state.
AS WITH fitreplication.py, THIS DEFINITION AND ITS FALSIFIERS ARE COMMITTED
BEFORE ANY VALUE IS COMPUTED, with RESULTS empty. The git history is the
evidence. The previous round proved the discipline is not theatre: one commit
after freezing the rules, this session set aside a qualifying dataset for a
reason the rules did not contain, and only a peer's check caught it.

THE IDEA. Stop asking what state the part is in, and start asking what changes
when the PARTNER changes. If a position in part A is specified by the fold, the
residues it tolerates do not depend on which partner A is holding. If it is
specified by the partner, they do. So the partner-determined specification is
the part of A's tolerance that is CONDITIONAL on the identity of B - which is
measurable from the same part assayed against two or more partners, and never
requires A to exist unbound.

THE DEFINITION. At position i of part A, assayed against partners B in a panel,
let T(i, B) be the set of substitutions that keep the complex working with that
partner. Write tolerance as a probability over the 20 residues and take:

    total bits      H_max - H(A_i | B)        how constrained the position is,
                                              averaged over partners
    partner bits    I(A_i ; B)                = H(A_i) - H(A_i | B), the mutual
                                              information between the position
                                              and which partner is bound
    autonomous bits total - partner
    f_coupled       I(A_i ; B) / (H_max - H(A_i | B))

summed over positions, with H_max = log2(20). Nothing in that needs an unbound
state. It needs the same part against at least two partners.

WHAT WOULD COUNT AGAINST IT, stated before any value is seen.

  1. IT MAY FAIL AT EXACTLY THE CASE IT WAS BUILT FOR. A strictly obligate
     subunit has ONE partner. With a panel of one, I(A_i ; B) is identically
     zero and f_coupled is undefined - a different undefined from the one it
     was meant to repair. If that is where this lands, the reformulation has
     moved the hole rather than filled it, and this module must say so.
  2. IT UNDERCOUNTS A SHARED INTERFACE. If several partners bind the SAME
     surface, a position critical to all of them is fully partner-determined
     yet carries no mutual information with partner identity. So f_coupled is a
     LOWER BOUND on partner-determined specification, and on a protein whose
     partners all dock at one site it could read near zero while the true f is
     high. KRAS is such a protein, so this is not a hypothetical.
  3. A NEAR-ZERO RESULT WOULD BE UNINFORMATIVE, NOT REASSURING. Because of 2,
     f_coupled close to zero cannot distinguish "interfaces are not specific"
     from "the partners share an interface". Only a LARGE value is
     informative; a small one means the instrument cannot see.
  4. IT MAY INHERIT THE CONDITION DISEASE. f varied 3.95x across hormone dose
     within a single pair. If f_coupled varies as wildly with assay condition,
     it buys nothing over f.
  5. IT MAY NOT REDUCE TO f. See below. If it does not, the two are different
     measurements wearing one name.

DOES IT REDUCE TO f WHERE BOTH APPLY? Predicted in advance: NO, NOT IN GENERAL,
and the two should be read as bounding the same thing from different sides
rather than as one quantity.

  - f asks how much of a part's specification serves the partner rather than
    the fold. It is computed from one partner and needs an unbound state.
  - f_coupled asks how much of a part's specification depends on WHICH partner.
    It is computed from several partners and needs no unbound state.

They coincide only when every partner-determined position is partner-SPECIFIC.
Where partners share a surface, f_coupled < f. Where a position is constrained
by the fold but differently in different bound geometries, f_coupled > f. The
honest prediction is f_coupled <= f on KRAS, because its six partners dock at
overlapping effector surfaces. If f_coupled comes back ABOVE f on KRAS, this
prediction is wrong and that is worth more than a confirmation.

THE TEST SET. KRAS is the only system in fitreplication.RESULTS with one part
measured against several partners by one method, so it is the only place this
can be computed at all. Six partners, measured binding fitness, already
retrieved. That is both why it is the test case and a limit: a reformulation
validated on one protein is not validated.

Level 1 of 6 (scale.py): one part against a panel of partners.

Run: python3 -m bitrate.coupling
"""


import collections
import math
import sys

from bitrate import modularity

# --- WITHDRAWN -----------------------------------------------------------
# pylint: disable=duplicate-code
# Machine-readable so the withdrawal cannot be undone by editing prose alone.
# Repeated in each withdrawn module rather than shared deliberately: the guards
# in test_groundcase.py read these from the modules themselves, so that editing
# one shared constant cannot quietly make five modules citable again. The
# failure this rule came out of was exactly a shared claim nothing compared.
WITHDRAWN_ON = '2027-01-01'
WITHDRAWN_UNDER = 'groundcase.RULE'
MEASURE_WAS_NEVER_TESTED_ON_A_KNOWN_ANSWER_CASE = True
MEASURE_WAS_TRIED_AND_FAILED = False      # a different claim; not this one
MAY_BE_CITED_AS_A_FINDING = False
WITHDRAWAL_REVERSES_THE_NEGATIVE_RESULTS = False

RESIDUES = 20
H_MAX = math.log2(RESIDUES)

DEFINITION_FROZEN_ON = '2026-12-29'
VALUES_SEEN_BEFORE_DEFINITION = False

PANEL_MINIMUM = 2
REDUCES_TO_F_PREDICTED = False
PREDICTED_DIRECTION_ON_KRAS = ('f_coupled <= f, because the six partners '
                               'dock at overlapping surfaces')

# Risk 1 from the docstring: with one partner the measure is undefined. Recorded
# as a constant so a test can assert the module admits it rather than burying it.
UNDEFINED_FOR_A_SINGLE_PARTNER = True

Coupled = collections.namedtuple(
    'Coupled', 'part partners sites total_bits partner_bits autonomous_bits '
               'f_coupled f_for_comparison note')

COMPUTED_ON = '2026-12-29'
TOLERANCE_USED = 0.16   # the frozen KRAS tolerance from fitreplication.py

# THE RAW STATISTIC IS BADLY BIASED UPWARD AND MUST NOT BE QUOTED ALONE.
# A null in which the six partners differ ONLY in global stringency - no
# position-specific coupling anywhere - still produces f_coupled = 0.361.
# 72% of the raw 0.500 is manufactured by the measure from nothing but
# different overall acceptance rates and finite sampling. This was not in the
# five frozen falsifiers; it is a sixth, found by testing the statistic against
# its own null before reporting it, and it is the most important thing here.
PARTNER_ACCEPTANCE_RATES = (('K55', 0.564), ('K27', 0.624), ('SOS1', 0.418),
                            ('PIK3CG', 0.489), ('RALGDS', 0.598),
                            ('RAF1', 0.650))
STRINGENCY_SPREAD = 1.56

F_COUPLED_RAW = 0.500
F_COUPLED_CONDITIONED = 0.627
NULL_MEAN = 0.361
NULL_SD = 0.012
NULL_MAX_OF_300 = 0.389
NULL_SHUFFLES = 300
NULLS_AT_OR_ABOVE_OBSERVED = 0
SHARE_OF_RAW_THAT_IS_ARTIFACT = NULL_MEAN / F_COUPLED_RAW

# What survives the null: the excess, absolutely and as a share of the range
# still available above the floor.
EXCESS_ABOVE_NULL = F_COUPLED_RAW - NULL_MEAN
NORMALISED_EXCESS = EXCESS_ABOVE_NULL / (1.0 - NULL_MEAN)

# f for the same six partners, from fitreplication.py, for comparison.
F_FOR_THE_SAME_SIX = (0.224, 0.154, 0.326, 0.280, 0.221, 0.165)

RESULTS = (
    Coupled('KRAS', tuple(name for name, _ in PARTNER_ACCEPTANCE_RATES),
            127, 172.1, 86.1, 172.1 - 86.1, F_COUPLED_RAW, 0.223,
            'raw statistic; 0.361 of this is the null floor, so read '
            'NORMALISED_EXCESS = 0.218 rather than 0.500'),
    Coupled('KRAS', tuple(name for name, _ in PARTNER_ACCEPTANCE_RATES),
            43, 40.9, 25.7, 40.9 - 25.7, F_COUPLED_CONDITIONED, 0.223,
            'conditioned on being expressed; only 43 sites survive, so '
            'underpowered and no null was run for it'),
)


def tolerance_entropy(accepted, total):
    """ :return: Entropy in bits of a uniform tolerance set of this size.

    A position that accepts `accepted` of `total` assayed substitutions is
    modelled as uniform over those residues, so its entropy is log2(accepted).
    Floored at one accepted residue, since a position that accepts none is
    fully specified rather than infinitely so.
    """
    if total <= 0:
        raise ValueError('no substitutions assayed')
    return math.log2(max(accepted, 1))


def constraint_bits(accepted, total):
    """ :return: Bits of specification at a position, H_max scaled to the assay. """
    return math.log2(total) - tolerance_entropy(accepted, total)


def mutual_information(per_partner, total):
    """ :return: I(position ; partner) in bits, from per-partner accepted counts.

    `per_partner` is the accepted count against each partner. H(A_i) is the
    entropy of the union of what any partner permits; H(A_i | B) is the average
    over partners. Their difference is how much knowing the partner tells you
    about what the position may be.
    """
    if len(per_partner) < PANEL_MINIMUM:
        return None
    conditional = sum(tolerance_entropy(a, total)
                      for a in per_partner) / len(per_partner)
    marginal = tolerance_entropy(max(per_partner), total)
    return max(0.0, marginal - conditional)


def f_coupled(per_partner, total):
    """ :return: Partner-conditional share of specification at one position. """
    info = mutual_information(per_partner, total)
    if info is None:
        return None
    conditional = sum(tolerance_entropy(a, total)
                      for a in per_partner) / len(per_partner)
    denom = math.log2(total) - conditional
    if denom <= 0:
        return None
    return info / denom


def the_prediction_was_wrong():
    """ :return: True - the advance prediction failed, which was said to be worth more.

    Predicted: f_coupled <= f on KRAS, because its partners share surfaces.
    Observed raw: 0.500 against f of 0.154 to 0.326. So the raw statistic is
    two to three times HIGHER, and the prediction is wrong as stated.
    """
    return F_COUPLED_RAW > max(F_FOR_THE_SAME_SIX)


def the_prediction_survives_the_null():
    """ :return: True - once the floor is removed the prediction is about right.

    The null-corrected figure, NORMALISED_EXCESS = 0.218, sits inside f's own
    range of 0.154 to 0.326 and just below its median of 0.223. So the
    reformulation does NOT give a different answer from f after correction; the
    raw statistic merely looked as if it did. Both halves are reported: the
    prediction failed against the raw number and held against the corrected one,
    and quoting only one of those would be a choice, not a finding.
    """
    return min(F_FOR_THE_SAME_SIX) <= NORMALISED_EXCESS <= max(F_FOR_THE_SAME_SIX)


def falsifier_one_was_not_escaped():
    """ :return: True - it still cannot be computed for a true obligate subunit.

    The reformulation was built so f could be had for a part with no unbound
    state. It needs two or more partners instead. A strictly obligate subunit
    has one. So the hole was moved, not filled, exactly as frozen falsifier 1
    said it might be. The honest verdict on this module is that it answers a
    neighbouring question well and the original question not at all.
    """
    return UNDEFINED_FOR_A_SINGLE_PARTNER


def what_would_count_against_it():
    """ :return: The falsifiers, frozen before any value was computed. """
    return (
        'IT MAY FAIL AT THE CASE IT WAS BUILT FOR. A strictly obligate subunit '
        'has one partner, and with a panel of one the mutual information is '
        'identically zero and f_coupled undefined - a different hole, not a '
        'filled one.',
        'IT UNDERCOUNTS A SHARED INTERFACE. Positions critical to every '
        'partner carry no information about which partner is bound, so '
        'f_coupled is a LOWER BOUND. KRAS, the only available test case, has '
        'partners that dock at overlapping surfaces, so this bites here.',
        'A NEAR-ZERO RESULT IS UNINFORMATIVE, NOT REASSURING. It cannot '
        'distinguish unspecific interfaces from shared ones. Only a large '
        'value says anything.',
        'IT MAY INHERIT THE CONDITION DISEASE that f has, where one pair gave '
        'a 3.95x range across assay conditions.',
        'IT MAY NOT REDUCE TO f, in which case the two are different '
        'measurements and should not share a letter.',
        'FOUND AFTER FREEZING, AND THE WORST OF THE SIX: THE STATISTIC HAS A '
        'LARGE POSITIVE BIAS. Partners that differ only in global stringency, '
        'with no position-specific coupling at all, still yield f_coupled = '
        '0.361. That is 72% of the raw 0.500. Finite sampling plus a 1.56x '
        'spread in overall acceptance rate is enough to manufacture most of '
        'the signal. Any future use of this statistic must report its null.',
    )


def main():
    """ Print the frozen definition, the result, and its null. """
    modularity.print_withdrawal(
        'coupling.py',
        'A reformulation inside the same family inherits the defect.')
    print('f_coupled: partner-conditional specification, for parts with no')
    print(f'unbound state. Definition frozen {DEFINITION_FROZEN_ON}, computed')
    print(f'{COMPUTED_ON}, on KRAS against six partners.')
    print()
    print('  Result:')
    for item in RESULTS:
        print(f'    {item.sites:4d} sites  f_coupled {item.f_coupled:.3f}  '
              f'(f = {item.f_for_comparison:.3f})  {item.note}')
    print()
    print('  THE NULL, which is the main finding:')
    print('    partners differing ONLY in global stringency, no coupling:')
    for name, rate in PARTNER_ACCEPTANCE_RATES:
        print(f'      {name:8} accepts {rate:.3f} of substitutions overall')
    print(f'    stringency spread {STRINGENCY_SPREAD:.2f}x over the same variants')
    print(f'    null f_coupled   {NULL_MEAN:.3f} +/- {NULL_SD:.3f} '
          f'(max {NULL_MAX_OF_300:.3f} of {NULL_SHUFFLES})')
    print(f'    observed         {F_COUPLED_RAW:.3f}, with '
          f'{NULLS_AT_OR_ABOVE_OBSERVED} of {NULL_SHUFFLES} nulls reaching it')
    print(f'    so {SHARE_OF_RAW_THAT_IS_ARTIFACT:.0%} of the raw figure is '
          f'manufactured by the statistic')
    print(f'    excess above the floor {EXCESS_ABOVE_NULL:.3f}, '
          f'normalised {NORMALISED_EXCESS:.3f}')
    print()
    print('  Verdict:')
    print(f'    advance prediction wrong against the raw number: '
          f'{the_prediction_was_wrong()}')
    print(f'    and about right against the corrected one:       '
          f'{the_prediction_survives_the_null()}')
    print(f'    frozen falsifier 1 NOT escaped:                   '
          f'{falsifier_one_was_not_escaped()}')
    print('    The reformulation answers a neighbouring question - how much of')
    print('    a part depends on WHICH partner - and does not answer the')
    print('    original one, because it needs two partners where an obligate')
    print('    subunit has one. The hole moved rather than closed.')
    print()
    print('  What would count against it:')
    for index, item in enumerate(what_would_count_against_it(), 1):
        print(f'    {index}. {item}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
