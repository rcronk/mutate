""" dryphase.py - how much the drying has to suppress hydrolysis, and the
retraction of Result 6 that falls out of asking.

decay.py measured how fast RNA phosphodiester linkages come apart, found the
rate rises tenfold per pH unit, and concluded that at the alkaline pH where
chains demonstrably grow they come apart faster than the measured chemistry
builds them. **That conclusion is withdrawn.** It rested on an assumption that
is not in the source it was built from, and correcting the assumption both
removes the contradiction and produces a better result.

THE ASSUMPTION THAT WAS WRONG

Every rate in decay.py is a rate in water. `length_ceiling` multiplies it by
the whole elapsed growth time, which silently assumes the chain is immersed for
all of that time. In a wet-dry cycling experiment it is not. Caimi et al. 2025
state their water exposure exactly (PMC12464751, Methods, read at source):

  "Samples were rehydrated every 24 h by adding 20 uL of deionized water and
  without any pH adjustment and allowed to equilibrate for 10 min before
  withdrawing any material for analysis."

Ten minutes of water in every twenty-four hours, which is 0.69 per cent of the
cycle. decay.py was charging the chains for 24 hours of hydrolysis per cycle
and they were only paying for ten minutes.

WHAT THAT FIXES

With the real exposure, the apparent contradiction disappears. At pH 11 a
Poisson loss model gives an 8-mer a 2.5 per cent chance of coming through ten
cycles untouched, against the 0.06 per cent at which Caimi detect 8-mers. The
observation fits inside the model with room to spare, and the same holds at
pH 10. No suppression factor is needed, no channel has to be switched off, and
**Caimi's results are consistent with decay.py rather than contradicting it.**

`tail_explains` does this test, and `WET_WINDOW_SWEEP` shows how quickly it
goes the other way: at sixty minutes of water per cycle instead of ten, pH 11
fails by ten orders of magnitude.

THE ALLOWANCE

Turn it round and the data yields something useful. Given the length they
report at each pH and the fraction at which they detect it, how much water per
cycle can the chain actually have taken? `max_wet_minutes` inverts the Poisson
model for it:

    pH 8     no constraint - a 10-mer survives a cycle of pure water
    pH 9     1,153 minutes   (80% of the cycle)
    pH 10      116 minutes   (8.1%)
    pH 11       20 minutes   (1.4%)
    pH 12        2 minutes   (0.14%)

At their stated optimum of pH 11, the chain may be in water for about twenty
minutes per cycle. Their rehydration step is ten. The protocol sits just inside
its own allowance, which is a consistency check on both the paper and the rate
law, and it passes.

THE PART THAT DOES NOT FIT, AND THE NUMBER IT GIVES

The rehydration is not the only water. The drying phase is water too, right up
until it is dry, and that phase is the one Caimi identify as load-bearing:

  "slow evaporation without any gas flow (8 to 10 h, see Methods)
  significantly improved the yield and length distribution of the oligomers."

Eight to ten hours of a liquid film at pH 10-11, against an allowance of twenty
minutes. **That overruns by 24 to 30 times**, and unlike the rehydration it
cannot be waved through. Something in the drying must stop the hydrolysis well
before the film looks dry - falling water activity as the last solvent goes is
the obvious candidate - or the rate law must over-predict at high pH.

That ratio is the dry-phase suppression factor, derived from the experiment's
own protocol rather than guessed: `suppression_lower_bound` returns it. It is a
**lower** bound, because it assumes the chain is present for the whole
evaporation and only needs to survive it.

**It has not been measured.** No measurement of oligoribonucleotide cleavage as
a function of water activity was found. What this module establishes is its
size, not its value, and the size is modest: a factor of thirty, not a factor
of a billion. This is the smallest unmeasured factor found anywhere in the
prebiotic slice, and it is the only one that works in the scenario's favour.

WHAT IS LEFT OF RESULT 6

Little, and the little is worth stating precisely.

Growth is not blocked. If the hydroxide channel is largely idle while the film
is dry, only the pH-independent isomerization to 2',5' links remains, which
gives a linkage half-life of ten years and a ceiling around 103 letters at one
letter a day. `growth_is_the_barrier` returns False for the 45-mer target.

Nor is the product's life in water as short as Result 6 implied, and this was
checked rather than assumed. `build_and_use_agree` asks whether any pH both
polymerizes and leaves a 45-mer intact for a day, and the answer is **yes**: at
pH 8 Caimi got their longest products - "the polymerization of G at pH 8
generated longer products than at pH 12 despite similar Y", similar yield - and
at pH 8 a 45-mer has a half-life of about 7.5 days. The claim that no water
both builds the chain and keeps it is false, and the "vise" framing that went
with it does not survive.

What survives is a trade-off rather than a wall. Yield improves with alkalinity
and product lifetime collapses with it, so the two optima do not coincide:

    pH 11, their best yield            a 45-mer lasts 12 minutes
    pH 10, other end of the optimum    a 45-mer lasts 2 hours
    pH 8, their longest products       a 45-mer lasts 7.5 days
    pH 6.6, reconstructed 4.0 Ga sea   a 45-mer lasts 59 days
    pH 6, negligible oligomerization   a 45-mer lasts 75 days

A workable middle exists around pH 8 to 9. That is a real finding against the
argument this slice was built to make, and it is reported here rather than
buried.

WHAT THIS LEAVES STANDING ELSEWHERE

Nothing here touches reactive.py or patches.py. Those are about concentration
and geometry, and their shortfall is a billion-fold rather than thirty-fold.
Nothing here touches clock.py's result either, except to sharpen it: the
8-to-10-hour evaporation that overruns the early-Earth day is the same window
that overruns the hydrolysis allowance, so compressing it into a short day cuts
the water exposure as well as the yield. That pulls in opposite directions and
neither has been measured.
"""

import math

from bitrate import decay

# Caimi et al. 2025, read at source. (pH, length reported as favoured, mass
# fraction at which such products were detected). Fractions are from "up to 6%
# of 4-mer and 0.1% of 10-mer" and from 8-mers detected "at a concentration of
# 30 uM" against a 50 mM start. pH 12 is included because their band statement
# is "pH 11-12", but their stated optimum is pH 11 and nothing here leans on 12.
OBSERVED = (
    (8.0, 10, 1e-3),
    (9.0, 10, 1e-3),
    (10.0, 10, 1e-3),
    (11.0, 8, 6e-4),
    (12.0, 8, 6e-4),
)

# The protocol, verbatim from their Methods: rehydrated every 24 h, allowed to
# equilibrate for 10 min.
CYCLE_MINUTES = 1440.0
REHYDRATION_MINUTES = 10.0
CYCLES = 10

# And the evaporation phase, which is also water: "slow evaporation without any
# gas flow (8 to 10 h)".
EVAPORATION_MINUTES = (480.0, 600.0)

# Their stated optimum, where the allowance is tightest.
OPTIMUM_PH = 11.0
OPTIMUM_LENGTH = 8
OPTIMUM_FRACTION = 6e-4

# How wet a cycle might be, for the sensitivity table.
WET_WINDOW_SWEEP = (10.0, 20.0, 60.0, 480.0, 600.0, 1440.0)

MINUTES_PER_DAY = 1440.0

# Gianni et al. 2026, as in prebiotic.py: the only ribozyme assay in the chain.
RIBOZYME_TEMPERATURE_C = -7.0


def wet_days(wet_minutes=REHYDRATION_MINUTES, cycles=CYCLES):
    """ :return: Total days in water over the run, at that window per cycle. """
    return cycles * wet_minutes / MINUTES_PER_DAY


def expected_losses(ph, length, wet_minutes=REHYDRATION_MINUTES,
                    cycles=CYCLES):
    """ :return: Mean linkages lost, charging only for time actually in water.

    This is decay.expected_losses with the immersion time corrected.
    """
    return (decay.bond_loss_rate(ph) * wet_days(wet_minutes, cycles)
            * length * (length - 1) / 2.0)


def survival_fraction(ph, length, **kwargs):
    """ :return: Fraction of chains reaching `length` with every linkage. """
    return math.exp(-expected_losses(ph, length, **kwargs))


def tail_explains(ph, length, observed, **kwargs):
    """ :return: True if ordinary survivors account for the observation. """
    return survival_fraction(ph, length, **kwargs) >= observed


def tail_shortfall(ph, length, observed, **kwargs):
    """ :return: Orders of magnitude by which the survivors fall short. """
    survival = survival_fraction(ph, length, **kwargs)
    if survival <= 0.0:
        return math.inf
    return math.log10(observed / survival)


def max_wet_minutes(ph, length, observed, cycles=CYCLES):
    """ :return: Most water per cycle consistent with seeing `length`.

    Inverts the Poisson model: solve exp(-k*t*l(l-1)/2) = observed for t.
    """
    budget = -math.log(observed)
    rate = decay.bond_loss_rate(ph)
    days = budget / (rate * length * (length - 1) / 2.0)
    return days * MINUTES_PER_DAY / cycles


def allowance_table(cycles=CYCLES):
    """ :return: (pH, length, minutes, fraction of cycle) for each observation. """
    rows = []
    for ph, length, observed in OBSERVED:
        minutes = max_wet_minutes(ph, length, observed, cycles)
        rows.append((ph, length, minutes, minutes / CYCLE_MINUTES))
    return tuple(rows)


def protocol_fits_its_allowance(ph=OPTIMUM_PH, length=OPTIMUM_LENGTH,
                                observed=OPTIMUM_FRACTION):
    """ :return: True if the stated rehydration fits the allowance.

    A consistency check on the paper and the rate law together. It passes.
    """
    return REHYDRATION_MINUTES <= max_wet_minutes(ph, length, observed)


def suppression_lower_bound(ph=OPTIMUM_PH, length=OPTIMUM_LENGTH,
                            observed=OPTIMUM_FRACTION):
    """ :return: (low, high) factor the drying must suppress hydrolysis by.

    The evaporation phase is liquid for 8 to 10 hours against an allowance of
    about twenty minutes. The ratio is what the drying has to buy, and it is a
    lower bound because it assumes the chain only has to survive the window.
    """
    allowance = max_wet_minutes(ph, length, observed)
    return tuple(minutes / allowance for minutes in EVAPORATION_MINUTES)


def dry_rate():
    """ :return: Loss rate per linkage per day with the hydroxide channel idle.

    The pH-independent isomerization alone. An inference, not a measurement.
    """
    neutral = (math.log(2.0)
               / (decay.NEUTRAL_HALF_LIFE_YEARS * decay.DAYS_PER_YEAR))
    return neutral * decay.ISOMERIZATION_PARITY


def dry_linkage_half_life():
    """ :return: Days for one linkage to go, with no bulk solvent. """
    return math.log(2.0) / dry_rate()


def dry_ceiling(add_days=None):
    """ :return: Longest chain buildable while the hydroxide channel is idle. """
    if add_days is None:
        add_days = decay.measured_add_time()
    return 0.5 + math.sqrt(0.25 + 2.0 / (dry_rate() * add_days))


def growth_is_the_barrier(length=decay.TARGET_LENGTH, add_days=None):
    """ :return: True if the loss term stops a chain of `length` being built.

    Result 6 said it did. This returns False. That is the retraction.
    """
    return dry_ceiling(add_days) < length


def functional_window(length=decay.TARGET_LENGTH, ph=OPTIMUM_PH):
    """ :return: Half-life in days of a finished chain sitting in water. """
    return decay.chain_half_life(length, ph)


def build_and_use_agree(length=decay.TARGET_LENGTH, want_days=1.0):
    """ :return: True if some reported pH both polymerizes and keeps the product.

    Returns True, at pH 8. The "vise" framing of Result 6 does not survive it.
    """
    return any(functional_window(length, ph) >= want_days
               for ph, _, _ in OBSERVED)


def workable_ph(length=decay.TARGET_LENGTH, want_days=1.0):
    """ :return: Reported pH values that both polymerize and keep the product. """
    return tuple(ph for ph, _, _ in OBSERVED
                 if functional_window(length, ph) >= want_days)


def _print_assumption():
    print('THE ASSUMPTION DECAY.PY GOT WRONG')
    print()
    print('Every rate in decay.py is a rate in water, and length_ceiling')
    print('charges the chain for the whole growth time. Caimi state their')
    print('water exposure exactly: rehydrated every 24 h, equilibrated for')
    print(f'{REHYDRATION_MINUTES:.0f} min. That is '
          f'{REHYDRATION_MINUTES / CYCLE_MINUTES * 100:.2f}% of the cycle, not '
          '100%.')
    print()
    print('With the real exposure the contradiction disappears:')
    print()
    print(f'{"pH":>5s} {"length":>7s} {"survival":>11s} {"detected":>10s} '
          f'{"verdict":>22s}')
    for ph, length, observed in OBSERVED:
        survival = survival_fraction(ph, length)
        if tail_explains(ph, length, observed):
            verdict = 'fits the model'
        else:
            verdict = f'short by {tail_shortfall(ph, length, observed):.0f} orders'
        print(f'{ph:5.1f} {length:7d} {survival:11.2e} {observed:10.1e} '
              f'{verdict:>22s}')
    print()
    print('Caimi are consistent with decay.py, not a counterexample to it.')


def _print_sensitivity():
    print()
    print('HOW FAST THAT GOES THE OTHER WAY')
    print()
    print(f'{"water/cycle":>12s} {"pH 10 (10-mer)":>16s} {"pH 11 (8-mer)":>16s}')
    for minutes in WET_WINDOW_SWEEP:
        ten = survival_fraction(10.0, 10, wet_minutes=minutes)
        eleven = survival_fraction(11.0, 8, wet_minutes=minutes)
        print(f'{minutes:9.0f} min {ten:16.2e} {eleven:16.2e}')
    print()
    print('At an hour of water per cycle instead of ten minutes, pH 11 fails')
    print('by ten orders of magnitude. The result is sensitive to the window.')


def _print_allowance():
    print()
    print('THE ALLOWANCE THEIR OWN LENGTHS IMPLY')
    print()
    print(f'{"pH":>5s} {"length":>7s} {"max water/cycle":>17s} {"% of cycle":>12s}')
    for ph, length, minutes, fraction in allowance_table():
        shown = ('no constraint' if minutes >= CYCLE_MINUTES
                 else f'{minutes:.0f} min')
        print(f'{ph:5.1f} {length:7d} {shown:>17s} {fraction * 100:11.2f}%')
    print()
    print(f'At their optimum of pH {OPTIMUM_PH:.0f} the chain may have about '
          f'{max_wet_minutes(OPTIMUM_PH, OPTIMUM_LENGTH, OPTIMUM_FRACTION):.0f} '
          'min')
    print(f'of water per cycle. Their rehydration is {REHYDRATION_MINUTES:.0f}. '
          f'It fits: {protocol_fits_its_allowance()}')


def _print_suppression():
    print()
    print('THE PART THAT DOES NOT FIT')
    print()
    low, high = EVAPORATION_MINUTES
    allowance = max_wet_minutes(OPTIMUM_PH, OPTIMUM_LENGTH, OPTIMUM_FRACTION)
    bound_low, bound_high = suppression_lower_bound()
    print('The drying phase is water too, until it is dry, and Caimi call it')
    print(f'load-bearing: slow evaporation over {low / 60:.0f} to '
          f'{high / 60:.0f} h improved yield and length.')
    print()
    print(f'  evaporation phase   {low:.0f} to {high:.0f} min of liquid')
    print(f'  allowance           {allowance:.0f} min')
    print(f'  overrun             {bound_low:.0f} to {bound_high:.0f} times')
    print()
    print('So the drying must stop the hydrolysis well before the film looks')
    print('dry, or the rate law over-predicts at high pH. That ratio is the')
    print('dry-phase suppression factor, and it is a LOWER bound.')
    print()
    print('It has not been measured: no study of oligoribonucleotide cleavage')
    print('against water activity was found. But note the size. Thirty, not a')
    print('billion - the smallest unmeasured factor in this whole slice, and')
    print('the only one that favours the scenario.')


def _print_retraction():
    print()
    print('WHAT IS LEFT OF RESULT 6')
    print()
    print(f'Dry-phase linkage half-life  {dry_linkage_half_life():.0f} d '
          f'({dry_linkage_half_life() / decay.DAYS_PER_YEAR:.0f} years)')
    print(f'Dry-phase length ceiling     {dry_ceiling():.0f} letters')
    print(f'Target length                {decay.TARGET_LENGTH} letters')
    print()
    print(f'  does the loss term stop a {decay.TARGET_LENGTH}-mer being built?   '
          f'{growth_is_the_barrier()}')
    print(f'  is there a pH that builds AND keeps it a day?   '
          f'{build_and_use_agree()}')
    print(f'  which pH                                        '
          f'{workable_ph()}')
    print()
    print('Both answers go against the argument. Result 6 said growth was')
    print('blocked and that no water both builds and keeps a chain. Neither')
    print('holds. At pH 8 Caimi got their longest products at similar yield,')
    print(f'and a {decay.TARGET_LENGTH}-mer lasts '
          f'{functional_window(decay.TARGET_LENGTH, 8.0):.1f} days there.')


def _print_tradeoff():
    print()
    print('WHAT SURVIVES: A TRADE-OFF, NOT A WALL')
    print()
    print(f'{"pH":>5s} {"45-mer half-life":>20s}  where that pH comes from')
    rows = ((11.0, 'their best yield'),
            (10.0, 'other end of the optimum'),
            (8.0, 'their longest products'),
            (decay.OCEAN_PH_4GA, 'reconstructed 4.0 Ga sea'),
            (6.0, 'negligible oligomerization'))
    for ph, source in rows:
        days = functional_window(decay.TARGET_LENGTH, ph)
        shown = (f'{days * 24.0 * 60.0:.0f} minutes' if days < 1.0
                 else f'{days:.1f} days')
        print(f'{ph:5.1f} {shown:>20s}  {source}')
    print()
    print('Yield rises with alkalinity and product lifetime collapses with it,')
    print('so the two optima do not coincide. A workable middle exists around')
    print('pH 8 to 9. That is a real finding against this slice and it stands.')


def main():
    """ Prints the suppression bound and the retraction of Result 6. """
    _print_assumption()
    _print_sensitivity()
    _print_allowance()
    _print_suppression()
    _print_retraction()
    _print_tradeoff()


if __name__ == '__main__':
    main()
