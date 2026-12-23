""" replication.py - the copier is written in what it copies: numbers for the circle.

Sources, and how each was read.
  - Hutchison et al. 2016, Science 351:aad6253 (doi 10.1126/science.aad6253), JCVI-syn3.0:
    531 kbp, 473 genes, grown in rich medium. Text and Table 1 read in full. Genes kept,
    by category: DNA replication 16, DNA topology 5, DNA repair 6, DNA metabolism 3,
    chromosome segregation 3, cell division 1 (34 in all, "genome preservation");
    195 for gene expression. The paper also says "36 genes, 7%" for the same group in a
    later passage; the 34 vs 36 is its own inconsistency, both recorded here.
  - Gianni et al. 2026, Science 391:1022 (doi 10.1126/science.adt2760), QT45: 45 nt,
    94.1% per-nucleotide fidelity for its complementary strand, 0.24% yield after 72 days,
    supplied triplet substrates, mildly alkaline eutectic ice, "slow and low-yielding", cycle
    not closed. Read from the author manuscript text.
  - Wang 1979, PNAS 76:200 (abstract): helical repeat of DNA in solution 10.4 bp per turn
    (probable error 0.1).
  - Leipe, Aravind, Koonin 1999 (abstract only): replicative polymerases and primases are
    non-homologous between bacteria and archaea/eukaryotes. Forterre and Gadelle 2009
    (abstract only): different topoisomerases in the ancestors of each domain.

Simpler copiers, measured (read in the papers' text):
  - Nonenzymatic copying of random templates with all four activated nucleotides, deep
    sequenced (Nucleic Acids Res 2021, PMC8053118): overall mismatch frequency 11%
    under the conditions the paper uses for that figure.
  - Leu et al. 2012, JACS (PMC3557965): after a mismatch the next incorporation is another
    error 54-75% of the time, and extension is 10-100 times slower. Its introduction quotes
    7-26% error per base from earlier work (a citation, not their measurement).
  - Kun, Santos, Szathmary 2005, Nat Genet 37:1008 (full text read, four pages; the critics
    are not read): with 0.999 per digit the PHENOTYPIC error threshold of two mutagenized
    ribozymes (Neurospora VS, 144 nt, 183 mutants; hairpin, 50 nt, 142 mutants) is L = 7,000-8,000
    nt by their equation 2, L = -ln(s) / ln(q + l - q*l), with l the fraction of neutral single
    substitutions (0.22-0.26, measured on those two ribozymes) and s = 318-386 the master's
    advantage over the average mutant. They say this needs 'an order of magnitude of
    improvement' in laboratory polymerase ribozymes. The ~10x over the plain bound is mostly
    s (ln 351 = 5.9 against ln 2 = 0.69, 8.5x), not neutrality (1/(1-l) = 1.3x). They calibrate
    s by inverting equation 2 at the thresholds of their own simulated landscape, which is
    multiplicative, built from the mutagenesis data plus assumptions; ribozyme activity is a
    proxy for fitness; applying it to other ribozymes is, in their words, 'an admitted leap'.

Arithmetic (mine, labelled):
  1. Turns to untangle. A circular chromosome of n bp has a linking number of about
     n / 10.4, all of which a copy must resolve. For 531 kbp, about 51,000.
  2. Mutual dependence. The 34 genome-preservation genes are copied only by a working copy
     machine; the 195 gene-expression genes are the only route from those genes to
     proteins. Together 229 of 473 genes (48%, the paper's own sum).
  3. Fidelity gap. The textbook Eigen bound (a heritable string survives if its per-copy
     error rate times its length is below ln of the copy advantage) needs, for a genome of
     L bases, per-nucleotide error below ln(s) / L. The best fidelity read here is
     94.1%. The gap is shown for a 45-nt string and for 34 average genes. The average gene
     length (genome / genes) includes non-coding DNA and is not the length of these genes.

  - Attwater, Wochner, Holliger 2013, Nat Chem 5:1011 (author manuscript, PMC3920166, read):
    ribozyme tC9Y, 202 nt, made by in-vitro selection from the R18 polymerase (itself derived
    from a ligase ribozyme), synthesises up to 206 nt at 17 C (60 h; 63 nt in 16 h) with 97.4%
    fidelity (Illumina, 1.17e5 positions; 97.7% full-length), 98.3% by Sanger. This is on
    'favourable' repeat templates with a tethering sequence; they say sequence dependence
    'remains an obstacle to self-replication'; efficient templates are low in secondary
    structure and G, with dinucleotide bias; 200 mM Mg2+; 'formidable challenges ahead'. Not a
    self-replicator. Wochner 2011 Science 332:209 (abstract only): up to 95 nt, 'accurate
    synthesis' of a hammerhead; no fidelity figure used.
  - Gianni 2026 (same paper as QT45; text read again): QT45 was tested on a 24-nt mixed
    template (8 of 16 triplet junctions), stem-loop templates (4, 6, 8 bp stems), a 33-nt
    hammerhead (seq0-HH; yield 1.88% with 11 defined triplets, 0.39% with all 64 random
    triplets, after 65 days) and its own complement; no survey of random templates. The authors
    estimate the abundance of QT ribozyme folds in random pools as 9.5e-17 (Supplementary Text,
    NOT read) and say three polymerase motifs were isolated from a pool of ~1.2e13 sequences.
  - Duzdevich et al. 2024, Nucleic Acids Res 52:13515 (PMC11662926, text read): nonenzymatic
    copying of random-sequence templates, deep sequenced (NERPE-Seq). With an oligo mix and
    methyl isocyanide activation: incorrect incorporations 0.063; 20-23% of primers extended
    in one round, over 69% after six cycles; trimer products spread 19x (UUU 0.003 to GGG 0.057)
    against 854x without the oligo mix, where 11 of the 64 trimers are not represented at all.
    Made with synthesised, purified, activated reagents and a hairpin construct the authors say
    is 'not in itself a realistic template'.
  - Gianni 2026 Supplementary Text (read from the Europe PMC supplement file): the 9.5e-17
    is the product, assuming independence, of the fraction of single substitutions that keep
    >= 80% of wild-type activity at each of QT45's 45 positions and 7 critical base pairs
    (table in QT45_TOLERANCE; recomputed here, it gives 9.51e-17 = 53.2 bits). It is the
    abundance of the matured QT45 fold, not of any polymerase; the isolated clones were
    mutagenised (24% per base) and re-selected on the way to QT45. The authors state their
    fitness values 'are proxies for replication rates ... not direct measures of
    self-replication fitness', and that the selective superiority needed in a self-replication
    context is unknown. Their Fig. S32A: counting both strands (84 nt for QT45, 402 for tC9Y,
    568 for t5+1), QT45 at 94.1% needs s above 166, tC9Y at 97.7% above 1.1e4, t5+1 at 97.4%
    above 2.6e6; their model puts <0.5% of a QT45 population in active variants at 92.6-94.1%
    fidelity and ~12% at 97.4%.
  - Attwater et al. 2025, Nat Chem (doi 10.1038/s41557-025-01830-y; accepted manuscript read):
    a replication CYCLE was closed, for the first time among the sources read here, by the
    experimenters' pH / temperature / freeze-thaw cycling: acidify with HCl, 80 C, neutralise with
    KOH, add ribozyme and triplets, flash-freeze, 24-48 h at -7 C, serial dilution into fresh
    ribozyme and substrate mix every fourth cycle. The catalyst is the in-vitro-evolved 5TU/t1
    heterodimer; all 64 triplets supplied. Exponential growth 1.2-1.38 per cycle for short
    duplexes (a 14-nt one plateaued at 3.5x and 7x); a 30-nt model duplex 9x and 31x over 21
    cycles after correcting for dilution. The ribozyme copied only a 29-nt fragment of
    its own catalytic subunit (at least 140 nt long; positions up to 140 are cited), so at most
    about a fifth of one subunit ('fragmentary and distributive'), with recombinant and partly
    homologous products as well. No per-nucleotide error rate in the main text. It does not
    close a self-replication cycle of the whole ribozyme, and the cycling is imposed from
    outside.
  - Hubai and Kun 2016, J Theor Biol (accepted manuscript read): genes copied one at a time
    inside compartments ('stochastic corrector'). Their model EXCLUDES mutation ('not
    investigated here'), assumes a replicase with near-equal affinity for every gene (within
    1%), and a fitness function in which a uniform gene mix is the best, so a designed fitness.
    It addresses how many genes coexist, not how accurate the copier must be. It does make
    copying 34 genes as one 38 kb string too pessimistic; per gene the gap is far smaller.

What this is not. No one has measured the minimum for a first copier. The minimal cell is
a modern, rich-broth-fed parasite. The bound is a textbook approximation, not a result of
these papers. It does not say a copier cannot arise from simpler copying; it says what that
simpler copying has to reach, and that this is the number a stepwise story must supply.

Run: python3 -m bitrate.replication
"""

import math
import sys

from bitrate import threshold

GENOME_BP = 531_000
GENES = 473
HELICAL_REPEAT = 10.4
PRESERVATION = {'DNA replication': 16, 'DNA topology': 5, 'DNA repair': 6,
                'DNA metabolism': 3, 'chromosome segregation': 3, 'cell division': 1}
PRESERVATION_TEXT = (34, 36)          # the paper's two statements of the same group
EXPRESSION_GENES = 195
COPIERS = {'nonenzymatic, random templates (2021)': 0.11,
           'nonenzymatic, designed oligo mix, random templates (2024)': 0.063,
           'QT45 ribozyme, complementary strand (2026)': 0.059,
           'tC9Y ribozyme, favourable templates (2013)': 0.026,
           'Kun 2005 target fidelity 0.999': 0.001}
KUN_THRESHOLD_NT = (7000, 8000)  # their L at fidelity 0.999, from equation 2
KUN_FIDELITY = 0.999
KUN_ADVANTAGE = 351              # s used for their Fig. 4 (318 and 386 for the two ribozymes)
KUN_NEUTRAL = (0.22, 0.26)       # fraction of neutral single substitutions (hairpin, VS)
QT_FOLD_ABUNDANCE = 9.5e-17     # authors' estimate for QT folds in random pools
QT_POOL = 1.2e13                # sequences in the starting pool
QT_MOTIFS = 3                   # polymerase motifs isolated from that pool
# Fraction of single substitutions keeping >= 80% activity, QT45 (Gianni 2026, Supp. Text).
QT45_PAIRS = ((13, 16), (5, 16), (6, 16), (1, 16), (2, 16), (2, 16), (2, 16))
QT45_SINGLES = {2: 4, 3: 4, 4: 4, 5: 3, 9: 1, 12: 1, 13: 4, 14: 1, 15: 2, 17: 1, 19: 1, 20: 1,
                21: 4, 22: 1, 23: 1, 24: 4, 25: 1, 26: 1, 27: 1, 28: 1, 29: 1, 31: 1, 32: 1,
                33: 1, 37: 1, 38: 2, 42: 3, 43: 4, 44: 4, 45: 4}   # tolerated of 4 per position
BOTH_STRANDS = {'QT45': (84, 0.941), 'tC9Y': (402, 0.977), 't5+1': (568, 0.974)}
ATT25 = {'fragment_nt': 29, 'subunit_nt_min': 140, 'per_cycle': (1.2, 1.38)}
TC9Y = {'length': 202, 'fidelity': 0.974, 'product_nt': 206, 'hours': 60}
QT45 = {'length': 45, 'fidelity': 0.941, 'yield': 0.0024, 'days': 72}
ADVANTAGES = (2.0, 10.0)


def linking_number(bp, repeat=HELICAL_REPEAT):
    """ Helical turns in `bp` base pairs. """
    return bp / repeat


def preservation_total():
    """ Genome-preservation genes from the Table 1 rows. """
    return sum(PRESERVATION.values())


def mutual_dependence():
    """ (genes, fraction of all genes) for preservation plus expression. """
    total = preservation_total() + EXPRESSION_GENES
    return total, total / GENES


def mean_gene_bp():
    """ Genome length per gene, including non-coding DNA. """
    return GENOME_BP / GENES


def max_error_rate(length, advantage):
    """ Eigen bound, per-nucleotide error rate below which a string of `length` is kept. """
    return math.log(advantage) / length


def fidelity_gap(length, fidelity, advantage):
    """ Measured error rate divided by the error rate the bound allows. """
    return (1.0 - fidelity) / max_error_rate(length, advantage)


def kun_length(fidelity, neutral=KUN_NEUTRAL[0], advantage=KUN_ADVANTAGE):
    """ Kun et al. equation 2: longest string held at `fidelity`; fraction `neutral` harmless. """
    return -math.log(advantage) / math.log(fidelity + neutral - fidelity * neutral)


def kun_allowed_error(length, neutral=KUN_NEUTRAL[0], advantage=KUN_ADVANTAGE):
    """ Per-nucleotide error their equation 2 allows for a string of `length` (inverted). """
    return (1.0 - math.exp(-math.log(advantage) / length)) / (1.0 - neutral)


def relaxation_parts(neutral=KUN_NEUTRAL[0], advantage=KUN_ADVANTAGE, plain_advantage=2.0):
    """ (gain from the larger advantage, gain from neutral mutations) over the plain bound. """
    return math.log(advantage) / math.log(plain_advantage), 1.0 / (1.0 - neutral)


def relaxed_gap(length, fidelity, neutral=KUN_NEUTRAL[0], advantage=KUN_ADVANTAGE):
    """ Measured error over the error their equation 2 allows for `length`. """
    return (1.0 - fidelity) / kun_allowed_error(length, neutral, advantage)


def abundance_bits(fraction):
    """ Functional information, in bits, of a sequence class that is `fraction` of a pool. """
    return -math.log2(fraction)


def pool_bound_bits(pool=QT_POOL, found=QT_MOTIFS):
    """ Bits for the abundance implied by finding `found` motifs in a pool (a lower bound
    on abundance, so an upper bound on bits, if all were in the starting pool). """
    return abundance_bits(found / pool)


def self_copied_fraction_max():
    """ Upper bound on the part of one ribozyme subunit the ribozyme has been shown to copy. """
    return ATT25['fragment_nt'] / ATT25['subunit_nt_min']


def qt45_abundance():
    """ Product of the tolerated fractions, assuming independence (the authors' method). """
    out = 1.0
    for tolerated, total in QT45_PAIRS:
        out *= tolerated / total
    for tolerated in QT45_SINGLES.values():
        out *= tolerated / 4.0
    return out


def required_advantage(length, fidelity):
    """ Smallest master-over-mutant advantage s that holds a string of `length` at `fidelity`,
    from L = -ln(s) / ln(q) as in Gianni 2026 Fig. S32A (length counts both strands). """
    return math.exp(-length * math.log(fidelity))


def perfect_copy_log10(length, fidelity):
    """ log10 of the chance a copy of `length` bases has no error. """
    return length * math.log10(fidelity)


def write_supplement_numbers(out):
    """ Print the numbers recomputed from the QT45 supplement. """
    for name, (both, fid) in BOTH_STRANDS.items():
        out.write(f'  {name}: both strands {both} nt at {fid:.1%} needs master advantage '
                  f'{required_advantage(both, fid):,.0f}\n')
    out.write(f'QT45 abundance recomputed from the supplement table: {qt45_abundance():.2e}\n')


def main():
    """ Print the numbers. """
    out = sys.stdout
    out.write(f'Genome preservation genes: {preservation_total()} '
              f'(paper also says {PRESERVATION_TEXT[1]}); expression {EXPRESSION_GENES}\n')
    total, fraction = mutual_dependence()
    out.write(f'Each needed to make or keep the other: {total} of {GENES} ({fraction:.0%})\n')
    out.write(f'Linking number of {GENOME_BP:,} bp: about {linking_number(GENOME_BP):,.0f}\n')
    q45 = QT45['length']
    q = QT45['fidelity']
    out.write(f'QT45: {q45} nt, fidelity {q:.1%}; chance of an error-free copy '
              f'{q ** q45:.1%} (paper: 10.9% of reads); yield {QT45["yield"]:.2%} in '
              f'{QT45["days"]} days\n')
    genes34 = int(round(preservation_total() * mean_gene_bp()))
    out.write(f'34 average genes ~ {genes34:,} bp; chance of an error-free copy at {q:.1%}: '
              f'10^{perfect_copy_log10(genes34, q):,.0f}\n')
    for advantage in ADVANTAGES:
        for name, length in (('45 nt', q45), ('34 genes', genes34)):
            out.write(f'  advantage {advantage:g}, {name}: allowed error '
                      f'{max_error_rate(length, advantage):.1e}, measured is '
                      f'{fidelity_gap(length, q, advantage):,.0f}x too high\n')
    out.write('Measured per-nucleotide error of copiers:\n')
    for name, error in COPIERS.items():
        out.write(f'  {name}: {error:.3f}\n')
    advantage_gain, neutral_gain = relaxation_parts()
    out.write(f'Kun 2005 equation 2 at fidelity {KUN_FIDELITY}: {kun_length(KUN_FIDELITY):,.0f} nt '
              f'(paper: 7,000-8,000); over the plain bound x{advantage_gain * neutral_gain:.1f} = '
              f'x{advantage_gain:.1f} from s={KUN_ADVANTAGE} times x{neutral_gain:.2f} from '
              f'neutral mutations\n')
    out.write(f'34 genes at QT45 accuracy against their equation: {relaxed_gap(genes34, q):,.0f}x '
              f'too high; QT45 itself: {relaxed_gap(QT45["length"], q):.2f}x\n')
    gene = int(round(mean_gene_bp()))
    out.write(f'Copied one gene at a time ({gene:,} bp, Hubai and Kun 2016 route): '
              f'{relaxed_gap(gene, q):.1f}x too high at QT45 accuracy\n')
    t9 = TC9Y['fidelity']
    out.write(f'tC9Y ({TC9Y["length"]} nt, fidelity {t9:.1%}, favourable templates): '
              f'against their equation {relaxed_gap(TC9Y["length"], t9):.2f}x; '
              f'one {gene:,}-bp gene {relaxed_gap(gene, t9):.1f}x; 34 genes as one string '
              f'{relaxed_gap(genes34, t9):,.0f}x; plain bound (s=2) on itself '
              f'{fidelity_gap(TC9Y["length"], t9, 2.0):.1f}x\n')
    out.write(f'QT fold abundance {QT_FOLD_ABUNDANCE:.1e} = {abundance_bits(QT_FOLD_ABUNDANCE):.1f}'
              f' bits; {QT_MOTIFS} motifs found in {QT_POOL:.1e} = at most '
              f'{pool_bound_bits():.1f} bits for any such motif (limit '
              f'{threshold.jump_limit(threshold.CELLS_EVER[0]):.0f} bits)\n')
    out.write(f'Attwater 2025: copied {ATT25["fragment_nt"]} nt of its own subunit, at most '
              f'{self_copied_fraction_max():.0%} of it\n')
    write_supplement_numbers(out)
    out.write('Textbook bound, modern minimal cell, no first-copier measurement.\n')


if __name__ == '__main__':
    main()
