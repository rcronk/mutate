""" coupling.py - f for parts with no unbound state. Definition first, again.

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

# Filled in by a LATER commit. Empty here on purpose: see the module docstring.
RESULTS = ()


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
    )


def main():
    """ Print the frozen definition, and results once they exist. """
    print('f_coupled: partner-conditional specification, for parts with no')
    print(f'unbound state. Definition frozen {DEFINITION_FROZEN_ON}, before')
    print('any value was computed.')
    print()
    if not RESULTS:
        print('  RESULTS is empty. This commit holds the definition and its')
        print('  falsifiers only; values are added in a later commit so the')
        print('  git history shows the definition came first.')
        print()
        print(f'  panel minimum: {PANEL_MINIMUM} partners')
        print(f'  reduces to f:  predicted {REDUCES_TO_F_PREDICTED}')
        print(f'  on KRAS:       {PREDICTED_DIRECTION_ON_KRAS}')
        print()
        print('  What would count against it:')
        for index, item in enumerate(what_would_count_against_it(), 1):
            print(f'    {index}. {item}')
        return 0
    return 0


if __name__ == '__main__':
    sys.exit(main())
