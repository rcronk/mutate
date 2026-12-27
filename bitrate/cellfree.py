""" cellfree.py - does the enrichment problem reach the platform that matters?

THE QUESTION THIS MODULE ANSWERS, AND THE ANSWER.

enrichment.py established that in PHAGE display, a hit count can be dominated
by something other than binding: Plessers 2021 watched artifacts outrun the
putative binders 805-fold to 433-fold, and a clone undetectable in the naive
library reach 7.39%. That finding has a stated limit, which enrichment.py puts
in capitals: the mechanism is host biology - infection, helper-phage rescue, and
clones that stop expressing a host-burdening fusion. Cell-free display has no
host and no growth competition, so none of it transfers, and WILSON 2001 IS
mRNA DISPLAY. The open question was whether anyone has run the equivalent
control in a cell-free system.

The answer is PARTLY YES, and the honest summary is three-layered:

1. A four-track mRNA-display design exists and is published. VERIFIED at source
   from a figure caption. So the field does run background tracks; the practice
   is not absent from cell-free work.

2. The primary paper reporting it COULD NOT BE READ. The publisher returned 403.
   Every quantitative claim about what its control tracks showed - the noise
   fraction, the motifs, the round-to-round comparison - reaches this repository
   only through a review's summary of it, and the review's own text for that
   section could not be read verbatim either. So the numbers are NOT recorded
   here as figures. They are recorded as unverified.

3. The one statement found that directly addresses non-binding enrichment in a
   cell-free system is WEAKER EVIDENCE THAN PLESSERS, not stronger. It is
   unpublished preliminary data mentioned in a Perspective, with no numbers, no
   rounds and no accession.

So the gap enrichment.py identified is narrowed but not closed, and this module
exists to say so precisely rather than to claim a result.

THE ONE THING WORTH MORE THAN ALL OF IT is a verbatim phrase about what
acellular display actually buys, quoted below as ACELLULAR_CLAIM: the field's
own words are REDUCED biases, not absent ones.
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
# NOT VERIFIED. Each of these reached this repository only through a summary of
# a section that could not be read verbatim. They are recorded so that the gap
# is explicit and so nobody re-derives them as if they were established. A
# figure in this block must never be used in a calculation.
UNVERIFIED = (
    ('the control tracks omitted the enzyme',
     'summary wording: "performed identically but without the addition of a '
     'LanJC enzyme (tracks 1 and 2, respectively)"'),
    ('93.6% of identified sequences from the WmnJC selection were classed as '
     'noise', 'two summaries word this differently, "discarded" vs "identified '
     'as noise"; neither is the paper'),
    ('round-to-round enrichment for WmnJC resembled the control track',
     'this is the claim that would most directly answer the question, and it '
     'is the least verified'),
    ('>90% of hits were attributed to nonenzymatic activity',
     'placed by one summary in a Trends discussion, not the RiPP section'),
    ('three motifs enriched strongly in the no-enzyme tracks',
     'the motif list differs between summaries'),
)

# The primary source. Its TITLE independently corroborates the four-track
# design, which is why the design is treated as established while its results
# are not. ACS returned 403; this was not worked around.
VINOGRADOV = ('Vinogradov, Bashiri and Suga 2024, J Am Chem Soc 146(45):'
              '31124-31136, doi 10.1021/jacs.4c11013')
VINOGRADOV_TITLE = ('Illuminating Substrate Preferences of Promiscuous '
                    'F420H2-Dependent Dehydroamino Acid Reductases with '
                    '4-Track mRNA Display')
VINOGRADOV_READ = False
VINOGRADOV_HTTP_STATUS = 403
VINOGRADOV_TITLE_SOURCE = 'search result listing, not the publisher page'

# ---------------------------------------------------------------------------
# The observation that is actually new here. Wilson 2001's selected clones all
# shifted the reading frame - Gold's contemporaneous commentary says so - and
# Blanco says library-synthesis contaminants INTRODUCE FRAME SHIFTS and may be
# amplified. Those are two different causes with the same signature, and for
# Wilson they were never separated, because the naive library was not sequenced.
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
                             FOUR_TRACK, TRACKS_ASSESS_BACKGROUND,
                             UNPUBLISHABLE) if q.verified)


def the_practice_exists_in_cell_free_display():
    """ :return: (established, why) - do cell-free background tracks exist? """
    return True, (f'{FOUR_TRACK.text} The design is corroborated by the primary '
                  f'paper\'s own title: "{VINOGRADOV_TITLE}".')


def the_results_are_not_established():
    """ :return: (count, why) - how many claims about those tracks are unread. """
    return len(UNVERIFIED), (
        f'The primary paper returned HTTP {VINOGRADOV_HTTP_STATUS} and the '
        f'review was readable only to character '
        f'{TRIFONOV_VERBATIM_CHARS_READ} of {TRIFONOV_TOTAL_CHARS}.')


def the_cell_free_evidence_is_weaker_than_the_phage_evidence():
    """ :return: (weaker, why) - comparing like with like, against our interest.

    Plessers sequenced the naive library and four rounds and gave percentages.
    The cell-free counterpart is a sentence containing the words "preliminary",
    "suggests" and "may", with no number, no round count and no accession. It
    would be a misuse of it to treat the two as equivalent.
    """
    return True, ('The phage finding is sequenced and quantified. The cell-free '
                  'statement is unpublished preliminary data with no number.')


def what_would_settle_it():
    """ :return: The experiment that would close this, stated concretely. """
    return ('Sequence a cell-free mRNA-display selection at every round, '
            'including the unselected library, with a parallel arm carrying no '
            'target at all, and report the frequency trajectory of every clone '
            'in both arms. Vinogradov 2024 may already be this. Until it is '
            'read, the repository does not know.')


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
    """ Print only what was read at its own source. """
    print('READ AT SOURCE')
    print(f'  {BLANCO}')
    print(f'    a Perspective, not primary research: '
          f'{not BLANCO_IS_PRIMARY_RESEARCH}')
    for quote in (ACELLULAR_CLAIM, CONTAMINANTS, PERSISTENCE):
        print(f'    [{quote.section}] "{quote.text}"')
    print(f'  {TRIFONOV}')
    for quote in (FOUR_TRACK, TRACKS_ASSESS_BACKGROUND):
        print(f'    [{quote.section}] "{quote.text}"')


def _print_unverified():
    """ Print the gap, itemised. """
    count, why = the_results_are_not_established()
    print(f'\nNOT VERIFIED - {count} claims, none usable as a figure')
    print(f'  {why}')
    for claim, note in UNVERIFIED:
        print(f'    - {claim}')
        print(f'      {note}')
    print(f'  primary: {VINOGRADOV}')
    print(f'    read: {VINOGRADOV_READ} (HTTP {VINOGRADOV_HTTP_STATUS})')


def _print_answer():
    """ Print the three-layered answer and the frame-shift observation. """
    established, why = the_practice_exists_in_cell_free_display()
    print(f'\nDOES THE PRACTICE EXIST IN CELL-FREE DISPLAY?  {established}')
    print(f'  {why}')
    weaker, reason = the_cell_free_evidence_is_weaker_than_the_phage_evidence()
    print(f'\nIS THE CELL-FREE EVIDENCE WEAKER THAN THE PHAGE EVIDENCE?  {weaker}')
    print(f'  {reason}')
    print(f'\nFRAME SHIFT\n  {FRAME_SHIFT_NOTE}')
    print(f'  does this impeach Wilson 2001? {THIS_IMPEACHES_WILSON}')
    print(f'\nWHAT WOULD SETTLE IT\n  {what_would_settle_it()}')
    print('\nWHAT THIS DOES NOT TOUCH')
    for item in what_this_does_not_touch():
        print(f'  - {item}')


def main():
    """ Print the state of the cell-free control question. """
    _print_verified()
    _print_unverified()
    _print_answer()


if __name__ == '__main__':
    main()
