""" firstinterface.py - the experiment that would price a first interface.

Step 3 of three the user asked for on 2026-12-27. Thread 5's standing verdict
is that NO MEASURED COST EXISTS for a first protein-protein interface arising
unguided: all four items in the interface table supply design, and two are
re-specification of something that already worked. The honest contribution,
since the data does not exist, is to write down exactly what the experiment
would have to be, work out how big it would have to be, and say where it stops
being possible.

CORRECTED 2026-12-27, the same day, after the user asked why nobody had run it.
THE ANSWER IS THAT SOMEBODY DID, in 2001, at thirty times the scale this module
said was needed. Wilson, Keefe and Szostak selected from about 1e13 molecules of
88 CONTIGUOUS RANDOM AMINO ACIDS - no scaffold, no disulfide constraints - against
streptavidin, a protein target, and got 20 distinct binders with dissociation
constants down to 5 nM. That satisfies conditions 1, 2 and 4 below and exceeds the
3e11 this module called for. The claim "nobody has run it" was wrong, and it was
wrong because this repository checked its own four-item table instead of the
literature.

WHAT SURVIVES THE CORRECTION, and it is narrower and better. Every one of those
20 binders carries an HPQ motif, and the crystal structures show "the HPQ motif
inserts itself into the biotin-binding cleft". Most carry TWO HPQ motifs, spanning
two of streptavidin's four biotin sites, so the nanomolar figure is avidity on a
tetramer. HPQ was already known from earlier phage display. So the experiment
prices the rediscovery of a known ligand-mimicking motif against a deep, famous
pocket. It does not price complementarity to an arbitrary protein surface.

So the gap is not scale, and never was. See `why_nobody_has_run_it`.

WHAT THE EXPERIMENT MUST SATISFY. Each condition below is here because one of
the four existing items fails it. They are not a wish list; they are the list
of ways the question has been dodged.

  1. NO SCAFFOLD. The library is random sequence, not variants of a folded,
     natural-derived framework with chosen positions. (PANCS-Binder is an
     affibody scaffold; Yang 2026's libraries are designed.)
  2. NO TRIAGE. No computational docking or structure filter stands between the
     library and the assay. (Yang 2026 triages by docking.)
  3. FIXED TARGET. The target surface is pre-existing and may not be
     redesigned, co-evolved or induced to accommodate the binder. This is the
     COMPLEMENTARITY_TEST in denovo.py, applied to the experiment itself.
  4. FIRST, NOT RE-SPECIFIED. The target must not be one the library's
     ancestors already bound. (ParD3/ParE re-specifies an existing interface
     between recent paralogs.)
  5. UNCHOSEN READOUT. The detection threshold is set before the library is
     seen, and the assay is not engineered until binding becomes detectable.

WHY A NEGATIVE RESULT IS THE LIKELY ONE, AND WHY THAT IS FINE. A library of N
with no hits bounds the density below 3/N at about 95% confidence - the rule of
three, which binderdensity.py already uses. A bound is a measurement. The
experiment is worth specifying even though it will probably return zero, because
zero at a stated N is the number thread 5 has never had.

WHAT THIS MODULE DOES NOT CLAIM. It does not predict the density. It takes the
range implied by this repository's own anchors and asks what each value would
cost to test.
"""

import collections
import math

from bitrate import threshold

# Display capacities, read at source from Fan et al., Acta Pharm Sin B,
# PMC11365444: "phage display libraries (library size: 10^10), ribosome and
# mRNA display libraries (library size: 10^12), YSD libraries (library size:
# 10^7)".
#
# SOURCES DISAGREE, and by a lot. Other reviews put ribosome and mRNA display at
# 1e13 to 1e15. The conservative figure is used for the verdict and the
# optimistic one is carried alongside, so the conclusion can be read either way.
CAPACITY_SOURCE = 'Fan et al., Acta Pharm Sin B, PMC11365444, read at source'
Platform = collections.namedtuple('Platform', 'name capacity optimistic note')
PLATFORMS = (
    Platform('yeast surface display', 1e7, 1e9, 'limited by transformation'),
    Platform('phage display', 1e10, 1e12, 'limited by transformation'),
    Platform('ribosome/mRNA display', 1e12, 1e15, 'cell-free, no transformation'),
)
BEST_VERIFIED_CAPACITY = 1e12
BEST_OPTIMISTIC_CAPACITY = 1e15

# Density anchors, all already in this repository with their own provenance.
Anchor = collections.namedtuple('Anchor', 'name density what')
ANCHORS = (
    Anchor('Keefe and Szostak 2001', 1e-11,
           'one folded ATP binder per 1e11 random 80-mers; a small molecule, '
           'not a protein surface'),
    Anchor('PANCS-Binder random 30-mer', 3e-8,
           '3 hits in 1e8; but a short peptide with an engineered readout, and '
           'a scaffold library beside it hit 49 of 96 targets at the same N'),
    Anchor('Wilson 2001, streptavidin', 2e-12,
           '20 binders from 1e13 scaffold-free 88-mers; but every one found the '
           'biotin cleft with a motif already known from phage display'),
    Anchor('PANCS-Binder undetectable targets', 3e-10,
           '42 of 96 targets gave nothing in 1e10 trials WITH a designed '
           'scaffold, so an undesigned library must do worse on those'),
)

# IT WAS RUN. Wilson, Keefe and Szostak 2001, PNAS 98:3750-3755, PMC31124, read
# at source. The one scaffold-free selection at the required scale against a
# protein target, and the reason this module's original verdict was wrong.
WILSON = 'Wilson, Keefe and Szostak 2001, PNAS 98:3750-3755, PMC31124'
WILSON_RANDOM_RESIDUES = 88
WILSON_LIBRARY = 1e13
WILSON_BINDERS = 20
WILSON_BEST_KD_NM = 5.0
WILSON_TARGET = 'streptavidin'
WILSON_SCAFFOLD = False
WILSON_DISULFIDES = False
WILSON_MOTIF = 'HPQ'
WILSON_MOTIF_WAS_ALREADY_KNOWN = True
WILSON_MOTIF_SITE = 'the biotin-binding cleft'
WILSON_TARGET_IS_A_TETRAMER = True
WILSON_CONDITIONS_MET = (1, 2, 4)
WILSON_CONDITION_DODGED = 3

# The second scaffold-free mega-library success against a protein, and it is an
# optimisation: the MDM2 work improved on DI, a known phage-derived binder, at
# MDM2's known p53-binding cleft. Fails condition 4.
MDM2_WAS_OPTIMISATION = True

# Trifonov, Sames and McAllister 2026, Biochemistry 65:1998-2018, PMC13348032,
# read at source. The denominator problem, stated in print by practitioners:
# "It is likely that this is a much more common occurrence than is suggested by
# reports in the literature, as 'failed selections' are not easily publishable."
FAILURE_REVIEW = 'Trifonov, Sames and McAllister 2026, Biochemistry 65:1998, PMC13348032'
FAILED_SELECTIONS_PUBLISHABLE = False

Reason = collections.namedtuple('Reason', 'rank reason evidence')
WHY_NOT_RUN = (
    Reason(1, 'it was run, against a pocket',
           f'{WILSON} used {WILSON_LIBRARY:.0e} molecules of '
           f'{WILSON_RANDOM_RESIDUES} random residues and got {WILSON_BINDERS} '
           f'binders - all carrying {WILSON_MOTIF}, which inserts into '
           f'{WILSON_MOTIF_SITE}'),
    Reason(2, 'targets are chosen for tractability, not representativeness',
           'the successes are streptavidin\'s biotin cleft and MDM2\'s p53 '
           'cleft; both are deep peptide-accommodating pockets'),
    Reason(3, 'the known-motif problem',
           f'{WILSON_MOTIF} came from earlier phage display, so the selection '
           'rediscovered a motif rather than finding complementarity blind'),
    Reason(4, 'the denominator is unpublishable',
           '"failed selections are not easily publishable" - '
           f'{FAILURE_REVIEW}'),
    Reason(5, 'condition 5 is incompatible with good practice',
           'selections are tuned - stringency, rounds, counter-selection - '
           'until enrichment appears, which is necessary and is exactly what '
           'makes the hit count uninterpretable as a frequency'),
)

# The rule of three: zero hits in N trials bounds the density below 3/N.
RULE_OF_THREE = 3.0
CONFIDENCE = 0.95

# Densities to price. The span is set by the anchors above, extended downward
# because the undesigned case must be rarer than the designed one.
DENSITIES = (1e-8, 1e-10, 1e-11, 1e-12, 1e-13, 1e-15)


def library_for_detection(density, wanted_hits=3.0):
    """ :return: Library size giving `wanted_hits` expected hits at that density. """
    return wanted_hits / density


def library_for_a_bound(density):
    """ :return: Library size whose empty result would bound the density below it.

    If the true density is `density`, a library of 3/density is the smallest
    whose zero result is informative rather than expected.
    """
    return RULE_OF_THREE / density


def detection_probability(library, density):
    """ :return: Chance of at least one hit, Poisson. """
    return 1.0 - math.exp(-library * density)


def is_reachable(density, optimistic=False):
    """ :return: True if some verified platform can detect at that density. """
    cap = BEST_OPTIMISTIC_CAPACITY if optimistic else BEST_VERIFIED_CAPACITY
    return library_for_detection(density) <= cap


def the_wall(optimistic=False):
    """ :return: (density, bits) where the experiment stops being possible.

    The rarest density the best platform can still test for, with three
    expected hits.
    """
    cap = BEST_OPTIMISTIC_CAPACITY if optimistic else BEST_VERIFIED_CAPACITY
    density = RULE_OF_THREE / cap
    return density, threshold.bits(density)


def pricing():
    """ :return: One row per density: what it would take and whether it can be done. """
    rows = []
    for density in DENSITIES:
        rows.append((
            density,
            threshold.bits(density),
            library_for_detection(density),
            is_reachable(density),
            is_reachable(density, optimistic=True),
        ))
    return tuple(rows)


def conditions():
    """ :return: The five conditions, each with the item that fails it. """
    return (
        ('no scaffold', 'PANCS-Binder uses an affibody framework'),
        ('no computational triage', 'Yang 2026 triages candidates by docking'),
        ('target fixed, not co-evolved', 'the complementarity test, applied here'),
        ('a first interface, not a re-specified one',
         'ParD3/ParE re-specifies an existing one between recent paralogs'),
        ('readout fixed before the library is seen',
         'engineered readouts choose the detection threshold'),
    )


def what_stops_it_is_not_money():
    """ :return: (limit, why).

    A 1e12-member template is about 1.7 picomole of DNA; a 1e15-member one is
    about 1.7 nanomole. Neither is a difficult quantity. The binding constraint
    is carrying that many DISTINCT sequences through synthesis, translation and
    several rounds of selection without losing diversity - which is exactly why
    transformation caps the cell-based platforms and why the cell-free ones
    exist at all.
    """
    return ('diversity, not materials',
            'the molecule counts are routine; keeping them distinct is not')


def the_verdict():
    """ :return: (reachable_now, reachable_optimistically, likely_density_bits).

    Taking this repository's own anchors seriously: 42 of 96 targets were
    already undetectable at 1e10 WITH a designed scaffold. An undesigned library
    must be rarer still on those targets, so the honest expectation sits at or
    below 1e-11, and probably well below.
    """
    likely = 1e-11
    return (is_reachable(likely), is_reachable(likely, optimistic=True),
            threshold.bits(likely))


def why_nobody_has_run_it():
    """ :return: The reasons, best evidenced first.

    Asked by the user on 2026-12-27. The first reason is that the premise was
    wrong: it was run. The rest explain why running it did not settle anything.
    """
    return WHY_NOT_RUN


def it_was_actually_run():
    """ :return: (source, library, random_residues, binders, conditions_met).

    The correction. Conditions 1, 2 and 4 are satisfied; 3 is where the target
    choice does the work.
    """
    return (WILSON, WILSON_LIBRARY, WILSON_RANDOM_RESIDUES, WILSON_BINDERS,
            WILSON_CONDITIONS_MET)


def what_wilson_actually_priced():
    """ :return: (density, bits, what_it_measures).

    Not complementarity to an arbitrary surface. A known ligand-mimicking motif
    against a deep pocket on a tetramer, with avidity from two copies.
    """
    density = WILSON_BINDERS / WILSON_LIBRARY
    return (density, threshold.bits(density),
            'rediscovery of a known motif in a famous ligand cleft, with '
            'avidity from two copies on a tetramer')


def the_target_choice_is_the_loophole():
    """ :return: True, and the two targets that prove it.

    Both scaffold-free mega-library successes against proteins hit deep
    peptide-accommodating clefts. Neither tested an arbitrary surface.
    """
    return True, (WILSON_TARGET, 'MDM2'), WILSON_CONDITION_DODGED


def the_denominator_is_unpublishable():
    """ :return: (publishable, source). Practitioners say so in print. """
    return FAILED_SELECTIONS_PUBLISHABLE, FAILURE_REVIEW


def _print_why():
    """ Prints why the experiment has not settled the question. """
    print('Why it has not been done - asked 2026-12-27, answered:')
    for item in why_nobody_has_run_it():
        print(f'  {item.rank}. {item.reason}')
        print(f'     {item.evidence}')


def _print_correction():
    """ Prints the correction to this module's own original verdict. """
    source, library, residues, binders, met = it_was_actually_run()
    print('CORRECTION. It was run:')
    print(f'  {source}')
    print(f'  {library:.0e} molecules of {residues} contiguous random residues, '
          f'no scaffold, no disulfides')
    print(f'  target {WILSON_TARGET}; {binders} distinct binders, best Kd '
          f'{WILSON_BEST_KD_NM:.0f} nM')
    print(f'  conditions satisfied: {met}; condition {WILSON_CONDITION_DODGED} '
          f'is where the target choice does the work')
    density, bits, measures = what_wilson_actually_priced()
    print(f'  density {density:.0e} ({bits:.1f} bits), but it measures:')
    print(f'    {measures}')


def _print_conditions():
    """ Prints what the experiment must satisfy and why each condition is there. """
    print('Conditions, each because an existing study fails it:')
    for i, (what, why) in enumerate(conditions(), start=1):
        print(f'  {i}. {what:42} {why}')


def _print_platforms():
    """ Prints the verified capacities. """
    print(f'Display capacities ({CAPACITY_SOURCE}):')
    for item in PLATFORMS:
        print(f'  {item.name:24} {item.capacity:.0e}  '
              f'(other reviews: up to {item.optimistic:.0e})  {item.note}')


def _print_pricing():
    """ Prints what each candidate density would cost to test. """
    print('  density      bits   library for 3 hits   reachable now   if optimistic')
    for density, bits, need, now, opt in pricing():
        print(f'  {density:<10.0e}  {bits:5.1f}   {need:18.0e}   '
              f'{str(now):>13}   {str(opt):>13}')


def _print_verdict():
    """ Prints where the wall is and what it means. """
    density, bits = the_wall()
    opt_density, opt_bits = the_wall(optimistic=True)
    print(f'The wall: {density:.0e} ({bits:.1f} bits) on verified capacity, '
          f'{opt_density:.0e} ({opt_bits:.1f} bits) if the optimistic reviews hold.')
    now, opt, likely_bits = the_verdict()
    print(f'At the density this repository\'s own anchors imply '
          f'({likely_bits:.1f} bits): reachable now = {now}, '
          f'optimistically = {opt}')
    print('  reachable is not the same as done: see the correction below - the '
          'scale was reached in 2001, against a pocket')
    limit, why = what_stops_it_is_not_money()
    print(f'What stops it: {limit} - {why}')


def main():
    """ Prints the specification for the experiment thread 5 has never had. """
    print('THE EXPERIMENT THAT WOULD PRICE A FIRST INTERFACE')
    print()
    _print_conditions()
    print()
    _print_platforms()
    print()
    _print_pricing()
    print()
    _print_verdict()
    print()
    _print_correction()
    print()
    _print_why()
    print()
    print('A library of N with no hits bounds the density below '
          f'{RULE_OF_THREE:.0f}/N at about {CONFIDENCE:.0%}. A bound is a '
          'measurement, and zero at a stated N is')
    print('the number thread 5 has never had.')
    return 0


if __name__ == '__main__':
    main()
