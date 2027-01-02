""" groundcase.py - a measure this project invented is not a finding until it
has been tested on a case whose answer is known independently of it.

THE RULE EXISTS BECAUSE OF ONE SPECIFIC FAILURE, FOUND ON 2026-12-30.
modularity.py scored the cost of building a machine part by part as

    joint block = max( (1 - f) * part_bits, untestable_interfaces * f * part_bits )

and the speedup from that block was reported as a finding over seven commits.
On a three-part chain the model returns 4.45x at f = 0.326 against 3.00x at
f = 0. That is a claim that parts which must match MORE precisely are EASIER to
assemble, and modularity.py printed it as "some fit specificity HELPS".

The arithmetic was correct. The rules had been frozen before the data was
touched, the pre-registered falsifiers fired as designed, the drift guards held,
and one statistic in the cluster was run against its own null before it was
reported. None of that machinery can detect a measure that is answering the
wrong question, because all of it points at the data and none of it points at
whether the quantity means anything.

The user caught it in one message, using a case whose answer is fixed without
any model at all: a turbofan engine has thousands of parts, so if more parts and
tighter fit made assembly easier, a randomly printed part would find a place in
one. It does not. A measure that says otherwise is refuted whatever its
arithmetic, and no amount of pre-registration substitutes for having asked.

WHAT A GROUND CASE IS. A case whose right answer is fixed by something other
than the measure being tested: ordinary mechanical experience, a published
result the measure played no part in producing, a shuffled-label null, or an
instance carrying a defect established by earlier work. The point is that the
measure can FAIL it.

THIS REPOSITORY ALREADY KNEW HOW. sourceaudit.py carries a positive control - a
generic checker, nothing special-cased, required to re-detect a known 442-
genotype shortfall blind before any of its null results counted. That worked.
contactgraph.py's label-shuffle null worked too, and cost us a headline that was
in our favour. The failure above is not that the technique was unavailable. It
is that it was applied to the audit of other people's data and not to the
measures this project invented for itself.

WHAT THIS RULE IS NOT. It is not an instruction to doubt everything, which is
cheap to write and produces hedging rather than detection - the modularity
failure was not caused by insufficient doubt, it was caused by doubt aimed one
layer below the defect. It is not a claim that a measure with a ground case is
correct; a ground case can be chosen as badly as a measure. And it cannot be
enforced on a measure nobody has reviewed, which is why UNREVIEWED below is a
count to be driven down rather than a clearance.
"""

import collections
import os

from bitrate import modularity

RULE = (
    'A measure this project invented is not reported as a finding until it '
    'has been run on a case whose answer is known independently of the '
    'measure. If no such case can be constructed, say so and report the '
    'measure as untested.')

RULE_FROZEN_ON = '2027-01-01'
RULE_PROMPTED_BY = ('modularity.py', 'the speedup rose with fit specificity')
RULE_WAS_FROZEN_BEFORE_ANY_MODULE_WAS_CLASSIFIED = True

# Where a measure came from.
INVENTED = 'invented here'
EXTERNAL = 'published model, applied here'
SOURCED = 'reports values from sources, defines no measure'

# What happened when a ground case was applied.
PASSED = 'passed'
REFUTED = 'refuted the measure'
NO_CASE = 'no ground case exists'

# What the measure may be used for now.
REPORTED = 'reportable as a finding'
UNTESTED = 'not reportable: no ground case'
WITHDRAWN = 'withdrawn'
UNREVIEWED = 'not yet classified against this rule'

Measure = collections.namedtuple(
    'Measure', 'module quantity origin ground_case outcome status')

# Classified on 2027-01-01. Only the modules where this session has direct
# evidence are classified; the rest are UNREVIEWED, which is not a clearance.
MEASURES = (
    Measure('sourceaudit.py', 'integrity of the sources under our claims',
            INVENTED,
            'the 442-genotype shortfall in phillips2021_cr9114 h1, known from '
            'earlier work, re-detected blind by a generic checker with no '
            'table special-cased',
            PASSED, REPORTED),
    Measure('rarityaxis.py', 'every measured rarity on one axis',
            INVENTED,
            'the Avida exhaustive census (914 of 26**8), reproduced at the '
            'authors\' own value by two independent units, plus a required '
            'refusal - which fired on eight figures, one of them ours and one '
            'of them the figure this project relies on most',
            PASSED, REPORTED),
    Measure('conversion.py',
            'whether a local constraint converts to an all-sequences frequency',
            INVENTED,
            'a product set built here, where the local estimate must return '
            'the closed-form answer exactly and does, plus k disjoint islands, '
            'where it must come back low by exactly k and does for every k '
            'tried. The real-data case proposed for the disputed step turned '
            'out not to bear on it, and that is recorded in the module rather '
            'than dropped',
            PASSED, REPORTED),
    Measure('contactgraph.py', 'how clique-like a real machine is',
            INVENTED,
            'label-shuffle null over the same 30 structures',
            PASSED, REPORTED),
    Measure('recombination.py', 'what recombining existing parts saves',
            INVENTED,
            'frozen block-shuffle null, which the result survived',
            PASSED, REPORTED),
    Measure('errorthreshold.py', 'where a population crosses the error threshold',
            EXTERNAL,
            'the single-peak landscape, whose threshold and transition width '
            'are known analytically and which calibrated the measured band',
            PASSED, REPORTED),
    Measure('modularity.py', 'speedup from building parts separately',
            INVENTED,
            'none was constructed before reporting; the turbofan case, applied '
            'after the fact, refutes it',
            REFUTED, WITHDRAWN),
    Measure('fitfraction.py', 'f, called fit specificity',
            INVENTED, 'none', NO_CASE, WITHDRAWN),
    Measure('fitreplication.py', 'f across eleven systems',
            INVENTED, 'none', NO_CASE, WITHDRAWN),
    Measure('fverdict.py', 'whether a single f exists',
            INVENTED, 'none', NO_CASE, WITHDRAWN),
    Measure('coupling.py', 'f_coupled, a reformulation of the same quantity',
            INVENTED,
            "its own null, which showed 72% of the raw figure was manufactured "
            "by the measure - a real negative result, and not a ground case "
            "for the quantity itself",
            NO_CASE, WITHDRAWN),
    Measure('fitgeometry.py', 'the 3D fit term our number does not price',
            INVENTED, 'none', NO_CASE, UNTESTED),
    Measure('bearing.py', 'the cost of a shaft turning inside a sleeve',
            INVENTED, 'none', NO_CASE, UNTESTED),
    Measure('softmachine.py', 'whether bearing intuition transfers to that scale',
            INVENTED, 'none', NO_CASE, UNTESTED),
)

# Modules that are NOT withdrawn but carry a section resting on the withdrawn
# measure. The measurements in them stand; the conclusions drawn through
# modularity.py do not, and are marked in place rather than deleted.
DEPENDENT_SECTIONS = (
    ('contactgraph.py', 'feeding the real graphs through modularity.py at the '
                        'measured f band'),
    ('advantage.py', 'measuring s in order to supply u to modularity.py'),
)

UNREVIEWED_MODULES = (
    'advantage.py', 'bootstrap.py', 'complementarity.py', 'depiction.py',
    'fidelity.py', 'motorclaims.py', 'novelinterface.py', 'qbeta.py',
    'replisome.py', 'rotorstator.py', 'rq135.py',
)

# Pinned so that the unreviewed set can only shrink by a deliberate edit, and
# so that a new finding-reporting module cannot be added without classifying it.
UNREVIEWED_COUNT = 11

# The convention that marks a module as reporting findings rather than holding
# helpers. A module matching any of these must appear in MEASURES or in
# UNREVIEWED_MODULES.
FINDING_MARKERS = (
    'def this_cuts_against_us(',
    'def what_this_does_not_settle(',
    'def what_this_cannot_do(',
)


def package_directory():
    """ :return: The directory holding this package's modules. """
    return os.path.dirname(os.path.abspath(__file__))


def modules_reporting_findings(directory=None):
    """ :return: Sorted basenames of modules that report findings.

    Scans for the repository's own convention rather than taking a list on
    trust, so that a module added later cannot escape classification by being
    left off a hand-written registry.
    """
    directory = directory or package_directory()
    found = []
    for name in sorted(os.listdir(directory)):
        if not name.endswith('.py') or name.startswith('test_'):
            continue
        if name == os.path.basename(__file__):
            continue            # holds the markers as literals, so it matches itself
        with open(os.path.join(directory, name), encoding='utf-8') as handle:
            body = handle.read()
        if any(marker in body for marker in FINDING_MARKERS):
            found.append(name)
    return found


def classified():
    """ :return: Every module name this rule has a position on. """
    return tuple(measure.module for measure in MEASURES) + UNREVIEWED_MODULES


def unclassified(directory=None):
    """ :return: Finding-reporting modules with no position recorded. """
    known = set(classified())
    return tuple(name for name in modules_reporting_findings(directory)
                 if name not in known)


def reportable(measure):
    """ :return: Whether this measure may be cited as a finding under the rule.

    A measure that reports other people's values, or applies a published model,
    does not need a ground case of ours; one we invented does.
    """
    if measure.origin in (SOURCED, EXTERNAL):
        return measure.outcome != REFUTED
    return measure.ground_case not in ('none',) and measure.outcome == PASSED


def violations():
    """ :return: Measures marked reportable that the rule does not allow. """
    return tuple(measure for measure in MEASURES
                 if measure.status == REPORTED and not reportable(measure))


def withdrawn():
    """ :return: Measures withdrawn under this rule. """
    return tuple(m for m in MEASURES if m.status == WITHDRAWN)


def untested():
    """ :return: Measures that stand but may not be cited as findings. """
    return tuple(m for m in MEASURES if m.status == UNTESTED)


def what_this_rule_cannot_do():
    """ :return: The standing limits of the rule itself. """
    return (
        'It cannot show that a measure with a ground case is correct. A ground '
        'case can be chosen as badly as the measure it tests, and a measure '
        'can pass one case and answer the wrong question everywhere else.',
        'It cannot be applied to a measure nobody has reviewed. Eleven '
        'finding-reporting modules are unreviewed against it, and that is a '
        'backlog, not a pass.',
        'It cannot tell whether a ground case was chosen after seeing the '
        'result. Only the commit order shows that, which is why this file was '
        'committed before any module was classified.',
        'It does not reach the claims in prose. A measure can satisfy this '
        'rule and still be described in a write-up as answering a question it '
        'does not answer, which is how the withdrawn cluster reached the user.',
        'It cannot find the case it most needs. The turbofan case came from '
        'the user, not from this repository, and nothing here generates the '
        'known-answer case that would refute a measure we believe in.',
    )


def main():
    """ Print the rule, what it classifies, and what it cannot do. """
    print(f'THE RULE, frozen {RULE_FROZEN_ON}:')
    print(f'  {RULE}')
    print()
    print(f'Prompted by {RULE_PROMPTED_BY[0]}: {RULE_PROMPTED_BY[1]}.')
    print()
    print(f'{"module":<22}{"status":<34}ground case')
    for measure in MEASURES:
        case = measure.ground_case.split(';')[0].split(',')[0]
        print(f'{measure.module:<22}{measure.status:<34}{case[:44]}')
    print()
    print(f'Unreviewed against this rule: {len(UNREVIEWED_MODULES)} modules '
          f'({", ".join(UNREVIEWED_MODULES)}).')
    outstanding = unclassified()
    print(f'Reporting findings with no position recorded: '
          f'{outstanding if outstanding else "none"}.')
    print(f'Measures marked reportable that the rule forbids: '
          f'{violations() if violations() else "none"}.')
    print()
    modularity.print_numbered('WHAT THIS RULE CANNOT DO',
                              what_this_rule_cannot_do())


if __name__ == '__main__':
    main()
