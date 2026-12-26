""" denovo.py - new genes from sequence that was not a gene, counted.

The open question this repository has carried for eight threads is whether
anyone has reported a route count for a NEW part, as opposed to a modification
of an existing one. paths.py answers it for modification: Summers et al. counted
two routes to chloroquine transport. For origination nothing had been checked
here at all, so this module goes to the literature that exists.

THE STUDY. Blevins, Ruiz-Orera, Messeguer, Blasco-Moreno, Villanueva-Canas,
Espinar, Diez, Carey and Alba 2021, "Uncovering de novo gene birth in yeast
using deep transcriptomics", Nature Communications, PMC7841160, CC BY, READ IN
FULL at source. Deep transcriptomics plus synteny across eleven yeast species,
rather than the usual survey of annotated open reading frames.

THE FUNNEL, which is the result worth having. Their pipeline, after BLAST checks
against paralogs cut the initial candidates "by about one third", identified 213
transcripts "likely to have arisen de novo over the past ~20 million years", with
no homologues beyond S. mikatae. That is "about 4.4% of all well-expressed S.
cerevisiae genes" (213 of 4,873), or 6.2% (436 of 6,986) without their
expression cut-off. Of the 213, ribosome profiling with three-nucleotide
periodicity found 97 "that contained ORFs with clear evidence of translation",
yielding 123 proteins, since some transcripts carry more than one ORF. Named
cases with a characterised function are a handful.

So: 213 transcribed, 97 translated, and a small number characterised. The number
that gets quoted is the first one.

THE SIZES. De novo proteins are "significantly smaller than annotated" ones, and
the length of the longest translated ORF rises with conservation level. Concrete
figures, where the paper states amino acids outright: four proteins of unknown
function "ranging in size from 35 to 88 amino acids", the mitochondrial MIN3
protein at 28, and AUA1 at 94. The boxplot summary of ORF lengths by
conservation class is on a transformed scale the extracted text does not name,
so those medians are not converted here.

THE FINDING THAT MATTERS MOST, and it is theirs, not mine. De novo transcripts
"are strongly enriched in transcripts overlapping other genes in antisense
configuration", significantly more so than conserved or genus-specific genes
(Fisher test, p < 1e-5). Their conclusion: these are "expressed from regions
which already harbor other genes in the opposite orientation; these transcripts
show similar expression changes in response to stress as their overlapping
counterparts, and some appear to translate small proteins. Thus, a large
fraction of de novo genes in yeast are likely to co-evolve with already existing
genes."

THE ONE CASE WITH AN EXPERIMENT. AUA1, 94 amino acids, with no homologues
identifiable beyond S. cerevisiae, partially overlapping another gene on the
opposite strand. "AUA1 mRNA inactivation experiments in yeast indicate that this
gene regulates the transport of amino acids across the plasma membrane", and
they suggest "the birth of the gene could have contributed to the adaptation of
yeast to high concentrations of ammonia."

CORRECTION, 2026-12-25, SAME DAY, AFTER THE USER CHALLENGED THE CONCESSION. The
first version of this module conceded AUA1 as a new part "from sequence that was
not coding". That was WRONG, and the paper's own methods say why. Their criterion
for de novo status is ABSENCE OF DETECTABLE HOMOLOGY, not demonstrated
origination: BLAST the transcript against other yeast transcriptomes and keep it
if "a transcript had a significant BLAST hit (E-value < 0.05) in another species
we considered that the two sequences were likely to share a common origin",
then confirm the region is syntenic - which establishes that THE DNA IS PRESENT
in the relatives. What is absent elsewhere is a detectable homologous
TRANSCRIPT, which is their own unit throughout.

No mutation is identified for AUA1. There is no ancestral reconstruction, and
nothing showing that substitutions built its start codon or cleared its stops.
And the sequence was not functionless: AUA1 "partially overlaps the gene WWM1",
whose product "interacts with a caspase-related protease that regulates
oxidative stress induced apoptosis". Those nucleotides were held in place by
selection for WWM1.

Their own coding metric points the same way. CIPHER scores codon usage bias of a
putatively coding sequence against non-coding sequence. Conserved genes have a
median of 0.23; de novo ORFs have a median of 0.06 with a lower quartile of
-0.01. By the standard measure of looking like protein-coding DNA, these barely
separate from non-coding sequence.

There is also a detection problem the study does not separate out. These were
found precisely because the authors used deep transcriptomics instead of
surveying annotated open reading frames, so some unknown share of the 213 is
newly DETECTED rather than newly ARISEN. Nothing here distinguishes the two.

So AUA1 is a switch, not a construction: a stretch of DNA that was already
present and already maintained for the gene on the other strand is now
transcribed and translated and does something. It is entered on devolve.py at
REDEPLOY, not NEW_PART, and the note there says that even REDEPLOY is generous.

WHAT WOULD EARN THE NEW_PART RUNG, stated so the bar is not moved later: an
ancestral sequence reconstruction showing the open reading frame absent in the
ancestor, together with the substitutions that produced it. Yona 2018 still
clears that bar, because there the starting sequences were random and the steps
were tracked, so the direction form of the claim remains refuted by that case
and not by this one.

MINE, AND MARKED AS MINE, in three parts.

First, the raw material was not free sequence. The commonest form of de novo
birth found here is on the opposite strand of a gene that already exists and is
already maintained by selection for its own product. The protein is new; the DNA
was already there, already transcribed in the neighbourhood, and already held in
place for another purpose. That is a narrower claim than "new genes arise from
non-coding DNA", and it is the authors' own emphasis.

Second, and this is the part that leaves the original question open: 213 is a
count of OUTCOMES, not of ROUTES. It says how many de novo transcripts a lineage
ended up with over 20 million years. It does not say how many distinct stretches
of sequence could have produced a working transcript, which is the k that
waiting.py's divisor needs. Counting what happened is not counting what could
have happened, and no paper read here does the second for origination.

Third, the ceiling is untouched. Nothing here is a part that must interface with
existing parts to work. AUA1 regulates a transport process; it is not reported
as a component of any multi-part machine, and no assembly of new parts into a
new machine appears in this study or its references as read. devolve.py's top
rung stays empty.
"""

import collections

STUDY = 'Blevins et al. 2021, Nat Commun, PMC7841160'
SPECIES = 'Saccharomyces cerevisiae'
SPECIES_COMPARED = 11
WINDOW_MYR = 20.0

TRANSCRIBED = 213
TRANSLATED = 97
PROTEINS = 123
WELL_EXPRESSED_GENES = 4873
ALL_EXPRESSED_GENES = 6986
TRANSCRIBED_NO_CUTOFF = 436
CANDIDATES_CUT_BY_BLAST = 1.0 / 3.0

AUA1_LENGTH_AA = 94
AUA1_OVERLAPS = 'WWM1'
CODING_SCORE_CONSERVED = 0.23
CODING_SCORE_DE_NOVO = 0.06
CODING_SCORE_DE_NOVO_LOWER_QUARTILE = -0.01
HOMOLOGY_CUTOFF = 0.05

# BSC4, put to the stated bar on 2026-12-26. Primary: Cai, Zhao, Jiang and Wang
# 2008, "De novo origination of a new protein-coding gene in Saccharomyces
# cerevisiae", Genetics 179:487-496, PMC2390625, read at source from the PMC
# article page. Challenge: Bozorgmehr 2024, Mol Genet Genomics 299:6,
# doi 10.1007/s00438-023-02090-6, preprint read in full; no published reply found.
BSC4_PRIMARY = 'Cai et al. 2008, Genetics 179:487-496, PMC2390625'
BSC4_CHALLENGE = 'Bozorgmehr 2024, Mol Genet Genomics 299:6'
BSC4_LENGTH_AA = 132
BSC4_SYNTHETIC_LETHAL_WITH = ('DUN1', 'RPN4')

# The bar from what_would_earn_the_new_part_rung(), split into its two halves so
# a candidate can be scored on each rather than waved through or dismissed whole.
ORF_ABSENT = 'the open reading frame is absent in the ancestor'
SUBSTITUTIONS_NAMED = 'the substitutions that produced it are identified'
BAR = (ORF_ABSENT, SUBSTITUTIONS_NAMED)
MIN3_LENGTH_AA = 28
UNKNOWN_FUNCTION_RANGE_AA = (35, 88)

OUTCOMES = 'how many new genes a lineage ended up with'
ROUTES = 'how many stretches of sequence could have produced one'
QUANTITIES = (OUTCOMES, ROUTES)

Stage = collections.namedtuple('Stage', 'stage count evidence')

FUNNEL = (
    Stage('transcribed', TRANSCRIBED,
          'deep transcriptomics plus synteny across eleven species, no homologues '
          'beyond S. mikatae'),
    Stage('translated', TRANSLATED,
          'ribosome profiling with three-nucleotide periodicity and homogeneity'),
    Stage('characterised', 1,
          'AUA1, by mRNA inactivation; the one case in this paper with an experiment'),
)


def funnel():
    """Transcribed, translated, characterised. The first number is the quoted one."""
    return FUNNEL


def attrition():
    """What fraction of transcribed de novo genes have evidence of translation."""
    return TRANSLATED / TRANSCRIBED


def fraction_of_expressed_genes(strict=True):
    """Their own two figures: 4.4% with the expression cut-off, 6.2% without."""
    if strict:
        return TRANSCRIBED / WELL_EXPRESSED_GENES
    return TRANSCRIBED_NO_CUTOFF / ALL_EXPRESSED_GENES


def birth_rate_per_million_years():
    """Transcripts per million years, in one lineage. A rate of outcomes."""
    return TRANSCRIBED / WINDOW_MYR


def raw_material_was_not_free_sequence():
    """Their finding: de novo transcripts sit antisense to genes already present."""
    return True, ('strongly enriched in transcripts overlapping other genes in antisense '
                  'configuration; a large fraction are likely to co-evolve with already '
                  'existing genes')


def a_new_part_with_an_experiment():
    """AUA1: length, what the experiment showed, and what it overlaps."""
    return AUA1_LENGTH_AA, ('mRNA inactivation experiments indicate that this gene regulates '
                            'the transport of amino acids across the plasma membrane'), \
        'partially overlaps another gene on the opposite strand'


def construction_is_real_here():
    """CORRECTED. It does not clear the new-part rung, and here is why.

    Their de novo criterion is absence of detectable homology in a syntenic
    region, so the DNA was present in the relatives. No mutation is identified
    and no ancestral state is reconstructed.
    """
    return False


def de_novo_status_rests_on_absent_homology():
    """What their criterion actually establishes, and what it does not."""
    return HOMOLOGY_CUTOFF, ('no BLAST hit against other yeast transcriptomes, in a region '
                             'confirmed syntenic, so the DNA is present in the relatives and '
                             'what is absent elsewhere is a detectable transcript')


def no_mutation_was_identified():
    """No ancestral reconstruction, no substitutions shown to build the ORF."""
    return True


def the_sequence_was_already_under_selection():
    """AUA1 overlaps a gene whose product has a characterised role."""
    return AUA1_OVERLAPS, ('its product "interacts with a caspase-related protease that '
                           'regulates oxidative stress induced apoptosis", so those '
                           'nucleotides were maintained for that gene')


def de_novo_orfs_barely_look_coding():
    """Their own CIPHER codon-usage metric: conserved, de novo, de novo lower quartile."""
    return (CODING_SCORE_CONSERVED, CODING_SCORE_DE_NOVO,
            CODING_SCORE_DE_NOVO_LOWER_QUARTILE)


def newly_detected_is_not_separated_from_newly_arisen():
    """A detection problem the study does not resolve."""
    return True, ('these were found by deep transcriptomics rather than by surveying '
                  'annotated ORFs, so an unknown share of the 213 is newly detected '
                  'rather than newly arisen')


def bar_components():
    """The two halves of the bar, so a candidate is scored on each."""
    return BAR


def bsc4_scorecard():
    """BSC4 against each half of the bar, with what the primary actually shows."""
    return collections.OrderedDict((
        (ORF_ABSENT, (True,
                      'established by genome comparison, not by a transcript search: '
                      '"there is no homologous ORF in all the sequenced genomes of other '
                      'fungal species, including its closely related species such as '
                      'S. paradoxus and S. mikatae". Stronger evidence than AUA1 has.')),
        (SUBSTITUTIONS_NAMED, (False,
                               'the paper proposes a scenario and does not enumerate the '
                               'changes. Its support is "population genetics, expression, '
                               'proteomics, and synthetic lethal data", none of which is an '
                               'ancestral reconstruction.')),
    ))


def bsc4_clears_the_bar():
    """Half of it. Recorded as half rather than rounded either way."""
    card = bsc4_scorecard()
    met = sum(1 for passed, _ in card.values() if passed)
    return met == len(card), met, len(card)


def bsc4_ancestor_was_already_transcribed():
    """The authors' own conclusion, which is why this is not construction from inert DNA."""
    return True, ('"Because the corresponding noncoding sequences in S. paradoxus, '
                  'S. mikatae, and S. bayanus also transcribe, we propose that a new de novo '
                  'protein-coding gene may have evolved from a previously expressed '
                  'noncoding sequence."')


def bsc4_challenge_is_weak_on_this_gene():
    """Fairness cuts both ways: the published challenge is poor on BSC4 specifically.

    Bozorgmehr proposes Vps38 as an ancestor but concedes the BLAST hits were
    "none ... better than the threshold for significance", that the alignment is
    out of position since "the N-terminus of the former corresponds to most of
    the latter's C-terminus", and that "By itself, this finding contradicts the
    assumption made about align-ability", rescuing it by invoking gene fission.
    He also grants that "The gene has no homolog in any fungal species,
    supporting its de novo status". So BSC4 is contested, not refuted.
    """
    return True, 'contested, not refuted; no published reply to the challenge was found'


def bsc4_rung_is_unresolved():
    """Whether BSC4 would even be a part rather than a site, if it were verified.

    Its only interaction evidence is synthetic lethality with DUN1 or RPN4
    (Pan et al. 2006, second hand through the primary). That is a pathway
    interaction, not a demonstrated complementarity to a specific surface, so
    devolve.py's COMPLEMENTARITY_TEST cannot be applied to it either way.
    """
    return BSC4_SYNTHETIC_LETHAL_WITH, ('synthetic lethality is a pathway interaction and '
                                        'does not establish that anything must dock')


def what_would_earn_the_new_part_rung():
    """The bar, stated so it cannot be moved later."""
    return ('an ancestral sequence reconstruction showing the open reading frame absent '
            'in the ancestor, together with the substitutions that produced it')


def outcomes_are_not_routes():
    """MINE. 213 counts what happened, not how many ways it could have happened.

    waiting.py's divisor needs the second. No paper read here reports it for
    origination, so the open question this module went looking for stays open.
    """
    return OUTCOMES, ROUTES, 'no paper read here reports the second for origination'


def interfaces_are_untouched():
    """Nothing here is a part that must fit existing parts to work."""
    return True, ('AUA1 regulates a transport process and is not reported as a component '
                  'of any multi-part machine; devolve.py\'s top rung stays empty')


def _print_why_the_rung_is_not_cleared():
    """The correction, kept out of main to hold its local count down."""
    print(f'Does this clear the new-part rung: {construction_is_real_here()}')
    cutoff, basis = de_novo_status_rests_on_absent_homology()
    print(f'  their criterion (E < {cutoff}): {basis}')
    overlaps, why = the_sequence_was_already_under_selection()
    print(f'  it overlaps {overlaps}, and {why}')
    conserved, de_novo, lower = de_novo_orfs_barely_look_coding()
    print(f'  coding score: conserved {conserved}, de novo {de_novo}, lower quartile {lower}')
    print(f'  to earn the rung: {what_would_earn_the_new_part_rung()}')


def main():
    """Print the funnel, the rate, and what the count is not."""
    print(f'De novo gene birth in {SPECIES}, {SPECIES_COMPARED} species compared ({STUDY})')
    print(f'Window: the past ~{WINDOW_MYR:.0f} million years')
    print()
    for stage in funnel():
        print(f'  {stage.stage:16} {stage.count:4d}   {stage.evidence}')
    print(f'  translated fraction: {attrition():.0%}')
    print()
    print(f'Share of expressed genes: {fraction_of_expressed_genes():.1%} with their cut-off, '
          f'{fraction_of_expressed_genes(strict=False):.1%} without')
    print(f'Rate of outcomes: {birth_rate_per_million_years():.1f} transcripts a million years')
    print()
    _, antisense = raw_material_was_not_free_sequence()
    print(f'Raw material: {antisense}')
    length, experiment, overlap = a_new_part_with_an_experiment()
    print(f'AUA1, {length} aa: {experiment}')
    print(f'  and it {overlap}')
    _print_why_the_rung_is_not_cleared()
    print()
    outcomes, routes, standing = outcomes_are_not_routes()
    print('MINE, not theirs:')
    print(f'  counted here: {outcomes}')
    print(f'  needed by waiting.py: {routes}')
    print(f'  {standing}')
    _, ceiling = interfaces_are_untouched()
    print(f'  {ceiling}')


if __name__ == '__main__':
    main()
