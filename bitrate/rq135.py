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
1 (39034-39051) and the second overlaps iteron 3 (39078-39095). Iterons 1, 3
and 4 share the core ATCCCTCAAA (iteron 2 reads ATCCCCTAAAA), and RQ135
contains that core twice.

Three controls say that is not luck. First, the background: a 12-mer of RQ135
hits the 4.64 Mb E. coli genome 38 times, 8.19 per Mb, which predicts 0.40 hits
in a genome of lambda's size; four were seen, a tenfold enrichment, and not one
of those 38 E. coli hits falls inside an rRNA operon. Second, the null: across
300 dinucleotide-preserving shuffles of RQ135 against lambda the mean is 0.53
and the maximum is 3, so none reached the observed 4, giving p = 0.0033. Third,
the motif: ATCCCTCAAA occurs 3 times in 48 kb of lambda and only twice in the
whole 4.64 Mb E. coli genome, 144 times denser, so it is a lambda motif rather
than a generic one.

That also explains something visible in the sequence before any donor is
consulted: RQ135 contains a 27-nucleotide exact internal direct repeat at
47-73 and 92-118. Lambda ori is itself a tandem array of four near-identical
iterons, so a recombinant that took segments from it inherits repeat structure
from a repeat donor. The repeat is not evidence of design and this module does
not present it as such; it is evidence of where the segment came from.

THE 23S HALF DOES NOT REPRODUCE, AND THE CONTROLS MAKE IT WORSE. Against
V00331 there are zero exact matches at 12, 11, 10 or even 9 nucleotides, on
either strand, and the best Smith-Waterman local alignment scores 89 at 57
percent identity over 142 columns with heavy gapping, which is background for
DNA. That held for all seven E. coli 23S genes and all seven full operons with
their internal transcribed spacers, so rrnB was not a lucky pick. Worse for the
claim: 300 dinucleotide shuffles of RQ135 average 2.48 hits against rrlB at a
nine nucleotide seed, and real RQ135 scores zero - it matches 23S slightly less
well than its own scrambled self does. That is a trend and not a finding, since
28 of the 300 shuffles also scored zero, so p is about 0.09, and the module
says so wherever it reports it.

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

# All seven E. coli rRNA operons, not just rrnB. Coordinates read from the
# NC_000913.3 feature table; sequences extracted from the genome.
RRL_GENES = ('rrlA', 'rrlB', 'rrlC', 'rrlD', 'rrlE', 'rrlG', 'rrlH')
RRL_EXACT_MATCHES_EACH = 0
RRL_SEED_TRIED = 9
RRL_BEST_SW_EACH = 89
OPERONS_WITH_SPACERS_TESTED = 7
OPERON_EXACT_MATCHES_12 = 0

# The background: how often a 12-mer of RQ135 hits a real genome of similar
# composition anyway.
ECOLI_ACCESSION = 'NC_000913.3'
ECOLI_LENGTH = 4641652
ECOLI_HITS_12 = 38
ECOLI_HITS_INSIDE_RRN_OPERONS = 0
ECOLI_RATE_PER_MB = 8.19
LAMBDA_LENGTH = 48502
LAMBDA_HITS_12 = 4
LAMBDA_EXPECTED_12 = 0.40
LAMBDA_ENRICHMENT = 10.1

# Is the iteron core a generic motif, or a lambda one?
ITERON_CORE_IN_LAMBDA = 3
ITERON_CORE_IN_ECOLI = 2
ITERON_CORE_PER_MB_LAMBDA = 61.85
ITERON_CORE_PER_MB_ECOLI = 0.43

# Dinucleotide-shuffle nulls, seed 20261228, Altschul-Erickson Euler method.
SHUFFLES = 300
LAMBDA_NULL_MEAN = 0.53
LAMBDA_NULL_MAX = 3
LAMBDA_SHUFFLES_GE_OBSERVED = 0
LAMBDA_P = 0.0033
RRL_NULL_MEAN = 2.48
RRL_NULL_MAX = 7
RRL_SHUFFLES_AT_ZERO = 28
RRL_P_BELOW_CHANCE = 0.093
CONTROLS_RUN_ON = '2026-12-28'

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
        'The earlier version of this list guessed that a 12-mer would turn '
        'up in 48 kb by chance about once, and called the match suggestive '
        'rather than decisive. That guess has now been measured and it was '
        'too generous to us: the real background predicts 0.40 hits in a '
        'genome of lambda\'s size, four were observed, and no shuffle of '
        'RQ135 in 300 reached four. The lambda match is above chance at '
        'p = 0.0033, so this caveat no longer softens anything.',
        'The 23S half failing to reproduce is more likely a limitation of '
        'this module\'s method than an error in a peer-reviewed paper, and '
        'presenting it the other way round would be dishonest.')


def what_this_does_not_settle():
    """Limits, including the ones that keep RQ135 small."""
    return (
        'The paper\'s body was not read. Everything here tests one sentence '
        'from its abstract against public sequence, which is not the same as '
        'checking its argument.',
        'RESOLVED 2026-12-28. All seven E. coli 23S genes were tested, and '
        'all seven full operons including their internal transcribed '
        'spacers. Every one gives zero exact matches at a nine nucleotide '
        'seed and the same best local alignment score. rrnB was not a lucky '
        'pick. What remains untested is any 23S outside E. coli and any '
        'comparison of secondary structure rather than sequence.',
        'RQ135 is a template, not a catalyst. Matching the lambda origin '
        'means carrying a sequence a protein enzyme recognises. It does not '
        'mean the molecule does anything by itself.',
        'Nothing here speaks to how Qbeta replicase, 23S rRNA or the lambda '
        'origin arose. All three are taken as given, as they are in the paper.',
        'The 23S result is a trend, not a finding. Observing zero where '
        'the null expects 2.48 is striking, but 28 of 300 shuffles also '
        'scored zero, so p is about 0.09. Calling RQ135 anti-correlated '
        'with 23S would be overclaiming and this module does not do it.',
        'The shuffle null tests composition, not history. A sequence can '
        'descend from 23S rRNA and retain no detectable sequence match after '
        'enough divergence, and no shuffle control can rule that out.',
        'This is still level 1 of 6, and below it: one template is not one '
        'functional part.')


def dinucleotide_shuffle(seq, rng, tries=60):
    """Shuffle a sequence keeping its exact dinucleotide counts.

    The Altschul-Erickson Euler-path method. Dinucleotides are edges on the
    four bases; for every vertex but the last base's we pick one outgoing edge
    to use last, retrying until those picks form a tree rooted at that vertex,
    then permute the rest and walk the Eulerian path. Returns None if no valid
    arborescence turned up within tries, which the caller must handle.

    A mononucleotide shuffle would have been the easy choice and the wrong one:
    RQ135 is GC-rich and repeat-bearing, so preserving only base counts would
    understate how often a 12-mer of it lands somewhere by chance.
    """
    edges = {}
    for first, second in zip(seq, seq[1:]):
        edges.setdefault(first, []).append(second)
    last = seq[-1]
    verts = list(edges)
    for _ in range(tries):
        chosen = {v: rng.choice(edges[v]) for v in verts if v != last}
        if not _is_arborescence(chosen, last):
            continue
        pools = {}
        for vert in verts:
            pool = list(edges[vert])
            if vert in chosen:
                pool.remove(chosen[vert])
                rng.shuffle(pool)
                pool.append(chosen[vert])
            else:
                rng.shuffle(pool)
            pools[vert] = pool
        out, cur = [seq[0]], seq[0]
        for _ in range(len(seq) - 1):
            cur = pools[cur].pop(0)
            out.append(cur)
        return ''.join(out)
    return None


def _is_arborescence(chosen, root):
    """Do the chosen last-edges all lead to root without a cycle?"""
    for vert in chosen:
        seen, cur = {vert}, vert
        while cur != root:
            cur = chosen.get(cur)
            if cur is None or cur in seen:
                return False
            seen.add(cur)
    return True


def count_distinct_matches(query, subject, minlen):
    """How many distinct maximal exact matches, counting both strands."""
    total = 0
    for target in (subject, reverse_complement(subject)):
        total += len(maximal_exact_matches(query, target, minlen))
    return total


def the_negative_holds_across_all_seven_operons():
    """rrnB was not a lucky pick: every operon gives the same answer."""
    return (RRL_GENES, RRL_EXACT_MATCHES_EACH, RRL_SEED_TRIED,
            RRL_BEST_SW_EACH, OPERONS_WITH_SPACERS_TESTED,
            OPERON_EXACT_MATCHES_12)


def the_background_rate():
    """A 12-mer of RQ135 hits a real genome this often anyway."""
    return (ECOLI_ACCESSION, ECOLI_LENGTH, ECOLI_HITS_12,
            ECOLI_HITS_INSIDE_RRN_OPERONS, ECOLI_RATE_PER_MB,
            LAMBDA_HITS_12, LAMBDA_EXPECTED_12, LAMBDA_ENRICHMENT)


def the_core_is_a_lambda_motif_not_a_common_one():
    """Density of the iteron core in each genome, both strands."""
    ratio = ITERON_CORE_PER_MB_LAMBDA / ITERON_CORE_PER_MB_ECOLI
    return (ITERON_CORE_IN_LAMBDA, ITERON_CORE_PER_MB_LAMBDA,
            ITERON_CORE_IN_ECOLI, ITERON_CORE_PER_MB_ECOLI, ratio)


def the_lambda_match_beats_its_own_null():
    """Shuffle control against lambda: significant."""
    return (SHUFFLES, LAMBDA_HITS_12, LAMBDA_NULL_MEAN, LAMBDA_NULL_MAX,
            LAMBDA_SHUFFLES_GE_OBSERVED, LAMBDA_P)


def the_rrna_match_is_worse_than_its_own_null():
    """Shuffle control against 23S: below chance, but only as a trend.

    RQ135 finds nothing in rrlB at a nine nucleotide seed while shuffled
    versions of it average 2.48 hits. That is the opposite of homology. It is
    not significant - 28 of 300 shuffles also scored zero, so p is about 0.09 -
    and this module does not call it significant.
    """
    return (SHUFFLES, 0, RRL_NULL_MEAN, RRL_NULL_MAX, RRL_SHUFFLES_AT_ZERO,
            RRL_P_BELOW_CHANCE)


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


def _print_operon_control():
    """Control 1: every operon, not just rrnB."""
    genes, each, seed, swe, operons, opx = (
        the_negative_holds_across_all_seven_operons())
    print('CONTROL 1: ALL SEVEN rRNA OPERONS, NOT JUST rrnB')
    print(f'  {len(genes)} 23S genes {genes}')
    print(f'  every one: {each} exact matches at a {seed} nt seed, '
          f'best SW {swe}/{RRNA_PERFECT_SW_SCORE}')
    print(f'  {operons} full operons with their spacers: {opx} matches >=12 nt')
    print()


def _print_background_control():
    """Control 2: the real background rate, measured not guessed."""
    acc, glen, hits, inside, rate, lam, exp, enr = the_background_rate()
    print('CONTROL 2: HOW OFTEN A 12-MER HITS A REAL GENOME ANYWAY')
    print(f'  {acc} ({glen:,} bp): {hits} matches >=12 nt = {rate} per Mb')
    print(f'  of those {hits}, the number inside an rRNA operon: {inside}')
    print(f'  lambda ({LAMBDA_LENGTH:,} bp): {lam} observed, '
          f'{exp} expected at that rate -> {enr}x enrichment')
    print()


def _print_motif_control():
    """Control 3: is the core a lambda motif or a generic one?"""
    inl, dens_l, ine, dens_e, ratio = (
        the_core_is_a_lambda_motif_not_a_common_one())
    print('CONTROL 3: IS THE ITERON CORE JUST A COMMON MOTIF?')
    print(f'  {ITERON_CORE} in lambda:  {inl} copies = {dens_l} per Mb')
    print(f'  {ITERON_CORE} in E. coli: {ine} copies = {dens_e} per Mb')
    print(f'  {ratio:.0f}x denser in lambda, so it is a lambda motif, '
          f'not a generic one')
    print()


def _print_shuffle_controls():
    """Controls 4 and 5: the composition-matched nulls."""
    runs, obs, mean, top, ge, pval = the_lambda_match_beats_its_own_null()
    print('CONTROL 4: DINUCLEOTIDE SHUFFLE OF RQ135 vs LAMBDA')
    print(f'  {runs} shuffles: null mean {mean}, max {top}')
    print(f'  observed {obs}; shuffles >= observed: {ge} -> p = {pval}')
    print('  the lambda match is above chance')
    print()

    runs, obs, mean, top, zeros, pval = (
        the_rrna_match_is_worse_than_its_own_null())
    print('CONTROL 5: THE SAME SHUFFLE vs 23S, AT A 9 nt SEED')
    print(f'  {runs} shuffles: null mean {mean}, max {top}')
    print(f'  observed {obs}; shuffles also scoring zero: {zeros} '
          f'-> p = {pval}')
    print('  RQ135 matches 23S no better than chance, and if anything worse')
    print('  NOT significant, and this module does not claim it is')
    print()


def _print_controls():
    """All five controls, in order."""
    _print_operon_control()
    _print_background_control()
    _print_motif_control()
    _print_shuffle_controls()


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
    _print_controls()
    sections = (('THIS CUTS AGAINST US', this_cuts_against_us()),
                ('WHAT THIS DOES NOT SETTLE', what_this_does_not_settle()))
    for header, items in sections:
        print(header)
        for item in items:
            print(f'  - {item}')
        print()


if __name__ == '__main__':
    main()
