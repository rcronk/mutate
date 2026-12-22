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
  - Kun, Santos, Szathmary 2005, Nat Genet 37:1008 (abstract only): with 0.999 per digit,
    the PHENOTYPIC error threshold of two mutagenized ribozymes rises 'well above 7,000
    nucleotides'; they say this needs 'an order of magnitude of improvement' in the accuracy of
    laboratory polymerase ribozymes. A relaxed threshold, which counts against the plain bound.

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

What this is not. No one has measured the minimum for a first copier. The minimal cell is
a modern, rich-broth-fed parasite. The bound is a textbook approximation, not a result of
these papers. It does not say a copier cannot arise from simpler copying; it says what that
simpler copying has to reach, and that this is the number a stepwise story must supply.

Run: python3 -m bitrate.replication
"""

import math
import sys

GENOME_BP = 531_000
GENES = 473
HELICAL_REPEAT = 10.4
PRESERVATION = {'DNA replication': 16, 'DNA topology': 5, 'DNA repair': 6,
                'DNA metabolism': 3, 'chromosome segregation': 3, 'cell division': 1}
PRESERVATION_TEXT = (34, 36)          # the paper's two statements of the same group
EXPRESSION_GENES = 195
COPIERS = {'nonenzymatic, random templates (2021)': 0.11,
           'QT45 ribozyme, complementary strand (2026)': 0.059,
           'Kun 2005 target fidelity 0.999': 0.001}
KUN_THRESHOLD_NT = 7000         # 'well above': a lower bound
KUN_FIDELITY = 0.999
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


def relaxation_factor(advantage=2.0):
    """ Kun et al.'s phenotypic threshold over the plain bound at their fidelity (lower bound). """
    return KUN_THRESHOLD_NT / (math.log(advantage) / (1.0 - KUN_FIDELITY))


def relaxed_gap(length, fidelity, advantage=2.0):
    """ Measured error over the allowed error if the bound is relaxed as Kun et al. found. """
    return fidelity_gap(length, fidelity, advantage) / relaxation_factor(advantage)


def perfect_copy_log10(length, fidelity):
    """ log10 of the chance a copy of `length` bases has no error. """
    return length * math.log10(fidelity)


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
    out.write(f'Kun 2005 relaxation at their fidelity: at least {relaxation_factor():.0f}x; '
              f'34 genes at QT45 accuracy still {relaxed_gap(genes34, q):,.0f}x too high\n')
    out.write('Textbook bound, modern minimal cell, no first-copier measurement.\n')


if __name__ == '__main__':
    main()
