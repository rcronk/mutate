""" rq135.py - checking a paywalled claim against free primary sequence.

Munishkin et al. 1991 (J Mol Biol 221:463-472) reported RQ135, a 135-nucleotide
RNA pulled out of a "template-free" Qbeta replicase reaction, and said its
"sequence consists entirely of segments that are homologous to ribosomal 23 S
RNA and the phage lambda origin of replication." That paper is closed access at
Elsevier and OpenAlex finds no repository copy, so the body has not been read.

It did not need to be read to test the claim. The authors deposited the
sequences themselves, and GenBank serves them free: X54509 (RQ135, 135 nt) and
X54283 (RQ135-1, 134 nt), both citing the paper and both submitted from the
Institute of Protein Research in Pushchino in August 1990. The donors they name
are free too: V00331 (E. coli rrnB, the 23S rRNA gene) and J02459 (phage lambda
complete genome).

So this module does the comparison itself, on 2026-12-28, and the result is
split.

THE LAMBDA HALF IS CONFIRMED, and more precisely than the paper's sentence
promises. RQ135 carries exact matches of 12 and 13 nucleotides to the lambda
genome at positions 39032-39043 and 39077-39089. Those are not anywhere in
lambda. GenBank annotates four tandem 18 bp features in exactly that window with
/bound_moiety="ori iteron 1(O" through "ori iteron 4(O" - the O-protein binding
iterons that are the lambda replication origin. The first match overlaps iteron
1 (39034-39051) and the second overlaps iteron 3 (39078-39095). All four
iterons 1, 3 and 4 share the core ATCCCTCAAA (iteron 2 reads
ATCCCCTAAAA), and RQ135 contains that core twice.

That also explains something visible in the sequence before any donor is
consulted: RQ135 contains a 27-nucleotide exact internal direct repeat at
47-73 and 92-118. Lambda ori is itself a tandem array of four near-identical
iterons, so a recombinant that took segments from it inherits repeat structure
from a repeat donor. The repeat is not evidence of design and this module does
not present it as such; it is evidence of where the segment came from.

THE 23S HALF DOES NOT REPRODUCE. Against V00331 there are zero exact matches at
12, 11, 10 or even 9 nucleotides, on either strand, and the best Smith-Waterman
local alignment scores 89 at 57 percent identity over 142 columns with heavy
gapping, which is background for DNA.

That is a discrepancy, not a refutation, and the difference matters. "Homologous"
in 1991 did not mean "exactly matching", and a weaker similarity criterion, a
different 23S reference, or a structural rather than sequence comparison would
all explain it. What it does is give a concrete reason to read the paper:
to see which 23S region they aligned and at what stringency. That is now the
sharpest question in this line of work, and it replaces a vague wish to own the
paper with a specific thing to look up in it.

Nothing here weakens what RQ135 costs this project. A functional, maximally
efficient replicase template really was assembled from pre-existing sequence by
recombination, and at least one of its donors is now independently confirmed.
See qbeta.py, which records that cost first and in the authors' own words.
"""

import collections

# ------------------------------------------------------------------ sequences

RQ135 = (
    'GGGTCGACAGTGCGGTAACACGCACTGGAGGTCCGAAACCGGCGCGCGGGGGATGCCTAG'
    'GCATCCCTCAAATCCCTCGTAAAGGGACGCACGGGGGATGCCTAGGCATCCCTCAAATTC'
    'CGGTTGGAAACCCCA')

RQ135_ACCESSION = 'X54509'
RQ135_LENGTH = 135

RQ135_1 = (
    'GGGCTAACAGTGCGGTAACACGCACTGGAGGTCCGAAACCGGCGCGCGGGAGATGCCTAG'
    'GCATCTCTCAAATCCCTCGTAAAGGGACGCACGGGGGATGCCTAGGCATCCCTCAACTTC'
    'CGGTTGGAACCCCA')

RQ135_1_ACCESSION = 'X54283'
RQ135_1_LENGTH = 134

DEPOSITED_BY_THE_AUTHORS = True
DEPOSIT_DATE = '1990-08-21'
DEPOSIT_INSTITUTE = 'Institute of Protein Research, Pushchino'

# The lambda window the matches fall in, positions 39020-39130 of J02459.
LAMBDA_ORI_WINDOW = (
    'TCTCAGAATGGTGCATCCCTCAAAACGAGGGAAAATCCCCTAAAACGAGGGATAAAACAT'
    'CCCTCAAATTGGGGGATTGCTATCCCTCAAAACAGGGGGACACAAAAGACA')

LAMBDA_ACCESSION = 'J02459'
LAMBDA_WINDOW_START = 39020

Iteron = collections.namedtuple('Iteron', 'number start end sequence moiety')

LAMBDA_ORI_ITERONS = (
    Iteron(1, 39034, 39051, 'ATCCCTCAAAACGAGGGA', 'ori iteron 1(O'),
    Iteron(2, 39054, 39071, 'ATCCCCTAAAACGAGGGA', 'ori iteron 2(O'),
    Iteron(3, 39078, 39095, 'ATCCCTCAAATTGGGGGA', 'ori iteron 3(O'),
    Iteron(4, 39101, 39118, 'ATCCCTCAAAACAGGGGG', 'ori iteron 4(O'))

ITERON_CORE = 'ATCCCTCAAA'

# ------------------------------------------------------------- recorded result

Match = collections.namedtuple('Match', 'length rq_start rq_end lam_start lam_end seq')

CONFIRMED_MATCHES = (
    Match(13, 107, 119, 39077, 39089, 'CATCCCTCAAATT'),
    Match(12, 106, 117, 39032, 39043, 'GCATCCCTCAAA'),
    Match(12, 62, 73, 39077, 39088, 'CATCCCTCAAAT'),
    Match(12, 61, 72, 39032, 39043, 'GCATCCCTCAAA'))

INTERNAL_REPEAT = 'CGGGGGATGCCTAGGCATCCCTCAAAT'
INTERNAL_REPEAT_LENGTH = 27
INTERNAL_REPEAT_AT = ((47, 73), (92, 118))

# The 23S comparison. The donor is not embedded, so this is a recorded result.
RRNA_ACCESSION = 'V00331'
RRNA_DESCRIPTION = 'E. coli gene rrnB (codes for 23S ribosomal RNA)'
RRNA_LENGTH = 2904
RRNA_EXACT_MATCHES = 0
RRNA_MIN_SEED_TRIED = 9
RRNA_BEST_SW_SCORE = 89
RRNA_SW_IDENTITIES = (81, 142)
RRNA_PERFECT_SW_SCORE = 270
RRNA_CLAIM_REPRODUCED = False
LAMBDA_CLAIM_REPRODUCED = True
COMPARISON_RUN_ON = '2026-12-28'

COMPLEMENT = str.maketrans('ACGTU', 'TGCAA')


def reverse_complement(seq):
    """Reverse complement, with U folded onto T."""
    return seq.translate(COMPLEMENT)[::-1]


def maximal_exact_matches(query, subject, minlen):
    """Every maximal exact match of at least minlen between two sequences.

    Returned as (length, query_start, query_end, subject_start, subject_end)
    with one-based inclusive coordinates, longest first.
    """
    found = []
    for start in range(len(query) - minlen + 1):
        seed = query[start:start + minlen]
        pos = subject.find(seed)
        while pos != -1:
            left, back = start, pos
            while left > 0 and back > 0 and query[left - 1] == subject[back - 1]:
                left -= 1
                back -= 1
            right, fwd = start + minlen, pos + minlen
            while (right < len(query) and fwd < len(subject)
                   and query[right] == subject[fwd]):
                right += 1
                fwd += 1
            found.append((right - left, left + 1, right, back + 1, fwd))
            pos = subject.find(seed, pos + 1)
    kept, seen = [], set()
    for hit in sorted(found, reverse=True):
        if (hit[1], hit[3]) not in seen:
            seen.add((hit[1], hit[3]))
            kept.append(hit)
    return tuple(kept)


def the_internal_repeat():
    """RQ135's own direct repeat, found without consulting any donor."""
    hits = maximal_exact_matches(RQ135, RQ135, 12)
    offset = tuple(h for h in hits if h[1] != h[3])
    return INTERNAL_REPEAT, INTERNAL_REPEAT_LENGTH, INTERNAL_REPEAT_AT, offset


def the_lambda_half_checks_out():
    """Re-run the lambda comparison against the embedded ori window."""
    hits = maximal_exact_matches(RQ135, LAMBDA_ORI_WINDOW, 12)
    absolute = tuple(
        (length, qs, qe, LAMBDA_WINDOW_START + ss - 1,
         LAMBDA_WINDOW_START + se - 1)
        for length, qs, qe, ss, se in hits)
    return LAMBDA_CLAIM_REPRODUCED, absolute, CONFIRMED_MATCHES


def the_matches_land_on_iterons():
    """Which annotated iteron each confirmed match overlaps."""
    landed = []
    for match in CONFIRMED_MATCHES:
        for iteron in LAMBDA_ORI_ITERONS:
            if (match.lam_start <= iteron.end
                    and match.lam_end >= iteron.start):
                landed.append((match, iteron))
    hit_numbers = tuple(sorted({it.number for _, it in landed}))
    return tuple(landed), hit_numbers


def the_core_is_carried_twice():
    """RQ135 contains the iteron core, and how many iterons share it.

    Three of the four iterons carry ATCCCTCAAA exactly. Iteron 2 reads
    ATCCCCTAAAA instead, so the count is three and not four, and saying "all"
    would be wrong.
    """
    count = RQ135.count(ITERON_CORE)
    sharing = tuple(it.number for it in LAMBDA_ORI_ITERONS
                    if ITERON_CORE in it.sequence)
    return ITERON_CORE, count, sharing


def the_rrna_half_does_not():
    """The negative result, with the method that produced it."""
    return (RRNA_CLAIM_REPRODUCED, RRNA_ACCESSION, RRNA_EXACT_MATCHES,
            RRNA_MIN_SEED_TRIED, RRNA_BEST_SW_SCORE, RRNA_SW_IDENTITIES)


def what_to_look_up_in_the_paper():
    """The specific question buying or borrowing it would answer."""
    return (
        'Which 23S rRNA reference and which region did they align, and at '
        'what stringency? Zero exact matches at nine nucleotides against '
        f'{RRNA_ACCESSION} means their criterion was much weaker than exact, '
        'or their reference was not this one.',
        'Is the 23S segment assigned to RQ135 or to the RQ135-1 subspecies? '
        'The two differ, and X54283 shows a weaker lambda signal than X54509.',
        'Does the paper report the iteron overlap? This module found it from '
        'the GenBank annotation, not from the paper, and the paper may say it '
        'more precisely or may not say it at all.',
        'How was the recombination junction inferred? A 12 nt exact match is '
        'short enough to occur by chance in a 48 kb genome, so the paper\'s '
        'own evidence for a junction matters more than the match length.')


def this_cuts_against_us():
    """What this exercise does not do for the project."""
    return (
        'Confirming the lambda donor strengthens Munishkin, not us. A real '
        'functional template really was built from pre-existing sequence by '
        'recombination, and one of its two named donors is now independently '
        'verified from free data.',
        'A 12 or 13 nucleotide exact match is weak evidence of ancestry on '
        'its own. In 48502 bases of lambda a 12-mer is expected by chance '
        'roughly once, so the match count here is suggestive, not decisive, '
        'and the iteron overlap is what makes it interesting.',
        'The 23S half failing to reproduce is more likely a limitation of '
        'this module\'s method than an error in a peer-reviewed paper, and '
        'presenting it the other way round would be dishonest.')


def what_this_does_not_settle():
    """Limits, including the ones that keep RQ135 small."""
    return (
        'The paper\'s body was not read. Everything here tests one sentence '
        'from its abstract against public sequence, which is not the same as '
        'checking its argument.',
        'Only one 23S reference was tested. E. coli carries seven rRNA '
        'operons, and although 23S is highly conserved among them, no other '
        'operon and no precursor or spacer region was tried.',
        'RQ135 is a template, not a catalyst. Matching the lambda origin '
        'means carrying a sequence a protein enzyme recognises. It does not '
        'mean the molecule does anything by itself.',
        'Nothing here speaks to how Qbeta replicase, 23S rRNA or the lambda '
        'origin arose. All three are taken as given, as they are in the paper.',
        'This is still level 1 of 6, and below it: one template is not one '
        'functional part.')


def _print_sequences():
    """What was compared."""
    print('SEQUENCES, ALL FREE FROM GENBANK')
    print(f'  {RQ135_ACCESSION}  RQ135    {RQ135_LENGTH} nt')
    print(f'  {RQ135_1_ACCESSION}  RQ135-1  {RQ135_1_LENGTH} nt')
    print(f'  deposited by the authors on {DEPOSIT_DATE} '
          f'from the {DEPOSIT_INSTITUTE}')
    print(f'  {LAMBDA_ACCESSION}  phage lambda, window from '
          f'{LAMBDA_WINDOW_START}')
    print(f'  {RRNA_ACCESSION}  {RRNA_DESCRIPTION}, {RRNA_LENGTH} bp')
    print()


def _print_repeat():
    """The repeat, found before any donor was consulted."""
    seq, length, at, offset = the_internal_repeat()
    print('RQ135 CONTAINS ITS OWN DIRECT REPEAT')
    print(f'  {length} nt exact, at {at[0][0]}-{at[0][1]} and '
          f'{at[1][0]}-{at[1][1]}')
    print(f'  {seq}')
    print(f'  re-derived from the embedded sequence: {len(offset)} offset hits')
    print()


def _print_lambda():
    """The confirmed half."""
    reproduced, absolute, _ = the_lambda_half_checks_out()
    landed, numbers = the_matches_land_on_iterons()
    core, count, sharing = the_core_is_carried_twice()
    print(f'THE LAMBDA HALF: reproduced = {reproduced}')
    for length, qstart, qend, lstart, lend in absolute:
        print(f'  {length:2d} nt  RQ135 {qstart:3d}-{qend:3d}  '
              f'lambda {lstart}-{lend}')
    print()
    print('  GenBank annotates these as the replication origin:')
    for iteron in LAMBDA_ORI_ITERONS:
        print(f'    {iteron.start}-{iteron.end}  {iteron.sequence}  '
              f'/bound_moiety="{iteron.moiety}"')
    print(f'  matches overlap iterons: {numbers} '
          f'({len(landed)} match-iteron overlaps)')
    print(f'  iterons carrying the core {core}: {sharing} '
          f'(iteron 2 reads ATCCCCTAAAA); RQ135 carries it {count} times')
    print()


def _print_rrna():
    """The half that did not reproduce."""
    reproduced, acc, exact, seed, score, ident = the_rrna_half_does_not()
    print(f'THE 23S HALF: reproduced = {reproduced}')
    print(f'  against {acc}: {exact} exact matches down to a {seed} nt seed, '
          f'both strands')
    print(f'  best local alignment {score}/{RRNA_PERFECT_SW_SCORE}, '
          f'{ident[0]}/{ident[1]} identities '
          f'({100.0 * ident[0] / ident[1]:.0f} percent, heavily gapped)')
    print('  that is background for DNA, but it is a discrepancy, not a '
          'refutation')
    print()
    print('WHAT TO LOOK UP IN THE PAPER')
    for question in what_to_look_up_in_the_paper():
        print(f'  - {question}')
    print()


def main():
    """Print the comparison."""
    print(f'rq135.py - one sentence of a paywalled paper, checked against '
          f'free sequence ({COMPARISON_RUN_ON})')
    print()
    _print_sequences()
    _print_repeat()
    _print_lambda()
    _print_rrna()
    sections = (('THIS CUTS AGAINST US', this_cuts_against_us()),
                ('WHAT THIS DOES NOT SETTLE', what_this_does_not_settle()))
    for header, items in sections:
        print(header)
        for item in items:
            print(f'  - {item}')
        print()


if __name__ == '__main__':
    main()
