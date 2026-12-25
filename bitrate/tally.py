""" tally.py - how adaptive mutations actually divide up, counted systematically.

WHY THIS EXISTS, AND WHAT IT IS NOT. Behe's 2010 review (Quarterly Review of
Biology 85:419-445) is the usual source for the claim that adaptive mutations
are overwhelmingly loss or modification of existing function. It was built while
that paper could not be obtained through any route tried here, so that the claim
would rest on sources that could be read rather than on one that could not.

The paper has since been OBTAINED - the user bought it - and read in full. Its
own tally is recorded in BEHE_TALLY below and its definitions in fct.py. This
module was not rewritten around it, for the reason given in the inclusion rule:
it is a narrative review, so it is not admitted to the screens counted here. The
two things are complementary rather than competing, and they agree.

Instead this is an INDEPENDENT tally, over sources that could be read in full.

THE INCLUSION RULE, fixed before the rows were filled in:
  1. Peer reviewed, and open enough to read at source. No narrative reviews -
     which excludes Behe's own paper, and would exclude it even if obtained.
  2. Systematic: a screen or meta-analysis spanning many genes or many
     conditions, with its scope stated as a number. Not a collection of
     anecdotes chosen by the author.
  3. Classifies adaptive changes by MECHANISM, so losses can be separated from
     amplifications and from regulatory rewiring.
  4. Counted whichever way the result falls.

WHAT THE SYSTEMATIC SCREENS FIND. The breakage result is real, it is large, and
it does not need Behe:

    Hottes 2013    beneficial null mutation in 139 of 144 conditions
    Klim 2024      nonsense rate above missense rate in 74% of 65 experiments
    Payen 2016     ~500 beneficial single-gene losses and amplifications
    Lang (2nd hand) 69 of 141 adaptive mutations frameshift or nonsense

So on frequency, the Behe-side claim is CORRECT and is confirmed by mainstream
work that never mentions him. This repository had no business doubting it, and
the ledger in devolve.py now rests on these sources rather than on his.

THE THREE COUNTERWEIGHTS, which the same screens supply, and which are the
reason the frequency result does not carry the conclusion it is usually asked to
carry:

  1. SCOPE. Every one of these results is about adaptation to a NOVEL condition
     measured over a SHORT run. Klim's own control: in yeast lab isolates in a
     relatively constant environment the nonsense rate runs about ten times
     BELOW the missense rate, with "very strong selection constraints preserving
     gene content". Hottes calls null mutations important "in the early stages
     of adaption". The dominance is a property of the experiment.

  2. LOSS IS NOT THE ONLY ROUTE FOUND. Payen 2016 screened deletions AND
     amplifications genome-wide in three conditions. Under sulfate limitation
     the dominant adaptive mutation was an AMPLIFICATION of the high-affinity
     sulfate transporter, not a loss. One of three conditions was won by gene
     copying.

  3. THE LOSSES ARE RECESSIVE, so the result is ploidy-dependent. Payen measured
     55 beneficial deletions in both haploid and diploid backgrounds: they
     "tended to be recessive, causing on average a 9.0% +/- 4.6 greater fitness
     increase in haploids than in diploids". A haploid screen is the condition
     most favourable to finding adaptive breakage, and that is what most of
     these screens are.

WHAT IS STILL MISSING AND CANNOT BE FILLED IN FROM HERE. None of these screens
counts gain of a NEW functional element, because none of them can: a deletion
collection cannot produce one, and a short run in a simple medium has, in
Lenski's own words about the LTEE, "closed the door on nearly all opportunities
for new functions to evolve". The denominator for a gain-of-function rate has
never been established by any of them. That is the same hole levels.py and
scaling.py found, arrived at from the direction of the mutation literature.
"""

import collections


Screen = collections.namedtuple('Screen', 'study scope finding source note')

SCREENS = (
    Screen(
        'Hottes et al. 2013', '144 conditions',
        'a beneficial null mutation in all but 5 of 144 conditions',
        'PLoS Genet 9(7):e1003617, PMC3708842, CC BY, read at source',
        'Transposon-mutagenised libraries plus a meta-analysis. Their words: "substantial '
        'adaptation can be achieved solely through loss of function mutations, which rewire '
        'the metabolism of the cell without gain of enzymatic or sensory function", and '
        'adaptive deletions of regulatory proteins and enzymes appear "in over half of the '
        'experimental conditions assayed".'),
    Screen(
        'Klim, Zielenkiewicz and Kaczanowski 2024', '65 experiments',
        'nonsense rate above missense rate in 74% of cases',
        'Sci Rep 14:7128, PMC10965932, CC BY, read at source',
        'Meta-analysis by modified dN/dS. Loss-of-function mutations "are almost exclusively '
        'adaptive in the majority of experiments". Their own yeast runs gave dNonsense/dS of '
        '4.96 in non-mutators and 1.14 in mutators.'),
    Screen(
        'Payen et al. 2016', 'almost all genes, 3 conditions',
        'about 500 single-gene losses or amplifications increased fitness',
        'PLoS Genet 12(10):e1006339, PMC5065121, CC BY, read at source',
        'Deletions AND amplifications of nearly every gene, fitness measured by pooled '
        'competition and barcode sequencing. 35% of mutations found in prior evolution '
        'experiments were shown advantageous. Under sulfate limitation the winner was an '
        'amplification, not a loss.'),
    Screen(
        'Lang et al., 1000 generations in yeast', '141 adaptive mutations',
        '69 of 141 were frameshift or nonsense',
        'reported by Klim 2024; primary NOT read here - second hand',
        'Carried because the figure is specific and its reporter was read at source, but it '
        'is one remove from the primary and is marked as such wherever it is used.'),
)

Counterweight = collections.namedtuple('Counterweight', 'point evidence source')

COUNTERWEIGHTS = (
    Counterweight(
        'the dominance is a property of the experiment, not of evolution',
        'in a relatively constant environment the nonsense rate runs about ten times BELOW '
        'the missense rate, with "very strong selection constraints preserving gene content"',
        'Klim 2024, the authors own control, read at source'),
    Counterweight(
        'gene copying wins where copying helps',
        'under sulfate limitation the dominant adaptive mutation was amplification of the '
        'high-affinity sulfate transporter: one of three conditions won by a gain of copies',
        'Payen 2016, read at source'),
    Counterweight(
        'adaptive breakage is recessive, so haploid screens flatter it',
        '55 beneficial deletions measured in both backgrounds "tended to be recessive, '
        'causing on average a 9.0% +/- 4.6 greater fitness increase in haploids than in '
        'diploids"',
        'Payen 2016, read at source'),
)

# Behe 2010 QRB 85:419-445. OBTAINED 2026-12-24: the user bought the paper and supplied it.
# His own count, verbatim from the text. See fct.py for the definitions behind it.
BEHE_TALLY = 2
BEHE_STATUS = ('obtained - the user bought the paper; read at source. His tally: "only two '
               'gain-of-FCT events have been reported", excluding virus experiments where '
               'elements were deliberately deleted and then restored. Still excluded from the '
               'screens above by the inclusion rule, being a narrative review, so it informs '
               'fct.py rather than the tally.')


def screens():
    """Every systematic source that cleared the inclusion rule."""
    return SCREENS


def first_hand():
    """The screens read at source, excluding anything second hand."""
    return tuple(s for s in SCREENS if 'NOT read here' not in s.source)


def conditions_with_adaptive_breakage():
    """Hottes' headline count, as (with, total)."""
    return 139, 144


def breakage_is_confirmed_without_behe():
    """The frequency claim stands on sources that never cite him."""
    return all('Behe' not in s.source and 'Behe' not in s.note for s in SCREENS)


def counterweights():
    """What the same screens say against the usual reading of the result."""
    return COUNTERWEIGHTS


def gain_of_function_denominator():
    """No screen here establishes a rate for gain of a new functional element.

    Returns None deliberately: a deletion collection cannot produce one, and a
    short run in a simple medium gives it no opportunity. The absence is the
    result, not a value waiting to be estimated.
    """
    return None


def main():
    """Print the tally, then everything that argues against reading it simply."""
    print('Adaptive mutation classes, from systematic screens only')
    print()
    for screen in SCREENS:
        hand = 'second hand' if screen not in first_hand() else 'read at source'
        print(f'  {screen.study}  ({screen.scope}, {hand})')
        print(f'      {screen.finding}')
    with_breakage, total = conditions_with_adaptive_breakage()
    print()
    print(f'Conditions with at least one beneficial null mutation: {with_breakage} of {total}')
    print(f'Confirmed without reference to Behe: {breakage_is_confirmed_without_behe()}')
    print()
    print('Counterweights, from the same screens:')
    for weight in COUNTERWEIGHTS:
        print(f'  - {weight.point}')
        print(f'      {weight.evidence}')
    print()
    print(f'Rate for gain of a NEW functional element: {gain_of_function_denominator()}')
    print(f'Behe 2010 QRB tally: {BEHE_TALLY} - {BEHE_STATUS}')


if __name__ == '__main__':
    main()
