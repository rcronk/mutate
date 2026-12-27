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

CORRECTED AGAIN, same day, after reading the Methods and Results instead of the
abstract. Four figures in the paragraph above were wrong in my first write-up and
one framing was wrong in kind:
  - 19 of the 20 clones carry HPQ, not all 20.
  - 5 of 20 carry two HPQ motifs, not "most".
  - The library was 6.7e12 by the authors' own complexity estimate, not 1e13.
  - 89% of the library was BINARY PATTERNED for helix or strand. It was not
    unpatterned random sequence, so condition 1 is satisfied only in the weaker
    sense that no natural framework was used.
  - 20 is the number of DISTINCT SEQUENCES among 33 clones sampled after SEVEN
    rounds of amplification. Dividing it by the library size does not give a
    frequency. It gives a FLOOR. See `the_density_is_a_floor_not_a_frequency`.

WHAT SURVIVES, and it is narrower and much better evidenced. The crystal
structures show "The HPQ motif inserts itself into the biotin-binding cleft",
HPQ was already known to bind streptavidin with micromolar affinity, and
Strep-tag II is an optimisation of that same consensus. Larry Gold's
contemporaneous commentary (PNAS 98:4825, PMC33119) names "the slight bias in
favor of HPQ sequences in their libraries (given that HPQ was a known consensus
motif for streptavidin binding from previous work)" as one of the contributors -
so this repository's caveat is not a hostile reading invented 25 years later.

AND THE PAPER HANDS OVER SOMETHING STRONGER THAN THE CAVEAT. The selection was
won by the library's own construction bias. HPQ occurs once per 45,000 members
in reading frame 1, once per 64 in frame 3, and once per 193 in an unbiased
random library - and frame 3 is the frame that was enriched, by frameshifts that
also destroyed the designed patterning. The largest unconstrained protein
selection ever run was decided by a 3-fold compositional enrichment of a
three-residue motif that was already known to fit the target's pocket.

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
    Anchor('Wilson 2001, streptavidin (FLOOR)', 3e-12,
           '20 distinct binders survived 7 rounds from 6.7e12, so density is AT '
           'LEAST this - it is a floor, not a frequency; and 19 of 20 found the '
           'biotin cleft with HPQ, already known from phage display'),
    Anchor('PANCS-Binder undetectable targets', 3e-10,
           '42 of 96 targets gave nothing in 1e10 trials WITH a designed '
           'scaffold, so an undesigned library must do worse on those'),
)

# IT WAS RUN. Wilson, Keefe and Szostak 2001, PNAS 98:3750-3755, PMC31124, read
# at source. The one scaffold-free selection at the required scale against a
# protein target, and the reason this module's original verdict was wrong.
WILSON = 'Wilson, Keefe and Szostak 2001, PNAS 98:3750-3755, PMC31124'
WILSON_RANDOM_RESIDUES = 88

# CORRECTED after reading the Methods and Results, not just the abstract. The
# abstract rounds to 1e13; the authors' own complexity figure is smaller, and it
# is an estimate of DISPLAYED MOLECULES asserted to equal sequence complexity:
# "we estimated the number of displayed peptides in the sample to be 6.7 x 10^12"
# and "This number also represents the complexity of the library, because it
# contains virtually no redundancy". That assertion is what makes 6.7e12 usable
# as a count of distinct sequences, and it is an assertion, not a measurement.
WILSON_LIBRARY_ABSTRACT = 1e13
WILSON_LIBRARY = 6.7e12
WILSON_COMPLEXITY_IS_ASSERTED_NOT_COUNTED = True

# CORRECTED: it is 19 of 20, not all 20, and 5 carry two motifs, not "most".
# My first write-up said "every one" and "most carry two". Both were wrong.
WILSON_CLONES_SEQUENCED = 33
WILSON_BINDERS = 20
WILSON_CLONES_WITH_HPQ = 19
WILSON_CLONES_WITH_TWO_HPQ = 5
WILSON_BEST_KD_NM = 5.0
WILSON_TARGET = 'streptavidin'
WILSON_SCAFFOLD = False
WILSON_DISULFIDES = False
WILSON_MOTIF = 'HPQ'
WILSON_MOTIF_WAS_ALREADY_KNOWN = True
WILSON_MOTIF_PRIOR_AFFINITY = 'micromolar'
WILSON_MOTIF_SITE = 'the biotin-binding cleft'
WILSON_TARGET_IS_A_TETRAMER = True
WILSON_CONDITIONS_MET = (1, 2, 4)
WILSON_CONDITION_DODGED = 3
WILSON_ROUNDS = 7
WILSON_ROUND7_BOUND_FRACTION = 0.61

# NEWLY FOUND, and it cuts against condition 1 being cleanly satisfied: 89% of
# the library was BINARY PATTERNED by design, not unpatterned random sequence.
# "Forty-four percent of the incorporated cassettes encode a random peptide with
# a pattern of polar versus nonpolar" (helix), "45% were similarly patterned to
# form beta-strands; 11% were unpatterned random sequence."
WILSON_PATTERNED_HELIX = 0.44
WILSON_PATTERNED_STRAND = 0.45
WILSON_UNPATTERNED = 0.11

# ...and the design did not help. The winners read in a SHIFTED FRAME, which
# destroys the pattern: "The designed pattern of polar and nonpolar residues was
# therefore discarded, leaving an essentially random sequence." Gold's
# commentary puts it flatly: "all of the selected and sequenced clones shifted
# the frame."
WILSON_WINNERS_SHIFTED_FRAME = True

# THE STRONGEST FINDING IN THE PAPER FOR THREAD 5, and the authors state it
# themselves. The frame that won is the frame where HPQ is commonest. The
# selection was decided by a compositional bias in how the library was built.
# "Frame 1 has a low incidence (1:45,000 library members) of the sequence HPQ";
# frame 3 "has a much higher expected incidence of the HPQ sequence (1:64)";
# an unbiased random library would give 1:193.
HPQ_INCIDENCE_FRAME1 = 1.0 / 45000
HPQ_INCIDENCE_FRAME3 = 1.0 / 64
HPQ_INCIDENCE_RANDOM = 1.0 / 193
HPQ_ENRICHED_FRAME = 3

# Table 2. The authors' own comparison is the 4-fold one, against Strep-tag II.
# The 0.16-versus-86 comparison is THIS REPOSITORY'S, read off the same column
# of the same table for the same HPQ spacing. It is not a claim the paper makes.
WILSON_NONSELECTED_HPQ19HPQ_PCT = 0.16
WILSON_STREPTAG_II_PCT = 0.04
WILSON_SB1_PCT = 86.0
WILSON_AUTHORS_COMPARISON = 'nonselected HPQ-19-HPQ bound 4-fold better than Strep-tag II'
WILSON_OUR_COMPARISON_IS_OURS = True

# Independent, contemporaneous, and it makes this repository's own caveat for it.
GOLD = 'Gold 2001, PNAS 98:4825-4826, PMC33119, commentary on Wilson et al.'
GOLD_NAMES_THE_HPQ_BIAS = True
GOLD_ATTRIBUTES_AFFINITY_MAINLY_TO = 'library diversity'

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
           f'{WILSON} used {WILSON_LIBRARY:.1e} displayed peptides of '
           f'{WILSON_RANDOM_RESIDUES} random residues and got {WILSON_BINDERS} '
           f'distinct binders - {WILSON_CLONES_WITH_HPQ} of them carrying '
           f'{WILSON_MOTIF}, which inserts into {WILSON_MOTIF_SITE}'),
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
    Reason(6, 'and when one IS run, the count is not a frequency',
           f'{WILSON_BINDERS} is the distinct-sequence count among '
           f'{WILSON_CLONES_SEQUENCED} clones after {WILSON_ROUNDS} rounds, by '
           f'which point {WILSON_ROUND7_BOUND_FRACTION:.0%} of the pool bound; '
           'the starting pool was never counted, so only a floor survives'),
    Reason(7, 'the library itself was biased toward the answer',
           f'{WILSON_MOTIF} occurs once per 45,000 members in frame 1, once per '
           '64 in frame 3 and once per 193 in an unbiased random library - and '
           'frame 3 is the frame the selection enriched'),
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
    """ :return: (density_floor, bits_ceiling, what_it_measures).

    Not complementarity to an arbitrary surface. A known ligand-mimicking motif
    against a deep pocket, in a library whose construction already enriched that
    motif threefold over random.
    """
    density = WILSON_BINDERS / WILSON_LIBRARY
    return (density, threshold.bits(density),
            'rediscovery of a known motif in a famous ligand cleft, in a '
            'library whose frame 3 carries HPQ 3x more often than random')


def the_density_is_a_floor_not_a_frequency():
    """ :return: (floor, bits_ceiling, why, upper_bound_known).

    THE METHODOLOGICAL CORRECTION. 20 is the count of distinct sequences among
    33 clones sampled after seven rounds, by which point 61% of the pool bound
    and eluted. Seven rounds of exponential amplification plus a 33-clone sample
    destroys any frequency information in the starting library. What survives is
    a one-directional statement: at least 20 distinct members of 6.7e12 could do
    it, so the density is AT LEAST 20/6.7e12 - and therefore the information
    content is AT MOST that many bits. There is no upper bound on the density
    from this experiment, because the pool was never counted before round one.
    """
    floor = WILSON_BINDERS / WILSON_LIBRARY
    return (floor, threshold.bits(floor),
            'a count of survivors after 7 rounds of amplification is not a '
            'count of starting members', False)


def the_library_was_patterned():
    """ :return: (helix, strand, unpatterned, winners_discarded_the_pattern).

    Condition 1 is met only in the weak sense. 89% of the library carried a
    designed binary polar/nonpolar pattern. The saving grace, and it is the
    authors' own observation, is that the winners frameshifted out of it.
    """
    return (WILSON_PATTERNED_HELIX, WILSON_PATTERNED_STRAND,
            WILSON_UNPATTERNED, WILSON_WINNERS_SHIFTED_FRAME)


def the_winning_frame_is_the_motif_rich_frame():
    """ :return: (frame, incidence_in_that_frame, in_frame_1, in_random, fold).

    The selection's outcome tracks the library's construction bias, not the
    target's demands. Frame 3 was enriched and frame 3 is where HPQ is commonest.
    """
    fold = HPQ_INCIDENCE_FRAME3 / HPQ_INCIDENCE_RANDOM
    return (HPQ_ENRICHED_FRAME, HPQ_INCIDENCE_FRAME3, HPQ_INCIDENCE_FRAME1,
            HPQ_INCIDENCE_RANDOM, fold)


def the_caveat_is_contemporaneous():
    """ :return: (source, names_the_bias, what_it_credits_instead).

    Gold 2001 made this repository's HPQ point in the same journal, three weeks
    later. The caveat is not hindsight.
    """
    return (GOLD, GOLD_NAMES_THE_HPQ_BIAS, GOLD_ATTRIBUTES_AFFINITY_MAINLY_TO)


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
    print(f'  {library:.1e} displayed peptides of {residues} random residues, '
          f'no scaffold, no disulfides')
    print(f'  target {WILSON_TARGET}; {binders} distinct binders among '
          f'{WILSON_CLONES_SEQUENCED} clones, best Kd {WILSON_BEST_KD_NM:.0f} nM')
    print(f'  conditions satisfied: {met}; condition {WILSON_CONDITION_DODGED} '
          f'is where the target choice does the work')


def _print_what_it_measures():
    """ Prints the three qualifiers, strongest last. """
    floor, ceiling, why, bounded = the_density_is_a_floor_not_a_frequency()
    print('What the number is:')
    print(f'  density >= {floor:.1e}, so information content <= {ceiling:.1f} '
          f'bits. A FLOOR, not a frequency.')
    print(f'  why: {why}')
    print(f'  upper bound on density known: {bounded}')
    _print_library_bias()


def _print_library_bias():
    """ Prints the two ways the library itself leaned toward the answer. """
    helix, strand, flat, shifted = the_library_was_patterned()
    print(f'  the library was {helix:.0%} helix-patterned, {strand:.0%} '
          f'strand-patterned, {flat:.0%} unpatterned')
    print(f'  but the winners frameshifted out of the pattern: {shifted}')
    frame, rich, frame1, rand, fold = the_winning_frame_is_the_motif_rich_frame()
    print(f'  frame {frame} won, and frame {frame} carries {WILSON_MOTIF} at '
          f'1:{1 / rich:.0f} against 1:{1 / frame1:.0f} in frame 1 and '
          f'1:{1 / rand:.0f} in unbiased random sequence ({fold:.1f}x)')
    source, named, instead = the_caveat_is_contemporaneous()
    print(f'  the caveat is not hindsight: {source}')
    print(f'    names the motif bias: {named}; credits the affinity mainly to '
          f'{instead}')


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
    _print_what_it_measures()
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
