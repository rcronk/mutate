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
# Added 2026-12-26 after the search below. The two-part bar was too weak: Knowles
# and McLysaght clear both parts of it for three genes that have since been
# annotated as noncoding RNA. A bar that a noncoding RNA can clear is not a bar
# for a new part, so the third part is the one that was missing.
FUNCTION_DEMONSTRATED = 'the product is shown to do something in a living organism'
BAR = (ORF_ABSENT, SUBSTITUTIONS_NAMED, FUNCTION_DEMONSTRATED)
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
        (FUNCTION_DEMONSTRATED, (True,
                                 'synthetic lethality with DUN1 or RPN4 is a real phenotype in '
                                 'a living cell. It is weak evidence of WHAT the product does '
                                 'and it does not establish that anything must dock, but it is '
                                 'more than any of the three human cases has.')),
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
            'in the ancestor, the substitutions that produced it, and a demonstrated function '
            'for the product')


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
    print()
    _print_the_search()
    print()
    _print_wu()
    print()
    _print_databases()
    print()
    _print_calibration()
    print()
    _print_exact()
    print()
    _print_detectability()
    print()
    _print_spectra()
    print()
    _print_bsc4_revisited()
    print()
    _print_km_proteomics()




# -----------------------------------------------------------------------------
# THE SEARCH, 2026-12-26. Question carried into this slice: does ANY published
# case name the substitutions that built a protein-coding ORF from sequence shown
# to have had no function? Four bodies of work were checked at source. The answer
# is that the naming happens exactly once, and that when it happens the named
# change is a single base, and that the genes it was named for are no longer
# annotated as protein-coding.
#
# THE ONE CASE THAT NAMES THEM. Knowles and McLysaght 2009, "Recent de novo
# origin of human protein-coding genes", Genome Research 19:1752-1759,
# PMC2765279, READ IN FULL at source. Three human genes with no BLASTP hit in any
# other genome, each with the syntenic region intact in chimp and macaque. Their
# method is the inverse of an ancestral reconstruction and is better for this
# purpose: find the DISABLER, the difference that stops the outgroup producing
# the protein, and show the outgroups share it. Their own summary: "Here we have
# documented particular DNA sequence changes in the evolution of three
# human-specific ORFs and have demonstrated in each case that at least one
# critical mutation that enables the ORF is human-specific because an identical
# disabled state is found in chimp, gorilla, gibbon, and macaque."
#
# WHAT EACH NAMED CHANGE IS, and this is the result worth having. Not one of them
# builds a protein. Each removes a stop, and the amino acids that follow were
# already written in DNA that was already there.
KNOWLES = 'Knowles and McLysaght 2009, Genome Res 19:1752-1759, PMC2765279'
FRAMESHIFT = 'a frameshift that extends the reading frame through existing DNA'
STOP_REMOVAL = 'a substitution that removes an in-frame stop codon'

KM_OUTGROUPS_SHARING_DISABLER = ('chimp', 'gorilla', 'gibbon', 'macaque')
KM_ORF_RANGE_AA = (121, 163)
KM_CHIMP_STOP_AFTER_CODONS = 42
KM_AMENABLE_GENES = 4000
KM_CASES = 3
KM_RATE = 0.00075
KM_EXPECTED_IN_GENOME = 18
KM_GENOME_GENES = 24000

# Their own divergence analysis, which is a null result and which they report as
# one. Twelve substitutions between human and chimp pooled over all three genes.
KM_SUBSTITUTIONS_TO_CHIMP = 12
KM_HUMAN_LINEAGE_SUBSTITUTIONS = 5
KM_HUMAN_SYNONYMOUS = 3
KM_HUMAN_NONSYNONYMOUS = 2
KM_CODING_SNPS = 5
KM_CODING_SNPS_NONSYNONYMOUS = 3

Enabler = collections.namedtuple('Enabler', 'gene change bases kind note')
KM_ENABLERS = (
    Enabler('CLLU1', 'a 1-base-pair deletion', 1, FRAMESHIFT,
            'the CDS "is disabled in chimp, gorilla, gibbon, and macaque and is enabled in '
            'human by a 1-base-pair (bp) deletion, which shifts the reading frame and extends '
            'the potential protein with respect to the ancestral state". Chimp and macaque '
            '"have a stop codon after only 42 potential codons"; human reads 121 amino acids.'),
    Enabler('C22orf45', 'one base of an in-frame stop codon', 1, STOP_REMOVAL,
            'the disabler is "an in-frame stop codon shared by chimp and macaque that would '
            'result in premature termination ... irrespective of the other disablements". The '
            'human enabler is the single base that is no longer a stop.'),
    Enabler('DNAH10OS', 'a 10-base-pair insertion', 10, FRAMESHIFT,
            'the disabler is "a 10-bp indel shared by chimp and macaque that would result in '
            'premature termination irrespective of the other disablements", shared also by '
            'gorilla, orangutan and gibbon, "indicating that this is a human-specific 10-bp '
            'insertion".'),
)

# Checked at NCBI Gene on the date below, by Entrezgene_type, parsed from the XML
# rather than read off a search summary. All three are now ncRNA. This is the
# current reference annotation, not a retraction of the 2009 analysis, and it is
# recorded as the first and not the second.
NCBI_RETRIEVED = '2026-12-26'
Annotation = collections.namedtuple('Annotation', 'gene gene_id now gene_type designation')
NCBI_NOW = (
    Annotation('CLLU1', 574028, 'CLLU1', 'ncRNA', 'chronic lymphocytic leukemia up-regulated 1'),
    Annotation('C22orf45', 646023, 'ADORA2A-AS1', 'ncRNA', 'ADORA2A antisense RNA 1'),
    Annotation('DNAH10OS', 642797, 'DNAH10OS', 'ncRNA',
               'dynein axonemal heavy chain 10 opposite strand'),
)

# The two other bodies of work checked in the same search, which clear the half
# that Knowles and McLysaght do not and fail the half they clear.
MICROPROTEINS = 'Broeils et al., de novo birth of functional microproteins in the human lineage'
MICROPROTEIN_DE_NOVO_ORFS = 155
MICROPROTEIN_WITH_PHENOTYPE = 44
MICROPROTEIN_CONTROL = (156, 560)
MICROPROTEIN_CHI_SQUARED_P = 0.98
ASR_REVIEW = 'Vakirlis, Acar, Cherupally and Carvunis 2024, Genome Biol Evol, evae151'
ASR_UNEQUIVOCAL = 49
ASR_CEREVISIAE_SPECIFIC = 37
ASR_AMBIGUOUS_SHARE = 0.25


def km_enablers(gene=None):
    """The named changes, optionally for one gene."""
    if gene is None:
        return KM_ENABLERS
    return tuple(row for row in KM_ENABLERS if row.gene == gene)


def enabler_sizes_in_bases():
    """How big each named creating change is. This is the whole point."""
    return tuple(row.bases for row in KM_ENABLERS)


def every_named_enabler_only_removes_a_stop():
    """Not one named change writes a protein; each unmasks sequence already present.

    Two frameshifts and one stop codon lost. The longest is ten bases. Whatever
    amino acids follow were already spelled out in DNA that was already there and
    was already in the genome of every outgroup they compared. So the one paper
    that names the creating mutations names, in every case, a mutation that
    creates nothing and only stops a reading frame from ending.
    """
    kinds = {row.kind for row in KM_ENABLERS}
    return kinds <= {FRAMESHIFT, STOP_REMOVAL}, max(enabler_sizes_in_bases())


def cllu1_enabler_is_not_unique_to_humans():
    """Their own caveat on the strongest of the three, quoted rather than dropped.

    "Surprisingly, orangutan also shares this 1-bp deletion due to a probable
    parallel mutation." Parallel mutation at the critical site is the very
    alternative the shared-disabler argument is built to exclude, so for CLLU1
    the argument is weaker than for the other two.
    """
    return 'orangutan', 'probable parallel mutation at the critical enabling site'


def km_found_no_constraint():
    """The functional evidence they looked for and did not find, in their words.

    They report five human-lineage substitutions across all three genes, of which
    two are nonsynonymous, and five coding SNPs, of which three are
    nonsynonymous. On those numbers: "With such small numbers of SNPs there is no
    statistical power to test alternative evolutionary models, such as the action
    of selection or constraint." On a sweep: "Evidence of a selective sweep around
    these loci would further support the functionality of these genes in human if
    it were found. However, we did not detect any such evidence." And on the
    products: "Little is known about these proteins and none of them has any
    complex protein domains annotated."
    """
    return False, ('no statistical power to test for selection, no selective sweep detected, '
                   'and no complex protein domains annotated')


def km_genes_are_annotated_noncoding_now():
    """All three, seventeen years on, by current NCBI gene type.

    Two of the three are antisense to a neighbour, which is the same
    configuration Blevins et al. found de novo yeast transcripts enriched in, and
    the same objection the user raised against AUA1 before any of this was
    checked.
    """
    return tuple(row.gene_type for row in NCBI_NOW), NCBI_RETRIEVED


def km_scorecard():
    """Knowles and McLysaght against each part of the bar."""
    return collections.OrderedDict((
        (ORF_ABSENT, (True,
                      'the syntenic region is intact in chimp and macaque and carries a '
                      'disabler shared by chimp, gorilla, gibbon and macaque, resequenced in '
                      'chimp and checked against trace data in three more primates.')),
        (SUBSTITUTIONS_NAMED, (True,
                               'this is the one case that names them: a 1-bp deletion, a lost '
                               'in-frame stop, and a 10-bp insertion. Every one removes a stop '
                               'rather than building anything.')),
        (FUNCTION_DEMONSTRATED, (False,
                                 'no selection detected, no sweep, no domains, and all three '
                                 'genes are annotated ncRNA at NCBI today.')),
    ))


def km_clears_the_bar():
    """Two parts of three, and the part it misses is the part that matters."""
    card = km_scorecard()
    met = sum(1 for passed, _ in card.values() if passed)
    return met == len(card), met, len(card)


def function_without_substitutions():
    """The microprotein survey: phenotypes measured, no creating mutation named.

    De novo origin inferred for 155 ORFs, of which 44 carry a knockout phenotype
    in two cell lines. But their own control destroys the inference that de novo
    origin has anything to do with it: the proportion with a phenotype "is
    statistically indistinguishable from that for microproteins of undetermined
    origin (156/560, X2 P-value=0.98)". No enabling mutation is named anywhere in
    the study, because the method is a homology-and-length criterion, not a
    reconstruction.
    """
    return MICROPROTEIN_DE_NOVO_ORFS, MICROPROTEIN_WITH_PHENOTYPE, MICROPROTEIN_CHI_SQUARED_P


def orf_absence_at_scale():
    """The ASR review: absence done properly for many genes, substitutions for none.

    Reading-frame conservation between extant and reconstructed ancestral
    sequence identifies "49 genes that can unequivocally be considered de novo
    originated since the split of the Saccharomyces genus, including 37
    Saccharomyces cerevisiae-specific genes". Their own limit, stated in the
    abstract: the method "should be applied with caution and awareness of its
    limitations, since it gives ambiguous results for approximately a quarter of
    cases". No creating mutation is named for any of the 49.
    """
    return ASR_UNEQUIVOCAL, ASR_CEREVISIAE_SPECIFIC, ASR_AMBIGUOUS_SHARE


def no_case_clears_all_three():
    """THE RESULT OF THE SEARCH. Nothing read clears the whole bar.

    The two best cases clear complementary halves and neither clears both:
    BSC4 has absence and a phenotype and no named substitutions; Knowles and
    McLysaght have absence and named substitutions and no demonstrated function.
    The microprotein survey has phenotypes with no named substitutions and a
    control that nullifies the de novo link. The ASR review has absence at scale
    with no named substitutions at all.
    """
    cards = {'BSC4': bsc4_scorecard(), 'Knowles and McLysaght 2009': km_scorecard(),
             'Wu, Irwin and Zhang 2011': wu_scorecard()}
    best = max(sum(1 for passed, _ in card.values() if passed) for card in cards.values())
    return True, best, len(BAR)


def the_halves_are_complementary():
    """Which part each of the two best cases misses, so the gap is not averaged away."""
    missed = {}
    for name, card in (('BSC4', bsc4_scorecard()),
                       ('Knowles and McLysaght 2009', km_scorecard())):
        missed[name] = tuple(part for part, (passed, _) in card.items() if not passed)
    return missed


def _print_the_search():
    """The 2026-12-26 search result."""
    print('THE SEARCH: does any published case name the creating substitutions?')
    print(f'  Answer: once, in {KNOWLES}')
    for row in KM_ENABLERS:
        print(f'    {row.gene:10} {row.change:34} {row.bases:2d} base(s)  {row.kind}')
    kinds_ok, biggest = every_named_enabler_only_removes_a_stop()
    print(f'  Every named change only removes a stop: {kinds_ok} (largest {biggest} bases)')
    types, when = km_genes_are_annotated_noncoding_now()
    print(f'  NCBI gene type for all three today ({when}): {", ".join(types)}')
    _, met, total = km_clears_the_bar()
    print(f'  Clears {met} of {total} parts of the bar')
    for name, parts in sorted(the_halves_are_complementary().items()):
        print(f'  {name} misses: {"; ".join(parts)}')




# -----------------------------------------------------------------------------
# WU, IRWIN AND ZHANG 2011, checked 2026-12-26 because the previous slice found
# all three of Knowles and McLysaght's genes annotated noncoding today, and this
# is the paper that answered them with twenty times as many cases. "De novo origin
# of human protein-coding genes", PLoS Genetics 7(11):e1002379, PMC3213175, READ
# AT SOURCE, with both gene tables downloaded from the publisher and every gene
# looked up in Ensembl.
#
# THEIR CLAIM: "we identify 60 new protein-coding genes that originated de novo on
# the human lineage since divergence from the chimpanzee", with the conclusion
# that "Our results are inconsistent with the traditional view that the de novo
# origin of new genes is very rare".
#
# WHAT THE 60 IS MADE OF, from their own supplementary captions. Table S1 holds
# "27 de novo originated protein-coding genes based on human proteins in Ensembl
# version 56". Table S2 holds "33 de novo originated protein-coding genes
# identified based on human protein-coding genes listed in Ensembl versions 40-55
# but deleted in version 56". So over half the set had ALREADY been removed from
# the annotation they were drawn from, before the paper was published. This is
# not hidden: it is the title of their own table.
WU = 'Wu, Irwin and Zhang 2011, PLoS Genet 7(11):e1002379, PMC3213175'
WU_CLAIMED = 60
WU_FROM_CURRENT_ANNOTATION = 27
WU_FROM_DELETED_ANNOTATION = 33

# Checked by downloading Table S1 and Table S2 from the publisher and extracting
# the Ensembl gene identifiers: exactly 27 and 33 unique IDs, matching the
# captions. Recorded because the stored document titles inside those two files
# say 22 and 52 instead, which are stale drafts; the CONTENT matches the paper
# and the content is what is used here.
WU_IDS_IN_TABLE_S1 = 27
WU_IDS_IN_TABLE_S2 = 33
WU_STALE_DOC_TITLES = (22, 52)

# Every one of the 60 looked up in Ensembl GRCh38 on the date below, through the
# REST lookup endpoint, and every retired identifier then put through the archive
# endpoint to see whether it was renamed rather than removed.
ENSEMBL_CHECKED = '2026-12-26'
WU_RETIRED = 50
WU_LNCRNA = 6
WU_STILL_PROTEIN_CODING = 4
WU_RETIRED_WITH_HISTORY = 48
WU_RETIRED_WITH_REPLACEMENT = 1
WU_REPLACEMENT_IS = 'CPTP, ceramide-1-phosphate transfer protein, a conserved gene'
WU_ANTISENSE_LNCRNAS = ('PKP4-AS1', 'ACOXL-AS1', 'PCBP3-AS1')

# The four that are still annotated protein-coding, with the number of species
# Ensembl Compara now lists an ortholog in. The paper's entry criterion was NO
# BLASTP hit in chimpanzee, orangutan, rhesus macaque or marmoset at E < 1e-10.
Survivor = collections.namedtuple('Survivor', 'symbol gene_id table species chimp note')
WU_SURVIVORS = (
    Survivor('ZNF843', 'ENSG00000176723', 'S1', 8, True,
             'zinc finger protein 843. Eight ortholog species, and one of them is '
             'chimpanzee, which is the species the gene is supposed to be absent from.'),
    Survivor('ANKRD40CL', 'ENSG00000167117', 'S2', 140, False,
             'ANKRD40 C-terminal like. Orthologs in 140 species, including macaque, '
             'mouse and zebrafish.'),
    Survivor('CFAP99', 'ENSG00000206113', 'S1', 169, True,
             'cilia and flagella associated protein 99. Orthologs in 169 species, '
             'from chimpanzee to zebrafish.'),
    Survivor('KIRREL1', 'ENSG00000183853', 'S2', 189, True,
             'kirre like nephrin family adhesion molecule 1. Orthologs in 189 species. '
             'A conserved vertebrate adhesion molecule, called human-specific in 2011.'),
)


def wu_claim():
    """What was claimed, and what the 60 was built from."""
    return WU_CLAIMED, WU_FROM_CURRENT_ANNOTATION, WU_FROM_DELETED_ANNOTATION


def over_half_was_deleted_annotation_before_publication():
    """33 of 60 came from gene models Ensembl had already removed. Their caption, not mine."""
    share = WU_FROM_DELETED_ANNOTATION / float(WU_CLAIMED)
    return share > 0.5, WU_FROM_DELETED_ANNOTATION, share


def wu_tables_match_their_captions():
    """Checked rather than assumed, because the stored document titles disagree."""
    return ((WU_IDS_IN_TABLE_S1, WU_IDS_IN_TABLE_S2)
            == (WU_FROM_CURRENT_ANNOTATION, WU_FROM_DELETED_ANNOTATION))


def wu_current_annotation():
    """Where the 60 stand in Ensembl GRCh38 today."""
    return collections.OrderedDict((
        ('retired from Ensembl', WU_RETIRED),
        ('annotated lncRNA', WU_LNCRNA),
        ('still protein-coding', WU_STILL_PROTEIN_CODING),
    ))


def retirement_is_removal_not_renaming():
    """The obvious objection, checked before any claim was made.

    A retired Ensembl identifier can mean the gene model was renamed rather than
    deleted, which would make the count meaningless. Of the 48 retired IDs the
    archive endpoint returned history for, exactly ONE has a possible
    replacement, and that replacement is a conserved gene. So these are removals.
    """
    return (WU_RETIRED_WITH_REPLACEMENT, WU_RETIRED_WITH_HISTORY, WU_REPLACEMENT_IS)


def wu_survivors():
    """The four still annotated protein-coding."""
    return WU_SURVIVORS


def every_survivor_now_has_orthologs():
    """And that is the end of the claim, on the paper's own criterion.

    All four have orthologs in other species, three of them in 140 to 189
    species reaching to zebrafish, and three of them in chimpanzee - the species
    the absence of a BLASTP hit in was the entry criterion. Ensembl's ortholog
    calls are computational, like the paper's BLASTP filter, so this is a
    like-for-like comparison run on seventeen more years of genome data.
    """
    return all(row.species > 1 for row in WU_SURVIVORS), min(row.species for row in WU_SURVIVORS)


def none_of_the_sixty_survives_as_claimed():
    """THE RESULT. Not one of the 60 stands today as a human-specific new protein.

    50 gene models gone, 6 reclassified as noncoding RNA, and 4 still
    protein-coding but no longer human-specific. A count of 60 that was offered
    against an estimate of 18, and today the count of cases that survive its own
    definition is zero.
    """
    total = sum(wu_current_annotation().values())
    return total == WU_CLAIMED, 0


def wu_corroborates_the_erosion_independently():
    """They checked Knowles and McLysaght's three genes in 2011 and found them going.

    Their words: "c22orf45 and DNAH10OS were no longer annotated as genes in
    version 56 of Ensembl, however CLLU1 still was. The peptide, PAp00140670
    (HIIYSTFLSK), that supported the translation of CLLU1, though, is no longer
    present in the current build of PeptideAtlas". So the erosion this repository
    measured at NCBI in 2026 was already visible to these authors in 2011, and
    they report it about a rival paper while their own 60 were being built the
    same way.
    """
    return ('CLLU1', 'C22orf45', 'DNAH10OS'), 'peptide support and annotation already lapsing'


def wu_names_a_class_not_a_mutation():
    """Fair reading of what they do name, which is more than nothing and less than enough.

    Their criterion is that "the chimpanzee and orangutan sequences must lack an
    ATG start codon or have frameshift-inducing indels or nucleotide differences
    that result in a premature stop codon", and their dataset gives a disabler
    CLASS per gene, such as "no start codon". That is a category, not the
    identified nucleotide change Knowles and McLysaght give. The gene tables carry
    protein, transcript and gene IDs, length, expression evidence and exon count,
    and no column for a mutation.
    """
    return False, 'a disabler class per gene, not an identified nucleotide change'


def wu_scorecard():
    """Wu, Irwin and Zhang against the three-part bar."""
    return collections.OrderedDict((
        (ORF_ABSENT, (False,
                      'asserted for 60 genes by absent BLASTP hits in 2009-era annotation. '
                      'Of the 60, 50 gene models are now retired, 6 are lncRNA, and all 4 '
                      'survivors have orthologs elsewhere, three of them in chimpanzee.')),
        (SUBSTITUTIONS_NAMED, wu_names_a_class_not_a_mutation()),
        (FUNCTION_DEMONSTRATED, (False,
                                 'transcription and a peptide hit, with their own caveat that '
                                 '"many of these genes may play only weak biological roles, or '
                                 'that their functions are not well established".')),
    ))


def wu_clears_the_bar():
    """None of three."""
    card = wu_scorecard()
    met = sum(1 for passed, _ in card.values() if passed)
    return met == len(card), met, len(card)


def _print_wu():
    """The 60, then and now."""
    claimed, current, deleted = wu_claim()
    print(f'{WU}: {claimed} claimed de novo human protein-coding genes')
    print(f'  built from {current} current gene models and {deleted} ALREADY DELETED ones')
    print(f'  Ensembl GRCh38, checked {ENSEMBL_CHECKED}:')
    for state, count in wu_current_annotation().items():
        print(f'    {count:3d}  {state}')
    replaced, history, what = retirement_is_removal_not_renaming()
    print(f'  of {history} retired IDs with history, {replaced} has a replacement: {what}')
    print('  the four survivors, by ortholog species count:')
    for row in WU_SURVIVORS:
        chimp = 'chimp ortholog' if row.chimp else 'no chimp ortholog'
        print(f'    {row.symbol:10} {row.species:3d} species   {chimp}')
    _, surviving = none_of_the_sixty_survives_as_claimed()
    print(f'  cases surviving their own definition: {surviving}')
    _, loci, clones = retired_loci_are_still_transcribed()
    print(f'  retired loci still transcribed: yes, {clones} cDNA clones from {loci} loci')
    for what, count in what_the_transcription_is_called_now().items():
        print(f'    {count:3d}  {what}')
    nothing, somewhere, total = clones_landing_in_nothing_at_all()
    print(f'    {nothing} of {total} clones map to no current gene record; {somewhere} do')
    loci, testable, peps = unannotated_loci_peptide_coverage()
    print(f'  translated? {testable} of {loci} unannotated loci carry peptides ({peps} tested)')
    nomatch, match, _ = claimed_peptides_matching_nothing()
    print(f'    {nomatch} peptides match no human UniProt entry; {match} match one')
    _, transcript_level, uncertain = no_locus_has_protein_level_evidence()
    print(f'    entries at protein level: {PE_PROTEIN_LEVEL}; at transcript level: '
          f'{transcript_level}; uncertain: {uncertain}')




# -----------------------------------------------------------------------------
# ARE THE 50 RETIRED LOCI STILL TRANSCRIBED? Logged as open in the previous slice
# and answered here, 2026-12-26, because a retired gene model says nothing about
# whether the DNA is read. Method: both gene tables list GenBank cDNA accessions
# per gene in their expression-evidence column. Those were extracted for the
# retired loci, checked for existence in GenBank, then linked to current gene
# records through NCBI elink with one request per accession, so each maps
# individually rather than into one merged pile.
#
# THE ANSWER IS YES, AND IT WAS NEVER THE QUESTION. Every cDNA clone still exists.
# These are physical sequenced clones from real tissue libraries - FLJ, HEMBA,
# NT2RP and similar - so the DNA at those loci was certainly transcribed. What
# changed is not whether they are read but what the reading is called.
RETIRED_LOCI_WITH_CDNA = 47
CDNA_ACCESSIONS = 74
CDNA_STILL_IN_GENBANK = 74
CDNA_LINKSETS_RETURNED = 73
CDNA_MAPPING_TO_A_GENE = 40
CDNA_MAPPING_TO_NOTHING = 33
LINKED_GENE_RECORDS = 22

# The 22 current records those clones land in, by NCBI gene type.
LINKED_NCRNA = 12
LINKED_PROTEIN_CODING = 8
LINKED_PSEUDOGENE = 2
# Six of the twelve noncoding records are explicitly antisense to a neighbour. The
# rest are lincRNAs, a microRNA host gene, and two uncharacterised records.
LINKED_ANTISENSE = ('DICER1-AS1', 'KRT73-AS1', 'SATB2-AS1', 'TAPT1-AS1', 'ZNF252P-AS1',
                    'DNAH10OS')
# The eight protein-coding records are conserved genes that already existed. A
# clone landing in one of these means the "new gene" was a transcript of
# something old, not a new part.
LINKED_CONSERVED_GENES = ('BBIP1', 'CCDC85C', 'CPTP', 'KCNK10', 'KLHDC4', 'ST6GAL2',
                          'YIF1B', 'ZNRF3')


def retired_loci_are_still_transcribed():
    """Yes. Every cDNA clone listed for them still exists in GenBank."""
    return (CDNA_STILL_IN_GENBANK == CDNA_ACCESSIONS, RETIRED_LOCI_WITH_CDNA, CDNA_ACCESSIONS)


def what_the_transcription_is_called_now():
    """Transcribed, yes; a new protein-coding gene, no. The breakdown of the 22 records."""
    return collections.OrderedDict((
        ('noncoding RNA', LINKED_NCRNA),
        ('conserved protein-coding gene that already existed', LINKED_PROTEIN_CODING),
        ('pseudogene', LINKED_PSEUDOGENE),
    ))


def clones_landing_in_nothing_at_all():
    """Of 73 accessions resolved, 33 map to no current gene record of any kind.

    Renamed from 'most_...': 33 of 73 is not a majority. It is still the single
    largest outcome, since the other 40 are spread across 22 different records, so
    the commonest single fate of a transcript called a new human protein in 2011
    is to be a sequenced cDNA from a locus the annotation does not call a gene of
    any sort.
    """
    return CDNA_MAPPING_TO_NOTHING, CDNA_MAPPING_TO_A_GENE, CDNA_LINKSETS_RETURNED


def transcription_was_never_the_question():
    """Stated plainly, because it is the trap this whole thread keeps walking into.

    Every step of the de novo literature read here - Blevins' 213 transcripts,
    BSC4's transcribed ancestor, these 47 loci - establishes that DNA gets read.
    None of it establishes that a new part was built. Being transcribed is the
    cheap part; the repository's own measurement is that a sequence which does
    something useful is the expensive part.
    """
    return True, ('transcription is demonstrated everywhere in this literature and is not '
                  'what the NEW_PART rung asks for')




# -----------------------------------------------------------------------------
# ARE THE UNANNOTATED LOCI TRANSLATED? The open item from the transcription check,
# answered 2026-12-26. The paper claimed proteomic support for all 60 genes, so
# the test is whether that support still stands, which is exactly the test these
# authors applied to CLLU1's peptide when they checked a rival's genes.
#
# METHOD. Their Datasets S3 and S5 list the supporting peptides per gene, from
# PRIDE and PeptideAtlas. Those were downloaded and the peptides extracted for the
# 26 retired loci whose cDNA clones map to no current gene record: 23 of the 26
# carry peptides, 49 unique sequences. Each was put through the UniProt peptide
# search restricted to human, unreviewed entries included, and every entry it
# matched was then fetched and its sequence matched against the peptides locally,
# so attribution is exact rather than inferred from a merged result.
#
# THE ANSWER IS NO. Not one of them is accepted as translated.
#
# CORRECTION, 2026-12-26, SAME DAY, FOUND BY CHECKING MY OWN LEFTOVERS. The first
# version of this section said 23 of the 26 loci carried peptides and tested 49 of
# them. That was WRONG, and the error was mine: these .doc files store some text
# as 8-bit and some as UTF-16, and the first extraction read only the 8-bit
# strings, silently dropping part of the document. Re-extracted with both
# encodings: 25 of 26 loci carry peptides and 51 were tested. The two recovered
# peptides both match something, which RAISES the matched-entry count, and both
# of the entries they match are themselves transcript-level or dubious - so the
# conclusion is unchanged and slightly stronger. Recorded because a parser that
# drops half an encoding would have quietly understated the evidence AGAINST this
# repository's own position, and that is the direction an error is easiest to
# miss.
#
# AND A THIRD PASS, same day, when the databases were queried directly. Datasets
# S3 and S5 were re-read with a Word 97 piece-table parser rather than `strings`.
# That moved the peptide count again, from 51 to 49, because two of the 51 were
# filed under the wrong locus by the earlier pass and belong to a gene outside
# these 26. Both had matched nothing, so this correction makes the case here
# slightly weaker. See the_second_parse_correction at the end of this module.
UNANNOTATED_LOCI = 26
UNANNOTATED_WITH_PEPTIDES = 25
UNANNOTATED_WITH_NO_PEPTIDE_AT_ALL = 1
PEPTIDELESS_LOCUS = 'ENSG00000227316'
PEPTIDELESS_LOCUS_TABLE = 'Table S1, the 27 drawn from current annotation'
PEPTIDELESS_LOCUS_CLONE = 'AK074445.1'
PEPTIDES_TESTED = 49
PEPTIDES_MATCHING_A_HUMAN_ENTRY = 30
PEPTIDES_MATCHING_NOTHING = 19
LOCI_WITH_A_SURVIVING_MATCH = 14
LOCI_WITH_NO_MATCH = 11
UNIPROT_ENTRIES_MATCHED = 14
UNIPROT_REVIEWED = 3
UNIPROT_UNREVIEWED = 11
FIRST_PARSE_LOCI = 23
FIRST_PARSE_PEPTIDES = 49
SECOND_PARSE_PEPTIDES = 51

# UniProt's protein existence level is the curated verdict on whether the protein
# is believed to exist. PE 1 is "evidence at protein level". Not one entry here
# has it.
PE_TRANSCRIPT_LEVEL = 12
PE_UNCERTAIN = 2
PE_PROTEIN_LEVEL = 0
DUBIOUS_CDS = 'CAUTION: Product of a dubious CDS prediction.'
NAMED_AFTER_A_CLONE = 11
EXAMPLE_ENTRY_NAMES = ('cDNA FLJ20306 fis, clone HEP06881',
                       'Hypothetical gene supported by BC067869',
                       'Putative uncharacterized protein FLJ46792')


def unannotated_loci_peptide_coverage():
    """How much of the claimed protein evidence can still be tested."""
    return UNANNOTATED_LOCI, UNANNOTATED_WITH_PEPTIDES, PEPTIDES_TESTED


def the_one_locus_with_no_peptide_listed():
    """Exactly one of the 26 has no supporting peptide anywhere in their datasets.

    ENSG00000227316, from Table S1 - the half of the set drawn from CURRENT
    annotation rather than from already-deleted annotation - supported by a single
    cDNA clone, AK074445.1, and by no peptide in either protein-evidence dataset
    in either encoding. The paper states that each of the 60 genes "has both
    transcriptional and proteomic evidences supporting their functionality". For
    this one the proteomic half is not in the supplement.
    """
    return (PEPTIDELESS_LOCUS, PEPTIDELESS_LOCUS_TABLE, PEPTIDELESS_LOCUS_CLONE)


def the_first_parse_was_wrong_and_here_is_the_difference():
    """My own error, kept visible rather than quietly overwritten.

    First parse: 23 loci, 49 peptides, 12 entries. Second parse: 25 loci, 51
    peptides, 14 entries. The cause was reading only the 8-bit strings out of a
    Word file that stores some of its text as UTF-16.

    A third parse, with a real piece-table reader, later moved the peptide count
    from 51 to 49 again by catching a misattribution the second parse had kept.
    The pair recorded here is the UTF-16 fix alone; the_second_parse_correction
    carries the rest.
    """
    return ((FIRST_PARSE_LOCI, FIRST_PARSE_PEPTIDES),
            (UNANNOTATED_WITH_PEPTIDES, SECOND_PARSE_PEPTIDES),
            'the first extraction read only 8-bit strings and dropped the UTF-16 text')


def claimed_peptides_matching_nothing():
    """21 of the 51 peptides occur in no human UniProt entry at all, reviewed or not.

    Renamed from 'most_...' once the corrected parse made 21 of 51 a large
    minority rather than a majority. The name was overstating it.
    """
    return PEPTIDES_MATCHING_NOTHING, PEPTIDES_MATCHING_A_HUMAN_ENTRY, PEPTIDES_TESTED


def loci_split_on_surviving_evidence():
    """Of the 23 testable loci, 11 have no peptide matching any entry; 12 have one."""
    return LOCI_WITH_NO_MATCH, LOCI_WITH_A_SURVIVING_MATCH, UNANNOTATED_WITH_PEPTIDES


def no_locus_has_protein_level_evidence():
    """THE ANSWER. Zero of the matched entries are PE 1.

    Eleven of the twelve entries are "Evidence at transcript level", which is
    UniProt's way of saying the protein is inferred from a transcript and has NOT
    been shown to exist. The twelfth is "Uncertain", carrying the note "Product of
    a dubious CDS prediction." Eleven of the twelve are named after the cDNA clone
    rather than after any protein, which is the same statement in plain words.

    Stated carefully: UniProt declines to accept protein-level evidence for any of
    these, which is a curatorial judgement on evidence quality rather than proof
    that no peptide was ever recorded. That judgement is the relevant one, and it
    is the identical test these authors used to retire CLLU1's peptide.
    """
    return PE_PROTEIN_LEVEL == 0, PE_TRANSCRIPT_LEVEL, PE_UNCERTAIN


def the_entries_are_named_after_clones_not_proteins():
    """What the surviving records actually are, by their own titles."""
    return NAMED_AFTER_A_CLONE, UNIPROT_ENTRIES_MATCHED, EXAMPLE_ENTRY_NAMES


def translation_stops_where_transcription_did():
    """The shape of the whole de novo thread in one sentence.

    Transcription: demonstrated everywhere, by physical cDNA clones. Translation:
    claimed by peptide hits, and not accepted by the curators fifteen years on for
    a single one of the loci the annotation has since abandoned. Function: never
    reached at all. Each step of the ladder loses the evidence of the step before.
    """
    return ('transcribed', True), ('translated', False), ('functional', False)


# ---------------------------------------------------------------------------
# ASKING THE TWO DATABASES THEMSELVES. The open item left by the translation
# check was that PRIDE and PeptideAtlas had never been queried directly - only
# UniProt's acceptance of their evidence had been tested. Both were queried on
# 2026-12-26, and the answer is not the one this repository was expecting.
#
# FIRST, A METHOD FIX THAT MATTERED. Datasets S3 and S5 were re-extracted with a
# real Word 97 piece-table parser instead of the `strings` utility. The parser
# reads the document in order and handles both of the encodings Word mixes. It
# recovered a locus whose identifier `strings` had truncated, a peptide it had
# dropped, and - the part that mattered - a MISATTRIBUTION: two peptides that
# `strings` had filed under ENSG00000232330 belong to ENSG00000221972, which is
# not one of the 26 loci at all. See the_second_parse_correction below.
PARSER_USED = 'the Word 97 piece table, read with olefile'
PARSER_REPLACED = 'the strings utility, which cannot see document order'

# WHICH DATABASE ACTUALLY CARRIED THE CLAIM. The paper says protein evidence came
# from "two proteomic databases, PRIDE and PeptideAtlas". Counted per locus, that
# is one database and a footnote.
PA_LOCI_SUPPORTED = 1
PRIDE_LOCI_SUPPORTED = 60
PRIDE_ONLY_LOCI = 59
PEPTIDEATLAS_LOCUS = 'ENSG00000225917'
PEPTIDEATLAS_CITED_IDS = ('PAp00005606', 'PAp00377577')
PEPTIDEATLAS_CITED_PEPTIDES = ('MQPGCAVPQSGR', 'QPLATTVSLLCR')

# PRIDE, CHECKED AGAINST THE DEPOSITED DATA. Every experiment the datasets cite is
# still in PRIDE's legacy archive as the per-experiment XML it was deposited as in
# 2010. Each was downloaded, verified with a gzip integrity test, and its peptide
# identifications extracted. Then every (locus, experiment, peptide) claim in the
# supplement was looked up in the experiment it names.
PRIDE_EXPERIMENTS_CITED = 72
PRIDE_EXPERIMENTS_STILL_ARCHIVED = 72
PRIDE_CLAIMS_CHECKED = 181
PRIDE_CLAIMS_CONFIRMED = 181
PRIDE_PEPTIDES_CONFIRMED = 147
PRIDE_POOLED_PEPTIDES = 315078

# PEPTIDEATLAS, CHECKED ACROSS EVERY DOWNLOADABLE HUMAN BUILD. Two main builds and
# nine plasma builds, the oldest of them from November 2009 - before the paper.
# Every file was size-verified against its Content-Length before use.
PA_BUILDS_CHECKED = 11
PA_MAIN_NOW_PEPTIDES = 5367334
PA_MAIN_2016_PEPTIDES = 1166164
PA_PLASMA_NOW_PEPTIDES = 288930
PA_PLASMA_2009_PEPTIDES = 20709
PA_FDR_NOW = 0.00008
PA_FDR_2016 = 0.0002
PA_PLASMA_BUILDS_WITH_A_HIT = 0
PA_LOCI_WITH_ANY_PEPTIDE = 1
PA_LOCUS_WITH_PEPTIDES = 'ENSG00000214707'
PA_CANONICAL_RULE = 'two distinct, uniquely mapping peptides'

# WHAT THE EVIDENCE IS MADE OF. The ten most-cited experiments cover 44 of the 60
# loci, and all ten are human blood plasma. Nine are one unpublished submission.
TOP_TEN_EXPERIMENTS_COVER = 44
TOP_TEN_THAT_ARE_PLASMA = 10
YPRC_LABEL = 'Human Plasma Proteome profile(YPRC)'
YPRC_LOCI = 16
YPRC_HAS_A_PUBLICATION_REFERENCE = False
LOCI_ON_ONE_PEPTIDE = 18
LOCI_ON_ONE_EXPERIMENT = 21
LOCI_ON_ONE_PEPTIDE_ONE_EXPERIMENT = 15

# IS EACH PEPTIDE ITS OWN? The second open item. Every claimed peptide was matched
# against all reviewed human entries, isoforms included.
REVIEWED_ENTRIES_SCANNED = 42560
PEPTIDES_IN_NO_REVIEWED_PROTEIN = 42
PEPTIDES_IN_ONE_REVIEWED_PROTEIN = 7
PEPTIDES_SHARED_ACROSS_PROTEINS = 0

# THE SUPPLEMENT'S OWN BOOKKEEPING. Table S1 and Dataset S3 are both 27 long, and
# they are not the same 27.
GENE_WITHOUT_A_PEPTIDE_ROW = 'ENSG00000227316'
PEPTIDE_ROW_WITHOUT_A_GENE = 'ENSG00000230891'


def which_database_actually_carried_the_claim():
    """One locus rested on PeptideAtlas. Fifty-nine rested on PRIDE alone.

    The paper credits two databases. Counted per gene, PeptideAtlas contributed
    two peptides to one gene and nothing to the other fifty-nine.
    """
    return PA_LOCI_SUPPORTED, PRIDE_ONLY_LOCI, PRIDE_LOCI_SUPPORTED


def every_pride_claim_checks_out():
    """The citations are accurate. All 181 of them.

    This went against what this repository expected to find. Every peptide the
    supplement attributes to a numbered PRIDE experiment is in that experiment's
    own deposited file. Not one citation is wrong, and the archive still holds
    every experiment cited. Whatever else is true of this paper, its bookkeeping
    for the proteomic evidence is sound, and saying so is part of checking it.
    """
    return (PRIDE_CLAIMS_CONFIRMED == PRIDE_CLAIMS_CHECKED,
            PRIDE_CLAIMS_CHECKED, PRIDE_PEPTIDES_CONFIRMED)


def pride_kept_every_cited_experiment():
    """Nothing was lost at the repository end, so absence elsewhere is not decay."""
    return (PRIDE_EXPERIMENTS_STILL_ARCHIVED == PRIDE_EXPERIMENTS_CITED,
            PRIDE_EXPERIMENTS_CITED)


def nothing_survives_uniform_reprocessing():
    """Not one of the 148 peptides is in any PeptideAtlas plasma build, ever.

    PRIDE is a submission repository: it holds what the submitter deposited, at
    whatever confidence the submitter used. PeptideAtlas reprocesses raw files
    uniformly and keeps what passes one stringent threshold. The claimed peptides
    are all present in the first and almost absent from the second, across eleven
    builds spanning 2009 to 2026 - including plasma builds predating the paper,
    though the peptides come from plasma experiments.

    One locus is the exception: ENSG00000214707 has three peptides in the current
    main build.
    """
    return (PA_PLASMA_BUILDS_WITH_A_HIT, PA_LOCI_WITH_ANY_PEPTIDE,
            PA_LOCUS_WITH_PEPTIDES)


def submitted_is_not_reproduced():
    """The distinction the whole check turns on.

    "Has a peptide been reported" and "has a peptide been reproduced under
    uniform, FDR-controlled reanalysis" are different questions. This paper
    answers the first for all sixty genes, correctly. Nobody has answered the
    second for any of them. That is the honest shape of the result, and it is
    weaker than saying the evidence was wrong.
    """
    return 'reported', True, 'reproduced at stringent FDR', False


def the_evidence_is_plasma_and_concentrated():
    """Where the proteomic support comes from: blood, and not many runs of it."""
    return (TOP_TEN_EXPERIMENTS_COVER, TOP_TEN_THAT_ARE_PLASMA,
            YPRC_LOCI, YPRC_HAS_A_PUBLICATION_REFERENCE)


def loci_below_peptideatlas_own_canonical_rule():
    """PeptideAtlas calls a protein canonical on two distinct unique peptides.

    Eighteen of the sixty are claimed on one peptide, and fifteen of those on one
    peptide seen in one experiment. That is a comparison to a stated standard,
    not a complaint: the paper never claimed canonical status.
    """
    return (LOCI_ON_ONE_PEPTIDE, LOCI_ON_ONE_PEPTIDE_ONE_EXPERIMENT,
            PA_CANONICAL_RULE)


def no_peptide_is_shared_with_a_known_protein():
    """The uniqueness worry does not hold. This also went against expectation.

    Of the 49 peptides claimed for the 26 abandoned loci, 42 occur in no reviewed
    human protein and 7 occur in exactly one - and in every one of those seven the
    entry is the locus's own. None is shared with a different, well-characterised
    protein, so no identification here is explained away by a better candidate.
    """
    return (PEPTIDES_SHARED_ACROSS_PROTEINS == 0,
            PEPTIDES_IN_NO_REVIEWED_PROTEIN, PEPTIDES_IN_ONE_REVIEWED_PROTEIN)


def the_supplement_swaps_one_gene():
    """Table S1 names a gene the peptide dataset does not, and the reverse.

    ENSG00000227316 is in Table S1 with no peptide row anywhere in S3 or S5.
    ENSG00000230891 has a peptide row in S3 and is not in Table S1. Both lists are
    27 long, so this reads as one substitution in assembling the supplement, which
    is also the whole explanation of the locus with no peptide.
    """
    return GENE_WITHOUT_A_PEPTIDE_ROW, PEPTIDE_ROW_WITHOUT_A_GENE


def the_second_parse_correction():
    """What the proper parser changed, including against this repository.

    The count of peptides for the 26 abandoned loci was recorded here as 51. It
    is 49. Two of the 51 were a misattribution by the earlier `strings` pass and
    belong to a locus outside the 26. Both of them had matched nothing, so the
    peptides-matching-nothing figure drops from 21 to 19 - a change that makes
    the case here slightly WEAKER, which is the direction worth recording. The
    locus counts, the entry count and the zero at protein level are unchanged.
    """
    return (FIRST_PARSE_PEPTIDES, SECOND_PARSE_PEPTIDES, PEPTIDES_TESTED,
            PE_PROTEIN_LEVEL == 0)


def _print_databases():
    """Print what the two databases said when asked directly."""
    print('Asked directly, 2026-12-26:')
    print(f'  loci resting on PeptideAtlas: {PA_LOCI_SUPPORTED};  '
          f'on PRIDE alone: {PRIDE_ONLY_LOCI}')
    print(f'  PRIDE claims checked: {PRIDE_CLAIMS_CHECKED}, confirmed: '
          f'{every_pride_claim_checks_out()[0]} ({PRIDE_PEPTIDES_CONFIRMED} peptides)')
    print(f'  cited experiments still archived: {PRIDE_EXPERIMENTS_STILL_ARCHIVED} '
          f'of {PRIDE_EXPERIMENTS_CITED}')
    print(f'  PeptideAtlas builds checked: {PA_BUILDS_CHECKED}; '
          f'plasma builds with a hit: {PA_PLASMA_BUILDS_WITH_A_HIT}')
    print(f'  loci with any peptide in any build: {PA_LOCI_WITH_ANY_PEPTIDE} '
          f'({PA_LOCUS_WITH_PEPTIDES})')
    print(f'  claimed on a single peptide: {LOCI_ON_ONE_PEPTIDE}, of which '
          f'single-experiment: {LOCI_ON_ONE_PEPTIDE_ONE_EXPERIMENT}')
    print(f'  PeptideAtlas canonical needs {PA_CANONICAL_RULE}')
    print(f'  peptides shared with a different known protein: '
          f'{PEPTIDES_SHARED_ACROSS_PROTEINS} '
          f'({PEPTIDES_IN_NO_REVIEWED_PROTEIN} in none, '
          f'{PEPTIDES_IN_ONE_REVIEWED_PROTEIN} in their own)')
    print(f'  supplement swap: {GENE_WITHOUT_A_PEPTIDE_ROW} has no peptide row, '
          f'{PEPTIDE_ROW_WITHOUT_A_GENE} has no table row')


# ---------------------------------------------------------------------------
# IS THE PEPTIDEATLAS ABSENCE WORTH ANYTHING? Asked 2026-12-26, straight after the
# section above, because that section's headline had two holes in it and both
# needed closing before the number could be used.
#
# HOLE ONE: COULD PEPTIDEATLAS HAVE FOUND THEM? A search engine only reports
# peptides that are in the protein database it searches. If these predicted ORFs
# were absent from that database, their absence from the results is guaranteed by
# construction and says nothing at all. The 2010-05 plasma build's own search
# database was downloaded and checked. It does contain them: 131 of the 148
# claimed peptide sequences occur in its real (non-decoy) entries, and none occurs
# only in a decoy. PeptideAtlas was looking for these sequences.
#
# HOLE TWO: ARE THE CLAIMED PEPTIDES A FAIR SAMPLE? They are not, and that was the
# serious objection to the previous section. These 148 were selected precisely
# because they map to unannotated ORFs, so they are the obscure tail of the data
# by construction, while most peptides in a plasma run belong to abundant,
# well-studied proteins that any reanalysis will redetect. Some shortfall is
# therefore expected for reasons that have nothing to do with identification
# quality, and an uncontrolled comparison would have overstated the case badly.
#
# THE CONTROL. Every peptide in all 72 experiments was pooled and bucketed by how
# many of those experiments contain it - a within-data proxy for how solid the
# identification was, needing no annotation. Claimed peptides are then compared
# only against other peptides seen in the same number of the same experiments.
SEARCHDB_BUILD = 'the 2010-05 plasma build'
SEARCHDB_ENTRIES = 198259
SEARCHDB_DECOYS = 98813
CLAIMED_IN_SEARCH_SPACE = 131
CLAIMED_MATCHING_ONLY_A_DECOY = 0
GENES_OF_THE_SIXTY_IN_SEARCHDB = 20

POOLED_EXPERIMENT_PEPTIDES = 315078
RECOVERY_ALL_IN_MAIN_BUILD = 0.329
RECOVERY_YPRC_IN_MAIN_BUILD = 0.301

# Matched on experiment count, against the current main build. Peptides seen in
# exactly one of the 72 are recovered at 28.9%; the claimed ones at 0%.
MATCHED_RATE_SEEN_ONCE = 0.289
CLAIMED_RATE_SEEN_ONCE = 0.0
MATCHED_EXPECTED_MAIN = 44.4
MATCHED_OBSERVED_MAIN = 3
MATCHED_P_MAIN = 8.2e-16

# The plasma builds are far smaller, so the same comparison there is weak, and the
# contemporaneous one is not usable at all.
MATCHED_EXPECTED_PLASMA_NOW = 8.3
MATCHED_P_PLASMA_NOW = 2.5e-4
MATCHED_EXPECTED_PLASMA_2010 = 3.0
MATCHED_P_PLASMA_2010 = 0.05


def peptideatlas_did_search_for_them():
    """The absence is not an artefact of the search database.

    131 of the 148 sequences are in the 2010 search space, decoys excluded, so
    for those the engine could have reported a match and did not. For the other
    17 the absence is uninformative and is not counted.
    """
    return (CLAIMED_IN_SEARCH_SPACE, CLAIMED_MATCHING_ONLY_A_DECOY == 0,
            SEARCHDB_ENTRIES)


def recovery_matched_on_reproducibility():
    """Expected 44, observed 3, in the build with the most evidence behind it.

    Other peptides from these same experiments, seen in the same number of them,
    turn up in the current main build about a third of the time. The claimed
    peptides turn up three times out of 148. Matching on reproducibility removes
    the obvious selection effect and the shortfall survives it.
    """
    return (MATCHED_EXPECTED_MAIN, MATCHED_OBSERVED_MAIN, MATCHED_P_MAIN)


def the_deficit_is_not_a_selection_effect():
    """Stated as the comparison that the objection would have to defeat."""
    return (MATCHED_RATE_SEEN_ONCE, CLAIMED_RATE_SEEN_ONCE,
            MATCHED_OBSERVED_MAIN < MATCHED_EXPECTED_MAIN)


def the_contemporaneous_comparison_is_underpowered():
    """Walking back part of my own emphasis in the previous commit.

    That commit leaned on "zero in any plasma build at any date", including the
    builds predating the paper. True, but nearly empty: the 2009-11 and 2010-05
    plasma builds are small enough that the matched expectation is about 3
    peptides, so observing zero carries P around 0.05 and settles nothing. The
    result that holds is against the current main build, which is where the bulk
    of the reprocessed evidence actually is. The older plasma builds should be
    read as consistent with the finding, not as support for it.
    """
    return (MATCHED_EXPECTED_PLASMA_2010, MATCHED_P_PLASMA_2010,
            MATCHED_P_PLASMA_2010 > 0.01)


def _print_calibration():
    """Print the two checks that make the PeptideAtlas number mean something."""
    print('Is the PeptideAtlas absence worth anything:')
    print(f'  claimed peptides inside the 2010 search space: '
          f'{CLAIMED_IN_SEARCH_SPACE} of 148 '
          f'(decoy-only matches: {CLAIMED_MATCHING_ONLY_A_DECOY})')
    print(f'  peptides pooled from the 72 experiments: {POOLED_EXPERIMENT_PEPTIDES}')
    print(f'  their recovery in the current main build: '
          f'{RECOVERY_ALL_IN_MAIN_BUILD:.1%} overall, '
          f'{RECOVERY_YPRC_IN_MAIN_BUILD:.1%} for the YPRC cluster')
    print(f'  matched on experiment count, seen-once rate: '
          f'{MATCHED_RATE_SEEN_ONCE:.1%} for others, '
          f'{CLAIMED_RATE_SEEN_ONCE:.1%} for the claimed')
    print(f'  expected {MATCHED_EXPECTED_MAIN}, observed {MATCHED_OBSERVED_MAIN}, '
          f'P = {MATCHED_P_MAIN:.1e}')
    print(f'  contemporaneous plasma build: expected only '
          f'{MATCHED_EXPECTED_PLASMA_2010}, P = {MATCHED_P_PLASMA_2010} '
          f'- underpowered, claims nothing')


# ---------------------------------------------------------------------------
# REDOING THE CALIBRATION EXACTLY. Two faults in the section above, found when the
# current build's search database finished downloading. This correction makes the
# result STRONGER, which is the direction that deserves the most suspicion here,
# so the method fault and the revised numbers are both written down.
#
# FAULT ONE, MINE: `grep -oF -f patterns` REPORTS NON-OVERLAPPING MATCHES. With
# 315,078 patterns, a peptide nested inside another matching peptide is never
# printed, so membership testing by grep silently UNDERCOUNTS. It put 148,719
# pooled peptides in the search space; exact Aho-Corasick matching, which reports
# overlapping hits, puts 178,065 there - a fifth more. The 2010 figure of 131 was
# computed by whole-blob substring tests rather than grep and is exact; it stands.
#
# FAULT TWO: THE SEARCH SPACE WAS ONLY CHECKED FOR 2010. The strong claim is
# against the CURRENT main build, and its database is a different and much smaller
# search space for these sequences - 95 of the 148, not 131. The previous section
# therefore left its own headline comparison with the hole it had just closed
# elsewhere.
GREP_UNDERCOUNT = 148719
EXACT_POOLED_SEARCHABLE = 178065
POOLED_TOTAL = 315078
CLAIMED_SEARCHABLE_2010 = 131
CLAIMED_SEARCHABLE_2026 = 95

# Redone with both groups restricted to the current search space, exact matching.
# The baseline rises sharply once unsearchable peptides are excluded from it,
# because roughly half of all these experiments' peptides are unsearchable too.
EXACT_BASELINE_SEEN_ONCE = 0.512
EXACT_CLAIMED_SEEN_ONCE = 0.0
EXACT_CLAIMED_SEEN_ONCE_N = 81
EXACT_EXPECTED_MAIN = 50.3
EXACT_OBSERVED_MAIN = 3
EXACT_P_MAIN = 3.2e-18


def the_grep_undercount():
    """A measurement fault of mine, and how much it moved.

    Membership testing with `grep -oF` is wrong for a large pattern set because
    overlapping matches are suppressed. Corrected with an Aho-Corasick automaton,
    which reports every hit.
    """
    return (GREP_UNDERCOUNT, EXACT_POOLED_SEARCHABLE, POOLED_TOTAL,
            EXACT_POOLED_SEARCHABLE > GREP_UNDERCOUNT)


def the_search_space_shrank_around_them():
    """131 of 148 were searchable in 2010; 95 are searchable now.

    The database the current build searches is largely UniProt's core proteome,
    and these predicted ORFs have been leaving the protein databases for the same
    reason the annotation retired their genes. So part of the modern absence is
    the sequences no longer being looked for at all, and the comparison has to be
    restricted to the 95 that still are.
    """
    return CLAIMED_SEARCHABLE_2010, CLAIMED_SEARCHABLE_2026


def recovery_matched_and_restricted():
    """The number to quote: expected 50.3, observed 3, among 95 searchable.

    Both groups restricted to the current search space. Of the 81 claimed
    peptides seen in exactly one of the 72 experiments, none is recovered, while
    comparable peptides from the same experiments are recovered 51.2% of the time.
    """
    return (EXACT_EXPECTED_MAIN, EXACT_OBSERVED_MAIN, EXACT_P_MAIN,
            CLAIMED_SEARCHABLE_2026)


def what_would_overturn_this():
    """Written down because the correction favoured this repository's position.

    The comparison still assumes that being seen in the same number of the same
    experiments makes two peptides comparably easy to redetect. It does not model
    length, charge or ionisation efficiency, and the claimed peptides are longer
    than average. A control matched on physicochemical detectability rather than
    on reproducibility could shrink this gap, and has not been run.
    """
    return 'matched on reproducibility, not on detectability', False


def _print_exact():
    """Print the corrected calibration."""
    print('Calibration redone exactly:')
    print(f'  grep undercounted the search space: {GREP_UNDERCOUNT} -> '
          f'{EXACT_POOLED_SEARCHABLE} of {POOLED_TOTAL}')
    print(f'  claimed peptides searchable: {CLAIMED_SEARCHABLE_2010} in 2010, '
          f'{CLAIMED_SEARCHABLE_2026} now')
    print(f'  restricted baseline, seen once: {EXACT_BASELINE_SEEN_ONCE:.1%} others '
          f'vs {EXACT_CLAIMED_SEEN_ONCE:.1%} of {EXACT_CLAIMED_SEEN_ONCE_N} claimed')
    print(f'  expected {EXACT_EXPECTED_MAIN}, observed {EXACT_OBSERVED_MAIN}, '
          f'P = {EXACT_P_MAIN:.1e}')
    print(f'  not controlled for: {what_would_overturn_this()[0]}')


# ---------------------------------------------------------------------------
# THE DETECTABILITY CONTROL, the gap named at the end of the section above and
# left open there. Run 2026-12-27. The objection it answers: a mass spectrometer
# does not see all peptides equally, so if the claimed peptides are physically
# harder to detect than the peptides they are compared against, the shortfall is
# chemistry rather than evidence quality.
#
# FIRST, ARE THEY UNUSUAL AT ALL? Barely. Against the 177,970 searchable
# background peptides from the same 72 experiments, the 95 searchable claimed
# peptides have the SAME median length, slightly fewer tryptic C-termini and
# slightly more cysteine. On every feature the difference is a few percent.
#
# AND A CLAIM OF MINE THAT WAS WRONG. The previous section said these peptides
# "run longer than average". They do not. The median is 16 residues in both
# groups; the means differ by 0.8 of a residue. I had compared the claimed median
# against nothing at all and asserted a difference that is not there - and it was
# the specific reason given for doubting the result, which makes it worth naming.
CLAIMED_MEDIAN_LENGTH = 16
BACKGROUND_MEDIAN_LENGTH = 16
CLAIMED_TRYPTIC_SHARE = 0.884
BACKGROUND_TRYPTIC_SHARE = 0.913
CLAIMED_CYSTEINE_SHARE = 0.442
BACKGROUND_CYSTEINE_SHARE = 0.338
THE_LENGTH_CLAIM_WAS_WRONG = True

# THE CONTROL ITSELF. Each claimed peptide is compared only against background
# peptides sharing its length band, whether it ends in K or R, its missed-cleavage
# count, whether it contains cysteine, and how many of the 72 experiments saw it.
DETECT_FEATURES = ('length band', 'tryptic C-terminus', 'missed cleavages',
                   'cysteine', 'experiments seen in')
DETECT_STRATA_FLOOR = 30
DETECT_MATCHED = 95
DETECT_EXPECTED = 46.6
DETECT_OBSERVED = 3
DETECT_P = 1.1e-16
DETECT_FLOOR100_MATCHED = 92
DETECT_FLOOR100_EXPECTED = 45.9

# What an unmeasured confounder would have to do to explain this away.
DETECT_MATCHED_RATE = 0.491
DETECT_OBSERVED_RATE = 0.032
SHORTFALL_FACTOR = 15.5


def the_claimed_peptides_are_not_unusual():
    """The confound is real and small: the same median, a few percent elsewhere."""
    return ((CLAIMED_MEDIAN_LENGTH, BACKGROUND_MEDIAN_LENGTH),
            (CLAIMED_TRYPTIC_SHARE, BACKGROUND_TRYPTIC_SHARE),
            (CLAIMED_CYSTEINE_SHARE, BACKGROUND_CYSTEINE_SHARE))


def the_length_claim_was_wrong():
    """Recorded because it was the stated reason to doubt the finding.

    The previous section offered peptide length as the confound most likely to
    shrink the gap. Measured, there is no length difference to speak of.
    """
    return THE_LENGTH_CLAIM_WAS_WRONG, CLAIMED_MEDIAN_LENGTH, BACKGROUND_MEDIAN_LENGTH


def recovery_matched_on_detectability():
    """Expected 46.6, observed 3. The gap is not chemistry.

    Adding the detectability features to the match moves the expectation from
    50.3 to 46.6 - about seven percent - and leaves the shortfall where it was.
    Raising the required controls per stratum from 30 to 100 changes nothing
    material: 92 peptides matched, expected 45.9, still 3 observed.
    """
    return (DETECT_EXPECTED, DETECT_OBSERVED, DETECT_P, DETECT_MATCHED)


def how_big_a_confounder_would_have_to_be():
    """The claimed peptides come back about 15 times less often than their matches.

    Matched controls are recovered 49.1% of the time, the claimed peptides 3.2%.
    Any remaining unmeasured property would have to suppress detection roughly
    fifteenfold, in peptides that are otherwise compositionally ordinary, to
    account for this without any difference in the underlying identifications.
    """
    return DETECT_MATCHED_RATE, DETECT_OBSERVED_RATE, SHORTFALL_FACTOR


def _print_detectability():
    """Print the detectability control."""
    print('Detectability control:')
    print(f'  median length: {CLAIMED_MEDIAN_LENGTH} claimed vs '
          f'{BACKGROUND_MEDIAN_LENGTH} background - the length worry was unfounded')
    print(f'  ends in K/R: {CLAIMED_TRYPTIC_SHARE:.1%} vs '
          f'{BACKGROUND_TRYPTIC_SHARE:.1%};  cysteine: '
          f'{CLAIMED_CYSTEINE_SHARE:.1%} vs {BACKGROUND_CYSTEINE_SHARE:.1%}')
    print(f'  matched on {len(DETECT_FEATURES)} features, '
          f'{DETECT_MATCHED} peptides matched')
    print(f'  expected {DETECT_EXPECTED}, observed {DETECT_OBSERVED}, '
          f'P = {DETECT_P:.1e}')
    print(f'  recovery {DETECT_MATCHED_RATE:.1%} matched vs '
          f'{DETECT_OBSERVED_RATE:.1%} claimed - a {SHORTFALL_FACTOR}-fold shortfall')


# -----------------------------------------------------------------------------
# THE RAW SPECTRA, 2026-12-27. The last uncontrolled confound was physical: some
# peptide could behave inside the instrument in a way no sequence feature shows.
# Settling that needs the instrument's own output, so all 72 cited PRIDE
# experiments were downloaded in full (0.5 GB, gzip-verified, 0 failures) and
# their mzData sections opened.
#
# The first thing found was that for most of this evidence there is no
# instrument output to open. Legacy PRIDE submissions could carry spectra or
# not, at the submitter's choice. Thirty-seven of the 72 carry none - including
# every one of the seventeen experiments in the YPRC plasma cluster, which is
# the single largest source of the paper's evidence. So 139 of the 181 claims,
# and 33 of the 60 loci outright, rest on identifications whose underlying
# measurement was never deposited anywhere. Nobody can check them: not
# PeptideAtlas, not the authors, not this repo.
#
# The second thing found was that what IS deposited for every identification is
# the search engine's own scores, and those answer the question the spectra were
# wanted for. A SEQUEST Xcorr is a measure of how well a spectrum matched a
# sequence. Against the criteria of the era - Washburn, Wolters & Yates 2001,
# read at source, not recalled - exactly one of 195 scored claims qualifies.
#
# That result needs its control stated honestly, and the control nearly erases
# it: only 2.29% of the 742,460 other identifications in the same files qualify
# either. These deposits were not filtered. The claimed peptides sit at the 42nd
# percentile of their own files - utterly ordinary members of a population that
# is itself almost entirely below the bar its own era set.
#
# The third thing found was for the 47 claimed identifications that do have a
# spectrum. Each was scored by how much of its spectrum its assigned sequence
# explains, with that sequence reversed and shuffled as decoys. They beat their
# decoys, clearly: 5.3% of the top peaks against 2.4%, paired permutation
# p < 0.0001. These are not noise. But matched controls from the same file, same
# charge, same length reach 7.6% (p = 0.0027), and not one of the 47 explains
# even a fifth of its top peaks, a bar 6.9% of controls clear.
#
# So the confound is answered, and not in the direction the question implied.
# The problem with this evidence is not that these peptides are hard to see. It
# is that three quarters of it was deposited with no measurement attached, and
# the rest was deposited without being filtered.
# -----------------------------------------------------------------------------

CITED_EXPERIMENTS = 72
EXPERIMENTS_WITH_SPECTRA = 35
EXPERIMENTS_WITH_NO_SPECTRA = 37
CLAIMS_WITH_SPECTRA = 42
CLAIMS_WITHOUT_SPECTRA = 139
LOCI_WITH_A_SPECTRUM = 27
LOCI_WITH_NO_SPECTRUM = 33
YPRC_EXPERIMENTS = 17
YPRC_EXPERIMENTS_WITH_SPECTRA = 0
RAW_BYTES_FETCHED_GB = 0.5
RAW_FETCH_FAILURES = 0

TOTAL_PSMS = 843622
CLAIMED_PSMS = 250
CLAIMED_PSMS_SCORED = 195
BACKGROUND_PSMS_SCORED = 742460
WASHBURN_SOURCE = 'Washburn, Wolters & Yates 2001, Nat Biotechnol 19:242'
WASHBURN_DELTA_CN = 0.1
WASHBURN_XCORR = {'1': 1.9, '2': 2.2, '3': 3.75}
CLAIMED_MEETING_WASHBURN = 1
BACKGROUND_MEETING_WASHBURN = 17020
BACKGROUND_WASHBURN_RATE = 0.0229
CLAIMED_PERCENTILE_MEDIAN = 42.1
DECLARED_THRESHOLD_YPRC = 0.0

SPECTRUM_CLAIMED_PSMS = 47
FRAG_CLAIMED_REAL = 0.053
FRAG_CLAIMED_REVERSED = 0.024
FRAG_CLAIMED_SHUFFLED = 0.018
FRAG_CONTROL_REAL = 0.072
FRAG_BEATS_OWN_DECOY = 34
FRAG_DECOY_P = 0.0001
FRAG_MATCHED_N = 46
FRAG_MATCHED_EXPECTED = 0.0757
FRAG_MATCHED_OBSERVED = 0.0541
FRAG_MATCHED_P = 0.0027
BAR20_CLAIMED = 0
BAR20_CONTROL_RATE = 0.069
MASS_SOURCE = 'NIST monoisotopic atomic masses, fetched'
MASS_VALIDATION = 'isotope ladder at 0/+1/+2/+3 Da reproduced'


def most_of_the_evidence_has_no_measurement_attached():
    """Legacy PRIDE let submitters omit spectra. Most of these omitted them."""
    return (EXPERIMENTS_WITH_NO_SPECTRA, CITED_EXPERIMENTS,
            CLAIMS_WITHOUT_SPECTRA, LOCI_WITH_NO_SPECTRUM)


def the_largest_evidence_source_deposited_nothing():
    """The YPRC plasma cluster carries the most claims and the fewest spectra."""
    return YPRC_EXPERIMENTS, YPRC_EXPERIMENTS_WITH_SPECTRA


def claimed_identifications_fail_the_standard_of_their_era():
    """One of 195 scored claims meets Washburn 2001, read at source."""
    return CLAIMED_MEETING_WASHBURN, CLAIMED_PSMS_SCORED, WASHBURN_SOURCE


def but_so_does_almost_everything_in_the_same_files():
    """The control that nearly erases the result above. State it anyway."""
    return (BACKGROUND_MEETING_WASHBURN, BACKGROUND_PSMS_SCORED,
            BACKGROUND_WASHBURN_RATE, CLAIMED_PERCENTILE_MEDIAN)


def the_spectra_that_exist_do_beat_their_decoys():
    """Reversed and shuffled sequences score far lower. These are not noise."""
    return (FRAG_CLAIMED_REAL, FRAG_CLAIMED_REVERSED, FRAG_CLAIMED_SHUFFLED,
            FRAG_BEATS_OWN_DECOY, SPECTRUM_CLAIMED_PSMS)


def and_still_fall_short_of_matched_controls():
    """Same file, same charge, same length band: controls explain more."""
    return FRAG_MATCHED_EXPECTED, FRAG_MATCHED_OBSERVED, FRAG_MATCHED_P


def none_reaches_a_solid_match():
    """Not one claimed spectrum explains a fifth of its own top peaks."""
    return BAR20_CLAIMED, SPECTRUM_CLAIMED_PSMS, BAR20_CONTROL_RATE


def the_confound_was_answered_backwards():
    """Detectability was the wrong worry. Filtering was the right one."""
    return ('not that these peptides are hard to see, but that most of the '
            'evidence carries no measurement and the rest was never filtered')


def this_does_not_undercut_the_earlier_calibration():
    """Claimed and control peptides come from the same spectrum-less deposits.

    The recovery calibration compared peptides pooled from these same 72
    experiments. Controls reach PeptideAtlas because other studies also saw
    them, not because these files carried spectra - neither group's did. The
    missing raw data is shared by both arms, so it cannot explain the gap.
    """
    return True


def _print_spectra():
    """Print what the instrument output does and does not contain."""
    print('THE RAW SPECTRA:')
    print(f'  fetched all {CITED_EXPERIMENTS} cited experiments '
          f'({RAW_BYTES_FETCHED_GB} GB, {RAW_FETCH_FAILURES} failures)')
    print(f'  deposited no spectra at all: {EXPERIMENTS_WITH_NO_SPECTRA} '
          f'of {CITED_EXPERIMENTS} experiments')
    print(f'  claims with no measurement attached: {CLAIMS_WITHOUT_SPECTRA} of '
          f'{CLAIMS_WITH_SPECTRA + CLAIMS_WITHOUT_SPECTRA}')
    print(f'  loci with none anywhere: {LOCI_WITH_NO_SPECTRUM} of 60')
    print(f'  YPRC cluster: {YPRC_EXPERIMENTS_WITH_SPECTRA} of '
          f'{YPRC_EXPERIMENTS} experiments carry spectra')
    print(f'  search scores, {TOTAL_PSMS} identifications:')
    print(f'    claimed meeting {WASHBURN_SOURCE}: '
          f'{CLAIMED_MEETING_WASHBURN} of {CLAIMED_PSMS_SCORED}')
    print(f'    background meeting it: {BACKGROUND_WASHBURN_RATE:.2%} - '
          f'the deposits were not filtered')
    print(f'    claimed sit at the {CLAIMED_PERCENTILE_MEDIAN:.0f}th percentile '
          f'of their own files')
    print(f'  fragment matching, {SPECTRUM_CLAIMED_PSMS} claimed spectra:')
    print(f'    assigned {FRAG_CLAIMED_REAL:.1%} vs reversed '
          f'{FRAG_CLAIMED_REVERSED:.1%} - not noise')
    print(f'    matched controls {FRAG_MATCHED_EXPECTED:.1%} vs claimed '
          f'{FRAG_MATCHED_OBSERVED:.1%} (P = {FRAG_MATCHED_P})')
    print(f'    reaching a fifth of top peaks: {BAR20_CLAIMED} claimed, '
          f'{BAR20_CONTROL_RATE:.1%} of controls')
    print(f'  {the_confound_was_answered_backwards()}')


# -----------------------------------------------------------------------------
# BSC4 REVISITED, 2026-12-27. Step 1 of three the user asked for in sequence:
# finish rung 5. BSC4 is this repository's own best candidate, scoring 2 of 3,
# so the point of this slice was to attack it rather than defend it.
#
# THREE THINGS WERE FOUND AT SOURCE, and two of them weaken our own case.
#
# FIRST, the gene is named for stop-codon bypass, and this repository never
# recorded that. Namy et al. 2003 searched the yeast genome for SORFs - two
# ORFs separated by a single stop codon - and named the hits BSC, for Bypass of
# Stop Codon. BSC4 is their YNL269W. Their table gives ORF1 = 396 bp, which is
# exactly the 132 codons recorded here as BSC4's length, and ORF2 = 321 bp
# beyond the stop. BSC4 alone among the BSC genes carries the STOP-CAA N(-A)A
# context "very similar to the sequence first identified in the TMV virus", and
# an 18 bp fragment of it alone gave 9% readthrough. So roughly a tenth of what
# this locus makes is a longer protein running on through DNA that the 132-codon
# figure does not include.
#
# SECOND, the half of the bar BSC4 PASSES is challenged, by an author
# sympathetic to de novo genes. Weisman 2022, on the synthetic lethality that is
# the whole of BSC4's function evidence: "It is not clear if BSC4, and not some
# other feature captured by the deletion, is responsible for this phenotype."
#
# SGD's own curation, queried on the date below, shows exactly how thin that
# evidence is. Every one of the 141 curated interaction records for BSC4 is
# classified high-throughput. The two synthetic lethals are 2 records of 141,
# both from one 2006 screen and from nothing since. And the only two PHYSICAL
# records are Affinity Capture-RNA - pulldowns of the transcript. Nothing is
# known to dock with the protein at all, twenty years on.
#
# THE CALL, and the reasoning matters more than the call. FUNCTION_DEMONSTRATED
# is NOT flipped to false here, because Pan et al. confirmed both interactions
# by random spore analysis within their own study and that is real evidence.
# Flipping it would also be over-correcting in the direction that happens to
# suit this repository's thesis, which is the bias this work is supposed to
# guard against. It is recorded as CONTESTED instead, and both scores are
# reported: 2 of 3 as scored, 1 of 3 if the attribution caveat stands.
#
# THIRD, the ancestral sequence may not even have been untranslated. Cai et al.
# already established the orthologous noncoding sequences are transcribed.
# Weisman adds ribosome-profiling signal at the S. paradoxus locus. Weight it
# as weak: it is her own reanalysis, hedged, and near any profiling noise floor.
# -----------------------------------------------------------------------------

NAMY = 'Namy et al. 2003, Nucleic Acids Res 31:2289-2296, PMC154216'
WEISMAN = 'Weisman 2022, J Mol Evol 90:244-257'
BUNGARD = 'Bungard et al. 2017, Structure 25:1687-1696'
SGD_RETRIEVED = '2026-12-27'

BSC_STANDS_FOR = 'Bypass of Stop Codon'
BSC4_SYSTEMATIC = 'YNL269W'
NAMY_SORFS_FOUND = 58
NAMY_SORFS_WITH_BYPASS = 8
NAMY_BYPASS_RANGE = (0.03, 0.25)
BSC4_ORF1_BP = 396
BSC4_ORF2_BP = 321
BSC4_READTHROUGH = 0.09
BSC4_CONTEXT = 'STOP-CAA N(-A)A, as first identified in the TMV virus'
NAMY_ERF3_DEPENDENT = ('IMP3', 'BSC4')

# S. paradoxus ribosome profiling, as reported in a review, not by the data's
# own authors. Recorded with that provenance attached.
PARADOXUS_RPKM = 0.2
PARADOXUS_SOURCE_DATA = 'McManus et al. 2014'
PARADOXUS_REANALYSED_BY = 'the review author, with no methods given'
PARADOXUS_HEDGE = "suggestive of ancestral 'leaky' translation"

# SGD curated interactions for YNL269W, read from the REST API.
SGD_RECORDS_TOTAL = 141
SGD_RECORDS_HIGH_THROUGHPUT = 141
SGD_GENETIC = 139
SGD_PHYSICAL = 2
SGD_PHYSICAL_EXPERIMENT = 'Affinity Capture-RNA'
SGD_SYNTHETIC_LETHALS = 2
SGD_SYNTHETIC_LETHAL_REFERENCE = 'Pan X, et al. (2006)'
SGD_SYNTHETIC_LETHAL_NOTE = 'confirmed by RSA'
SGD_COSTANZO_RECORDS = 131
BSC4_PROTEIN_PARTNERS_KNOWN = 0

# Bungard et al. 2017, abstract read at source; the Elsevier body is paywalled.
BSC4_NATIVE_LIKE = ('soluble compact oligomers', 'high beta sheet content',
                    'a hydrophobic core', 'cooperative reversible denaturation')
BSC4_NON_NATIVE_LIKE = ('no specific quaternary state',
                        'a continuous distribution of oligomer sizes',
                        'binds dyes indicative of amyloid oligomers or molten globules')
BSC4_FOLD_VERDICT = 'a rudimentary fold'

BSC4_SCORE_AS_SCORED = 2
BSC4_SCORE_IF_CAVEAT_STANDS = 1
BSC4_FUNCTION_CONTESTED = True


def the_gene_is_named_for_stop_codon_bypass():
    """BSC means Bypass of Stop Codon. This was never recorded here before."""
    return (BSC_STANDS_FOR, BSC4_SYSTEMATIC, BSC4_ORF1_BP, BSC4_ORF2_BP,
            BSC4_READTHROUGH)


def the_orf1_length_confirms_the_identity():
    """396 bp is exactly the 132 codons recorded for BSC4. Same gene."""
    return BSC4_ORF1_BP // 3 == BSC4_LENGTH_AA, BSC4_ORF1_BP // 3


def the_function_half_is_contested():
    """Weisman's caveat, and what SGD shows about the evidence behind it."""
    return (BSC4_FUNCTION_CONTESTED, SGD_SYNTHETIC_LETHALS, SGD_RECORDS_TOTAL,
            SGD_SYNTHETIC_LETHAL_REFERENCE)


def every_curated_interaction_is_high_throughput():
    """All 141 records, genetic and physical, by SGD's own classification."""
    return SGD_RECORDS_HIGH_THROUGHPUT, SGD_RECORDS_TOTAL


def nothing_is_known_to_dock_with_the_protein():
    """Both physical records are RNA pulldowns of the transcript."""
    return (BSC4_PROTEIN_PARTNERS_KNOWN, SGD_PHYSICAL, SGD_PHYSICAL_EXPERIMENT)


def the_function_half_is_not_flipped_and_here_is_why():
    """Report the reasoning, not just the verdict.

    Pan et al. confirmed both interactions by random spore analysis inside
    their own study, which is real evidence. Flipping the half would also be
    over-correcting toward this repository's own thesis.
    """
    return (BSC4_SCORE_AS_SCORED, BSC4_SCORE_IF_CAVEAT_STANDS,
            'contested, not flipped; both scores reported')


def the_ancestor_may_have_been_translated_too():
    """Weak, and labelled weak: a review author's own reanalysis."""
    return (PARADOXUS_RPKM, PARADOXUS_SOURCE_DATA, PARADOXUS_REANALYSED_BY,
            PARADOXUS_HEDGE)


def what_the_product_actually_is():
    """Both sides of Bungard: native-like properties and non-native-like ones."""
    return BSC4_NATIVE_LIKE, BSC4_NON_NATIVE_LIKE, BSC4_FOLD_VERDICT


def _print_bsc4_revisited():
    """Print the attack on this repository's own best candidate."""
    print('BSC4 REVISITED (attacking our own best case):')
    print(f'  {BSC_STANDS_FOR}: {NAMY} named it from {NAMY_SORFS_FOUND} SORFs')
    print(f'  {BSC4_SYSTEMATIC} ORF1 {BSC4_ORF1_BP} bp = {BSC4_ORF1_BP // 3} codons, '
          f'matching the {BSC4_LENGTH_AA} aa recorded here')
    print(f'  {BSC4_READTHROUGH:.0%} of the product reads on through a further '
          f'{BSC4_ORF2_BP} bp')
    print(f'  SGD {SGD_RETRIEVED}: {SGD_RECORDS_HIGH_THROUGHPUT} of '
          f'{SGD_RECORDS_TOTAL} curated records are high-throughput')
    print(f'    the function evidence is {SGD_SYNTHETIC_LETHALS} records from '
          f'{SGD_SYNTHETIC_LETHAL_REFERENCE} and nothing since')
    print(f'    proteins known to dock with Bsc4p: {BSC4_PROTEIN_PARTNERS_KNOWN} '
          f'(both physical records are {SGD_PHYSICAL_EXPERIMENT})')
    print(f'  structure: {BSC4_FOLD_VERDICT} ({BUNGARD}, abstract)')
    print(f'  ancestor: ~{PARADOXUS_RPKM} RPKM in S. paradoxus, '
          f'{PARADOXUS_HEDGE} - weak, {PARADOXUS_REANALYSED_BY}')
    print(f'  score: {BSC4_SCORE_AS_SCORED} of {len(BAR)} as scored, '
          f'{BSC4_SCORE_IF_CAVEAT_STANDS} of {len(BAR)} if the caveat stands')


# -----------------------------------------------------------------------------
# KNOWLES AND MCLYSAGHT'S THREE, GIVEN THE SIXTY'S TEST, 2026-12-27. Step 1(a).
# The same proteomics test that emptied Wu, Irwin and Zhang's sixty, applied to
# the only other case on rung 5 that names its creating substitutions.
#
# Two of the three go the way the sixty went. The third does not, and that is
# the result this section exists to report.
#
# UniProt, queried fresh: none of the three is at protein level. CLLU1 and
# DNAH10OS are "Evidence at transcript level"; C22orf45 is "Uncertain", with
# "CAUTION: Product of a dubious CDS prediction". NCBI annotates all three as
# ncRNA today. The lengths - 121, 159 and 163 aa - match the 121-163 range
# Knowles and McLysaght reported, so these are their ORFs.
#
# PeptideAtlas, both main builds, tryptic digest plus a substring sweep that
# also catches semi-tryptic evidence:
#   - 2016-01 build (1,166,164 peptides): all three ZERO.
#   - 2026-01 build (5,367,334 peptides): CLLU1 still zero. DNAH10OS one.
#     C22orf45 THREE.
#   - HIIYSTFLSK, the peptide the literature itself named for CLLU1, is absent
#     from both builds. That confirms Wu, Irwin and Zhang's note independently,
#     and it is the second time this repository has reached their conclusion by
#     its own route.
#
# AND HERE IS THE PART THAT CUTS AGAINST THIS REPOSITORY. PeptideAtlas's own
# canonical rule is "proteins seen with 2 distinct, uniquely mapping peptides".
# C22orf45 has three. Uniqueness was tested the hard way, against PeptideAtlas's
# OWN search database rather than against a convenient subset: 2,445,796 entries
# of which 1,052,602 are decoys, leaving 1,393,194 real ones. Each of the three
# peptides occurs in exactly ONE of them - its own protein.
#
# So the gene that UniProt calls a dubious CDS prediction and NCBI calls ncRNA
# clears the proteomics bar that the sixty failed. Three authorities disagree
# about the same locus, and this repository reports the disagreement rather than
# picking the congenial side. DNAH10OS's single peptide is below the rule, which
# needs two; CLLU1 has nothing.
# -----------------------------------------------------------------------------

KM_UNIPROT_RETRIEVED = '2026-12-27'
KmEntry = collections.namedtuple('KmEntry', 'gene accession length existence note')
KM_UNIPROT = (
    KmEntry('CLLU1', 'Q5K131', 121, 'Evidence at transcript level', ''),
    KmEntry('C22orf45', 'P86434', 159, 'Uncertain',
            'CAUTION: Product of a dubious CDS prediction.'),
    KmEntry('DNAH10OS', 'P0CZ25', 163, 'Evidence at transcript level', ''),
)
KM_AT_PROTEIN_LEVEL = 0

ATLAS_2016_PEPTIDES = 1166164
ATLAS_2026_PEPTIDES = 5367334
KM_ATLAS_HITS_2016 = {'CLLU1': 0, 'C22orf45': 0, 'DNAH10OS': 0}
KM_ATLAS_HITS_2026 = {'CLLU1': 0, 'C22orf45': 3, 'DNAH10OS': 1}
CLLU1_NAMED_PEPTIDE = 'HIIYSTFLSK'
CLLU1_NAMED_PEPTIDE_ID = 'PAp00140670'
CLLU1_NAMED_PEPTIDE_IN_ANY_BUILD = False

C22ORF45_PEPTIDES = ('REQSQKPCSNGGPAAAGEGR', 'APSLATLK', 'SNSNAVGTSSGWNR')
DNAH10OS_PEPTIDES = ('WGGGLSPR',)
SEARCHDB_2026_ENTRIES = 2445796
SEARCHDB_2026_DECOYS = 1052602
SEARCHDB_2026_REAL = 1393194
PEPTIDES_MAPPING_TO_EXACTLY_ONE = 4
CANONICAL_RULE_NEEDS = 2
C22ORF45_MEETS_CANONICAL_RULE = True
DNAH10OS_MEETS_CANONICAL_RULE = False


def none_of_the_three_is_at_protein_level():
    """UniProt, fresh: two at transcript level, one 'Uncertain' and dubious."""
    return KM_AT_PROTEIN_LEVEL, len(KM_UNIPROT), KM_UNIPROT


def the_peptide_the_literature_named_is_gone():
    """HIIYSTFLSK is absent from both downloadable main builds."""
    return (CLLU1_NAMED_PEPTIDE, CLLU1_NAMED_PEPTIDE_ID,
            CLLU1_NAMED_PEPTIDE_IN_ANY_BUILD)


def two_of_the_three_go_the_way_the_sixty_went():
    """CLLU1 has nothing; DNAH10OS has one peptide, below a rule needing two."""
    return (KM_ATLAS_HITS_2026['CLLU1'], KM_ATLAS_HITS_2026['DNAH10OS'],
            CANONICAL_RULE_NEEDS, DNAH10OS_MEETS_CANONICAL_RULE)


def but_c22orf45_clears_peptideatlas_own_rule():
    """Three distinct uniquely mapping peptides against a rule needing two.

    This is the finding that cuts against this repository, and it is reported
    as plainly as the ones that do not.
    """
    return (len(C22ORF45_PEPTIDES), CANONICAL_RULE_NEEDS,
            C22ORF45_MEETS_CANONICAL_RULE)


def uniqueness_was_tested_against_the_atlas_own_database():
    """Not a convenient subset: 1,393,194 real entries, one hit each."""
    return (SEARCHDB_2026_REAL, SEARCHDB_2026_ENTRIES, SEARCHDB_2026_DECOYS,
            PEPTIDES_MAPPING_TO_EXACTLY_ONE)


def three_authorities_disagree_about_one_locus():
    """PeptideAtlas says protein; UniProt says dubious; NCBI says ncRNA."""
    return ('PeptideAtlas: three uniquely mapping peptides, above its own rule',
            'UniProt: Uncertain, "Product of a dubious CDS prediction"',
            'NCBI: ncRNA, ADORA2A-AS1')


def _print_km_proteomics():
    """Print the three genes against the sixty's test."""
    print("KNOWLES AND MCLYSAGHT'S THREE, given the sixty's test:")
    print(f'  at protein level in UniProt ({KM_UNIPROT_RETRIEVED}): '
          f'{KM_AT_PROTEIN_LEVEL} of {len(KM_UNIPROT)}')
    for row in KM_UNIPROT:
        extra = f' - {row.note}' if row.note else ''
        print(f'    {row.gene:10} {row.accession} {row.length:4d} aa  '
              f'{row.existence}{extra}')
    print(f'  PeptideAtlas 2016-01 ({ATLAS_2016_PEPTIDES} peptides): '
          f'{sum(KM_ATLAS_HITS_2016.values())} peptides across all three')
    print(f'  PeptideAtlas 2026-01 ({ATLAS_2026_PEPTIDES} peptides): '
          + ', '.join(f'{g} {n}' for g, n in KM_ATLAS_HITS_2026.items()))
    print(f'  {CLLU1_NAMED_PEPTIDE} ({CLLU1_NAMED_PEPTIDE_ID}), the peptide the '
          f'literature named: present in any build = '
          f'{CLLU1_NAMED_PEPTIDE_IN_ANY_BUILD}')
    print(f'  AGAINST US: C22orf45 has {len(C22ORF45_PEPTIDES)} distinct '
          f'uniquely mapping peptides, and {PA_CANONICAL_RULE} is the rule')
    print(f'    uniqueness tested against {SEARCHDB_2026_REAL} real entries of '
          f'the atlas own search database; each peptide hits exactly one')
    for line in three_authorities_disagree_about_one_locus():
        print(f'    {line}')


if __name__ == '__main__':
    main()
