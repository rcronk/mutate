""" cellfree.py - the no-target control, run in the platform that matters.

THE QUESTION AND THE ANSWER, RESOLVED 2026-12-27 FROM THE PRIMARY SOURCE.

enrichment.py established that in PHAGE display a hit count can be dominated by
something other than binding, and stated its own limit in capitals: the
mechanism is host biology, cell-free display has no host, and WILSON 2001 IS
mRNA DISPLAY. The open question was whether anyone had run the equivalent
control without a host.

THEY HAVE. Vinogradov, Bashiri and Suga 2024 ran a four-track mRNA display
experiment in which TRACKS 1 AND 2 CONTAIN NO ENZYME AT ALL, carried them
through five rounds alongside the enzyme tracks, sequenced them, and deposited
every track under its own DDBJ accession. The supporting information was read at
source. Verbatim, section 2.6:

    "Track 1 and 2 peptide lists (the results of the selection and
     antiselection experiments performed in the absence of a dhAAR enzyme)
     were utilized to train a denoiser model."

THE NUMBER. Table S5, "Denoiser statistics", read from the supplementary
spreadsheet: of the unique sequences recovered from the WmnJC SELECTION arm at
round five, 93.62% were classified as noise. For MaeJC, 54.96%. The classifier
that says so was trained on the no-enzyme tracks, so the definition of noise
comes from the control arm itself rather than from a guess.

A CORRECTION TO THIS MODULE'S FIRST VERSION. It said the cell-free evidence was
weaker than the phage evidence. That was written before the primary source could
be read and it is now wrong. This evidence is in several ways STRONGER: five
rounds, NGS at ~10e7 reads per track, six deposited accessions, two independent
enzymes, and an internal control in that the antiselection tracks come back at
0.06% noise rather than 50-90%, which is what rules out a classifier that simply
labels everything.

WHAT THE ARTIFACTS ACTUALLY WERE, and why this still does not impeach Wilson.
The no-enzyme tracks enriched peptides whose motifs survive the chemistry by
NON-ENZYMATIC routes: dipeptides "resistant to oxidative elimination", and
His-containing peptides that cyclise by "an intramolecular Michael addition".
That is chemistry mimicking the read-out, and it is specific to a SUBSTRATE
selection. Wilson 2001 is an AFFINITY selection against streptavidin. The form
of the finding crosses over to cell-free display; this particular mechanism does
not. THIS DOES NOT IMPEACH WILSON 2001 either, and the reason is unchanged: his
affinities were measured off-platform by Kd.

WHAT IT DOES ESTABLISH. In a system with no host, no infection and no growth
competition, a majority of what a five-round selection recovers can still be
there for reasons other than the selection criterion. The host-biology
explanation was never load-bearing for the conclusion; it was only load-bearing
for the mechanism.
"""

import collections

Quote = collections.namedtuple('Quote', 'text section verified')

# ---------------------------------------------------------------------------
# Blanco, Verbanic, Seelig and Chen 2020. READ AT SOURCE, in full, from the
# publisher's own PDF, with an independent parser. This is a Perspective, not a
# primary research paper, and nothing below is its own new measurement.
BLANCO = ('Blanco, Verbanic, Seelig and Chen 2020, Phys Chem Chem Phys 22:6492, '
          'doi 10.1039/c9cp05912a, read at source')
BLANCO_IS_A_PERSPECTIVE = True
BLANCO_IS_PRIMARY_RESEARCH = False
BLANCO_PLATFORM = 'mRNA display, acellular'

# What acellular display is claimed to buy. Note the word "reduced".
ACELLULAR_CLAIM = Quote(
    'acellular approaches show reduced biases by avoiding cellular expression '
    '(e.g., the toxicity of protein sequences is not relevant in acellular '
    'approaches)',
    'Introduction', True)

# The closest thing found in any cell-free source to the Plessers mechanism.
# Note what it is: PRELIMINARY, OURS, UNPUBLISHED, no number attached.
PERSISTENCE = Quote(
    'While these sequences might be lost during selection, preliminary data '
    'from our mRNA display studies suggests they persist and may be amplified '
    'in at least some conditions.',
    '7.2 Library synthesis', True)

# What those sequences are, and why the signature matters (see FRAME_SHIFT_NOTE).
CONTAMINANTS = Quote(
    'synthesis can be contaminated by monomer, dimer, or tetramer blocks, '
    'which introduce frame shifts that can result in undesired codons and '
    'truncated sequences',
    '7.2 Library synthesis', True)

DEPTH_REVEALS_BIAS = Quote(
    'The high depth of HTS analysis requires additional attention to detail '
    'and can reveal biases in the selection, the library design or the library '
    'synthesis that would otherwise be undetectable or considered minor.',
    '7 Possible issues and suggested practices', True)

VALIDATE_OFF_PLATFORM = Quote(
    'It is also good practice to validate results obtained from HTS by '
    'classical biochemical assays whenever possible, to ensure the reliability '
    'of the results and expose any biases that may have been introduced by the '
    'HTS analysis itself.',
    '7 Possible issues and suggested practices', True)

# Searched for and ABSENT from this paper: no-target, targetless, mock, or
# beads-only control arms. The word "control" appears four times, none of them
# describing a control selection.
BLANCO_DESCRIBES_A_NO_TARGET_ARM = False
BLANCO_CONTROL_WORD_COUNT = 4

# ---------------------------------------------------------------------------
# Trifonov, Sames and McAllister 2026. PARTIALLY read: characters 0-79,882 of
# the PMC HTML came back verbatim, the remainder only as a tool-written
# summary, and the PDF sits behind a JavaScript download interstitial that was
# NOT circumvented. The two quotes below are from the verbatim range.
TRIFONOV = ('Trifonov, Sames and McAllister 2026, Biochemistry 65:1998, '
            'PMC13348032, partially read at source')
TRIFONOV_IS_A_REVIEW = True
TRIFONOV_VERBATIM_CHARS_READ = 79882
TRIFONOV_TOTAL_CHARS = 157661

FOUR_TRACK = Quote(
    'Four-track mRNA-display approach used to identify substrates of LanJC '
    'enzymes, MaeJC and WmnJC.',
    'Figure 16 caption', True)

TRACKS_ASSESS_BACKGROUND = Quote(
    'The four tracks used to assess background reactions and create better '
    'data for computational models.',
    'Figure 16 caption, part (b)', True)

# Already in firstinterface.py, re-quoted here because it is the reason the
# denominator question keeps coming back unanswered.
UNPUBLISHABLE = Quote(
    'as "failed selections" are not easily publishable.',
    'Post-translational modifications', True)

# ---------------------------------------------------------------------------
# Vinogradov, Bashiri and Suga 2024. THE PRIMARY SOURCE. The article itself is
# paywalled (ACS returned 403 and no gate was circumvented), but the supporting
# information and the supplementary spreadsheet are open, and they carry the
# methods, the statistics tables and the deposition accessions. Both were
# supplied by the user and read here at source.
VINOGRADOV = ('Vinogradov, Bashiri and Suga 2024, J Am Chem Soc 146(45):'
              '31124-31136, doi 10.1021/jacs.4c11013')
VINOGRADOV_TITLE = ('Illuminating substrate preferences of promiscuous '
                    'F420H2-dependent dehydroamino acid reductases with '
                    '4-track mRNA display')
VINOGRADOV_ARTICLE_READ = False
VINOGRADOV_ARTICLE_HTTP_STATUS = 403
VINOGRADOV_SI_READ = True
VINOGRADOV_SI_FILES = ('ja4c11013_si_001.pdf', 'ja4c11013_si_002.xlsx')
VINOGRADOV_SI_SUPPLIED_BY_USER = True

# THE SENTENCE THAT ANSWERS THE QUESTION. Section 2.6, verbatim.
NO_ENZYME_TRACKS = Quote(
    'Track 1 and 2 peptide lists (the results of the selection and '
    'antiselection experiments performed in the absence of a dhAAR enzyme) '
    'were utilized to train a denoiser model.',
    '2.6 NGS data processing and deep learning', True)

# The authors' own statement that a sequence can be enriched BOTH ways at once,
# which is the cell-free form of "magnitude cannot separate them".
BOTH_PATHWAYS = Quote(
    'because a peptide can also be simultaneously enriched during selection '
    'via both pathways',
    '2.6 NGS data processing and deep learning', True)

# What enriched in the arms with no enzyme in them. Chemistry, not binding.
RESISTANT_MOTIFS = Quote(
    'Track 1 selection uncovered Sec(Me)-Pro and Sec(Me)-MeAla as dipeptide '
    'motifs resistant to oxidative elimination.',
    'Figure S9 caption, part (a)', True)

MICHAEL_ADDITION = Quote(
    'Dha-Xaa-Xaa-His-containing peptides enriched over the course of track 1 '
    'selection likely undergo an intramolecular Michael addition between the '
    'imidazole of His and Dha.',
    'Figure S10 caption, part (a)', True)

CONVERGENCE = Quote(
    'Convergence of the selection/antiselection data after five rounds of '
    'mRNA display.',
    'Figure S11 caption', True)

ROUNDS = 5

# Table S5, "Denoiser statistics", read from the supplementary spreadsheet.
# "Noise" means the denoiser (trained on tracks 1 and 2, the no-enzyme arms)
# assigned p > 0.5 to the sequence. Track 3 is selection, track 4 antiselection.
Denoised = collections.namedtuple(
    'Denoised', 'sample enzyme track kind raw kept noise_pct')

DENOISER_STATISTICS = (
    Denoised('Mae_se_r5', 'MaeJC', 3, 'selection', 16969317, 7642245, 54.9643),
    Denoised('Mae_an_r5', 'MaeJC', 4, 'antiselection', 5310793, 5307572, 0.0607),
    Denoised('Wmn_se_r5', 'WmnJC', 3, 'selection', 28833763, 1840218, 93.6178),
    Denoised('Wmn_n_r5', 'WmnJC', 4, 'antiselection', 7237326, 7232449, 0.0674),
)

# Table S4, "NGS parser statistics". The enzyme column for tracks 1 and 2 is
# a literal dash: no enzyme. Every track has its own accession, which is what
# the phage papers in enrichment.py could not supply.
DRA_ACCESSION = 'DRA018924'
TRACK_ACCESSIONS = {
    (1, 'selection', None): 'DRX560739',
    (2, 'antiselection', None): 'DRX560740',
    (3, 'selection', 'MaeJC'): 'DRX560741',
    (4, 'antiselection', 'MaeJC'): 'DRX560742',
    (3, 'selection', 'WmnJC'): 'DRX560743',
    (4, 'antiselection', 'WmnJC'): 'DRX560744',
}
NO_ENZYME_TRACK_READS = {1: 12872482, 2: 10845595}
NO_ENZYME_TRACK_UNIQUE = {1: 7122524, 2: 6938619}
CODE_AVAILABLE_AT = 'https://github.com/avngrdv/4_track_mRNA_display'

# ---------------------------------------------------------------------------
# WHAT IS STILL NOT VERIFIED. Short, now, and none of it load-bearing.
UNVERIFIED = (
    ('the main article\'s own framing of these numbers',
     f'ACS returned HTTP {VINOGRADOV_ARTICLE_HTTP_STATUS}; only the open '
     'supporting information was read'),
    ('">90% of hits were attributed to nonenzymatic activity"',
     'a review\'s wording, not the paper\'s; the paper\'s own figure is '
     '93.6178% for WmnJC and 54.9643% for MaeJC, so the review rounds one case '
     'and omits the other'),
    ('whether any round before round five was sequenced',
     'every deposited sample in Table S4 is round five, so this is a parallel '
     'endpoint comparison and NOT a per-round trajectory'),
)

# ---------------------------------------------------------------------------
# THE DENOISER ITSELF, read from the authors' repository (GPL-3.0, read not run).
# This matters because 93.62% is a MODEL'S VERDICT, not a count, so the method
# behind it has to be inspectable for the figure to mean anything.
REPO = 'github.com/avngrdv/4_track_mRNA_display'
REPO_LICENCE = 'GNU General Public License v3.0, no warranty'
REPO_IS_A_FORK_OF = 'github.com/avngrdv/mRNA-display-deep-learning (LazBF/LazDEF)'
REPO_READ_NOT_RUN = True

# The operational definition of "noise", read out of 4-track-pipeline.ipynb
# cell 5. Track 1 is the no-enzyme SELECTION arm, track 2 the no-enzyme
# ANTISELECTION arm. There is no "artifact" label anywhere: the model learns to
# tell one no-enzyme arm from the other, and a track 3 peptide is called noise
# when it looks like a track 1 winner.
NOISE_MEANS = (
    'this peptide resembles the peptides recovered in the selection arm when '
    'no enzyme was present')
POSITIVE_LABEL_IS = 'track 1, no-enzyme selection, y = 1'
NEGATIVE_LABEL_IS = 'track 2, no-enzyme antiselection, y = 0'
DISCARD_THRESHOLD = 0.5

# Preprocessing, in order, from the same cell. The two deduplication steps are
# the ones worth knowing about: pop_interset removes any sequence present in
# BOTH no-enzyme arms before training, so the classifier is fitted on the most
# separable cases and then applied to everything.
PREPROCESSING = ('int_repr', 'pop_intraset', 'pop_interset', 'merge', 'shuffle',
                 'x_expand_and_shift', 'tt_split', 'to_h5')
POP_INTERSET_DOC = 'If an entry is found in X1 and X2, pop it from X1 and X2.'
TEST_FRACTION = 0.02

# Architecture, from src/tf/cnn_model.py and the shipped model summary. One
# function, cnn_vm_J2, builds the denoiser and both enzyme models.
MODEL_FUNCTION = 'cnn_vm_J2'
MODEL_INPUT_SHAPE = (18, 204)
MODEL_TOTAL_PARAMS = 3209281
MODEL_TRAINABLE_PARAMS = 3206497
MODEL_OUTPUT_UNITS = 1
MODEL_FORKS = ('regular n=128 size=3', 'dilated n=128 size=3 base_rate=2',
               'regular n=128 size=3', 'dilated n=80 size=3 base_rate=2')

# The weights ship, and they are weights ONLY: the HDF5 holds layer_names but
# no model_config, so they cannot be loaded without the matching source.
WEIGHT_FILES = ('trained_denoiser_CNN.h5', 'trained_MaeJC_model.h5',
                'trained_WmnJC_model.h5')
WEIGHTS_ARE_SELF_DESCRIBING = False
DENOISER_WEIGHTS_SHA256 = (
    'c6c9e7a3dad9ba38f8b6bd4e254fedfa5f0573f36617cd4ba943b0bbeda8bf1b')
PINNED_DEPENDENCIES = ('python 3.8.5', 'tensorflow 2.4.1', 'rdkit 2021.03.3',
                       'h5py 2.10.0', 'numpy 1.19.5')

# The repository's own run logs restate two figures from Table S4 of the paper's
# supporting information. Different artifact, same numbers, so the table and the
# pipeline agree.
LOG_CONFIRMS_TRACK1_READS = 12872482
LOG_CONFIRMS_TRACK1_AFTER_Q30 = 9030589


def the_definition_is_not_circular():
    """ :return: (sound, why) - is 'noise' defined independently of the answer?

    Yes, and this is the design's strongest feature. The labels come from two
    arms that contain NO ENZYME, so nothing about the enzyme's real substrates
    enters the training set. The model cannot have learned "not a substrate"
    from substrate data, because it never saw any.
    """
    return True, (f'positive class = {POSITIVE_LABEL_IS}; negative class = '
                  f'{NEGATIVE_LABEL_IS}; no enzyme-containing data is used to '
                  f'fit the denoiser at all.')


def the_number_is_a_verdict_not_a_count():
    """ :return: (model_based, why) - the honest caveat about 93.62%.

    A sequence is noise when a 3.2-million-parameter CNN assigns it p > 0.5.
    That is a classification, and it carries the classifier's error, however
    well the training data was chosen.
    """
    return True, (f'{MODEL_TOTAL_PARAMS:,} parameters, threshold '
                  f'p > {DISCARD_THRESHOLD}, trained on {TEST_FRACTION:.0%} '
                  f'held out for test.')


def the_training_set_is_not_a_random_sample():
    """ :return: (filtered, why) - what pop_interset does to the training data.

    Sequences found in both no-enzyme arms are deleted before training. That is
    deliberate and documented, and it sharpens the boundary, but it means the
    classifier is fitted on the clearest cases and then applied to all of them.
    """
    return True, POP_INTERSET_DOC


def the_authors_hedge_the_same_way():
    """ :return: True if the paper itself avoids a hard artifact/real split.

    Track 3 peptides are labelled 1 - p rather than discarded outright, which is
    the authors conceding exactly the point: p is a resemblance score, and a
    real substrate can resemble a no-enzyme winner.
    """
    return 'simultaneously enriched' in BOTH_PATHWAYS.text


def reproducibility():
    """ :return: What can and cannot be re-run from the repository as shipped. """
    return (f'Shipped: {len(WEIGHT_FILES)} weight files, demo .npy peptide '
            f'lists, run logs, and the full pipeline notebook.',
            'Not shipped: the preprocessed training tensors, which the '
            'notebook states run to "195 Gb+".',
            f'Weights are not self-describing ('
            f'{WEIGHTS_ARE_SELF_DESCRIBING}), so they need the matching '
            f'source and {PINNED_DEPENDENCIES[1]}.',
            'Raw reads are at DDBJ and were not downloaded.')


def _print_denoiser():
    """ Print the audit of the method behind the figure. """
    print(f'\nTHE DENOISER ({REPO}, read not run)')
    print(f'  "noise" means: {NOISE_MEANS}')
    print(f'  {MODEL_FUNCTION}: input {MODEL_INPUT_SHAPE}, '
          f'{MODEL_TOTAL_PARAMS:,} params, {MODEL_OUTPUT_UNITS} output')
    sound, why = the_definition_is_not_circular()
    print(f'  definition independent of the answer: {sound}')
    print(f'    {why}')
    _, caveat = the_number_is_a_verdict_not_a_count()
    print(f'  but it is a verdict, not a count: {caveat}')
    _, filtered = the_training_set_is_not_a_random_sample()
    print(f'  training set is pre-filtered: {filtered}')
    print(f'  authors hedge the same way: {the_authors_hedge_the_same_way()}')
    print(f'  pipeline log restates Table S4: '
          f'{LOG_CONFIRMS_TRACK1_READS:,} reads')
    for line in reproducibility():
        print(f'    {line}')


# ---------------------------------------------------------------------------
# Wilson 2001's selected clones all shifted the reading frame, and Blanco says
# library-synthesis contaminants INTRODUCE FRAME SHIFTS and may be amplified.
# Two different causes with the same signature, never separated for Wilson
# because the unselected library was not sequenced. Kept deliberately narrow.
FRAME_SHIFT_NOTE = (
    'A frame shift in the winners has at least two candidate causes: selection '
    'for a motif-rich frame, and synthesis contamination that was never '
    'removed. Wilson 2001 is consistent with the first. Nothing in it excludes '
    'the second, because the unselected library was not sequenced.')
WILSON_WINNERS_SHIFTED_FRAME = True
WILSON_NAIVE_LIBRARY_WAS_SEQUENCED = False
THIS_IMPEACHES_WILSON = False


def verified_quotes():
    """ :return: Every quote actually read at its own source. """
    return tuple(q for q in (ACELLULAR_CLAIM, PERSISTENCE, CONTAMINANTS,
                             DEPTH_REVEALS_BIAS, VALIDATE_OFF_PLATFORM,
                             FOUR_TRACK, TRACKS_ASSESS_BACKGROUND, UNPUBLISHABLE,
                             NO_ENZYME_TRACKS, BOTH_PATHWAYS, RESISTANT_MOTIFS,
                             MICHAEL_ADDITION, CONVERGENCE) if q.verified)


def the_control_was_run():
    """ :return: (yes, how) - was a no-target arm run in cell-free display? """
    return True, (f'{ROUNDS} rounds, two enzyme-free tracks, '
                  f'{len(TRACK_ACCESSIONS)} deposited accessions under '
                  f'{DRA_ACCESSION}.')


def selections():
    """ :return: The enzyme-containing selection arms (track 3). """
    return tuple(d for d in DENOISER_STATISTICS if d.track == 3)


def antiselections():
    """ :return: The antiselection arms (track 4). """
    return tuple(d for d in DENOISER_STATISTICS if d.track == 4)


def worst_selection():
    """ :return: The selection arm with the most noise. """
    return max(selections(), key=lambda d: d.noise_pct)


def recomputed_noise(row):
    """ :return: Noise percent recomputed from the raw and kept counts.

    The table states the percentage AND the two counts it came from, so the
    arithmetic can be checked rather than taken on trust.
    """
    return 100.0 * (row.raw - row.kept) / row.raw


def the_table_is_self_consistent(tolerance=0.001):
    """ :return: True if every stated percentage matches its own counts. """
    return all(abs(recomputed_noise(d) - d.noise_pct) < tolerance
               for d in DENOISER_STATISTICS)


def the_antiselection_arms_are_the_internal_control():
    """ :return: (clean, why) - the check that the classifier is not trivial.

    A denoiser that simply labelled everything would flag the antiselection
    tracks too. It does not: they come back under a tenth of a percent, three
    orders of magnitude below the selection arms. So the 93.6% is a property of
    the selection arm, not of the model's appetite.
    """
    worst_anti = max(antiselections(), key=lambda d: d.noise_pct)
    best_sel = min(selections(), key=lambda d: d.noise_pct)
    return worst_anti.noise_pct < 1.0, (
        f'antiselection at most {worst_anti.noise_pct:.4f}% against '
        f'selection at least {best_sel.noise_pct:.2f}%, a factor of '
        f'{best_sel.noise_pct / worst_anti.noise_pct:.0f}')


def the_majority_was_not_the_target(row=None):
    """ :return: (majority, pct) - did noise exceed half the recovered set? """
    row = row or worst_selection()
    return row.noise_pct > 50.0, row.noise_pct


def both_enzymes_agree_in_direction():
    """ :return: True if every selection arm exceeded every antiselection arm. """
    return min(d.noise_pct for d in selections()) > max(
        d.noise_pct for d in antiselections())


def the_mechanism_is_chemistry_not_propagation():
    """ :return: (chemical, why) - what drove enrichment with no enzyme present.

    This is the finding that matters for the argument, because it needs no host.
    Plessers' phage artifacts won by growing faster. These won by surviving the
    chemistry that defines the read-out, in a tube with no cells in it.
    """
    return True, f'{RESISTANT_MOTIFS.text} {MICHAEL_ADDITION.text}'


def this_still_does_not_impeach_wilson():
    """ :return: (safe, why) - stated against our own interest, again. """
    return True, (
        'This is a SUBSTRATE selection and the artifacts are specific to its '
        'chemistry: resistance to oxidative elimination, and intramolecular '
        'cyclisation. Wilson 2001 is an AFFINITY selection against '
        'streptavidin, and its affinities were measured off-platform by Kd. '
        'The FORM of the finding crosses over. This MECHANISM does not.')


def what_the_first_version_got_wrong():
    """ :return: The correction, kept in the code rather than only in history. """
    return ('This module first said the cell-free evidence was weaker than the '
            'phage evidence. Written before the primary source could be read, '
            'and wrong: five rounds, ~1e7 reads per track, six accessions, two '
            'enzymes and a working internal control are stronger, not weaker.')


def what_would_still_help():
    """ :return: The remaining gap, concretely. """
    return ('Every deposited sample is round five, so this is a parallel '
            'endpoint comparison rather than a per-round trajectory. A '
            'frequency path across all five rounds, as Plessers gave for '
            'phage, is still not in hand for any cell-free selection.')


def what_this_does_not_touch():
    """ :return: Claims this module makes no contribution to. """
    return (
        'Whether Wilson 2001\'s affinities are real. They were measured off '
        'the platform, by Kd, which is exactly the off-platform validation '
        'Blanco recommends.',
        'Whether the 6.7e12 library complexity figure is right.',
        'Anything about levels 2 to 6 of the scale context. This is still one '
        'part, and a peptide at that.',
    )


def _print_verified():
    """ Print the quotes read at their own sources. """
    print('READ AT SOURCE')
    print(f'  {VINOGRADOV}')
    print(f'    article read: {VINOGRADOV_ARTICLE_READ} '
          f'(HTTP {VINOGRADOV_ARTICLE_HTTP_STATUS}); '
          f'SI read: {VINOGRADOV_SI_READ}')
    for quote in (NO_ENZYME_TRACKS, BOTH_PATHWAYS, RESISTANT_MOTIFS,
                  MICHAEL_ADDITION, CONVERGENCE):
        print(f'    [{quote.section}] "{quote.text}"')
    print(f'  {BLANCO}')
    for quote in (ACELLULAR_CLAIM, CONTAMINANTS, PERSISTENCE):
        print(f'    [{quote.section}] "{quote.text}"')


def _print_table():
    """ Print the denoiser statistics and their self-check. """
    print(f'\nTABLE S5, DENOISER STATISTICS (round {ROUNDS})')
    print(f'  {"sample":<12}{"enzyme":<8}{"track":<7}{"kind":<15}'
          f'{"unique":>11}{"kept":>11}{"noise %":>10}')
    for row in DENOISER_STATISTICS:
        print(f'  {row.sample:<12}{row.enzyme:<8}{row.track:<7}{row.kind:<15}'
              f'{row.raw:>11,}{row.kept:>11,}{row.noise_pct:>9.4f}%')
    print(f'  every stated percentage matches its own counts: '
          f'{the_table_is_self_consistent()}')


def _print_answer():
    """ Print the resolved answer. """
    yes, how = the_control_was_run()
    print(f'\nWAS THE NO-TARGET CONTROL RUN IN CELL-FREE DISPLAY?  {yes}')
    print(f'  {how}')
    print(f'  "{NO_ENZYME_TRACKS.text}"')
    majority, pct = the_majority_was_not_the_target()
    print(f'\nDID NOISE EXCEED HALF THE RECOVERED SET?  {majority}  '
          f'({pct:.2f}% for {worst_selection().enzyme})')
    clean, why = the_antiselection_arms_are_the_internal_control()
    print(f'  internal control holds: {clean} - {why}')
    print(f'  both enzymes agree in direction: {both_enzymes_agree_in_direction()}')


def _print_limits():
    """ Print the corrections and the limits, which are the point. """
    _, why = the_mechanism_is_chemistry_not_propagation()
    print(f'\nWHAT WON WITH NO ENZYME PRESENT\n  {why}')
    safe, reason = this_still_does_not_impeach_wilson()
    print(f'\nDOES THIS IMPEACH WILSON 2001?  {not safe}')
    print(f'  {reason}')
    print(f'\nCORRECTION TO THIS MODULE\n  {what_the_first_version_got_wrong()}')
    print(f'\nWHAT WOULD STILL HELP\n  {what_would_still_help()}')
    print('\nSTILL NOT VERIFIED')
    for claim, note in UNVERIFIED:
        print(f'  - {claim}')
        print(f'    {note}')
    print('\nWHAT THIS DOES NOT TOUCH')
    for item in what_this_does_not_touch():
        print(f'  - {item}')


def main():
    """ Print the state of the cell-free control question. """
    _print_verified()
    _print_table()
    _print_answer()
    _print_denoiser()
    _print_limits()


if __name__ == '__main__':
    main()
