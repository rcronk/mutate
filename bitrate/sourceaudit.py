""" sourceaudit.py - are the sources under this repository's claims sound?

Every result in this repository rests on data somebody else produced: 43 papers
cited outside the virtual environment, 8 deposited tables in the repository, 3
more it refuses to redistribute, and 30 structures downloaded from the PDB. If
any of those is retracted, corrected, obsoleted, or simply does not say what we
took it to say, then whatever stands on it is unsupported - and because this
project argues a position, the ones that would cut most are the ones we would
be least likely to notice.

So this module checks the sources themselves, by identifier, against registries
that have no stake in the question, and recomputes published headline numbers
from the deposited tables wherever the deposit makes that possible.

THE TRAP THIS TIME IS THE INSTRUMENT'S SENSITIVITY. An audit that finds nothing
proves nothing: a check too weak to detect a defect returns "clean" on a
corrupt source and on a sound one alike. So this audit carries a POSITIVE
CONTROL. One defect in these sources is already known from earlier work - the
h1 column of phillips2021_cr9114 is 442 genotypes short of combinatorially
complete, which was found by counting, not by reading. The audit's own
consistency check must re-detect that defect WITHOUT BEING TOLD WHERE IT IS. If
it does not, the audit is not sensitive enough for its null results to mean
anything, and that is reported instead of a clean bill of health.

THE SECOND TRAP IS ABSENCE OF EVIDENCE. "No retraction found" is not "not
retracted". Registries lag, and retraction notices are indexed inconsistently.
Every status here is recorded as what a named registry said on a named date,
never as a fact about the paper.

THE THIRD TRAP IS SCOPE CREEP IN OUR OWN FAVOUR. The temptation in an audit run
by a partisan is to audit hardest where a failure would help. The sources are
therefore enumerated BEFORE any check runs, from the repository itself by a
mechanical scan, and every one of them is checked - including the ones holding
up findings that cut against this project. A source dropped from the list after
the scan is a defect in the audit, not a judgement about the source.

WHAT THIS CANNOT DO. It cannot detect fabricated raw data that is internally
consistent, image manipulation, or a paper whose numbers are right and whose
interpretation is wrong. It is a check on identifiers, status, arithmetic and
internal consistency. Nothing here licenses calling any paper fraudulent.

SCALE. This module makes no claim about biology at all. It is housekeeping on
the evidence base, at level 1 of 6 like everything else here.
"""
import collections

RULES_FROZEN_ON = '2026-12-30'
CHECKS_RUN_BEFORE_RULES = False
# The inventory is produced by a mechanical scan of the repository, not by
# recollection: every DOI matching 10.x/y outside the virtual environment,
# every table in ridge/data, every PDB id in contactgraph.RESULTS.
INVENTORY_IS_MECHANICAL = True
INVENTORY_SCAN = ('DOIs: regex 10.[0-9]{4,9}/... over *.py and *.md, '
                  'excluding venv; datasets: ls ridge/data; structures: '
                  'contactgraph.RESULTS')
SOURCES_EXPECTED = {'papers': 43, 'datasets': 11, 'structures': 30}

# --- WHAT IS CHECKED, AND WHAT COUNTS AS A FAILURE ---------------------------
CHECKS = (
    ('existence', 'the identifier resolves at a registry with no stake in the '
     'question: Crossref or DataCite for a DOI, RCSB for a PDB entry'),
    ('status', 'retracted, corrected, withdrawn, expression of concern, '
     'obsoleted or superseded, as reported by a named registry on a named '
     'date'),
    ('reproduction', 'a headline number the publication states and the '
     'deposit makes checkable is recomputed from the local file'),
    ('consistency', 'row counts, duplicate rows, impossible values, and '
     'completeness against the combinatorial design the paper claims'),
    ('dependency', 'which claims in this repository stop being supported if '
     'this source fails'),
)
# A check can only return one of these. "unavailable" is not "pass".
VERDICTS = ('pass', 'fail', 'unavailable', 'not-applicable')
UNAVAILABLE_IS_NOT_A_PASS = True

# --- FALSIFIERS, FIXED BEFORE ANY CHECK RUNS ---------------------------------
FALSIFIERS = (
    ('F1', 'a source under existing work is retracted, withdrawn or carries '
     'an expression of concern; the dependent claims are marked in their own '
     'modules, not only here'),
    ('F2', 'a published headline does not reproduce from the deposited data'),
    ('F3', 'a deposited table fails internal consistency - duplicate rows, '
     'impossible values, or a design presented as complete that is not'),
    ('F4', 'a structure identifier does not resolve, or is obsolete or '
     'superseded by a later entry'),
    ('F5', 'the audit finds nothing wrong anywhere. On a body of 84 sources '
     'that is more likely to mean the instrument is blunt than that the '
     'literature is clean, and it is reported as a failure of the audit '
     'rather than as a clean bill of health'),
)
# The audit predicts, before running, which falsifier it expects to fire. This
# is recorded so that being wrong about it is visible later.
PREDICTED_FALSIFIER = 'F3'
PREDICTION_REASON = (
    'Retractions are rare and these are mostly well-cited papers, so F1 is '
    'unlikely. Deposited tables are where defects hide, and this project has '
    'already found one by counting (the h1 column), so F3 is the likely one. '
    'If F1 fires, it matters far more than anything else in this audit.')

# --- THE POSITIVE CONTROL ----------------------------------------------------
# The consistency check is pointed at every table without being told where the
# known defect is. If it does not independently flag the h1 column of
# phillips2021_cr9114 as short of combinatorially complete, the audit's null
# results are worthless and must be reported as such.
POSITIVE_CONTROL = ('phillips2021_cr9114.csv.gz', 'h1',
                    'incomplete: 442 genotypes short of 2**16')
CONTROL_MUST_BE_REDETECTED_BLIND = True
CONTROL_WAS_REDETECTED = None          # filled in after the run
AUDIT_IS_SENSITIVE_ENOUGH = None       # False if the control is missed

# --- RESULTS -----------------------------------------------------------------
# Empty on purpose. The rules above are committed before any registry is
# queried and before any table is recomputed; the git history is the evidence
# that they were not written to fit what came back.
Source = collections.namedtuple(
    'Source', 'kind identifier where existence status reproduction '
    'consistency depends_on note')
RESULTS = ()
REGISTRIES_QUERIED = ()
CHECKED_ON = ()
FALSIFIER_FIRED = None
PREDICTION_HELD = None

# A broken source under existing work is reported the moment it is found,
# before the rest of the audit finishes, because waiting costs something there
# and nowhere else in this project.
REPORT_A_BREAK_IMMEDIATELY = True


def verdict_for(value):
    """ :return: The verdict string, refusing anything not declared. """
    if value not in VERDICTS:
        raise ValueError(f'not a declared verdict: {value}')
    return value


def is_clean(source):
    """ A source is clean only if nothing failed AND nothing was unavailable
    that the audit needed. An unavailable check leaves the source unproven.

    :return: Whether every check on this source passed. """
    checks = (source.existence, source.status, source.reproduction,
              source.consistency)
    if any(c == 'fail' for c in checks):
        return False
    return all(c in ('pass', 'not-applicable') for c in checks)


def what_this_cannot_do():
    """ :return: The limits of this audit, written before it was run. """
    return (
        'It cannot detect fabricated data that is internally consistent. A '
        'table invented carefully enough to pass arithmetic checks passes '
        'this audit.',
        'It cannot detect image manipulation, which is where most documented '
        'fraud in biology has actually been found.',
        'It cannot detect a paper whose numbers are correct and whose '
        'interpretation is wrong. That is the more common problem in this '
        'literature and it needs reading, not checking.',
        'It cannot establish that an unretracted paper is sound. Registries '
        'lag by years, and most bad papers are never retracted at all.',
        'It cannot audit what this repository never cited. A source we did '
        'not use cannot be checked here, and a position supported only by '
        'sources we chose is not made sound by auditing those sources.',
    )


def main():
    """ :return: 0, with the state of the audit printed. """
    print('SOURCE AUDIT')
    print(f'  rules frozen on:     {RULES_FROZEN_ON}')
    print(f'  checks run first:    {CHECKS_RUN_BEFORE_RULES}')
    print(f'  inventory:           {SOURCES_EXPECTED}')
    print(f'  predicted falsifier: {PREDICTED_FALSIFIER}')
    if not RESULTS:
        print('  RESULTS is empty: the rules are frozen, nothing is checked')
    print('\nWHAT THIS CANNOT DO')
    for i, line in enumerate(what_this_cannot_do(), 1):
        print(f'  {i}. {line}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
