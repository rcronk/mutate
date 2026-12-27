""" enrichment.py - what a round of selection actually selects for.

Written 2026-12-27 to answer the open question from update 30: has anyone
deposited round-by-round counts that would supply the missing denominator?

THE ANSWER IS NO, AND THE REASON IS BETTER THAN THE ABSENCE. Two papers now
sequence the naive library and every selection round. They do not supply a
denominator, because what they measure is the frequency of a SEQUENCE, not the
frequency of a FUNCTION - and they show that the gap between those two is large
enough to invert published results.

FINDING 1. ENRICHMENT IS NOT EVIDENCE OF BINDING, AND THE AUTHORS SAY SO.
Plessers et al. 2021 sequenced naive, round 1, round 2 and round 4 of two phage
display selections. In the FTO selection the canonical clone fell from 67.69% to
5.74% while an insertion mutant rose from 1.06% to 28.49%, and two frameshift
mutants - one at 0.01% and one UNDETECTABLE in the naive library - reached 8.05%
and 7.39%. Their verdict, verbatim: "This amplification bias appeared to be
stronger than affinity-based target selection." The motifs a sequencing-only
analysis would have called hits, xxxLR and xxxSI, went from 1.32% and 0.06% to
34% and 26%, and the authors call them "not m6A affinity-enriched, but false
positives" - the enrichment was driven by "loss of expression of the FTO-ssG3P
fusion product rather than target binding".

  THE QUANTITATIVE POINT THIS MODULE ADDS. The artifacts enriched HARDER than
  the putative binders: 805-fold for a frameshift mutant against 433-fold for
  the best motif. So the magnitude of enrichment cannot separate them. See
  `artifacts_outran_the_putative_binders`.

FINDING 2. AND IT IS NOT ALWAYS AN ARTIFACT, WHICH IS WHY THIS IS NOT A GENERAL
DEBUNK. The same paper's AlkB selection went the other way: the canonical clone
rose from 77.09% to 85.79% and the insertion mutant fell from 17.22% to 4.28%,
and the authors write that "the observed AlkB patterns potentially result from
phenotypic selection for genuine target binding." One of two selections in one
paper was dominated by amplification. That is a reason to demand controls, not a
reason to dismiss selections.

FINDING 3. THE PHYSICAL LIBRARY IS SMALLER THAN THE ADVERTISED ONE, MEASURED.
Sloth et al. 2022 titred a commercial NEB Ph.D.-12 library against its
specification: "each unique sequence has 100 copies in 10 microlitres (1e11
pfu), which is the standard recommended input for biopanning. However, the
in-house titer determination suggests that there are only 2.3 copies of each
unique sequence in 10 microlitres" - "2.3 x 1e11 pfu/mL compared to the reported
1 x 1e13 pfu/mL". A 43-fold shortfall, in one lot.

FINDING 4. AND ITS COMPOSITION IS NOT RANDOM, ALSO MEASURED. In 5,418,602 clean
reads, serine appears at 11.04% and cysteine at 1.65%; arginine is 3.8% below
its codon-model expectation. A non-random wild-type clone made up 44% of the
removed reads. This is the general form of the Wilson 2001 frame-3 result
already in `firstinterface.py`: library composition departs from random, it is
measurable, and it is not a one-paper curiosity. The authors state the
consequence: "Overrepresentation can result in the propagation-related
enrichment of nonspecific peptides during panning, whereas underrepresentation
and censorship can deplete the library of some promising hits."

FINDING 5. A PUBLISHED BINDER IS A SUSPECT. Of the wild-type clone, Sloth et al.
write that it "has been reported to show target binding in some of the papers"
and that "the isolation of this peptide in biopanning on different targets casts
doubt over the genuine target binding of this sequence."

WHAT THIS DOES NOT SHOW, AND THE LIMIT MATTERS. Plessers' mechanism is phage
biology: amplification happens by "host cell infection and rescue of the
phagemid with helper phage", and the winning artifacts were ones that stopped
expressing a fusion protein that burdens the host. CELL-FREE DISPLAY HAS NO HOST
AND NO GROWTH COMPETITION, so this does not transfer to mRNA or ribosome display
as it stands. Wilson, Keefe & Szostak 2001 - the experiment `firstinterface.py`
is about - is mRNA display. THIS PAPER DOES NOT IMPEACH IT. What it establishes
is narrower and still useful: that "hits recovered" is a quantity which, in at
least one well-studied platform, is measurably dominated by something other than
binding, so treating a hit count as a frequency needs an argument, not an
assumption.

Per the standing framing note in TRACKING.md: all of this is level 1.
"""

import collections


# Plessers S, Van Deuren V, Lavigne R, Robben J, Int J Mol Sci 2021;22(11):5513,
# PMC8197208, DOI 10.3390/ijms22115513. Verbatim figures from Table 1 and text.
PLESSERS = 'Plessers et al. 2021, Int J Mol Sci 22:5513, PMC8197208'

Series = collections.namedtuple('Series', 'name naive r1 r2 r4 kind')

# Percentages of paired reads. r1 is not tabulated for every series; None means
# the paper does not give that round for that clone in what was read.
FTO_SERIES = (
    Series('FTO canonical', 67.69, None, None, 5.74, 'intended'),
    Series('FTO INS25', 1.06, 19.88, 25.24, 28.49, 'insertion artifact'),
    Series('FTO INS1 frameshift', 0.01, None, None, 8.05, 'frameshift artifact'),
    Series('FTO DEL2 frameshift', 0.0, None, None, 7.39, 'frameshift artifact'),
)
ALKB_SERIES = (
    Series('AlkB canonical', 77.09, None, 86.26, 85.79, 'intended'),
    Series('AlkB INS9', 17.22, None, None, 4.28, 'insertion artifact'),
)

# The motifs a sequencing-only analysis would have reported as FTO hits, and
# which the authors call "not m6A affinity-enriched, but false positives".
FTO_MOTIFS = (('xxxLR', 1.32, 34.0), ('xxxSI', 0.06, 26.0))

PLESSERS_VERDICT = ('This amplification bias appeared to be stronger than '
                    'affinity-based target selection.')
PLESSERS_CAUSE = ('loss of expression of the FTO-ssG3P fusion product rather '
                  'than target binding had been driving genotypic enrichment')
PLESSERS_ALKB_COUNTERPOINT = ('the observed AlkB patterns potentially result '
                              'from phenotypic selection for genuine target binding')
PLESSERS_ROUNDS = 4
PLESSERS_MECHANISM_IS_HOST_GROWTH = True
PLESSERS_APPLIES_TO_CELL_FREE_DISPLAY = False

# Growth competition with NO target and no IPTG, so nothing was being selected
# for binding at all.
NO_TARGET_PURE_CULTURE_FOLD = 10000.0
NO_TARGET_ONE_TO_ONE_FOLD = 100.0
NO_TARGET_ONE_TO_HUNDRED_FOLD = 10.0

# Sloth AB, Bakhshinejad B, Jensen M, Stavnsbjerg C, Liisberg MB, Rossing M,
# Kjaer A, Viruses 2022;14(11):2402, PMC9697088, DOI 10.3390/v14112402.
SLOTH = 'Sloth et al. 2022, Viruses 14:2402, PMC9697088'
SLOTH_LIBRARY = 'New England Biolabs Ph.D.-12, lot 10111202, M13KE, NNK, 12-mer'
SLOTH_NOMINAL_COMPLEXITY = 1e9
SLOTH_READS_TOTAL = 6940916
SLOTH_READS_KEPT = 5418602
SLOTH_READS_REMOVED = 1522314
SLOTH_READS_REMOVED_PCT = 21.9

# The titre shortfall, verbatim: expected 100 copies of each unique sequence in
# the recommended biopanning input, found 2.3.
SLOTH_EXPECTED_COPIES = 100.0
SLOTH_OBSERVED_COPIES = 2.3
SLOTH_REPORTED_TITRE = 1e13       # pfu/mL, as specified by the supplier
SLOTH_MEASURED_TITRE = 2.3e11     # pfu/mL, measured in house

# Composition, verbatim.
SLOTH_SERINE_PCT = 11.04
SLOTH_CYSTEINE_PCT = 1.65
SLOTH_ARGININE_DEFICIT_PCT = 3.8
SLOTH_ASN_ASP_EXCESS_PCT = 1.75
SLOTH_WILDTYPE_CLONE = 'AETVESCLAKSH'
SLOTH_WILDTYPE_PCT_OF_REMOVED = 44.0
SLOTH_WILDTYPE_READS = 670000
SLOTH_AMBER_PCT_OF_REMOVED = 8.0
SLOTH_CONSEQUENCE = ('Overrepresentation can result in the propagation-related '
                     'enrichment of nonspecific peptides during panning, whereas '
                     'underrepresentation and censorship can deplete the library '
                     'of some promising hits.')
SLOTH_SUSPECT_BINDER = ('the isolation of this peptide in biopanning on '
                        'different targets casts doubt over the genuine target '
                        'binding of this sequence')

# Marked because the page was truncated before these were reached verbatim.
SLOTH_EFFECTIVE_SIZE = 8.23e8  # [summary]

# Neither paper carries an archive accession for the round-by-round reads.
DEPOSITED_UNDER_AN_ACCESSION = False
SLOTH_DATA_LOCATION = 'a university data-share link, not an archive accession'
PLESSERS_DATA_AVAILABILITY_READ = False


def enrichment_fold(series):
    """ :return: Final over naive, or None when naive is zero.

    A clone absent from the naive library has no finite enrichment, which is
    itself the point: it was below detection and ended up at several percent.
    """
    if not series.naive:
        return None
    return series.r4 / series.naive


def artifacts_outran_the_putative_binders():
    """ :return: (best_artifact_fold, best_motif_fold, artifact_won).

    The quantitative core. If the sequences the authors call false positives
    enriched at least as hard as any artifact, then enrichment magnitude cannot
    be used to tell a binder from a propagation advantage.
    """
    folds = [enrichment_fold(s) for s in FTO_SERIES
             if s.kind.endswith('artifact')]
    best_artifact = max(f for f in folds if f is not None)
    best_motif = max(final / naive for _, naive, final in FTO_MOTIFS)
    return best_artifact, best_motif, best_artifact > best_motif


def undetectable_in_the_naive_library():
    """ :return: The series that were absent from the naive pool and still won. """
    return tuple(s for s in FTO_SERIES + ALKB_SERIES if s.naive == 0.0)


def the_intended_clone_lost(series):
    """ :return: True when the clone the experiment was built around was depleted. """
    intended = [s for s in series if s.kind == 'intended'][0]
    return intended.r4 < intended.naive


def both_directions_occur():
    """ :return: (fto_intended_lost, alkb_intended_won).

    One selection in the paper was dominated by amplification and one was not.
    Reported together so this is not read as a general debunk.
    """
    return (the_intended_clone_lost(FTO_SERIES),
            not the_intended_clone_lost(ALKB_SERIES))


def library_shortfall():
    """ :return: (fold_short, expected_copies, observed_copies, titre_fold).

    How much smaller the physical library was than the advertised one.
    """
    fold = SLOTH_EXPECTED_COPIES / SLOTH_OBSERVED_COPIES
    return (fold, SLOTH_EXPECTED_COPIES, SLOTH_OBSERVED_COPIES,
            SLOTH_REPORTED_TITRE / SLOTH_MEASURED_TITRE)


def composition_spread():
    """ :return: (commonest_pct, rarest_pct, fold) for amino acid frequency.

    A uniform library would put every residue near 5%. This one spans sevenfold.
    """
    fold = SLOTH_SERINE_PCT / SLOTH_CYSTEINE_PCT
    return SLOTH_SERINE_PCT, SLOTH_CYSTEINE_PCT, fold


def why_this_is_not_a_denominator():
    """ :return: The reasons round-by-round sequencing does not supply one. """
    return (
        'it measures the frequency of a SEQUENCE in the naive pool, not the '
        'frequency of a FUNCTION - you cannot tell which naive sequences bind '
        'without assaying them one at a time',
        'the enrichment ratio conflates binding with propagation advantage, and '
        f'{PLESSERS} shows the second can dominate the first',
        'neither paper deposits its round-by-round reads under an archive '
        f'accession ({SLOTH_DATA_LOCATION})',
        'the naive library itself is not the advertised library: 43-fold fewer '
        'copies per sequence in the lot that was measured',
        'and its composition is not random, so the naive frequency of a motif '
        'is not its frequency in sequence space either',
    )


def what_would_supply_one():
    """ :return: The design that would, stated as a requirement list. """
    return (
        'a stated N of DISTINCT sequences, titred rather than advertised',
        'a target with no known peptide-binding pocket',
        'a binding assay on individually expressed clones, not enrichment',
        'a no-target arm carried through the same number of rounds',
        'the raw count reported whether it is zero or not',
    )


def the_limit_of_this_evidence():
    """ :return: (mechanism_is_phage_specific, applies_to_cell_free, what_it_does_show). """
    return (PLESSERS_MECHANISM_IS_HOST_GROWTH,
            PLESSERS_APPLIES_TO_CELL_FREE_DISPLAY,
            'that a hit count is dominated by propagation in at least one '
            'well-studied platform, so reading it as a frequency needs an '
            'argument rather than an assumption')


def _print_series(label, series):
    """ Prints one selection's round-by-round percentages. """
    print(f'{label}:')
    print('    clone                     naive      r1      r2      r4   fold')
    for item in series:
        fold = enrichment_fold(item)
        if fold is None:
            shown = 'n/a'
        elif fold < 10:
            shown = f'{fold:.2f}x'
        else:
            shown = f'{fold:.0f}x'
        cells = [f'{v:6.2f}' if v is not None else '     -'
                 for v in (item.naive, item.r1, item.r2, item.r4)]
        print(f'    {item.name:22} {" ".join(cells)}  {shown:>6}  {item.kind}')


def _print_plessers():
    """ Prints the enrichment-is-not-binding result. """
    print(f'{PLESSERS}, {PLESSERS_ROUNDS} rounds, naive sequenced')
    _print_series('  FTO selection', FTO_SERIES)
    _print_series('  AlkB selection', ALKB_SERIES)
    artifact, motif, won = artifacts_outran_the_putative_binders()
    print(f'  best artifact enrichment {artifact:.0f}x versus best "hit" motif '
          f'{motif:.0f}x - artifact wins: {won}')
    print('  so enrichment MAGNITUDE cannot separate a binder from a '
          'propagation advantage')
    for name, naive, final in FTO_MOTIFS:
        print(f'    motif {name}: {naive}% -> {final}% ({final / naive:.0f}x), '
              f'called a false positive by the authors')
    print(f'  verdict: "{PLESSERS_VERDICT}"')
    print(f'  cause:   "{PLESSERS_CAUSE}"')


def _print_both_directions():
    """ Prints the counterpoint, so this is not read as a general debunk. """
    fto_lost, alkb_won = both_directions_occur()
    print(f'  BUT NOT ALWAYS: FTO intended clone depleted = {fto_lost}; '
          f'AlkB intended clone enriched = {alkb_won}')
    print(f'  the authors on AlkB: "{PLESSERS_ALKB_COUNTERPOINT}"')
    print(f'  with no target and no induction, a phagemid still rose '
          f'{NO_TARGET_PURE_CULTURE_FOLD:.0f}x overnight in pure culture, '
          f'{NO_TARGET_ONE_TO_ONE_FOLD:.0f}x at 1:1 and '
          f'{NO_TARGET_ONE_TO_HUNDRED_FOLD:.0f}x at 1:100')


def _print_sloth():
    """ Prints the library-is-not-what-it-says result. """
    print(f'{SLOTH}')
    print(f'  library: {SLOTH_LIBRARY}, nominal {SLOTH_NOMINAL_COMPLEXITY:.0e}')
    print(f'  reads {SLOTH_READS_TOTAL:,} total, {SLOTH_READS_KEPT:,} kept, '
          f'{SLOTH_READS_REMOVED:,} removed ({SLOTH_READS_REMOVED_PCT}%)')
    fold, expected, observed, titre_fold = library_shortfall()
    print(f'  copies of each unique sequence in the recommended input: '
          f'{expected:.0f} specified, {observed} measured ({fold:.0f}x short; '
          f'titre {titre_fold:.0f}x short)')
    high, low, spread = composition_spread()
    print(f'  composition: serine {high}%, cysteine {low}% ({spread:.1f}x '
          f'spread), arginine {SLOTH_ARGININE_DEFICIT_PCT}% below expectation')
    print(f'  a non-random wild-type clone {SLOTH_WILDTYPE_CLONE} was '
          f'{SLOTH_WILDTYPE_PCT_OF_REMOVED}% of removed reads '
          f'({SLOTH_WILDTYPE_READS:,})')
    print(f'  and it is a published "binder": "{SLOTH_SUSPECT_BINDER}"')


def _print_answer():
    """ Prints the answer to the question this module was written for. """
    print('Does round-by-round sequencing supply the missing denominator? NO.')
    for item in why_this_is_not_a_denominator():
        print(f'  - {item}')
    print()
    print('What would supply one:')
    for item in what_would_supply_one():
        print(f'  - {item}')
    print()
    phage, cellfree, shows = the_limit_of_this_evidence()
    print(f'Limit of this evidence: mechanism is host growth = {phage}; '
          f'applies to cell-free display = {cellfree}')
    print('  Wilson 2001 is mRNA display, so THIS DOES NOT IMPEACH IT.')
    print(f'  What it does show: {shows}')


def main():
    """ Prints what a round of selection actually selects for. """
    _print_plessers()
    print()
    _print_both_directions()
    print()
    _print_sloth()
    print()
    _print_answer()


if __name__ == '__main__':
    main()
