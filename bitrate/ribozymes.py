""" ribozymes.py - the measured polymerase ribozymes, length and fidelity.

Split out of fidelity.py on 2026-12-28, when that module passed a thousand
lines. This file holds only DATA: the quotes that establish each ribozyme's
length and copying fidelity, and the table built from them. Every computation
on it lives in fidelity.py, which imports from here. Nothing here imports from
fidelity.py, so the dependency runs one way.

The reason this data deserves its own module is that it changed under the
project. fidelity.py carried "the smallest reported RNA polymerase ribozyme is
165 nucleotides" from a review, flagged as not read at source. The flag earned
its keep: the figure was obsolete. Gianni et al. reported a 45-nucleotide
polymerase ribozyme in Science in February 2026, which is shorter than the
ceiling the old comparison used, so the old headline did not merely weaken - it
inverted. Keeping the numbers that move in one place makes the next such
revision cheaper.

Every quote here was fetched and grep-matched against its source by this
session. Rendering artifacts are recorded in each locator.
"""

import collections

Quote = collections.namedtuple('Quote', 'text source locator url verified')

QT45_LENGTH = Quote(
    'a 45-nucleotide polymerase ribozyme, discovered from random sequence pools',
    'Gianni et al. 2026, Science 391:1022',
    'Abstract. PRIMARY. This supersedes the 165 nt figure this module carried '
    'from a review until 2026-12-28. The same abstract gives the fidelity '
    '(94.1 percent on the complement) and the yield (~0.2 percent in 72 days)',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC7618777/', True)

QT45_FIDELITY = Quote(
    'the average per nucleotide fidelity for full-length product synthesis by '
    'QT45 to be 92.6%',
    'Gianni et al. 2026, Science 391:1022',
    'Results. PRIMARY. The sentence continues "slightly higher than that of '
    'the most highly evolved mononucleotide polymerase ribozyme 71-89 (90.9%)" '
    'and gives 5TU at 89.5% and t5+1 at 97.4%',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC7618777/', True)

CLASS_ONE_SIZE = Quote(
    'This may be due to both their size (~150-300 nucleotides), which imposes '
    'a high synthetic burden',
    'Gianni et al. 2026, Science 391:1022',
    'Introduction. PRIMARY, and the sourced replacement for the unsourced 165. '
    'The preceding clause is "they have so far fallen short of '
    'self-replication, unable to synthesize even their (+) or (-) strands '
    'individually"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC7618777/', True)

THE_PARADOX_IN_THEIR_WORDS = Quote(
    'ribozymes must be large and complex to encode polymerase activity, but '
    'that same size and complexity impede both their self-replication and '
    'initial emergence',
    'Gianni et al. 2026, Science 391:1022',
    'Introduction, immediately after "This leads to seemingly paradoxical '
    'requirements for RNA self-replication, whereby". PRIMARY. This is Eigen '
    'catch-22 restated for RNA by working experimentalists in 2026',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC7618777/', True)

SIZE_CHALLENGES_RNA_WORLD = Quote(
    'the large size of these ribozymes challenges the validity of the RNA '
    'World hypothesis, due to the implausibility of their spontaneous emergence',
    'Gianni et al. 2026, Science 391:1022',
    'Introduction. PRIMARY. The next sentence adds that such lengths "are far '
    'outside the range of RNA oligomers observed to form abiotically"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC7618777/', True)

THEY_RAN_THE_CALCULATION = Quote(
    'at the fidelities observed for QT45 products (92.6% and 94.1%) the '
    'population of active variants (quasispecies) would be minimal (<0.5%)',
    'Gianni et al. 2026, Science 391:1022',
    'Results, in the paragraph that names the "Eigen error threshold" '
    'explicitly. PRIMARY, and the strongest single item in this module: the '
    'authors ran this calculation on their own measured mutant landscape and '
    'got the same sign of answer',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC7618777/', True)

THEIR_OWN_RESCUE = Quote(
    'an increase in fidelity to levels observed in other polymerase ribozymes '
    '(e.g. 97.4%',
    'Gianni et al. 2026, Science 391:1022',
    'Results, same sentence as THEY_RAN_THE_CALCULATION. The clause continues '
    '"would enable maintenance of a sizeable population of active variants of '
    'QT45 length". AGAINST this module: a measured fidelity that already '
    'exists elsewhere would lift the active fraction to ~12 percent',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC7618777/', True)

FITNESS_WAS_A_PROXY = Quote(
    'as proxies for replication rates',
    'Gianni et al. 2026, Science 391:1022',
    'Results. PRIMARY. The full clause is "using the empirical relative '
    'fitness values measured in this study (Fig. 2D) as proxies for '
    'replication rates". Even the paper that runs the calculation did not '
    'measure s; it substituted enrichment-derived fitness for it',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC7618777/', True)

FOLDING_BLOCKS_COPYING = Quote(
    'RNA catalysis is dependent upon RNA folding, and this yields structures '
    'that can block replication of such RNAs',
    'Attwater, Raguram, Morgunov, Gianni and Holliger 2018, eLife 7:e35255',
    'Abstract. PRIMARY. The Introduction adds that even the best ribozymes '
    '"are substantially impeded by template secondary structures" which are '
    '"generally indispensable for function"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC6003772/', True)

FOLDING_ARRESTS_COPYING = Quote(
    'synthesis by the Z RPR is completely arrested by the 6S and 8S hairpins',
    'Attwater et al. 2018, eLife 7:e35255',
    'Figure 5 legend, panel A. PRIMARY. A measured rate ratio of zero, in the '
    'direction that lowers s rather than raising it',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC6003772/', True)

THE_ONLY_MEASURED_RATES = Quote(
    'the highest measured for any replicator in the presence of 15',
    'Lincoln and Joyce 2009, Science 323:1229',
    'Text at the Fig. 5 legend. PRIMARY. The surrounding sentences give '
    'exponential growth rates of 0.75, 0.68, 0.33, 0.84 per hour among '
    'competing cross-replicators. ENCODING: PMC spaces the superscript and '
    'uses U+2212, so grep "0.75 h" not "0.75 h-1"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC2652413/', True)

ENRICHMENT_IS_A_RATE_RATIO = Quote(
    'Most enrichment factors are between 20-fold and 1000-fold',
    'Kuhnlein and Higgs 2025 review, in vitro selection of ribozymes',
    'Section 2.2. REVIEW. The same section derives E as the ratio of '
    'catalysed to background reaction rates through the capture step, and '
    'says the factor "can be estimated from the initial size of the library '
    'and the number of rounds until active sequences dominate". It is a '
    'recovery-probability ratio, NOT a replication-rate ratio. See '
    '`enrichment_is_not_the_advantage`',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC11999736/', True)

# SUPERSEDED 2026-12-28. This module carried 165 nt from a review, flagged as
# not read at source. The flag earned its keep: the figure was obsolete. Gianni
# et al. 2026 in Science report QT45, a 45-nucleotide polymerase ribozyme,
# measured at source by this session. The old figure is kept for the record.
SMALLEST_POLYMERASE_RIBOZYME = 45
RIBOZYME_LENGTH_SOURCE = 'Gianni et al. 2026, Science 391:1022 (QT45)'
RIBOZYME_LENGTH_READ_AT_SOURCE = True
SUPERSEDED_LENGTH = 165
SUPERSEDED_LENGTH_SOURCE = 'Szostak, Wasik and Blazewicz 2016, PLoS Comput Biol 12:e1004853'

# The class I polymerase lineage, which is every large polymerase ribozyme.
CLASS_I_LENGTH_RANGE = (150, 300)

# Length and fidelity together. `length_floor` is True where the length is a
# sourced lower bound rather than an exact count. A ribozyme appears in the
# fidelity-matched comparison only when BOTH its length and its fidelity are
# sourced to a primary paper read by this session.
Ribozyme = collections.namedtuple(
    'Ribozyme', 'name length error_rate length_floor sourced note')

RIBOZYMES = (
    Ribozyme('QT45, self-copy with defined triplets', 45, 0.074, False, True,
             'fidelity 92.6 percent, Gianni 2026 Results'),
    Ribozyme('QT45, complement from a random triplet pool', 45, 0.059, False,
             True, 'fidelity 94.1 percent, Gianni 2026 Abstract'),
    Ribozyme('5TU triplet polymerase', 255, 0.105, True, True,
             'fidelity 89.5 percent; length from "5TU is more than 5 times '
             'larger than QT51", and QT51 is 51 nt, so 255 is a floor'),
    Ribozyme('71-89 mononucleotide polymerase', 150, 0.091, True, False,
             'fidelity 90.9 percent is sourced; the exact length is not, so '
             'the bottom of the class I range is used as a floor'),
    Ribozyme('t5+1 triplet polymerase', 150, 0.026, True, False,
             'fidelity 97.4 percent is sourced and is the best located for '
             'any polymerase ribozyme; the exact length is not sourced'),
    Ribozyme('24-3 lineage wild type', 150, 0.034, True, False,
             'fidelity 96.6 percent from Horning and Joyce 2016; the exact '
             'length is not sourced'),
)

# What Gianni et al. got when they ran this calculation themselves, on their
# own measured landscape of 132 single and 8346 double mutants.
QT45_ACTIVE_FRACTION = 0.005
QT45_RESCUE_FIDELITY = 0.974
QT45_RESCUE_FRACTION = 0.12
AUTHORS_RAN_IT_THEMSELVES = True

# The quantity the whole result turns on, and its status.
MEASURED_S_EXISTS = False
LINCOLN_JOYCE_RATES = (0.84, 0.33)
SELEX_ENRICHMENT_RANGE = (12.0, 10000.0)
ENRICHMENT_IS_THE_SAME_QUANTITY = False
