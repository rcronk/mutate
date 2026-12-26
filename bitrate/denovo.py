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

MINE, AND MARKED AS MINE, in three parts.

First, this is real construction and the repository should say so plainly. A
protein that did not exist, from sequence that was not coding, with a function
established by inactivating it, is a new part on devolve.py's ladder. It is
entered there as one.

Second, the raw material was not free sequence. The commonest form of de novo
birth found here is on the opposite strand of a gene that already exists and is
already maintained by selection for its own product. The protein is new; the DNA
was already there, already transcribed in the neighbourhood, and already held in
place for another purpose. That is a narrower claim than "new genes arise from
non-coding DNA", and it is the authors' own emphasis.

Third, and this is the part that leaves the original question open: 213 is a
count of OUTCOMES, not of ROUTES. It says how many de novo transcripts a lineage
ended up with over 20 million years. It does not say how many distinct stretches
of sequence could have produced a working transcript, which is the k that
waiting.py's divisor needs. Counting what happened is not counting what could
have happened, and no paper read here does the second for origination.

AND THE CEILING IS UNTOUCHED. Nothing here is a part that must interface with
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
    """The repository's own verdict: this clears the new-part rung."""
    return True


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
    print(f'Does this clear the new-part rung: {construction_is_real_here()}')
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
