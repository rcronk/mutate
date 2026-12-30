""" provenance.py - what was actually measured, and what was chosen.

Slice 11, and it audits this repository's own slices rather than someone else's
paper. The prompt is the objection that the only data path into a genome is
reproduction or death, and that a "gradient" can be a way for a tester to lead
a test to its goal. Slices 6, 7, 9 and 10 all rest on the word "fitness". This
module asks, for every source they rest on, what was put on the scales.

Three classes, and the difference between them is not a quibble.

  REPRODUCTIVE - survival or growth of an organism was measured. The gradient
    is a consequence of chemistry that nobody chose: a bacterium carrying a
    better enzyme lives at a cefotaxime concentration that kills its neighbour.
    No experimenter decides the payoff; they only read it off.

  PROXY - a molecular property was measured and called fitness. Binding
    affinity, fluorescence, display enrichment. These are real measurements of
    real molecules, but the step from "binds tighter" to "leaves more
    offspring" is supplied by the reader, not by the experiment. In the
    landscapes used here no organism's reproduction was ever at stake.

  DESIGNED - a payoff schedule was written by the experimenters. Avida's reward
    table is the case: the number of nand operations sets the reward, because
    the authors said so. The objection lands squarely here and cannot be
    answered, only acknowledged. Slice 10 showed the schedule may be sparse and
    shallow and still work, which bears on how MUCH was supplied, not on who
    supplied it.

WHAT THE AUDIT FINDS. Most of this repository's landscape evidence is PROXY. Of
the eight landscape sources, two measure reproduction and six measure a
molecular property. Slice 7's conclusion, that real landscapes supply a usable
gradient at low K, is carried mainly by the six. That is a weakness in slice 7
that was not stated when slice 7 was written, and stating it is the point of
this module.

A HYPOTHESIS THAT DID NOT SURVIVE ITS OWN TEST. Slice 7's direct-path figures
made the reproductive landscape look harder than the proxy one: at four sites
TrpB showed 2% of targets reachable against GB1's 12%. The obvious hypothesis
was that measuring reproduction, rather than a molecular property, is what makes
a landscape look rugged. On the detour measure, which is the better one and is
computed below, that hypothesis fails: GB1 and TrpB come out at 64% and 64% at
two sites, 55% and 58% at three, and only separate at four. The earlier
impression was an artefact of counting direct paths, which is the same artefact
slice 7's own correction identified. So the class of assay does not, on this
evidence, predict how rugged a landscape looks. The comparison is kept, with its
confounds, because it is the test that refuted the idea and it should stay
refutable if more reproductive landscapes appear.

THE CASE WHERE NO CLASS APPLIES. Selection of any kind needs three things at
once: reproduction, heritable variation, and a difference in reproductive
success. Before there is reproduction there is no selection, so there is no
gradient of any class - not a designed one, not a measured one. Every source
here, and every argument built on any of them, concerns a world that already
reproduces. None of them bears on how the first reproducing thing arrived. That
is a logical point, not an empirical one, and it is why the arrival question in
bitrate/ARRIVAL_AUDIT.md is not answered by anything in this package.

Run: python -m kaxis.provenance
"""

import os
import sys

from ridge import gb1, indirect_experiment, trpb

REPRODUCTIVE = 'reproductive'
PROXY = 'proxy'
DESIGNED = 'designed'

_DATA = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'ridge', 'data')

# Every fitness source this repository draws on. The quote is from the source
# document named in ridge/data/SOURCE.md or from the paper itself, so the class
# can be checked rather than taken on trust.
SOURCES = {
    'beta-lactamase (Weinreich 2006)': {
        'class': REPRODUCTIVE,
        'measured': 'minimum inhibitory concentration of cefotaxime',
        'quote': 'Minimum inhibitory concentration (MIC, ug/mL) of cefotaxime',
        'why': 'the bacterium lives or dies at a given dose; nobody set the payoff',
    },
    'TrpB (Johnston 2024)': {
        'class': REPRODUCTIVE,
        'measured': 'growth rate of a tryptophan-starved auxotroph',
        'quote': 'a growth rate in a tryptophan-starved E. coli auxotroph',
        'why': 'growth rate is reproduction, measured directly',
    },
    'GB1 (Wu 2016)': {
        'class': PROXY,
        'measured': 'IgG binding, read as display enrichment',
        'quote': 'the enrichment-based binding fitness normalised so wild type '
                 'equals 1.0',
        'why': 'enrichment in a display experiment, not any organism reproducing',
    },
    'CR9114 and CR6261 (Phillips 2021)': {
        'class': PROXY,
        'measured': 'antibody binding affinity to three antigens',
        'quote': 'the mean -log10(Kd) over three replicates',
        'why': 'a dissociation constant; no organism was at stake',
    },
    'Omicron RBD (Moulana 2022)': {
        'class': PROXY,
        'measured': 'spike binding affinity for ACE2',
        'quote': 'ace2 is -log10 of the dissociation constant',
        'why': 'binding affinity, not viral replication',
    },
    'avGFP (Sarkisyan 2016)': {
        'class': PROXY,
        'measured': 'fluorescence brightness',
        'quote': 'Fluorescence (log10 brightness) of avGFP variants',
        'why': 'brightness did nothing for the host in the assay',
    },
    'fluorescent proteins (Poelwijk 2019)': {
        'class': PROXY,
        'measured': 'brightness, itself inferred from sorting',
        'quote': '"Brightness" is a normalised sorting enrichment, not a direct '
                 'measurement',
        'why': 'a proxy read through a second proxy',
    },
    'AncSR1 steroid receptor (Herrera 2025)': {
        'class': PROXY,
        'measured': 'fluorescence-based binding to response elements',
        'quote': 'individual meanF values away from measured genotypes are '
                 'model estimates, not direct readings',
        'why': 'binding by fluorescence, and partly imputed rather than read',
    },
    'Avida reward table (Lenski 2003)': {
        'class': DESIGNED,
        'measured': 'nothing; the payoff was written down',
        'quote': 'The reward for computational merit increases with 2^n, where n '
                 'is the minimum number of nand operations needed',
        'why': 'the experimenters chose the schedule, which is the objection',
    },
}

# Weinreich's published result, quoted in ridge/data/SOURCE.md. Carried here as
# the reproductive landscape that is not a four-site cube and so cannot go
# through the accessibility comparison below.
#
# THIS NUMBER DID NOT REPRODUCE from the table this repository used to hold,
# which the source audit found on 2026-12-30 and which is recorded here rather
# than tidied away. The abstract of Weinreich et al. 2006 states that "102
# trajectories are inaccessible to Darwinian selection", which is 18 of 120
# accessible. The third-party table gave 20, and ridge/betalactamase.py printed
# 20 for weeks while this constant said 18, because nothing compared them.
#
# The cause was the table, not the criterion; the data file was replaced with
# the paper's own Table 1 on 2026-12-30 and the figure now reproduces. The note
# below is kept because the failure mode - two numbers coexisting unchecked -
# is worth more than the number.
#
# BETALACTAMASE_ACCESSIBLE STAYS AT 18 BECAUSE 18 IS WHAT IS PUBLISHED.
BETALACTAMASE_ACCESSIBLE = (18, 120)        # published; do not "correct" this
BETALACTAMASE_RECOMPUTED = (18, 120)        # what the analysis now recomputes
BETALACTAMASE_THIRD_PARTY = (20, 120)       # what the superseded deposit gave
BETALACTAMASE_DOES_NOT_REPRODUCE = False
# SETTLED 2026-12-30. The analysis now reads the paper's own Table 1 and
# reproduces the published figure exactly: 18 strict, 76 non-decreasing. The
# third-party recomputation is kept beside it as
# weinreich2006_betalactamase_mic_ogplexus_means.csv so the discrepancy stays
# checkable rather than erased, and the tests pin BOTH tables - 18 from the
# paper's medians and 20 from the means - so putting the old file back under
# the canonical name fails loudly instead of quietly restoring the bug.
BETALACTAMASE_REPRODUCES_THE_PAPER = True
BETALACTAMASE_THIRD_PARTY_IS_KEPT = True
# RESOLVED 2026-12-30 by reading the paper, which was never paywalled - it was
# unlocated, sitting in the machine's Downloads folder while TRACKING recorded
# it as unobtainable.
#
# The expected cause was that the accessibility criterion required each MIC
# increase to be STATISTICALLY SIGNIFICANT. Table 1 carries four footnotes
# reading "These two values not significantly different after Bonferroni
# correction", which made that plausible. It is wrong: blocking those four
# pairs gives 14 of 120, not 18.
#
# The actual cause is the table. The paper's own Table 1 gives EXACTLY 18 of
# 120 under precisely the criterion ridge/data/SOURCE.md states, so that gloss
# was correct all along. The deposited file is a third-party recomputation
# (github.com/OgPlexus/DEFPreflect) that reports the MEAN of three replicates
# where the paper reports the MEDIAN; six of its 32 cells differ, and those six
# turn 18 into 20. (Six, not the five first reported: a 1 per cent tolerance in
# the first comparison hid a cell differing by 0.83 per cent.)
BETALACTAMASE_CAUSE_IS_UNRESOLVED = False
BETALACTAMASE_CAUSE = 'replicate means in the deposit where the paper took medians'
BETALACTAMASE_PAPER_BODY_IS_UNREAD = False
# The non-decreasing count is 76 on the paper's medians and 76 on the deposit,
# so the strict-against-drift argument is the same on either table.
BETALACTAMASE_DRIFT_IS_UNAFFECTED = True
# What does NOT change: ridge/betalactamase.py argues from the contrast between
# strict selection and neutral drift, 20 against 76 of 120. Moving 18 to 20
# moves 15 per cent to 17 per cent and reverses nothing.
BETALACTAMASE_CONCLUSION_IS_UNAFFECTED = True


def by_class():
    """ :return: {class: sorted source names}. """
    grouped = {REPRODUCTIVE: [], PROXY: [], DESIGNED: []}
    for name, entry in SOURCES.items():
        grouped[entry['class']].append(name)
    return {kind: sorted(names) for kind, names in grouped.items()}


def landscape_share():
    """ :return: (reproductive count, proxy count) among the landscape sources.

    The designed source is excluded: it is not a landscape anybody measured.
    """
    grouped = by_class()
    return len(grouped[REPRODUCTIVE]), len(grouped[PROXY])


def _load(name):
    """ :return: A loaded four-site landscape by short name. """
    if name == 'GB1':
        return gb1.load_gb1_landscape(os.path.join(_DATA,
                                                   'gb1_wu2016_landscape.csv'))
    return trpb.load_trpb_landscape(
        os.path.join(_DATA, 'johnston2024_trpb_landscape.csv'))


def accessible_share(name, distance):
    """ :return: (share reachable without a fitness loss, number of targets).

    Uses the same reachability measure as slice 7's correction, so the figures
    are comparable with the table in this package's README.
    """
    rows = indirect_experiment.by_distance(_load(name))[distance]
    targets = rows['targets']
    return (rows['any'] / targets if targets else float('nan')), targets


def comparison(distances=(2, 3, 4)):
    """ :return: {distance: {'GB1': (share, targets), 'TrpB': (share, targets)}}.

    GB1 is the proxy landscape, TrpB the reproductive one. One against one, so
    this is a hypothesis generator and nothing more; the confounds are listed in
    the module docstring and printed with the table.
    """
    return {distance: {name: accessible_share(name, distance)
                       for name in ('GB1', 'TrpB')}
            for distance in distances}


def selection_preconditions():
    """ :return: The conditions selection of any kind requires, in order.

    Stated in code because the argument this module answers turns on it: none of
    the sources above, and nothing in this package, applies before all three
    hold.
    """
    return ('reproduction',
            'heritable variation',
            'a difference in reproductive success')


def _print_classes():
    """ Prints every source grouped by what was put on the scales. """
    grouped = by_class()
    headings = {
        REPRODUCTIVE: 'REPRODUCTIVE - survival or growth measured; nobody set '
                      'the payoff',
        PROXY: 'PROXY - a molecular property measured and called fitness',
        DESIGNED: 'DESIGNED - a payoff schedule written by the experimenters',
    }
    for kind in (REPRODUCTIVE, PROXY, DESIGNED):
        print(f'  {headings[kind]}')
        for name in grouped[kind]:
            entry = SOURCES[name]
            print(f'    {name}')
            print(f'        measured: {entry["measured"]}')
            print(f'        quote:    "{entry["quote"]}"')
            print(f'        so:       {entry["why"]}')
        print()


def _print_comparison():
    """ Prints the accessibility comparison with its confounds. """
    print('  Share of fitter targets reachable with no fitness loss, by distance:')
    print(f"      {'distance':>8}  {'GB1 (proxy)':>13}  {'TrpB (reproductive)':>20}")
    for distance, pair in comparison().items():
        proxy_share, proxy_targets = pair['GB1']
        real_share, real_targets = pair['TrpB']
        print(f'      {distance:>8}  {proxy_share:>12.0%}  {real_share:>19.0%}'
              f'   ({proxy_targets} vs {real_targets} targets)')
    accessible, total = BETALACTAMASE_ACCESSIBLE
    third_party, _same_total = BETALACTAMASE_THIRD_PARTY
    print(f'  Beta-lactamase, the other reproductive landscape: {accessible} of '
          f'{total} trajectories')
    print(f'  ({accessible / total:.0%}) are selectively accessible, and that '
          f'is now RECOMPUTED from the')
    print("  paper's own Table 1, not quoted. The third-party recomputation "
          'this repository')
    print(f'  used until 2026-12-30 gave {third_party} of {total}, because it '
          'reported replicate')
    print('  means where the paper reported medians; it is kept beside the '
          'data for checking.')
    print('  REFUTED, and recorded as such: the hypothesis was that measuring '
          'reproduction')
    print('  rather than a molecule is what makes a landscape look rugged. On '
          'detours the')
    print('  two agree closely, so the class of assay does not predict '
          'ruggedness here. The')
    print("  contrary impression came from slice 7's direct-path figures (2% "
          'against 12% at')
    print('  four sites), which is the counting artefact slice 7 itself '
          'corrected.')
    print('  Confounds that would anyway have blocked a positive reading: one '
          'landscape')
    print('  against one; sites chosen by different people for different '
          'reasons; differing')
    print('  dynamic range; and a proxy assay can resolve differences too small '
          'to matter to')
    print('  any organism, which would flatter proxy landscapes for a purely '
          'technical reason.')


def main():
    """ Prints the provenance audit of every fitness source used here. """
    print('Provenance audit: what was measured, and what was chosen.')
    print()
    _print_classes()
    reproductive, proxy = landscape_share()
    print(f'  Of {reproductive + proxy} landscape sources, {reproductive} measure '
          f'reproduction and {proxy} measure a')
    print("  molecular property. Slice 7's conclusion, that real landscapes "
          'supply a usable')
    print(f'  gradient at low K, is carried mainly by the {proxy}. That was not '
          'stated when')
    print('  slice 7 was written.')
    print()
    _print_comparison()
    print()
    print('  Selection of any kind requires, all at once:')
    for condition in selection_preconditions():
        print(f'    - {condition}')
    print('  Before there is reproduction there is no selection, so there is no')
    print('  gradient of any class to argue about. Every source above concerns a '
          'world')
    print('  that already reproduces. None bears on how the first reproducing '
          'thing')
    print('  arrived, which is why nothing in this package answers the arrival')
    print('  question in bitrate/ARRIVAL_AUDIT.md.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
