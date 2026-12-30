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
# A DEFECT IN THE AUDIT'S OWN INSTRUMENT, left visible rather than corrected in
# place. The first scan's regex excluded ')' and so truncated every old-style
# Elsevier DOI - 10.1016/0022-2836(91)80067-5 became 10.1016/0022-2836(91 -
# which undercounted the papers. The repaired scan finds 44. The frozen figure
# above is left at 43 because that is what was frozen; the count actually
# checked is len(DOI_STATUS).
SCAN_UNDERCOUNTED = True
SCAN_DEFECT = ("the first regex excluded ')' and truncated DOIs containing a "
               "parenthesised year, so 43 was counted where 44 exist")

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
# THE CONTROL PASSED. The consistency check was pointed at all eleven tables
# with none special-cased, and it printed "column 'h1': 65094 values
# INCOMPLETE: 442 short of 2**16" without being told where to look. So the null
# results below are worth something: the instrument detects the one defect
# whose presence was known in advance.
CONTROL_WAS_REDETECTED = True
AUDIT_IS_SENSITIVE_ENOUGH = True

# --- RESULTS -----------------------------------------------------------------
# Empty on purpose. The rules above are committed before any registry is
# queried and before any table is recomputed; the git history is the evidence
# that they were not written to fit what came back.
Source = collections.namedtuple(
    'Source', 'kind identifier where existence status reproduction '
    'consistency depends_on note')
REGISTRIES_QUERIED = ('Europe PMC REST (search, resultType=core)',
                      'Crossref REST (/works)',
                      'DataCite REST (/dois)',
                      'RCSB Data API (/rest/v1/core/entry)')
CHECKED_ON = ('2026-12-30',)

# --- STATUS OF EVERY CITED DOI -----------------------------------------------
# All 44, not a selection: the ones holding up findings that cut against this
# project are in here too. existence is 'pass' if Crossref or Europe PMC
# resolved it, 'datacite' if it is a data deposit that resolves at DataCite
# instead, 'FAIL' if neither. notices are Europe PMC's commentCorrection links,
# which is where a retraction would appear if there were one.
#  (doi, existence, notices)
DOI_STATUS = (
    ('10.1002/bies.201800149', 'pass', 'Comment in+Comment on'),
    ('10.1006/jmbi.1993.1648', 'pass', 'none'),
    ('10.1007/978-1-4615-6971-8_1', 'pass', 'none'),
    ('10.1007/s00438-023-02090-6', 'pass', 'none'),
    ('10.1016/0022-2836(91)80067-5', 'pass', 'none'),
    ('10.1016/0022-2836(91)90729-p', 'pass', 'none'),
    ('10.1016/s0092-8674(00)81890-5', 'pass', 'none'),
    ('10.1021/bi00279a036', 'pass', 'none'),
    ('10.1021/bi00309a012', 'pass', 'none'),
    ('10.1021/bi00344a037', 'pass', 'none'),
    ('10.1021/jacs.4c11013', 'pass', 'none'),
    ('10.1038/301350a0', 'pass', 'none'),
    ('10.1038/321089a0', 'pass', 'none'),
    ('10.1038/35102081', 'pass', 'none'),
    ('10.1038/nature05135', 'pass', 'none'),
    ('10.1038/s41557-025-01830-y', 'pass', 'none'),
    ('10.1039/c9cp05912a', 'pass', 'none'),
    ('10.1073/pnas.58.1.217', 'pass', 'none'),
    ('10.1073/pnas.72.1.162', 'pass', 'none'),
    ('10.1073/pnas.90.9.4191', 'pass', 'none'),
    ('10.1093/gbe/evag159', 'pass', 'none'),
    ('10.1101/2023.05.28.542624v2.full', 'FAIL', 'none'),
    ('10.1101/2023.08.08.552427', 'pass', 'none'),
    ('10.1101/2024.01.18.576253', 'pass', 'none'),
    ('10.1101/2024.04.08.588565', 'pass', 'none'),
    ('10.1101/2025.10.14.682342', 'pass', 'none'),
    ('10.1119/1.10903', 'pass', 'none'),
    ('10.1126/sciadv.aeh3295', 'pass', 'Preprint in+Update of'),
    ('10.1126/science.1176343', 'pass', 'Comment in'),
    ('10.1126/science.aad6253', 'pass', 'Comment in'),
    ('10.1126/science.aaw4056', 'pass', 'none'),
    ('10.1126/science.adt2760', 'pass', 'none'),
    ('10.1126/science.adx6931', 'pass', 'none'),
    ('10.1134/s0006297918140031', 'pass', 'none'),
    ('10.1371/journal.pbio.0040112', 'pass', 'Comment in'),
    ('10.22002/h5rah-5z170', 'datacite', 'none'),
    ('10.3389/fbinf.2022.793914', 'pass', 'none'),
    ('10.3389/fbinf.2024.1353807', 'pass', 'none'),
    ('10.3390/ijms22115513', 'pass', 'none'),
    ('10.3390/v14112402', 'pass', 'none'),
    ('10.5281/zenodo.13910506', 'datacite', 'none'),
    ('10.6084/m9.figshare.3102154', 'datacite', 'none'),
    ('10.6084/m9.figshare.3102154.v1', 'datacite', 'none'),
    ('10.7554/elife.09696', 'pass', 'none'),
)
# NOT ONE RETRACTION, withdrawal or expression of concern on any of the 44, at
# either registry, on 2026-12-30. That is reported as what two registries said
# on one date, NOT as a finding that these papers are sound: registries lag by
# years and most unsound papers are never retracted at all.
RETRACTIONS_FOUND = 0
WITHDRAWALS_FOUND = 0
EXPRESSIONS_OF_CONCERN_FOUND = 0
NO_RETRACTION_IS_NOT_A_CLEAN_BILL = True

# The five notice links, run down one at a time rather than left as a count,
# because "has a comment" covers both a published rebuttal and a puff piece.
#  (doi, what the notice actually is, does it bear on our use of the paper)
NOTICES_IDENTIFIED = (
    ('10.1002/bies.201800149', 'a real published debate: the paper we cite is '
     'itself a comment on two others, and has a published reply at '
     '10.1002/bies.201800208 that we have not read', True),
    ('10.1126/sciadv.aeh3295', 'not a critique: a link to its own preprint at '
     '10.1101/2025.08.18.670924. This UNBLOCKS a standing open item - the body '
     'we had marked abstract-only is readable there', True),
    ('10.1126/science.1176343', 'an accompanying Science perspective, '
     '"Excavating the functional landscape of bacterial cells"', False),
    ('10.1126/science.aad6253', 'a Nature Biotechnology news piece, "The '
     'minimal genome comes of age"', False),
    ('10.1371/journal.pbio.0040112', 'a PLoS Biology synopsis OF the paper, '
     '"A smart mutation scheme produces hundreds of functional proteins" - '
     'not a criticism of it', False),
)

# --- STATUS OF EVERY STRUCTURE ------------------------------------------------
# All 30 resolve, all are status REL, none is obsoleted or superseded. And the
# numbers this repository recorded for them are the PDB's own: entity count,
# chain count and resolution match for 30 of 30, which independently confirms
# contactgraph.PART_COUNT_AGREES_WITH_PDB instead of taking it on trust.
STRUCTURES_CHECKED = 30
STRUCTURES_RESOLVING = 30
STRUCTURES_OBSOLETE_OR_SUPERSEDED = 0
STRUCTURE_METADATA_MISMATCHES = 0

# --- THE FINDINGS, AS Source ROWS --------------------------------------------
# Only the sources with something to report are listed individually. The clean
# ones are counted above and their per-DOI status is in DOI_STATUS, so this is
# not a shortlist of the interesting ones chosen after the fact.
RESULTS = (
    Source('dataset', 'weinreich2006_betalactamase_mic.csv',
           'ridge/data', 'pass', 'pass', 'fail', 'pass',
           ('kaxis.provenance.BETALACTAMASE_ACCESSIBLE',
            'bitrate/README.md accessibility row',
            'ridge/data/SOURCE.md published-result line'),
           'F2, RESOLVED. Published 18 of 120 accessible trajectories; this '
           'table gives 20. Cause: it is a third-party recomputation '
           'reporting replicate MEANS where the paper reports MEDIANS, and 6 '
           'of its 32 cells differ. The paper\'s own Table 1 gives 18 under '
           'exactly the criterion SOURCE.md states, so our gloss was right '
           'and the table is wrong. The non-decreasing figure, 76, is the '
           'same either way, so no conclusion moves.'),
    Source('dataset', 'phillips2021_cr6261.csv.gz', 'ridge/data', 'pass',
           'pass', 'not-applicable', 'fail',
           ('ridge/extrapolation_complete.py DATASETS',
            'ridge/PREREGISTRATION_extrapolation.md section A'),
           'F3. h1 holds 1887 values and h9 holds 1842, which is 161 and 206 '
           'short of 2**11, and the preregistration files this table under '
           '"Complete two-state landscapes". The loader fills with None and '
           'never assumes a full cube, so the LABEL is wrong and no result '
           'is.'),
    Source('dataset', 'phillips2021_cr9114.csv.gz', 'ridge/data', 'pass',
           'pass', 'not-applicable', 'fail',
           ('bitrate.errorthreshold arm B', 'ridge/extrapolation_complete.py'),
           'F3, and the POSITIVE CONTROL. h1 is 442 short of 2**16, h3 is 1 '
           'short, fluB is 2 short. Already known and already handled; '
           're-detected here blind, which is what makes the clean results '
           'above mean anything.'),
    Source('paper', '10.1101/2023.05.28.542624v2.full', 'TRACKING.md', 'fail',
           'unavailable', 'not-applicable', 'not-applicable',
           ('TRACKING.md de novo gene discussion',),
           'Malformed: a URL suffix is glued to the DOI, so it resolves '
           'nowhere as written. Stripped to 10.1101/2023.05.28.542624 it '
           'resolves to "Four classic de novo genes all have plausible '
           'homologs". A reader cannot follow the citation as printed.'),
    Source('paper', '10.1002/bies.201800149', 'bitrate/PREBIOTIC_AUDIT.md',
           'pass', 'pass', 'not-applicable', 'not-applicable',
           ('bitrate/PREBIOTIC_AUDIT.md',),
           'One side of a published argument with a reply we have not read '
           '(10.1002/bies.201800208). Not a defect in the paper; a gap in our '
           'reading of the dispute around it.'),
    Source('paper', '10.1126/sciadv.aeh3295', 'bitrate/advantage.py', 'pass',
           'pass', 'not-applicable', 'not-applicable',
           ('bitrate.advantage frequency-dependence note',),
           'Carried as ABSTRACT ONLY, NOT VERIFIED IN THE BODY. Its own '
           'preprint at 10.1101/2025.08.18.670924 is open, so that limitation '
           'is removable without paying anyone.'),
)
# --- F2 RESOLVED, AND NOT THE WAY ANYONE EXPECTED ----------------------------
# The paper was never paywalled, it was UNLOCATED: a copy had been sitting in
# the machine's Downloads folder since 27 December while TRACKING recorded it
# as unobtainable. That is a cheaper failure than a paywall and a different
# one, and the lesson is recorded here: before filing a source as unread
# because of a paywall, check whether a copy is already on the machine.
WAS_NOT_PAYWALLED_BUT_UNLOCATED = True
# Reading it settles the cause, and refutes the hypothesis this audit and its
# reviewer both favoured.
#
# WHAT WE EXPECTED (cause 1): that Weinreich's accessibility criterion required
# each MIC step to be STATISTICALLY SIGNIFICANT, which would have made our
# gloss - "MIC increases at every step" - the thing to correct. Table 1 does
# carry four footnotes reading "These two values not significantly different
# after Bonferroni correction", which is what made this plausible. IT IS WRONG.
# Blocking those four pairs as neutral gives 14 of 120, not 18.
#
# WHAT IS ACTUALLY THE CASE (cause 2): the paper's own Table 1, under exactly
# the plain criterion SOURCE.md states, gives 18 of 120 - the published figure,
# to the trajectory. Our gloss of the criterion was RIGHT. The deposited table
# is what differs: it is a third-party recomputation that reports the MEAN of
# three replicates where the paper reports the MEDIAN, and SIX of its 32 cells
# differ as a result. Those six are what turn 18 into 20.
F2_CAUSE = 'the deposited table reports replicate means; the paper reports medians'
F2_CAUSE_IS_RESOLVED = True
OUR_GLOSS_OF_THE_CRITERION_WAS_CORRECT = True
SIGNIFICANCE_HYPOTHESIS_WAS_WRONG = True
# (genotype as g4205a,A42G,E104K,M182T,G238S; the paper's median; the mean)
# SIX, NOT FIVE. The first comparison used a 1 per cent relative tolerance and
# missed 01110, where the two differ by 0.83 per cent. The sixth cell was found
# by the cell-by-cell guard in kaxis/test_provenance.py, which is the test
# written to notice exactly this class of thing, and the earlier count of five
# was wrong. Exact comparison, not tolerance, is what the record now uses.
CELLS_THAT_DIFFER = (
    ('00010', 0.063, 0.0713333333333333),
    ('00100', 0.13, 0.132666666666667),
    ('00110', 0.18, 0.163333333333333),
    ('01110', 0.8, 0.806666666666667),
    ('11100', 2.0, 2.06666666666667),
    ('11101', 1500.0, 1700.0),
)
TOLERANCE_HID_A_SIXTH_CELL = True
# Each one is arithmetic, not noise: three times the deposit's value is a sum of
# three MIC readings, 0.214, 0.398, 0.49, 2.42, 6.2 and 5100. For the clearest
# four, every value in the triple appears elsewhere in the paper's own series -
# 0.0713333 is (0.063 + 0.063 + 0.088) / 3, 0.163333 is (0.18 + 0.18 + 0.13) / 3
# and 1700 is (1500 + 1500 + 2100) / 3.
MEAN_VERSUS_MEDIAN_IS_ARITHMETIC = True
# Recomputed on the paper's published medians: 18 strict and 76 non-decreasing.
# The strict figure is the published one; the non-decreasing figure is
# UNCHANGED from the deposited table, so the argument in ridge/betalactamase.py
# - which runs on strict against drift - is untouched either way.
PAPER_TABLE_STRICT = 18
PAPER_TABLE_NON_DECREASING = 76
DRIFT_FIGURE_IS_UNAFFECTED = True
# WHAT THIS LEAVES OPEN, and it is a decision rather than a question: whether
# to replace the third-party table with the paper's own Table 1. Doing so would
# make the repository reproduce the published figure exactly, at the cost of
# changing ridge/betalactamase.py's strict count from 20 to 18. It changes an
# existing result, so it is not done here on an audit's authority.
# DECIDED 2026-12-30: the table was replaced with the paper's own Table 1, and
# the third-party recomputation is kept beside it as
# weinreich2006_betalactamase_mic_ogplexus_means.csv. The analysis now
# reproduces 18 of 120 by recomputation rather than quoting it, and the tests
# pin both files cell by cell so a silent revert fails.
REPLACING_THE_TABLE_IS_AN_OPEN_DECISION = False
TABLE_WAS_REPLACED_ON = '2026-12-30'

FALSIFIER_FIRED = ('F2', 'F3')
PREDICTION_HELD = True
# The prediction held and UNDERSTATED the result: F3 was predicted and fired,
# but F2 fired as well and is the more serious of the two - a published figure
# that does not reproduce is worse than a table labelled sloppily.
PREDICTION_UNDERSTATED_THE_RESULT = True
# F5 did not fire: the audit found things. F1 and F4 did not fire either, and
# those two nulls are the ones the positive control licenses.
F1_FIRED = False
F4_FIRED = False
F5_FIRED = False

# A broken source under existing work is reported the moment it is found,
# before the rest of the audit finishes, because waiting costs something there
# and nowhere else in this project.
REPORT_A_BREAK_IMMEDIATELY = True


# --- THE FINDING UNDER THE FINDING ------------------------------------------
# Stated plainly rather than as a footnote, because it is the clearest evidence
# in this audit for why the NEXT item - auditing our own claims rather than our
# sources - is worth doing.
#
# THE REPOSITORY ALREADY KNEW. ridge/test_dms.py pinned the accessibility count
# at 20 and its docstring named the cause correctly: "sensitivity to how
# replicate MICs were averaged". At the same time kaxis/provenance.py printed 18
# "as published" and ridge/data/SOURCE.md called 18 "the published result to
# reproduce". Three files, two numbers, one correct diagnosis, and nothing
# joining them - for as long as all three have existed.
#
# Nobody had to find anything new to catch this. Somebody had to make two
# numbers meet. That is what the audit contributed, and it is why a defect can
# sit in a repository that is pre-registered, drift-guarded and tested: the
# guards all pointed at data, and none pointed at the agreement between claims.
REPOSITORY_ALREADY_HELD_THE_DIAGNOSIS = True
FILES_THAT_DISAGREED = ('ridge/test_dms.py',
                        'kaxis/provenance.py',
                        'ridge/data/SOURCE.md')
NOTHING_COMPARED_THEM = True
# The same shape, one level down: the test that was supposed to check the
# published count asserted (18, 120) == (18, 120). Both failures are the same
# failure - a claim with nothing cross-checking it - and neither is a failure of
# data integrity, which is all this audit was pointed at.
TAUTOLOGICAL_TEST_IS_THE_SAME_FAILURE = True
THIS_AUDIT_DID_NOT_CHECK_CLAIM_AGREEMENT = True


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
        'It cannot check whether this repository\'s own claims agree with '
        'each other. Both defects it found that were ours - a published figure '
        'contradicted by our own code, and a test asserting a constant equals '
        'itself - are of that kind, and it found them by accident while '
        'checking data. Three files held two numbers and one correct '
        'diagnosis with nothing joining them. An audit pointed at sources '
        'cannot find that class of thing on purpose.',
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
    else:
        print(f'  registries:          {len(REGISTRIES_QUERIED)}, '
              f'checked {CHECKED_ON[0]}')
        print(f'  retractions found:   {RETRACTIONS_FOUND} of '
              f'{len(DOI_STATUS)} DOIs')
        print(f'  structures:          {STRUCTURES_RESOLVING} of '
              f'{STRUCTURES_CHECKED} resolve, '
              f'{STRUCTURE_METADATA_MISMATCHES} metadata mismatches')
        print(f'  positive control:    re-detected blind = '
              f'{CONTROL_WAS_REDETECTED}')
        print(f'  falsifiers fired:    {", ".join(FALSIFIER_FIRED)}')
        print('\nWHAT THE AUDIT FOUND')
        for i, row in enumerate(RESULTS, 1):
            print(f'  {i}. [{row.kind}] {row.identifier}')
            print(f'     {row.note}')
            print(f'     depends on it: {"; ".join(row.depends_on)}')
    print('\nWHAT THIS CANNOT DO')
    for i, line in enumerate(what_this_cannot_do(), 1):
        print(f'  {i}. {line}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
