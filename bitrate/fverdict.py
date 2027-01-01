""" fverdict.py - whether a single f exists at all. The answer is no.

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

WHAT FAILED. This module's subject is the withdrawn quantity, so its verdict
goes with it.

ITS NEGATIVE CONCLUSIONS ARE NOT REVERSED. "A single f does not exist" and "the
worse-than-together claim is not robust" were both arguments against positions
this project held, and withdrawing the measure does not turn them into their
opposites. Withdrawing f does not establish that f is constant, and it does not
restore the clique result that the_worse_than_together_claim_is_not_robust()
retired.


Three modules tried to put a number on f, the fraction of a part's
specification fixed by what it must mate with:

  fitfraction.py    measured it once, got 0.116
  fitreplication.py measured it eleven times, got 0.071 to 0.326
  coupling.py       reformulated it to avoid needing an unbound state, and
                    found 72% of the new statistic was its own null

This module stops trying to measure f and asks whether a single f EXISTS. It
is deliberately negative and it ends the line of work rather than extending it.

WHAT WOULD HAVE TO BE TRUE. For "f = x" to be a fact about protein parts rather
than a fact about one experiment, five things would have to hold. Each is
checkable against what the project now holds, and four of the five fail.

  1. THRESHOLD INVARIANCE. f must not depend much on where the line between
     'works' and 'does not' is drawn, since that line is a choice.
     VERDICT: PARTIAL FAILURE. On the RBD, f runs 0.112 to 0.150 as the
     tolerance moves - tolerable. On PYL1 the same sweep moves it much further.
     The choice matters more than a measured constant should allow.

  2. CONDITION INVARIANCE. f must not depend on the assay conditions, which are
     also a choice.
     VERDICT: FAILS. PYL1 against ABI1 - one protein, one partner, one method -
     gives f from 0.261 to 0.066 across hormone dose. 3.95x inside a single
     pair. The other ten systems were each measured at ONE condition, so
     nothing is known about how far they would move.

  3. CONVERGENCE ACROSS SYSTEMS. Independent systems must cluster.
     VERDICT: FAILS. Eleven systems span 0.071 to 0.326, a 4.59x spread,
     against a 3x falsifier registered before any value was seen.

  4. DEFINEDNESS OVER THE DOMAIN THE ARGUMENT COVERS. f must be defined for the
     parts in dispute, which are tightly matched components.
     VERDICT: FAILS, AND THIS IS THE WORST ONE. The decomposition needs a
     folded-but-unbound population. A part that does not persist without its
     partner has none, so f is undefined there - not unmeasured, undefined.
     The reformulation built to escape that needs two or more partners, and
     such a part has one. Both formulations are blind in the same place.

  5. AGREEMENT BETWEEN FORMULATIONS. Two honest measures of one quantity should
     agree.
     VERDICT: PARTIAL FAILURE. f_coupled agrees with f only AFTER a null
     correction that removes 72% of its raw value. Uncorrected it disagreed by
     two to three times. A quantity whose measures agree only after a large
     correction is not yet a quantity.

SO f IS NOT A CONSTANT, AND modularity.py SHOULD BE READ ACCORDINGLY: its curve
is sound as arithmetic, and its x-axis carries a DECLARED UNMEASURED PARAMETER -
one that may not have a single value to be measured. The measured band 0.071 to
0.326 applies only to parts that have an autonomous existence, assayed at one
condition each. It is a sample of one corner, not an estimate of the whole.

WHAT THIS DOES AND DOES NOT MEAN FOR THE OBJECTION. Both halves matter and
neither is softened here.

  NOT REFUTED. The measured values are low, but every one comes from a part
  with an autonomous existence, because that is what the method requires.
  Tightly matched parts are excluded by construction. Low numbers from the
  measurable corner say NOTHING about the corner that cannot be measured, and
  it is the unmeasurable corner that the piston-and-piano objection is about.

  NOT CONFIRMED. No measurement anywhere shows f high for tightly matched
  parts. The expectation that it should be high is an INFERENCE from the fact
  that such a part has little autonomous specification to carry. It is an
  argument, and a reasonable one, but it is not data and this project will not
  present it as data.

  WHAT IS ESTABLISHED, and it survives the whole measured band: the advantage
  of building parts separately FALLS MONOTONICALLY as parts and interfaces are
  added, at every f from 0.071 to 0.326 and in both topologies tested. At three
  parts it is retained in full or better (108% to 148%). By twenty-four parts in
  a chain it is down to 61% at the lowest f and 13% at the highest. That
  scale-dependence is the one durable result of this line of work.

  WHAT IS NOT ESTABLISHED: that building separately becomes WORSE than building
  together. That happens for densely joined parts at 12 to 48 components
  depending on f, and never for a chain anywhere in 3 to 48. The earlier
  write-up leaned on the clique case; it is real but topology-dependent, and
  no real machine's contact graph has been used here.

Level 1 of 6 (scale.py). Run: python3 -m bitrate.fverdict
"""


import collections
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

Condition = collections.namedtuple('Condition', 'number name requirement verdict evidence')

FAILS = 'FAILS'
PARTIAL = 'PARTIAL FAILURE'
HOLDS = 'HOLDS'

CONDITIONS = (
    Condition(1, 'threshold invariance',
              'f must not turn on where the works/fails line is drawn',
              PARTIAL,
              'RBD moves 0.112 to 0.150 across the sweep, which is tolerable; '
              'PYL1 moves much further on the same kind of sweep'),
    Condition(2, 'condition invariance',
              'f must not turn on the assay conditions',
              FAILS,
              'PYL1-ABI1 gives 0.261 to 0.066 across hormone dose: 3.95x '
              'within one protein, one partner, one method. The other ten '
              'were measured at one condition each'),
    Condition(3, 'convergence across systems',
              'independent systems must cluster',
              FAILS,
              'eleven systems span 0.071 to 0.326, a 4.59x spread, against a '
              '3x falsifier registered before any value was seen'),
    Condition(4, 'definedness over the domain in dispute',
              'f must be defined for tightly matched parts',
              FAILS,
              'the decomposition needs a folded-but-unbound population, which '
              'such a part does not have; the reformulation needs two '
              'partners, which it also does not have. Both are blind in the '
              'same place, and it is the place the argument is about'),
    Condition(5, 'agreement between formulations',
              'two honest measures of one quantity should agree',
              PARTIAL,
              'f_coupled agrees with f only after a null correction removing '
              '72% of its raw value; uncorrected it disagreed by 2-3x'),
)

MEASURED_LOW = 0.071
MEASURED_HIGH = 0.326
MEASURED_MEDIAN = 0.167
SYSTEMS_MEASURED = 11
PROTEINS_MEASURED = 4

A_SINGLE_F_EXISTS = False
F_IS_A_DECLARED_UNMEASURED_PARAMETER = True
OBJECTION_REFUTED = False
OBJECTION_CONFIRMED = False


def failures():
    """ :return: Conditions that fail outright. """
    return tuple(c for c in CONDITIONS if c.verdict == FAILS)


def partial_failures():
    """ :return: Conditions that hold only weakly. """
    return tuple(c for c in CONDITIONS if c.verdict == PARTIAL)


def retention(parts, topology=modularity.CHAIN, fit_fraction=MEASURED_MEDIAN):
    """ :return: Share of the maximum modular advantage retained. """
    links = modularity.interfaces(parts, topology)
    best = modularity.speedup(parts, 100.0, 0.0, links)
    return modularity.speedup(parts, 100.0, fit_fraction, links) / best


def the_scale_result_is_robust(counts=(3, 6, 12, 24, 48)):
    """ :return: True if retention falls with part count at every measured f.

    This is the one claim that survives not knowing f. Checked across the whole
    measured band and both topologies rather than asserted.
    """
    for topology in (modularity.CHAIN, modularity.CLIQUE):
        for fraction in (MEASURED_LOW, MEASURED_MEDIAN, MEASURED_HIGH):
            shares = [retention(n, topology, fraction) for n in counts]
            if any(b > a + 1e-9 for a, b in zip(shares, shares[1:])):
                return False
    return True


def the_worse_than_together_claim_is_not_robust():
    """ :return: True if 'worse than all at once' depends on topology.

    It does. A chain never falls below parity anywhere in 3 to 48 parts at any
    measured f; a clique does. The earlier write-up leaned on the clique case.
    """
    chain_ever_worse = any(
        modularity.speedup(n, 100.0, f, modularity.interfaces(n, modularity.CHAIN)) < 1.0
        for n in (3, 6, 12, 24, 48)
        for f in (MEASURED_LOW, MEASURED_MEDIAN, MEASURED_HIGH))
    clique_ever_worse = any(
        modularity.speedup(n, 100.0, f, modularity.interfaces(n, modularity.CLIQUE)) < 1.0
        for n in (3, 6, 12, 24, 48)
        for f in (MEASURED_LOW, MEASURED_MEDIAN, MEASURED_HIGH))
    return clique_ever_worse and not chain_ever_worse


def plain_english():
    """ :return: The whole result without jargon, for a reader who is not a biologist. """
    return (
        'THE QUESTION. When you build a machine out of parts, how much of each '
        'part is decided by the part itself, and how much is decided by what '
        'it has to bolt onto? Call the second share f. If f is small, building '
        'parts one at a time is a huge shortcut. If f is large, the shortcut '
        'mostly vanishes, because the matching still has to be paid for.',
        'WHAT WE TRIED. We measured f in real protein parts, using experiments '
        'that test every single change to a part twice over: once for whether '
        'the part still works at all, and once for whether it still joins its '
        'partner. Eleven part-and-partner pairs, four different proteins.',
        'WHAT CAME BACK. Between 7% and 33%, with no sign of settling on one '
        'number. Worse, one pair that was tested under twelve different '
        'conditions gave anything from 7% to 26% depending on the condition - '
        'same part, same partner, same method. So f is not a property of a '
        'pair of parts. It is partly a property of how you measured.',
        'THE BIGGER PROBLEM. Every one of these experiments needs a part that '
        'can exist on its own, so you can ask "does it still work?" separately '
        'from "does it still join?". But the parts this whole argument is '
        'about are the ones that CANNOT exist on their own - the ones so '
        'tightly matched to their partner that they fall apart without it. '
        'Those are exactly the parts the method cannot see. We tried a second '
        'method designed to get around that, and it needs a part with two or '
        'more different partners, which a tightly matched part also does not '
        'have. Both methods are blind in the same spot.',
        'WHAT THIS MEANS FOR YOUR ARGUMENT - NOT REFUTED. The numbers we got '
        'are low, which on its face favours the other side. But every one came '
        'from a part that can stand alone, because that is what the '
        'measurement requires. Low numbers from the parts we CAN measure tell '
        'us nothing about the parts we CANNOT, and your argument is about the '
        'ones we cannot.',
        'WHAT THIS MEANS FOR YOUR ARGUMENT - NOT CONFIRMED EITHER. Nobody has '
        'shown f is high for tightly matched parts. The reason to expect it is '
        'an argument - such a part has little of its own to specify, so almost '
        'all of it is about the partner - and it is a decent argument. But it '
        'is not a measurement, and we are not going to dress it up as one.',
        'WHAT WE DID ESTABLISH, and it holds no matter what f turns out to be: '
        'the shortcut from building parts separately SHRINKS as you add parts. '
        'At three parts it is intact at any f we measured. By twenty-four '
        'parts in a chain it is down to somewhere between 61% and 13% of what '
        'it would be with interchangeable parts. That does not depend on '
        'pinning f down, which is why it is the part worth keeping.',
        'WHAT WE DID NOT ESTABLISH: that building separately becomes actively '
        'WORSE than building everything at once. That happens only when every '
        'part has to match every other part, and not for parts joined in a '
        'simple chain. An earlier write-up of mine leaned on that case more '
        'than it should have.',
        'HONEST BOTTOM LINE. We set out to replace an assumption with a '
        'number. We finished with a reason to think the number may not exist, '
        'and with one result that does not need it. That is a smaller '
        'conclusion than we wanted and it is the one the evidence supports.',
    )


def _print_conditions():
    """ Print the five conditions and their verdicts. """
    for item in CONDITIONS:
        print(f'  {item.number}. {item.name} - {item.verdict}')
        print(f'     requires: {item.requirement}')
        print(f'     evidence: {item.evidence}')
        print()


def _print_what_survives():
    """ Print the robust and non-robust conclusions. """
    print('  robust across the whole measured band 0.071 to 0.326:')
    print(f'    advantage falls monotonically with part count: '
          f'{the_scale_result_is_robust()}')
    print('    retention, chain topology:')
    print('      f        3 parts  12 parts  24 parts')
    for fraction in (MEASURED_LOW, MEASURED_MEDIAN, MEASURED_HIGH):
        cells = '  '.join(f'{100 * retention(n, modularity.CHAIN, fraction):7.0f}%'
                          for n in (3, 12, 24))
        print(f'      {fraction:.3f}  {cells}')
    print()
    print('  NOT robust:')
    print(f'    "worse than building together" is topology-dependent: '
          f'{the_worse_than_together_claim_is_not_robust()}')
    print('    it happens for densely joined parts, never for a chain in 3..48')
    print()


def main():
    """ Print the verdict on f. """
    modularity.print_withdrawal(
        'fverdict.py',
        'Its subject is the withdrawn quantity; its negatives are not reversed.')
    print('Does a single f exist? No. Five conditions, four failures.')
    print()
    _print_conditions()
    print(f'  a single f exists: {A_SINGLE_F_EXISTS}')
    print(f'  f is a declared unmeasured parameter of modularity.py: '
          f'{F_IS_A_DECLARED_UNMEASURED_PARAMETER}')
    print(f'  objection refuted: {OBJECTION_REFUTED}   '
          f'objection confirmed: {OBJECTION_CONFIRMED}')
    print()
    print('What survives not knowing f:')
    _print_what_survives()
    print('In plain English:')
    modularity.print_numbered('', plain_english())
    return 0


if __name__ == '__main__':
    sys.exit(main())
