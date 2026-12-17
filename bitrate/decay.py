""" decay.py - the chain has to outlast its own construction.

SCOPE CORRECTION (2026-12-16). Every rate in this module is a rate in water.
`length_ceiling` multiplies it by the whole elapsed growth time, which assumes
the chain is immersed for all of that time. In a wet-dry cycling experiment it
is not: Caimi et al. rehydrate for ten minutes in every twenty-four hours.
Charged correctly, their observed chain lengths are consistent with the rates
below rather than contradicted by them, and the conclusion once drawn from this
module - that chains come apart faster than they are built - IS WITHDRAWN.
`dryphase.py` does that correction and states what is left. Read it before
using `length_ceiling` for anything.


prebiotic.py counts chains made. It never asks how long one lasts. Every
figure in that module is a cumulative count: 1e25 activated nucleotides a
cycle for 0.5e9 cycles, 5e33 nucleotide-cycles in all, every chain ever
assembled counted as a trial that waits to be used. Totani's model has no
loss term, and neither does the measured extrapolation built on top of it.
Caimi et al. measured how much of each length is present after ten days of
wetting and drying; nobody measured how long a chain of a given length
survives, so nothing in that extrapolation knows that the longer a chain is,
the more bonds it has to lose.

This module puts the loss term in. It is the other half of the balance: a
chain is built one bond at a time and every bond already built is exposed the
whole time the rest is being built. That sets a length past which a growing
chain expects to have lost a linkage before it is finished, and no amount of
time or planets moves it, because it is a ratio of two rates, not a
probability. It is the one argument in this project that a larger universe
cannot answer.

WHAT IS MEASURED

Two reactions, not one. Lonnberg (2018, Beilstein J. Org. Chem. 14:1977,
"Phosphodiester models for cleavage of nucleic acids"; the review was
downloaded and read here, quotations verbatim) separates them:

  "The predominant buffer-independent reactions of RNA phosphodiester
  linkages at physiological pH (pH 6-8) are pH-independent isomerization to
  2',5'-bonds (red line in Figure 6) and hydroxide-ion-catalyzed
  transesterification to a 2',3'-cyclic phosphate by departure of the
  5'-linked nucleoside"

and gives their relative size:

  "The predominant buffer-independent reactions of RNA 3',5'-phosphodiester
  linkages under neutral conditions are approximately as fast pH-independent
  isomerization to 2',5'-bonds and hydroxide-ion-catalyzed transesterification
  to a 2',3'-cyclic phosphate."

So near neutrality a 3',5' linkage is lost by two routes at about equal rates.
Only one of them shortens the chain. The other leaves the length alone and
converts the linkage to 2',5', which is not the linkage the measured ribozyme
abundance was measured for. Both are counted here as loss of the linkage,
because both destroy the thing being built. ISOMERIZATION_PARITY = 1.0 is that
"approximately as fast", and setting it to 0.0 recovers the cleavage-only case.

The rate. From the same review:

  "The half-life at pH 6-7 and 25 C is around 10 years [4,5]"

That is the anchor, and it is a review's round figure, not a primary reading:
its references 4 and 5 are Kaukinen, Lyytikainen, Mikkola & Lonnberg (2002,
Nucleic Acids Res. 30:468) and Linjalahti & Mikkola (2007, Chem. Biodiversity
4:2938). The quoted range is pH 6 to 7, and over that range the reaction is
already hydroxide-catalyzed, so the figure is itself uncertain by up to
tenfold depending on which end of the range it describes. REFERENCE_PH = 7.0
takes the fast end; `band` shows what the other end does.

The pH law, from the same review, and the reason it matters here:

  "The hydrolysis of dineopentyl phosphate, taken as a model of P-O bond
  cleavage in DNA, is pH independent over a wide pH range from pH 7 to 12 [2],
  in striking contrast to cleavage of RNA which turns hydroxide-ion-catalyzed
  already at pH 5 [44]."

Hydroxide-ion-catalyzed means first order in hydroxide: tenfold per pH unit,
from pH 5 upward. That single fact is what makes this a vise rather than an
estimate, because the experiments that make the longest chains are run alkaline.

The isomerization channel closes the other jaw. Because it is pH-independent
it does not fall when the pH does, so it floors the total loss rate at about
half its neutral value no matter how acidic the water gets. Lowering the pH
to protect the backbone stops working below neutrality: `_print_rates` prints
the floor, and it is the reason this is a vise and not merely a slope.

Sequence. Kaukinen et al. 2002 report ">100- and up to 35-fold reactivity
differences" between linkages depending on the flanking bases, and half-lives
of 5, 270 and 160 days for particular bonds in dodecamers at pH 8.5 and 35 C,
with a dodecamer range of "2 to >400 days". Those figures reached me only
through a subagent reading the PMC page under a quotation cap, and Table 1 of
that paper is an image whose numbers I never saw, so they are recorded as
SEQUENCE_SPREAD and used only to say that every number below is the middle of
a band two orders of magnitude wide, not a point.

Temperature is NOT modelled. No measured Arrhenius activation energy for
cleavage of an oligoribonucleotide linkage was found; the values that search
returned were activation free energies from simulation, which are not the same
quantity. Every rate here is therefore at 25 C, the temperature of the anchor,
and the one calculation that needs another temperature states the factor it
would require instead of guessing it.

THE CEILING

A chain grows by one letter every `add_days`. The bond formed first is exposed
for the whole build; the bond formed last is exposed for none of it. At length
l the ages of the l-1 bonds sum to add_days * l * (l - 1) / 2, so the expected
number of linkages lost on the way to length l is

    k_loss * add_days * l * (l - 1) / 2

and the length at which that reaches one is `length_ceiling`. It is a typical
ceiling, not a wall: it is where the median growing chain has lost a linkage,
so rarer chains do run past it, which is why a measured 0.1%-by-mass tail can
sit above it.

WHAT IT SAYS

Run as a script. At pH 10, where Caimi et al. actually got their chains (the
audit records "KOH to pH 10-11; water added daily"), and at their own implied
growth rate of about one letter a day for ten days, the ceiling is near four
letters, and reaching 45 would need a letter every eight minutes, about 190
times faster than they achieved. At pH 7 the ceiling clears 45 comfortably -
but no experiment in data/rna_polymerization.csv grows chains at pH 7. That is
the vise: the hydroxide that forms the bonds breaks them, by the same power of
ten, and the two published numbers come from opposite ends of it.

WHAT IT DOES NOT SAY

The race against the measured ribozyme does not go my way, and is reported as
it came out. Gianni et al.'s 45-mer needs 72 days to reach 0.2% yield; a
45-mer at pH 7 and 25 C has an intact half-life near 40 days, so the
experiment's freezing to -7 C has to slow loss by only about 1.7-fold for the
molecule to outlast its own reaction. Freezing very likely clears that. This
calculation settles nothing, and `required_slowdown` prints the figure rather
than hiding it.

Nor is the ceiling a proof of impossibility. It is a statement about one
chemistry at one temperature under one pH law, with a tenfold uncertainty in
its anchor and a hundredfold spread across sequences. Drying removes water and
must suppress hydrolysis during the dry phase by some factor nobody here has
measured; Higgs (2016) holds that cycling "can never do better than" the
equilibrium limit, which is an argument, not a measurement of that factor.
What the module establishes is that the loss term is not negligible at the
conditions the experiments use, and that leaving it out - as every chain-supply
figure in prebiotic.py does - is an assumption with a direction.
"""

import math
import sys

SECONDS_PER_DAY = 86400.0
DAYS_PER_YEAR = 365.25

# Lonnberg 2018: "The half-life at pH 6-7 and 25 C is around 10 years".
NEUTRAL_HALF_LIFE_YEARS = 10.0
REFERENCE_PH = 7.0
REFERENCE_TEMPERATURE_C = 25.0
# The quoted range runs to pH 6, and the reaction is tenfold per pH unit.
ANCHOR_UNCERTAINTY_PH = 1.0
# "turns hydroxide-ion-catalyzed already at pH 5"; flat below.
HYDROXIDE_ONSET_PH = 5.0
# "approximately as fast pH-independent isomerization": one extra channel.
ISOMERIZATION_PARITY = 1.0
# Kaukinen 2002, ">100- ... fold reactivity differences" (relayed, not read).
SEQUENCE_SPREAD = 100.0
# Kaukinen 2002, individual linkages in dodecamers at pH 8.5 and 35 C, in days:
# "5, 270 and 160 days" for three named bonds, a range of "2 to >400 days".
# Relayed under a quotation cap, Table 1 never seen. Used only as a check.
KAUKINEN_PH = 8.5
KAUKINEN_TEMPERATURE_C = 35.0
KAUKINEN_RANGE_DAYS = (2.0, 400.0)

# Caimi et al. 2025, as recorded in PREBIOTIC_AUDIT.md and prebiotic.py.
CAIMI_PH = 10.0
CAIMI_DAYS = 10.0
CAIMI_LENGTH = 10

# The pH of the water that was actually there. Krissansen-Totton, Arney and
# Catling 2018 (PNAS 115:4105, arXiv 1804.00763, read at source), verbatim:
# "the pH of Earth's ocean has evolved monotonically from 6.6 +0.6 -0.4 at
# 4.0 Ga (2 sigma) to 7.0 +0.7 -0.5 at 2.5 Ga (2 sigma), and 8.2 in the modern
# ocean." Their Archean range at 95% confidence is 6.3-7.7, and they note
# "Empirical constraints are scant and conflicting."
OCEAN_PH_4GA = 6.6
OCEAN_PH_4GA_BOUNDS = (6.2, 7.2)

# And the pH at which the chemistry does anything. Caimi et al. 2025, verbatim:
# "All nucleotides and mixtures exhibited only negligible oligomerization at
# pH 6, while the reaction efficiency increased at alkaline pH values." Their
# optimum: "an optimal condition for oligomerization, which appeared to be
# around pH 10-11", and "We found that pH 11 provided an optimal trade-off".
NEGLIGIBLE_PH = 6.0
CAIMI_OPTIMUM_PH = 11.0

# Gianni et al. 2026, as recorded in prebiotic.py.
TARGET_LENGTH = 45
RIBOZYME_DAYS = 72.0
RIBOZYME_TEMPERATURE_C = -7.0

# Totani's assumed window, from prebiotic.CYCLES.
TOTANI_YEARS = 0.5e9

PH_SWEEP = (6.0, 7.0, 8.0, 8.5, 9.0, 10.0, 11.0)


def bond_loss_rate(ph=REFERENCE_PH, isomerization=ISOMERIZATION_PARITY):
    """ :return: Linkages lost per linkage per day at that pH, 25 C.

    Cleavage is first order in hydroxide above HYDROXIDE_ONSET_PH and flat
    below it. Isomerization is pH-independent, so it is added at its neutral
    size whatever the pH; above neutral it is quickly irrelevant.
    """
    neutral = math.log(2.0) / (NEUTRAL_HALF_LIFE_YEARS * DAYS_PER_YEAR)
    exponent = max(ph, HYDROXIDE_ONSET_PH) - max(REFERENCE_PH, HYDROXIDE_ONSET_PH)
    return neutral * (10.0 ** exponent + isomerization)


def chain_half_life(length, ph=REFERENCE_PH, **kwargs):
    """ :return: Days until a chain of that length has probably lost a linkage.

    A chain of length l has l - 1 linkages and loses its integrity when any
    one of them goes, so the rate is l - 1 times the per-linkage rate.
    """
    if length < 2:
        return float('inf')
    return math.log(2.0) / ((length - 1) * bond_loss_rate(ph, **kwargs))


def expected_losses(length, add_days, ph=REFERENCE_PH, **kwargs):
    """ :return: Linkages expected lost while growing to that length. """
    exposure = add_days * length * (length - 1) / 2.0
    return bond_loss_rate(ph, **kwargs) * exposure


def length_ceiling(add_days, ph=REFERENCE_PH, **kwargs):
    """ :return: Length at which a growing chain expects to lose one linkage.

    Solves k * add_days * l * (l - 1) / 2 = 1 for l.
    """
    budget = 2.0 / (bond_loss_rate(ph, **kwargs) * add_days)
    return 0.5 + math.sqrt(0.25 + budget)


def required_add_time(length, ph=REFERENCE_PH, **kwargs):
    """ :return: Days per letter needed to reach that length before a loss. """
    return 2.0 / (bond_loss_rate(ph, **kwargs) * length * (length - 1))


def measured_add_time():
    """ :return: Days per letter implied by Caimi et al.: 10-mers in ten days. """
    return CAIMI_DAYS / CAIMI_LENGTH


def shortfall(length=TARGET_LENGTH, ph=CAIMI_PH, **kwargs):
    """ :return: How many times faster growth must be than was measured. """
    return measured_add_time() / required_add_time(length, ph, **kwargs)


def required_slowdown(length=TARGET_LENGTH, days=RIBOZYME_DAYS,
                      ph=REFERENCE_PH, **kwargs):
    """ :return: Factor by which loss must be slowed for the chain to outlast
    a reaction of that duration. Below 1.0 the chain already outlasts it. """
    return days / chain_half_life(length, ph, **kwargs)


def standing_crop_ratio(length=TARGET_LENGTH, ph=REFERENCE_PH,
                        years=TOTANI_YEARS, **kwargs):
    """ :return: How many times a cumulative count exceeds the number intact
    at one moment.

    This correction applies only where two molecules must be present together
    - a replicator and its template, a ribozyme and its substrate. Where one
    functional chain arising at any time in the window is enough, the
    cumulative count is the right one and this ratio does not apply.
    """
    lifetime = chain_half_life(length, ph, **kwargs) / DAYS_PER_YEAR
    return years / lifetime


def band(length=TARGET_LENGTH, ph=REFERENCE_PH, **kwargs):
    """ :return: (low, middle, high) ceiling-relevant half-lives in days,
    spanning the anchor's pH range and nothing else. """
    middle = chain_half_life(length, ph, **kwargs)
    slow = chain_half_life(length, ph - ANCHOR_UNCERTAINTY_PH, **kwargs)
    return (middle, middle, slow)


def ocean_band(length=TARGET_LENGTH, **kwargs):
    """ :return: Chain half-life in days across the 4.0 Ga ocean pH bounds.

    The water that was there, rather than the water the experiments use.
    """
    low, high = OCEAN_PH_4GA_BOUNDS
    return (chain_half_life(length, high, **kwargs),
            chain_half_life(length, low, **kwargs))


def vise(length=TARGET_LENGTH, **kwargs):
    """ :return: (half-life where it grows, half-life where the water was).

    The two jaws. At CAIMI_OPTIMUM_PH the chemistry works and the chain does
    not last; at OCEAN_PH_4GA the chain lasts and the chemistry does nothing.
    """
    return (chain_half_life(length, CAIMI_OPTIMUM_PH, **kwargs),
            chain_half_life(length, OCEAN_PH_4GA, **kwargs))


def _print_earth():
    """ Names the natural case, instead of only sweeping pH. """
    print('THE pH THE WATER ACTUALLY HAD')
    print()
    low, high = OCEAN_PH_4GA_BOUNDS
    print(f'Ocean at 4.0 Ga: pH {OCEAN_PH_4GA} ({low} to {high}). Not a '
          'measurement - a')
    print('reconstruction by Krissansen-Totton et al. 2018 from carbon and')
    print('calcium cycling, who say "Empirical constraints are scant and')
    print('conflicting".')
    print(f'Caimi et al. report "only negligible oligomerization at pH '
          f'{NEGLIGIBLE_PH:.0f}" and put')
    print(f'their optimum at pH {CAIMI_OPTIMUM_PH:.0f} - about '
          f'{10.0 ** (CAIMI_OPTIMUM_PH - OCEAN_PH_4GA):,.0f} times more '
          'alkaline than that ocean.')
    print()
    print('Caimi answer this by pointing at alkaline lakes, which do exist, and')
    print('what fraction of ponds were alkaline is an open item here, not a')
    print('settled one. The ocean figure is the background, not a refutation.')
    print()
    grows, lasts = vise()
    print(f'A {TARGET_LENGTH}-mer half-life:')
    print(f'  at pH {CAIMI_OPTIMUM_PH:.0f}, where it grows   '
          f'{grows * 24.0 * 60.0:8.1f} minutes')
    print(f'  at pH {OCEAN_PH_4GA}, where the water was  {lasts:8.1f} days')
    print()
    print('That is the vise: the pH that builds it fastest destroys it fastest,')
    print('and the pH the planet had does neither.')


def _print_rates():
    """ Prints the per-linkage rate and chain lifetimes against pH. """
    print('Loss of a 3\',5\' linkage at 25 C. Cleavage is tenfold per pH unit')
    print('from pH 5 up; isomerization to 2\',5\' is flat and about as fast at')
    print('neutrality. Half-lives are for the whole chain staying intact:')
    print('   pH    per linkage/day    one linkage    10-mer      45-mer')
    for ph in PH_SWEEP:
        rate = bond_loss_rate(ph)
        print(f'  {ph:4.1f}    {rate:12.2e}  {math.log(2.0) / rate:10.1f} d'
              f'  {chain_half_life(10, ph):8.2f} d  {chain_half_life(45, ph):9.3f} d')
    floor = bond_loss_rate(0.0) / bond_loss_rate(REFERENCE_PH)
    print('The anchor is a review\'s round figure for pH 6-7, so the pH 7 row')
    print('could belong a row up. Across sequences the spread is another')
    print(f'{SEQUENCE_SPREAD:.0f}-fold (Kaukinen et al. 2002, relayed).')
    print()
    print('Going acidic does not escape it. Isomerization is pH-independent, so')
    print(f'it floors the loss rate at {floor:.2f} of its pH '
          f'{REFERENCE_PH:.0f} value however far the pH')
    print(f'falls: a {TARGET_LENGTH}-mer cannot be made to last beyond '
          f'{chain_half_life(TARGET_LENGTH, 0.0):.0f} days at 25 C by')
    print('acidity alone. Only one of the two channels can be turned down.')


def predicted_linkage_half_life(ph=KAUKINEN_PH, **kwargs):
    """ :return: Days for one linkage at that pH, 25 C. """
    return math.log(2.0) / bond_loss_rate(ph, **kwargs)


def check_against_kaukinen(**kwargs):
    """ :return: True if the predicted single-linkage half-life falls inside
    the only measured oligomer range on hand.

    This is the one independent check available. It is weak: their 35 C is not
    this module's 25 C, so the prediction should sit slow, and their range is
    wide enough that landing inside it is not much of an achievement.
    """
    low, high = KAUKINEN_RANGE_DAYS
    return low <= predicted_linkage_half_life(**kwargs) <= high


def _print_check():
    """ Prints the one comparison with measured oligomer lifetimes. """
    predicted = predicted_linkage_half_life()
    low, high = KAUKINEN_RANGE_DAYS
    print('Checked against measurement. Kaukinen et al. 2002 report individual')
    print(f'linkages in dodecamers at pH {KAUKINEN_PH} and '
          f'{KAUKINEN_TEMPERATURE_C:.0f} C lasting {low:.0f} to '
          f'{high:.0f}+ days,')
    print('with 5, 270 and 160 days for three named bonds. This module predicts')
    print(f'{predicted:.0f} days at pH {KAUKINEN_PH} and 25 C: '
          f'{"inside" if check_against_kaukinen() else "outside"} that range, and it '
          f'should sit slow,')
    print('since their water was ten degrees warmer. Those figures were relayed')
    print('under a quotation cap and their rate table is an image I never saw,')
    print('so this is a sanity check, not a validation.')


def _print_ceiling():
    """ Prints the ceiling and what reaching 45 would require. """
    measured = measured_add_time()
    print(f'Growing at the rate Caimi et al. imply, one letter per '
          f'{measured:.1f} day(s)\n(10-mers after ten days of daily wetting), '
          f'the length at which a chain\nexpects to have lost a linkage:')
    print('   pH    ceiling   to reach 45 needs      measured is')
    for ph in PH_SWEEP:
        ceiling = length_ceiling(measured, ph)
        need = required_add_time(TARGET_LENGTH, ph)
        ratio = measured / need
        if need >= 2.0:
            when = f'a letter per {need:5.1f} d  '
        elif need * 24.0 >= 2.0:
            when = f'a letter per {need * 24.0:5.1f} h  '
        else:
            when = f'a letter per {need * 24.0 * 60.0:5.1f} min'
        verdict = f'{ratio:8.0f}x short' if ratio > 1.0 else '   clears it'
        print(f'  {ph:4.1f}  {ceiling:8.1f}   {when} {verdict}')
    print(f'Caimi et al. ran at pH 10-11. There the ceiling is '
          f'{length_ceiling(measured, CAIMI_PH):.1f} letters and')
    print(f'reaching {TARGET_LENGTH} needs growth '
          f'{shortfall():.0f} times faster than they measured.')
    print('At pH 7 the ceiling clears 45 - and no experiment in')
    print('data/rna_polymerization.csv grows chains at pH 7. The hydroxide that')
    print('forms the bonds breaks them, by the same power of ten.')


def _print_races():
    """ Prints the two comparisons that do not settle anything. """
    slowdown = required_slowdown()
    print(f'Against the measured ribozyme. Gianni et al.\'s {TARGET_LENGTH}-mer needs '
          f'{RIBOZYME_DAYS:.0f} days\nto reach 0.2% yield, at '
          f'{RIBOZYME_TEMPERATURE_C:.0f} C. A {TARGET_LENGTH}-mer at pH '
          f'{REFERENCE_PH:.0f} and {REFERENCE_TEMPERATURE_C:.0f} C stays')
    print(f'intact for {chain_half_life(TARGET_LENGTH):.0f} days, so freezing need only '
          f'slow loss by {slowdown:.1f}-fold for')
    print('the molecule to outlast its own reaction. Freezing probably clears')
    print('that, and no measured activation energy was found to check it. This')
    print('comparison does not rule the experiment out.')
    print()
    ratio = standing_crop_ratio()
    print(f'Cumulative against standing crop. prebiotic.py counts every chain '
          f'made\nin {TOTANI_YEARS:.0e} years. A {TARGET_LENGTH}-mer lasts '
          f'{chain_half_life(TARGET_LENGTH) / DAYS_PER_YEAR:.2f} years, so the '
          f'number intact at\nany one moment is about {ratio:.0e} times below '
          f'the cumulative count.')
    print('That correction bites only where two molecules must be present')
    print('together - a copier and its template. Where one chain arising at any')
    print('time is enough, the cumulative count is the right one.')


def main():
    """ Prints the loss term prebiotic.py leaves out. """
    _print_earth()
    print()
    _print_rates()
    print()
    _print_check()
    print()
    _print_ceiling()
    print()
    _print_races()
    print()
    print('Temperature is not modelled: no measured activation energy for')
    print('cleavage of an oligoribonucleotide linkage was found. Every figure')
    print('above is at 25 C, the temperature of the anchor.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
