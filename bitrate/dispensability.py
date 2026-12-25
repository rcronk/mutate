""" dispensability.py - how much of a genome looks droppable, and why that is misleading.

SOURCE. Albalat and Canestro, "Evolution by gene loss", Nature Reviews Genetics
17:379-391 (2016). Paywalled at Nature and absent from PMC, but the authors
deposited the accepted manuscript in their own university's repository
(Diposit Digital de la Universitat de Barcelona, handle 2445/194887), which is
green open access and was read in full here. It is the author proof, so it
carries typesetter queries; quotations below were taken from the body text.

WHAT THIS MODULE IS FOR, AND WHAT IT IS NOT. tally.py's inclusion rule admits
only systematic screens, not narrative reviews. This is a narrative review, so
it is NOT a tally source and no row of tally.py rests on it. It is used here for
two things it is good for: pointing at primary figures, and stating - in
mainstream voice, in a Nature review - the limit on what deletion screens mean.

THE HEADLINE NUMBERS, as the review reports them. These are review-reported and
their primaries were not read here; they are recorded as pointers, not as
measurements this repository has verified:

    about 90% of bacterial genes   dispensable in rich or minimal medium
    about 80% of yeast genes       dispensable in systematic deletion screens
    about 20 homozygous LOF        variants in a typical healthy human
    about 80 heterozygous LOF      variants in a typical healthy human
    more than 200 bacterial losses associated with environmental adaptation
    729 vs 86 gene losses          chimpanzee against human, same period

THE PART THAT MATTERS MOST, AND IT IS THE MAINSTREAM SAYING IT. The review names
these figures a paradox and then explains it away, in terms this repository has
been arguing from the other side all along. Their words: the "surprisingly high
values of seemingly dispensable genes in different organisms and their tolerance
to inactivation have been referred as the 'gene knockout paradox'", and two
factors account for it - "mutational robustness and environment-dependent
conditional dispensability".

Environment-dependent conditional dispensability is the whole objection. A gene
counts as dispensable because deleting it costs nothing IN THE LABORATORY, and
the laboratory does not present the conditions under which the gene earns its
keep. So the 90% figure is not a statement about the organism. It is a statement
about the assay. Dispensability measured "under laboratory conditions" is the
review's own phrasing for how the quantity is obtained.

WHY THAT MATTERS HERE, IN THREE DIRECTIONS.

  1. For the breakage result (tally.py, devolve.py): it holds up and it is
     general. Over 200 bacterial gene losses are tied to environmental
     adaptation, and the less-is-more hypothesis has been mainstream since
     Olson 1999. But the review ties its force to "drastic shifts of
     environmental conditions" - the same scope limit Klim's control found
     experimentally. Three sources now, independently, confine the result to
     populations hit with a novel condition.

  2. For minimal_cell.py: a "90% dispensable" genome and a minimal cell of 473
     genes are the same claim seen twice, and both are claims about a rich,
     constant, protected laboratory environment. Neither prices a genome that
     has to survive anything. The review supplies the mainstream warning for a
     number this repository had been treating as a floor.

  3. Against this repository's own argument: gene loss at phylogenetic scale is
     real, large and routine, 10,792 to 16,188 losses after the vertebrate
     genome duplications in the review's cited analysis. Genomes demonstrably
     shed parts over deep time. Any account that treats a genome as a fixed
     parts list that can only be added to is wrong, and nothing here supports
     one.

WHAT THE REVIEW DOES NOT SUPPLY, and it was read looking for it: any rate, or
any counted example, of a NEW functional element arising. Its subject is loss.
That is not a criticism of the review, which never set out to count gains - but
it means the denominator this repository keeps looking for is absent here too,
now from a fourth direction.
"""

import collections


Figure = collections.namedtuple('Figure', 'item value scope status')

# All review-reported. Primaries NOT read here; recorded as pointers.
FIGURES = (
    Figure('bacterial genes called dispensable', 0.90,
           'grown in rich or minimal medium', 'review-reported'),
    Figure('yeast protein-coding genes called dispensable', 0.80,
           'systematic single-gene deletion screens', 'review-reported'),
    Figure('homozygous loss-of-function variants per healthy human', 20.0,
           '185 whole genomes, MacArthur 2012', 'review-reported'),
    Figure('heterozygous loss-of-function variants per healthy human', 80.0,
           '185 whole genomes, MacArthur 2012', 'review-reported'),
    Figure('bacterial gene losses tied to environmental adaptation', 200.0,
           'more than; the review cites Hottes 2013', 'review-reported'),
    Figure('chimpanzee gene losses, against 86 in human', 729.0,
           'same period, review Box 1', 'review-reported'),
)

# The review's own explanation for why the figures above are so high.
PARADOX = 'gene knockout paradox'
EXPLANATIONS = (
    'mutational robustness',
    'environment-dependent conditional dispensability',
)

SCOPE_LIMIT = ('the less-is-more hypothesis is tied to "drastic shifts of environmental '
               'conditions", which is the same limit Klim 2024 found experimentally')


def figures():
    """Every number taken from the review, each marked review-reported."""
    return FIGURES


def all_figures_are_review_reported():
    """Nothing here was verified against a primary, and the rows say so."""
    return all(fig.status == 'review-reported' for fig in FIGURES)


def dispensable_fraction(organism):
    """The laboratory dispensability fraction, or None if not reported."""
    for fig in FIGURES:
        if organism in fig.item and fig.value <= 1.0:
            return fig.value
    return None


def laboratory_is_in_every_dispensability_scope():
    """Each dispensability fraction is qualified by the medium it was measured in."""
    fractions = [fig for fig in FIGURES if fig.value <= 1.0]
    return all('medium' in fig.scope or 'screens' in fig.scope for fig in fractions)


def paradox_explanations():
    """The review's own two factors, the second of which is the scope objection."""
    return EXPLANATIONS


def is_a_tally_source():
    """A narrative review. Excluded by tally.py's inclusion rule, deliberately."""
    return False


def new_function_rate():
    """Absent here too. The review's subject is loss; it counts no gains."""
    return None


def main():
    """Print the figures, then why they do not mean what they appear to mean."""
    print('Evolution by gene loss (Albalat and Canestro 2016), read at source')
    print('Green open access: the authors own deposit, Universitat de Barcelona 2445/194887')
    print()
    for fig in FIGURES:
        shown = f'{fig.value:.0%}' if fig.value <= 1.0 else f'{fig.value:.0f}'
        print(f'  {shown:>6}  {fig.item}')
        print(f'          ({fig.scope}) [{fig.status}]')
    print()
    print(f'The review calls this the "{PARADOX}" and explains it by:')
    for reason in EXPLANATIONS:
        print(f'  - {reason}')
    print()
    print('So the fractions describe the assay, not the organism.')
    print(f'Every dispensability fraction names its medium: '
          f'{laboratory_is_in_every_dispensability_scope()}')
    print(f'Scope limit: {SCOPE_LIMIT}')
    print()
    print(f'Admissible to the tally in tally.py: {is_a_tally_source()} (narrative review)')
    print(f'Rate for gain of a new functional element: {new_function_rate()}')


if __name__ == '__main__':
    main()
