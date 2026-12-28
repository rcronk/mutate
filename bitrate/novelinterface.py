""" novelinterface.py - the one question left standing, and what is actually known.

resurrection.py, valleys.py and omissions.py all converged on the same survivor:
no case anywhere measured the arrival of a NOVEL INTERFACE BETWEEN TWO PREVIOUSLY
UNRELATED PROTEINS. Every quote here was fetched and grep-matched against the
primary by this session.

THE DIRECT ANSWER IS STILL NO. No study reconstructs the origin of an interface
between two non-homologous proteins. There is no ancestral state in which two
unrelated subunits are shown to be unbound, and no laboratory evolution of a new
heterotypic interface between two unrelated natural proteins.

AND THE NEAREST CASES CARRY A TWIST THAT HELPS THE OBJECTION. The two
best-characterised de novo proteins that bind an ancient unrelated partner both
work by MIMICKING AN EXISTING PARTNER'S INTERFACE rather than by presenting a new
surface. Arabidopsis QQS binds NF-YC through motifs "similar to motifs within
NF-YB", the subunit it displaces. Yeast Mdf1 "mimics Mata1 in having a
three-helix-domain that can bind to Mat a 2". So even the cases offered as new
interfaces are re-use of an interface that already existed, which is the same
finding as updates 42 to 45, arrived at from a fourth direction.

BUT THE SHAPE TERM HAS BEEN MEASURED, AND IT CAME BACK GENERIC. This is the
hardest result in the file and it runs against the objection in fitgeometry.py.
Gao and Skolnick docked 244 "randomly generated, compact polyvaline structures"
dressed in "random protein sequences" into 20,000 artificial complexes
specifically to ask "whether the library of interfaces just reflects the physics
of packing bumpy protein structures or if evolution must be involved". About 83%
of real interfaces found a significant match among those random ones, at a mean
score of 0.291 against 0.317 for real-to-real. Interface GEOMETRY is close to
generic. What that does NOT show is that a random pair of proteins binds: a
matching backbone geometry and contact pattern is not an affinity. It prices
fitgeometry.py's SHAPE term, and only that term, and it prices it low.

THE TWO ROUTES TO THE SAME MACHINE DISAGREE BY 10^100, AND THE DISAGREEMENT IS
INFORMATIVE. For the flagellum core:

    bits route   23 fits x 19.9 bits, nothing selectable between = 458 bits
                 against a budget of 121.3. Broken by 337 bits.
    rate route   interfaces are gained at a measured 2-2.25e-8 per protein per
                 year, so 24 parts acquire the 46 interface ends needed in under
                 0.1 Gyr, inside a 4.2 Gyr window.

Both cannot be right, and the reconciliation is not a mystery: the bits route
prices g = 23 and the rate route assumes g = 1. A measured acquisition rate
counts interfaces gained one at a time, by co-option and duplication, which is
exactly what the rate literature says they are - paralogue and self interactions
are "three to seven times more likely to be conserved" than interactions between
unrelated proteins. So the factor of 10^100 between the two routes IS the g
question, in different units, for the third time. See `two_routes_disagree`.

A TRAP, AND IT IS THE KIND THIS PROJECT EXISTS TO CATCH. A 2025 Nature Genetics
review states that "Over 83% of de novo proteins in rice were observed to form
new protein complexes". The source says no such thing. Partners were chosen by
"highly correlated expression pattern", the complexes are AlphaFold2-Multimer
models, and the 83% is a count of predicted binding energies. There is no
pull-down, no co-immunoprecipitation and no structure behind it. "Observed" is
the review's word, not the data's. See `a_prediction_was_cited_as_an_observation`.

Run: python3 -m bitrate.novelinterface
"""

import collections
import sys

from bitrate import scale
from bitrate import weakest

Quote = collections.namedtuple('Quote', 'text source locator url verified')

# ---------------------------------------------------------------------------
# The direct answer.

THE_ORIGIN_HAS_NOT_BEEN_RECONSTRUCTED = True

NOT_FOUND = (
    'an ancestral state in which two non-homologous subunits are shown unbound',
    'laboratory evolution of a new interface between two unrelated natural proteins',
    'a measured fitness valley en route to a novel interface',
)

# ---------------------------------------------------------------------------
# The nearest cases, and why each is not the case wanted.

MIMICRY = 'mimics an existing partner interface'
HOMOLOGOUS_PAIR = 'both partners are the same scaffold'
NO_ORIGIN = 'interface characterised, origin not reconstructed'

Case = collections.namedtuple('Case', 'name partner evidence shortfall')

CASES = (
    Case('Arabidopsis QQS', 'NF-YC4 (conserved across eukaryotes)',
         'pull-down of 12-aa and 19-aa fragments; no co-crystal', MIMICRY),
    Case('yeast Mdf1', 'Mat alpha 2',
         'co-IP and Y2H; structure by prediction server only', MIMICRY),
    Case('human NCYM', 'GSK3 beta (ancient kinase)',
         'co-IP and GST pull-down; no interface mapping', NO_ORIGIN),
    Case('synthetic Z-domain pairs', 'another Z-domain',
         'four crystal structures, synthetic coevolution', HOMOLOGOUS_PAIR),
)

QQS_MIMICS = Quote(
    'identified a 7-aa consensus motif REQEIYV',
    'Li et al. 2018, Plant Biotechnol J 16:1807',
    'Results, "Potential QQS interactions with NF-Y"; the motif is "similar to '
    'motifs within NF-YB", the subunit QQS displaces. PMC renders every hyphen '
    'in this paper as U+2010, not ASCII',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC6330549/', True)

QQS_SAME_SITE = Quote(
    'bind to NF-YC at the same binding sites as NF-YB',
    'Li et al. 2018, Plant Biotechnol J 16:1807',
    'Results; the authors call this a proposal, not a measurement',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC6330549/', True)

MDF1_MIMICS = Quote(
    'mimics Mata1 in having a three-helix-domain that can bind to Mat a 2',
    'Review of de novo genes in yeast, PMC9544372',
    'Table 1, row for Li et al. 2010. Greek alpha renders as " a " in the '
    'stripped text; the published form is the alpha character',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC9544372/', True)

# ---------------------------------------------------------------------------
# The shape term, measured.

SHAPE_IS_GENERIC = Quote(
    '90% of native interfaces have a close structural neighbor with similar backbone',
    'Gao and Skolnick 2010, PNAS 107:22517',
    'Abstract; the full sentence begins "Even without structural similarity '
    'between individual monomers" and ends "C a geometry and interfacial '
    'contact pattern"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3012513/', True)

SIXTY_MILLION_TO_ONE_THOUSAND = Quote(
    'This is a remarkable reduction from 60 million geometrically possible '
    'dimeric structures to 1,000 known native interfaces.',
    'Gao and Skolnick 2010, PNAS 107:22517',
    'Results, "Completeness of the Interface Library"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3012513/', True)

THE_TEST_THEY_RAN = Quote(
    'Because these artificial interfaces are not subject to evolutionary '
    'pressure, we can explore whether the library of interfaces just reflects '
    'the physics of packing bumpy protein structures or if evolution must be '
    'involved.',
    'Gao and Skolnick 2010, PNAS 107:22517',
    'Results; this is the experiment that bears on "only a few parts can fit"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3012513/', True)

RANDOM_SEQUENCES_WERE_USED = Quote(
    'converted them to all-atom models using random protein sequences',
    'Gao and Skolnick 2010, PNAS 107:22517',
    'Results/Methods; applied to "244 randomly generated, compact polyvaline '
    'structures"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3012513/', True)

ARTIFICIAL_MATCHES_REAL = Quote(
    'about 83% of native interfaces find an artificial interface match with a '
    'significant score',
    'Gao and Skolnick 2010, PNAS 107:22517',
    'Results; mean IS-score 0.291 against 0.317 for native-to-native',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3012513/', True)

AUTHORS_OWN_CAVEAT = Quote(
    'Note that the estimate of number of possible quaternary structures ignores '
    'evolutionary selection, which likely dramatically reduces the number of '
    'dimeric structures utilized by nature in practice.',
    'Gao and Skolnick 2010, PNAS 107:22517',
    'Results, immediately after the 60-million sentence',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3012513/', True)

# ---------------------------------------------------------------------------
# The nearest laboratory experiment.

NAIVE_SURFACES = Quote(
    'protein Z-domain pairs that have no pre-existing interaction with one another',
    'Yang et al. 2026, Science 391:eadx6931',
    'Results, first paragraph; free author manuscript, Science version paywalled',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC12904254/', True)

SILENT_SURFACES_BIND_WORSE = Quote(
    'shallower energy landscape than natural binding sites, disfavoring tight binding',
    'Yang et al. 2026, Science 391:eadx6931',
    'Abstract; the authors attribute it to "evolutionary counter-selection"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC12904254/', True)

NOT_IN_ONE_STEP = Quote(
    'it is unlikely that a suitable constellation of mutations would arise '
    'simultaneously at the seed stage',
    'Yang et al. 2026, Science 391:eadx6931',
    'Discussion; the authors concede the simultaneity problem in their own words',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC12904254/', True)

# ---------------------------------------------------------------------------
# The rate route.

INTERFACE_GAIN_RATE = Quote(
    'the median number of interactions increases at a rate of 2-2.25',
    'Abrusan 2013, Genetics 195:1407',
    'Results; full form "2-2.25 x 10 -8 /year (7/311 MY and 15/760 MY)". The '
    'dash is an en dash U+2013 and a normaliser that converts it will fail the '
    'grep - this one did, and the quote is genuine',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3832282/', True)

PARALOGUE_INTERFACES_ARE_OLDER = Quote(
    'three to seven times more likely to be conserved from yeast to fly and '
    'worm than interactions between unrelated proteins',
    'Pereira-Leal et al. 2007, Genome Biol 8:R51',
    'Results, "Homomeric interactions and interactions between paralogues '
    'precede interactions between unrelated proteins"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC1895999/', True)

PPI_GAIN_PER_YEAR = (2.0e-8, 2.25e-8)
FLAGELLUM_PARTS = 24
WINDOW_GYR = 4.2

# ---------------------------------------------------------------------------
# The trap.

ALPHAFOLD_NOT_OBSERVATION = Quote(
    'suggesting that most of de novo genes (83%) can form highly compact and '
    'high-affinity complexes',
    'Chen et al. 2024, Genome Biol Evol 16:evae107',
    'Results; the figure is a count of AlphaFold2-Multimer models, not of '
    'measured complexes',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC11149777/', True)

PARTNERS_CHOSEN_BY_COEXPRESSION = Quote(
    'highly correlated expression pattern',
    'Chen et al. 2024, Genome Biol Evol 16:evae107',
    'Methods, "The Analyses of Protein Complex Based on AlphaFold2-Multimer"; '
    'one of four criteria by which partners were chosen rather than measured',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC11149777/', True)

REVIEW_SAID_OBSERVED = ('Over 83% of de novo proteins in rice were observed to '
                        'form new protein complexes')
REVIEW_SOURCE = ('Xia et al. 2025, Nat Genet 57:295, read as an author PDF, '
                 'not the version of record')
REVIEW_QUOTE_VERIFIED_HERE = False

QUOTES = (QQS_MIMICS, QQS_SAME_SITE, MDF1_MIMICS, SHAPE_IS_GENERIC,
          SIXTY_MILLION_TO_ONE_THOUSAND, THE_TEST_THEY_RAN, RANDOM_SEQUENCES_WERE_USED,
          ARTIFICIAL_MATCHES_REAL, AUTHORS_OWN_CAVEAT, NAIVE_SURFACES,
          SILENT_SURFACES_BIND_WORSE, NOT_IN_ONE_STEP, INTERFACE_GAIN_RATE,
          PARALOGUE_INTERFACES_ARE_OLDER, ALPHAFOLD_NOT_OBSERVATION,
          PARTNERS_CHOSEN_BY_COEXPRESSION)


def verified_quotes():
    """ :return: Quotes this session fetched and grep-matched itself. """
    return tuple(q for q in QUOTES if q.verified)


def the_question_is_still_open():
    """ :return: (True while no origin has been reconstructed, what is missing). """
    return THE_ORIGIN_HAS_NOT_BEEN_RECONSTRUCTED, NOT_FOUND


def every_near_case_falls_short():
    """ :return: ((case, shortfall), ...) for all four, with none left unexplained. """
    return tuple((c.name, c.shortfall) for c in CASES)


def the_de_novo_cases_are_mimicry():
    """ :return: (how many of the natural cases mimic, the quotes).

    Both best-characterised de novo proteins that bind an ancient unrelated
    partner do it by reproducing a motif from the partner they displace. That
    makes them re-use of an existing interface, not arrival of a new one.
    """
    count = sum(1 for c in CASES if c.shortfall == MIMICRY)
    return count, (QQS_MIMICS, MDF1_MIMICS)


def shape_came_back_generic():
    """ :return: (the test, the result, the caveat).

    Against the objection. Random compact structures in random sequences, docked
    without any evolutionary pressure, reproduce most real interface geometries.
    The caveat is that geometry is not affinity, and the authors state their own.
    """
    return THE_TEST_THEY_RAN, ARTIFICIAL_MATCHES_REAL, AUTHORS_OWN_CAVEAT


def geometry_is_not_affinity():
    """ :return: Why a matching interface geometry does not price a working fit.

    This is the mirror of fitgeometry.may_be_multiplied. A random docked model
    with the right backbone geometry and contact pattern has not been shown to
    bind anything. Gao and Skolnick price the SHAPE term low; they do not touch
    the affinity term, which stays at 19.9 to 33.2 bits.
    """
    return ('a matching backbone geometry and contact pattern is not an affinity; '
            'the 83% figure is a count of structural neighbours among docked models, '
            'not of complexes that were shown to form')


def interfaces_gained(gyr, parts=FLAGELLUM_PARTS):
    """ :return: (low, high) interface ends gained by `parts` proteins in `gyr`. """
    years = gyr * 1e9
    return tuple(rate * years * parts for rate in PPI_GAIN_PER_YEAR)


def interface_ends_needed(fits=None):
    """ :return: Interface ends the flagellum core needs; each fit has two. """
    fits = scale.FITS[0][1] if fits is None else fits
    return 2 * fits


def two_routes_disagree(fits=None, bits_per_fit=None, cells=None):
    """ :return: (bits-route cost, budget, gyr the rate route needs, they disagree).

    The same machine, priced two ways. The bits route assumes nothing is
    selectable until all the fits are present; the rate route counts interfaces
    arriving one at a time. The gap between them is not a contradiction in the
    data, it is the g question restated.
    """
    fits = scale.FITS[0][1] if fits is None else fits
    bits_per_fit = min(scale.BITS_PER_FIT) if bits_per_fit is None else bits_per_fit
    cost = fits * bits_per_fit
    budget = weakest.budget_bits(cells)
    needed = interface_ends_needed(fits)
    gyr = needed / (PPI_GAIN_PER_YEAR[0] * 1e9 * FLAGELLUM_PARTS)
    return cost, budget, gyr, cost > budget and gyr < WINDOW_GYR


def the_disagreement_is_g_again():
    """ :return: (what each route assumes about g, the common unknown). """
    return (('bits route', 'g equals every fit in the machine'),
            ('rate route', 'g equals one, interfaces arrive singly'),
            'neither route measures g; they assume opposite extremes of it')


def the_rate_counts_the_easy_kind():
    """ :return: (the quote, why the measured rate is not a rate of novel interfaces).

    The acquisition rate is drawn from interactions correlated with gene age in
    extant genomes. The same literature reports that the conserved ones are
    disproportionately self-interactions and paralogue dimers, so the rate is
    dominated by exactly the route this module is trying to exclude.
    """
    return PARALOGUE_INTERFACES_ARE_OLDER, (
        'the measured rate is dominated by homomers and paralogue dimers, which '
        'are the cases resurrection.py already found and set aside')


def a_prediction_was_cited_as_an_observation():
    """ :return: (the review's wording, the source's wording, verified here). """
    return (REVIEW_SAID_OBSERVED, (ALPHAFOLD_NOT_OBSERVATION, PARTNERS_CHOSEN_BY_COEXPRESSION),
            REVIEW_QUOTE_VERIFIED_HERE)


def this_goes_against_the_thesis():
    """ :return: True; the shape term and the rate route both came back favourable to chance. """
    return True


def what_survives_for_the_objection():
    """ :return: Lines stating what is left after the unfavourable results. """
    return (
        'The origin of an interface between two non-homologous proteins has '
        'still never been reconstructed. That is unchanged.',
        'Both natural de novo cases work by mimicking the interface of the '
        'partner they displace, so neither is a new surface.',
        'The nearest laboratory experiment used two copies of the same scaffold, '
        'and found that surfaces with no binding history bind worse.',
        'Gao and Skolnick price interface GEOMETRY, not affinity. The 19.9 to '
        '33.2 bits per fit is untouched by their result.',
        'The measured acquisition rate is dominated by homomers and paralogue '
        'dimers, which is the route already set aside.',
    )


def what_this_does_not_settle():
    """ :return: Lines naming the limits of this module. """
    return (
        'No peer-reviewed critique of Gao and Skolnick 2010 was located or read '
        'here, and a result this load-bearing needs one.',
        'The Nature Genetics review sentence was reported by a subagent from an '
        'author PDF and was NOT grep-matched here. REVIEW_QUOTE_VERIFIED_HERE is '
        'False; nothing in this module depends on it.',
        'Li et al. 2010, the MDF1 primary, returned HTTP 503 and is unread. The '
        'mimicry quote is a later review characterising it.',
        'Abrusan 2013 counts interactions detected by two-hybrid methods in '
        'extant genomes; their false-positive rate is not assessed here.',
        'The QQS interface is mapped by fragment pull-down with no structure, '
        'and the binding model is the authors\' proposal.',
    )


def _print_cases(out):
    """ Writes the four near cases and the shortfall of each. """
    out.write('Nearest cases, and why each is not the case wanted:\n')
    for name, shortfall in every_near_case_falls_short():
        out.write(f'  {name:<28}{shortfall}\n')


def _print_routes(out):
    """ Writes the two-route disagreement and its resolution. """
    cost, budget, gyr, disagree = two_routes_disagree()
    out.write('\nFlagellum core, two routes:\n')
    out.write(f'  bits route  {cost:.0f} bits against a budget of {budget:.1f}\n')
    out.write(f'  rate route  needed in {gyr:.3f} Gyr, inside a {WINDOW_GYR} Gyr window\n')
    out.write(f'  they disagree: {disagree}\n')
    for route, assumption in the_disagreement_is_g_again()[:2]:
        out.write(f'    {route:<12}{assumption}\n')
    out.write(f'    {the_disagreement_is_g_again()[2]}\n')


def main():
    """ Prints the answer, the near cases, the shape result and the trap. """
    out = sys.stdout
    still_open, missing = the_question_is_still_open()
    out.write(f'Origin of a novel interface reconstructed anywhere: '
              f'{not still_open}\n')
    for item in missing:
        out.write(f'  missing: {item}\n')

    _print_cases(out)
    count, _ = the_de_novo_cases_are_mimicry()
    out.write(f'  of these, working by mimicry: {count}\n')

    out.write('\nThe shape term was measured, and came back generic:\n')
    for quote in shape_came_back_generic():
        out.write(f'  "{quote.text}"\n      {quote.source}\n')
    out.write(f'  but: {geometry_is_not_affinity()}\n')

    _print_routes(out)

    review, sources, verified = a_prediction_was_cited_as_an_observation()
    out.write(f'\nA review says: "{review}"\n')
    out.write(f'  verified here: {verified}\n')
    for quote in sources:
        out.write(f'  the source says: "{quote.text}"\n      {quote.locator}\n')

    out.write('\nWhat survives for the objection:\n')
    for line in what_survives_for_the_objection():
        out.write(f'  * {line}\n')
    out.write('\nWhat this does not settle:\n')
    for line in what_this_does_not_settle():
        out.write(f'  * {line}\n')
    out.write(f'\nVerified quotes: {len(verified_quotes())} of {len(QUOTES)}\n')


if __name__ == '__main__':
    main()
