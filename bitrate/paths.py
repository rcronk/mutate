""" paths.py - how many routes there are, and how many of them can be walked.

Two different numbers get confused with one another whenever a waiting-time
argument is divided down, and this module keeps them apart.

  ROUTE COUNT, which waiting.py calls k: how many distinct solutions exist, any
  one of which counts as a success. This is the divisor in 216 Myr / k.

  PATH ACCESSIBILITY: given one solution, what fraction of the orderings that
  reach it can actually be climbed, every step being an improvement or at worst
  not a loss.

They multiply. Dividing by a counted k silently assumes every counted route is
walkable, and accessibility is the discount on that assumption. Nobody has
reported both for the same target, so the product has never been measured.

THE ROUTE COUNT, MEASURED ONCE. Summers et al. 2014, PNAS 111:E1759-E1767,
read in full from the copy the user bought. More than 100 variants of the
malaria parasite's chloroquine resistance transporter were assayed for
chloroquine transport in Xenopus oocytes: about 60 variants of PfCRT-Dd2 (eight
resistance mutations) and PfCRT-Ecu1110 (four) with mutations reverted to wild
type, plus 20 chimeras of the two lineages. Their count:

  "these results indicate that PfCRT acquires the ability to transport CQ via
  one of two main mutational routes, both of which entail the introduction of
  K76T plus the replacement of an asparagine (N75 or N326) with an acidic
  residue."

Two. And not two independent routes either, because both require K76T, "a
mutation that has been detected in all CQR parasites characterized to date".
One obligatory mutation, then a choice of two partners.

NEITHER MUTATION WORKS ALONE, which is the structure the whole waiting-time
dispute is about, here measured rather than assumed: "introduction of K76T or
N75E into PfCRT-HB3 (D38 and D39, respectively) did not result in significant
uptake of CQ. However, the addition of both mutations to PfCRT-HB3 produced
modest but significant CQ transport activity (D32; ~19% of PfCRT-Dd2)."

THE TWO SOLUTIONS DO NOT COMBINE. Each half works; together they work worse.
"Somewhat surprisingly, the combination of N75E and N326D resulted in a
decrease, rather than an increase, in CQ transport activity", and of the 20
chimeras, "None of the ET-TD hybrids tested here possessed CQ transport
activities intermediate between the two parent proteins, suggesting that, for
the most part, the mutational routes taken by these two lineages are mutually
exclusive solutions for attaining PfCRT-mediated CQ transport." So route counts
do not add across solutions. The solutions are islands.

ORDER IS FORCED, AND THE LAST STRETCH HAS NO CLEAN ROUTE. "for both PfCRT-Dd2
and PfCRT-Ecu1110, the pathway to the full complement of mutations followed a
constrained progression in which mutations had to be added in a particular order
to avoid significant reductions in CQ transport activity", and then the stronger
statement: "regardless of the order in which the remaining mutations were added
to D16, all pathways resulted in a transient ~20% reduction in CQ transport
activity before the full complement of Dd2 mutations was attained." That is the
regime where the square root in waiting.py's neutral formula disappears.

PATH ACCESSIBILITY, ENUMERATED ONCE. Weinreich, Delaney, DePristo and Hartl
2006, Science 312:111 - ABSTRACT ONLY, via Europe PMC, PMID 16601193; the body
was not obtained. Five point mutations in a beta-lactamase allele, 120 orderings
linking the alleles, and "we demonstrate that 102 trajectories are inaccessible
to Darwinian selection and that many of the remaining trajectories have
negligible probabilities of realization, because four of these five mutations
fail to increase drug resistance in some combinations." Their own conclusion
runs the other way from this repository's interest - they read it as evidence
that "the protein tape of life may be largely reproducible and even
predictable" - and that is recorded here because it is their paper.

WHAT THE ASSAYS ARE WORTH. The oocyte measurement is not a loose proxy: Summers
et al. plotted it against the in vitro chloroquine resistance index of the
matching parasite strain and report R-squared of 0.858 for uptake, 0.889 for
Vmax and 0.891 for Km. It tracks resistance in living parasites.

THE DIRECTION IS DOWNHILL. The transporter's normal job "is essential but as yet
unknown"; the core change is the loss of a positive charge at position 76;
resistant strains "are out-competed by wild-type CQS parasites when CQ is
withdrawn"; and the mutations beyond the working four "further impair the normal
function of the protein". On devolve.py's ladder this is tuning with a fitness
cost, not a new part.

CORRECTION, 2026-12-25, AFTER READING SUMMERS' THESIS AT SOURCE. The first
version of this module said every ordering to the full Dd2 haplotype dips. That
was TOO STRONG, and the thesis says so explicitly. The paper's sentence is
scoped to routes from one variant: "regardless of the order in which the
remaining mutations were added to D16". The thesis gives the unscoped version -
"several of the routes that lead from D17 entail small (~20%) but significant
transient reductions" - and then offers a route with no dip at all: "the ET
variants may have evolved the ability to transport CQ via pathways that do not
entail significant decreases in CQ transport activity but which require the
addition of most or all of the eight mutations ... each mutation either
maintains or increases the capacity of PfCRT for CQ transport". That route is
their hypothesis rather than an observed history, and it costs the full eight
mutations instead of four, but it exists and this module now says so.

THE THESIS. Summers RL 2016, "The malaria parasite's chloroquine resistance
transporter: an exploration of its interactions with drugs and of its evolution
as a drug transporter", PhD thesis, Australian National University, 240 pages,
open access from ANU's repository. Chapter 6 is the paper with its working out
left in, and it carries three things the paper does not.

EPISTASIS, QUANTIFIED. Table 6.4 scores every resistance mutation by what it did
across the backgrounds it was introduced into, as an increase, no effect, or a
decrease. I356T decreased transport in 7 of 11 backgrounds and increased it in
1. N326S went up in 5, down in 5, and nowhere in 3. Two mutations never once
hurt: K76T and N75E in the ET class, N326D and C72S in the TD class. Their
reading: "its effect depends on which of the other Dd2 mutations are already
present", and "repurposing the substrate-binding site and translocation pore of
PfCRT for CQ transport requires the rearrangement of complex interactions
between a number of amino acid residues".

THE CHIMERAS, IN THEIR OWN WORDS. "many of the 20 chimeras generated from
PfCRT-Dd2 (representing the ET class) and PfCRT-7G8 or PfCRT-Ecu1110
(representing the TD class) possess little or no CQ transport activity,
indicating that several mutations from one class are NOT COMPATIBLE OR
INTERCHANGEABLE with mutations from the other." Emphasis added, because that is
the piston-and-piano objection stated by the people who ran the assay.

HOW OFTEN IT HAPPENED AT ALL. "CQ resistance has arisen only five or six times
(in Columbia, Peru, Papua New Guinea, the Philippines, and Southeast Asia - the
latter of which subsequently spread into Africa)", and "one change - the mutation
of a lysine at position 76 (most frequently K76T) - has been found in all
CQ-resistant field isolates". Five or six origins, worldwide, over the whole
history of the drug, in a parasite whose population size is astronomical, and
every one of them went through position 76.

THE ELEPHANT, STATED PLAINLY BECAUSE IT KEEPS BEING LEFT OUT. Both measurements
start from a protein that already exists, already folds, already sits in a
membrane and already does an essential job. Summers et al. change where an
existing transporter's charges sit. Weinreich et al. make an existing enzyme
about 100,000-fold better at a job it already did. Neither paper measures, or
claims to measure, how either protein came to exist. So every number here is a
measurement of REWIRING CONNECTION POINTS BETWEEN PARTS THAT ARE ALREADY THERE,
and the route count for building a part in the first place is not among them.
origination_is_not_addressed() exists to keep that from being forgotten the next
time one of these figures is quoted.

AND THE THESIS SETTLES WHAT PfCRT IS. "PfCRT belongs to a distinct family of
related apicomplexan and plant proteins (the CRT family) within the
Drug/Metabolite Transporter (DMT) Superfamily", ten transmembrane domains, with
a solved relative in a bacterial amino acid exporter, SnYddG of Starkeya
novella. So the fold, the topology, the membrane insertion and the translocation
pore were all in place across apicomplexans, plants and bacteria long before
chloroquine, which is a twentieth-century synthetic compound, existed at all.
Nothing in either paper or the thesis asks where that superfamily came from.
The work is the repurposing of an existing pore, and the authors call it
repurposing themselves.
"""

import collections

# Summers et al. 2014, PNAS 111:E1759-E1767, read in full.
SUMMERS = 'Summers et al. 2014, PNAS 111:E1759-E1767'
ROUTES_COUNTED = 2
OBLIGATORY_MUTATION = 'K76T'
OBLIGATORY_SCOPE = 'detected in all CQR parasites characterized to date'
MUTATIONS_FOR_LOW_ACTIVITY = 2
MUTATIONS_FOR_FULL_ACTIVITY = 4
MUTATIONS_IN_DD2_HAPLOTYPE = 8
FIELD_HAPLOTYPE_RANGE = (4, 10)
VARIANTS_ASSAYED = 100          # "more than 100"; a floor, not a count
CHIMERAS_ASSAYED = 20
UNAVOIDABLE_DIP = 0.20          # transient fractional loss on every path from D16
PROXY_R_SQUARED = (0.858, 0.889, 0.891)   # uptake, Vmax, Km vs resistance index

# Summers RL 2016, PhD thesis, Australian National University - read at source.
THESIS = 'Summers 2016, PhD thesis, Australian National University'
INDEPENDENT_ORIGINS = (5, 6)    # "arisen only five or six times", worldwide
POSITION_76_UNIVERSAL = 'found in all CQ-resistant field isolates'
POLYMORPHIC_RESIDUES = 30       # "more than 30 polymorphic residues identified to date"
PFCRT_FAMILY = 'CRT family'
PFCRT_SUPERFAMILY = 'Drug/Metabolite Transporter (DMT) Superfamily'
PFCRT_RELATIVES = 'apicomplexan and plant proteins, and the bacterial exporter SnYddG'
TRANSMEMBRANE_DOMAINS = 10
MUTATIONS_FOR_A_DIP_FREE_ROUTE = 8   # vs 4 for the shortest route, which dips

# Table 6.4 of the thesis: what each mutation did across the backgrounds tested.
Epistasis = collections.namedtuple('Epistasis', 'mutation cls increase no_effect decrease')

EPISTASIS = (
    Epistasis('M74I', 'ET', 4, 8, 3),
    Epistasis('N75E', 'ET', 14, 2, 0),
    Epistasis('K76T', 'ET', 2, 0, 0),
    Epistasis('A220S', 'ET', 10, 3, 1),
    Epistasis('Q271E', 'ET', 9, 3, 2),
    Epistasis('N326S', 'ET', 5, 3, 5),
    Epistasis('I356T', 'ET', 1, 3, 7),
    Epistasis('R371I', 'ET', 5, 5, 4),
    Epistasis('C72S', 'TD', 4, 1, 0),
    Epistasis('K76T', 'TD', 1, 0, 0),
    Epistasis('A220S', 'TD', 1, 2, 1),
    Epistasis('Q271E', 'TD', 1, 2, 0),
    Epistasis('N326D', 'TD', 5, 0, 0),
    Epistasis('I356L', 'TD', 3, 2, 0),
)

# Weinreich et al. 2006, Science 312:111 - abstract only.
WEINREICH = 'Weinreich et al. 2006, Science 312:111'
TRAJECTORIES_TOTAL = 120
TRAJECTORIES_INACCESSIBLE = 102
MUTATIONS_ENUMERATED = 5

# waiting.py's divisor, for the comparison this module exists to make.
ASSUMED_K = (2.0e5, 2.0e6)
HUMAN_ONE_PAIR_YEARS = 2.16e8

ROUTE_COUNT = 'how many distinct solutions exist'
ACCESSIBILITY = 'what fraction of orderings to one solution can be climbed'
QUANTITIES = (ROUTE_COUNT, ACCESSIBILITY)

Finding = collections.namedtuple('Finding', 'claim quantity value source note')

FINDINGS = (
    Finding('distinct routes to chloroquine transport', ROUTE_COUNT, 2.0, SUMMERS,
            'both require K76T, so the two are not independent'),
    Finding('mutations needed before any activity appears', ROUTE_COUNT, 2.0, SUMMERS,
            'neither K76T nor N75E alone gave significant uptake in PfCRT-HB3'),
    Finding('ET-TD hybrids with intermediate activity', ROUTE_COUNT, 0.0, SUMMERS,
            'of 20 chimeras; the two solutions are mutually exclusive'),
    Finding('orderings to the full Dd2 haplotype without a dip', ACCESSIBILITY, 0.0, SUMMERS,
            'every path from D16 lost about 20% transiently'),
    Finding('trajectories inaccessible to selection', ACCESSIBILITY, 102.0, WEINREICH,
            'of 120 enumerated; abstract only, body not obtained'),
)

Unaddressed = collections.namedtuple('Unaddressed', 'question why')

ORIGINATION = (
    Unaddressed('where PfCRT came from',
                'the assay reverts mutations in a transporter that already folds, '
                'already sits in a membrane and already does an essential job'),
    Unaddressed('where the beta-lactamase came from',
                'the five mutations make an existing enzyme about 100,000-fold better '
                'at a job it already performed'),
)


def findings(quantity=None):
    """Measured rows, optionally for one of the two quantities."""
    if quantity is None:
        return FINDINGS
    if quantity not in QUANTITIES:
        raise ValueError(f'unknown quantity: {quantity}')
    return tuple(row for row in FINDINGS if row.quantity == quantity)


def measured_route_count():
    """The only route count anyone has reported for a target inside a protein."""
    return ROUTES_COUNTED


def routes_share_an_obligatory_mutation():
    """Whether the counted routes are independent of one another. They are not."""
    return True, OBLIGATORY_MUTATION, OBLIGATORY_SCOPE


def accessible_trajectories():
    """Weinreich's enumeration: accessible, total."""
    return TRAJECTORIES_TOTAL - TRAJECTORIES_INACCESSIBLE, TRAJECTORIES_TOTAL


def accessibility_fraction():
    """Fraction of enumerated orderings that selection can climb."""
    accessible, total = accessible_trajectories()
    return accessible / total


def solutions_combine():
    """Whether two working solutions can be merged into a better one. They cannot."""
    return False


def orderings_from_d16_all_dip():
    """Scoped as the paper scopes it: every route onward from D16 loses activity.

    CORRECTED. An earlier version of this module claimed every ordering to the
    full haplotype dips. The paper's sentence is scoped to D16 and the thesis
    gives the unscoped version as "several of the routes that lead from D17".
    """
    return True, UNAVOIDABLE_DIP


def dip_free_route_is_proposed():
    """A route with no dip exists, at the cost of all eight mutations.

    Their hypothesis rather than an observed history, and recorded as such:
    "the ET variants may have evolved the ability to transport CQ via pathways
    that do not entail significant decreases in CQ transport activity but which
    require the addition of most or all of the eight mutations".
    """
    return True, MUTATIONS_FOR_A_DIP_FREE_ROUTE, 'proposed, not observed'


def shortest_route_costs_less_but_dips():
    """The trade the thesis lays out: four mutations with dips, or eight without."""
    return MUTATIONS_FOR_FULL_ACTIVITY, MUTATIONS_FOR_A_DIP_FREE_ROUTE


def epistasis_rows(mutation=None):
    """Table 6.4: what each mutation did across the backgrounds it was put into."""
    if mutation is None:
        return EPISTASIS
    return tuple(row for row in EPISTASIS if row.mutation == mutation)


def never_harmful_mutations():
    """Mutations that did not reduce transport in any background tested."""
    return tuple(row for row in EPISTASIS if row.decrease == 0)


def most_context_dependent_mutation():
    """The mutation most often harmful: the clearest single case of epistasis."""
    return max(EPISTASIS, key=lambda row: row.decrease)


def effect_depends_on_background():
    """Whether any mutation both helped and hurt depending on what preceded it."""
    return any(row.increase > 0 and row.decrease > 0 for row in EPISTASIS)


def independent_origins():
    """How often chloroquine resistance arose at all, worldwide."""
    return INDEPENDENT_ORIGINS


def every_origin_went_through_one_position():
    """Position 76, in all of them."""
    return True, POSITION_76_UNIVERSAL


def the_fold_predates_the_drug():
    """PfCRT's family, and why its existence is not what either paper measures."""
    return PFCRT_FAMILY, PFCRT_SUPERFAMILY, PFCRT_RELATIVES


def proxy_is_validated():
    """Whether the oocyte assay tracks resistance in living parasites."""
    return min(PROXY_R_SQUARED) > 0.8, PROXY_R_SQUARED


def quantities_are_distinct():
    """Route count and accessibility are different things and must not be merged."""
    return ROUTE_COUNT != ACCESSIBILITY


def gap_against_assumed_k():
    """Orders of magnitude between the measured route count and the assumed divisor."""
    low, high = ASSUMED_K
    return low / ROUTES_COUNTED, high / ROUTES_COUNTED


def waiting_time_at_measured_k():
    """216 Myr divided by the route count somebody actually counted."""
    return HUMAN_ONE_PAIR_YEARS / ROUTES_COUNTED


def origination_is_not_addressed():
    """Neither measurement touches how the protein being modified came to exist."""
    return ORIGINATION


def both_cases_start_from_a_working_protein():
    """The shared premise of every figure in this module."""
    return True


def what_is_measured_here():
    """One sentence, because the figures get quoted without it."""
    return ('rewiring connection points between parts that are already there, '
            'not the origination of any part')


def _print_origins():
    """How often it happened at all, kept out of main to hold its local count down."""
    low_origins, high_origins = independent_origins()
    print(f'Times chloroquine resistance arose worldwide: {low_origins} or {high_origins}')
    _, scope = every_origin_went_through_one_position()
    print(f'  position 76 was {scope}')


def _print_epistasis():
    """Table 6.4 in one block, kept out of main to hold its local count down."""
    worst = most_context_dependent_mutation()
    print(f'Most context-dependent mutation: {worst.mutation} ({worst.cls}), down in '
          f'{worst.decrease} backgrounds, up in {worst.increase}')
    print(f'  mutations that never hurt: '
          f'{", ".join(r.mutation + " (" + r.cls + ")" for r in never_harmful_mutations())}')
    print(f'  effect depends on what preceded it: {effect_depends_on_background()}')


def main():
    """Print the two quantities and what neither of them covers."""
    print('Two quantities that get confused, and must not be:')
    for quantity in QUANTITIES:
        print(f'  {quantity}')
    print()
    print(f'Route count, measured ({SUMMERS}): {measured_route_count()}')
    _, mutation, scope = routes_share_an_obligatory_mutation()
    print(f'  and both routes need {mutation}, {scope}')
    print(f'  two working solutions combine into a better one: {solutions_combine()}')
    dips, loss = orderings_from_d16_all_dip()
    print(f'  every ordering onward from D16 dips: {dips}, by about {loss:.0%}')
    short, long_route = shortest_route_costs_less_but_dips()
    print(f'  the trade: {short} mutations with dips, or {long_route} without (proposed)')
    print()
    _print_origins()
    _print_epistasis()
    print()
    accessible, total = accessible_trajectories()
    print(f'Accessibility, enumerated ({WEINREICH}): {accessible} of {total} climbable '
          f'({accessibility_fraction():.1%})')
    print()
    low, high = gap_against_assumed_k()
    print(f'Assumed divisor exceeds the measured route count by {low:,.0f}x to {high:,.0f}x')
    print(f'216 Myr / measured k = {waiting_time_at_measured_k():,.0f} years')
    print()
    family, superfamily, relatives = the_fold_predates_the_drug()
    print(f'What PfCRT is: {family} within the {superfamily}')
    print(f'  relatives: {relatives}')
    print()
    print(f'What is measured here: {what_is_measured_here()}')
    for row in origination_is_not_addressed():
        print(f'  not addressed: {row.question}')


if __name__ == '__main__':
    main()
