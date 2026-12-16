""" clock.py - the early Earth did not run on a 24-hour day.

Every wet-dry oligomerization experiment in the literature is run on a cycle
borrowed from the present: dry in the day, rewet at night, 24 hours per turn.
Caimi et al. 2025 is explicit about the analogy - "mimicking humid nights and
dry days on early Earth" - and runs ten cycles at 24-hour intervals. prebiotic.py
and reactive.py take the chemistry those cycles produced and apply it to a
planet four billion years ago.

This module asks whether that planet had a 24-hour day. It did not, and the
error is not small: the oldest day length anyone has measured in rock is about
thirteen hours, and that measurement is 800 million years younger than the era
the model is about.

The question matters in two opposite directions, and both are worked out here.
A shorter day means more wet-dry cycles per year, which helps. It also means a
shorter drying phase, and the drying phase is the part Caimi measured as
load-bearing.

WHAT IS MEASURED AND WHAT IS NOT

There is no measurement of Earth's rotation rate at 4.0 Ga. There is no
measurement of Earth's obliquity at 4.0 Ga. Both figures used here for the pond
era are model output or bounds, and the module marks them as such.

What has been measured, from tidal rhythmites and tidal bundles:

Williams 2000 (Rev. Geophys. 38:37, read at source) on the late Neoproterozoic
Elatina-Reynella rhythmites of South Australia:

  "Paleotidal and paleorotational values provided by late Neoproterozoic
  (~620 Ma) tidal rhythmites in South Australia are validated by these tests
  and indicate 13.1 +/- 0.1 synodic (lunar) months/yr, 400 +/- 7 solar
  days/yr, a length of day of 21.9 +/- 0.4 h, and a relative Earth-Moon
  distance a/a0 of 0.965 +/- 0.005."

and on the Paleoproterozoic banded iron formation of Western Australia:

  "Cyclicity displayed by Paleoproterozoic (2450 Ma) banded iron formation in
  Western Australia may record tidal influences ... and suggests 14.5 +/- 0.5
  synodic months/yr and a/a0 = 0.906 +/- 0.029."

Eulenfeld & Heubeck 2023 (JGR Planets, arXiv 2207.05464, read at source) on the
oldest tidal record that can be analysed at all, the 3.22 Ga Moodies Group of
South Africa:

  "We find that the Earth-Moon distance 3.2 billion years ago was about 70% of
  today's value. The Archean solar day was around 13 hours long."

Their table 2 gives 12.9 hours with bounds (11.5, 13.9) and 680 solar days per
year. That is the oldest clock reading in the rock record. For the initial
state they repeat the standard figure, which is a model and not a measurement:

  "The angular momentum of the Earth-Moon system was initially dominated by
  Earth's rotation with a short solar day of around 5 hours duration."

THE BRACKET THAT NEEDS NO MODEL

Day length at 4.0 Ga can be bracketed without any tidal model at all, from two
facts. Above, lunar recession runs one way: the Moon is outside synchronous
orbit and Earth turns faster than the Moon goes round, so the tidal bulge leads
the Moon, angular momentum moves outward, and the day lengthens monotonically.
A day at 4.0 Ga is therefore no longer than the oldest measured day, 13.9 hours
at the generous end of the Moodies bounds. Below, no body can spin faster than
it holds together: `breakup_day_hours()` computes that limit from Earth's own
mass and radius and gets about 1.4 hours.

So the pond era had a day somewhere in 1.4 to 13.9 hours, with no model
assumed, and 5 to 13.9 hours if the standard post-impact figure is granted.
Every one of those is shorter than the 24 hours the experiments use.

WERE THERE SEASONS

Yes, and this was checked rather than assumed, because `reactive.py` quotes
Totani using a season as his destruction timescale.

Seasons need two things: a planet going round a star, and a spin axis that is
not upright. The first is not in question. For the second, every published
scenario puts Earth's obliquity well away from zero at 4.0 Ga. The canonical
reconstruction has it near 10 degrees just after the impact, and Cuk et al.
2021 (PSJ, arXiv 2107.03353, read at source) report the constraint that it must
then have been higher:

  "Based on the constraints of the current lunar orbit and terrestrial
  rotation rate, the post-LPT obliquity of Earth would need to have been in
  the range 10 - 15 degrees (Touma & Wisdom 1994b; Rubincam 2016)."

The high-obliquity alternative, in which the impact leaves Earth tipped past
61 degrees, does not reach the pond era: in that paper's own simulations the
Laplace Plane transition that brings the obliquity back down runs its course
within about 114 million years of the impact, and the impact itself is dated no
later than roughly 4.36 Ga. By 4.0 Ga either branch is in the same place.

Eulenfeld & Heubeck put a number on the later drift, citing Goldreich 1966 and
Rubincam 2016:

  "precise calculations of Goldreich (1966) and Rubincam (2016) suggest
  obliquity variations only down to around 20 degrees for a = 0.6."

So the honest answer to the seasonal question is that seasons existed, somewhat
weaker than today's. Totani's year-long destruction cycle survives it. The year
itself was the same length in absolute time; only the number of days in it
changed, from 365 to somewhere between 680 and 6300, depending on where
in the bracket the real day fell.

WHAT ACTUALLY BREAKS

Not the year. The day.

Caimi et al. rewet every 24 hours and let the sample dry in between, and they
are specific that the slowness of the drying is what produced their result:

  "Compared to previously reported experiments at room temperature, where
  rapid drying was caused by nitrogen flow, we show here that slow evaporation
  without any gas flow (8 to 10 h, see Methods) significantly improved the
  yield and length distribution of the oligomers."

Eight to ten hours of drying. On the longest day the pond era can have had,
13.9 hours, daylight is about 7 hours. The drying phase that produced the
yield is longer than the entire lit half of the day, by between 1.2 and 1.4
times. On the standard 5-hour day it is longer by 3.2 to 4.0 times.

This is not the claim that the material could not dry. It could dry faster -
hotter, drier, windier - and fast drying is precisely the condition Caimi
measured and reported as worse. The claim is narrower and harder to escape:
the protocol that produced the published lengths needs more hours of slow
evaporation than the early-Earth day had to give. Run it on a real day and you
are running the other condition, the one with the lower yield and the shorter
products, and nobody has published the length distribution for that.

WHAT THE SHORTER DAY GIVES BACK

Two things, and they are included because they go the other way.

More cycles. At 12.9 hours there are 680 of them in a year instead of 365, a
factor of 1.9. Against a trial count whose dominant factor is raised to the
power of the chain length, 1.9 is nothing, but it is real and it is counted.

A faster letter. If a letter is added per cycle rather than per hour, a shorter
cycle means a faster chain, and `decay.length_ceiling` improves as the square
root of the growth rate. `ceiling_gift` works out that factor. It is around
1.4, and it is conditional on the chemistry counting cycles rather than hours -
which Caimi's own evaporation result says it does not.

Not used: the diurnal temperature range. A 13-hour day has less time to heat
and cool than a 24-hour one, which plausibly means a narrower swing and a less
complete dry-down. No measurement supports a number, so none is given.

Not used: tides. The Moon at 0.703 of its present distance raises a tide about
2.9 times today's, and at 4.0 Ga more. That would matter for a coastal pond,
and Totani's ponds are inland.
"""

import collections
import math

# Earth, for the breakup limit. CODATA/IAU values.
EARTH_RADIUS_M = 6.371e6
EARTH_GM = 3.986004418e14
SECONDS_PER_HOUR = 3600.0
HOURS_PER_DAY_NOW = 24.0
HOURS_PER_YEAR = 8766.0
DAYS_PER_YEAR_NOW = 365.25

# The era prebiotic.py and reactive.py are about.
POND_ERA_MA = 4000.0

# Measured clock readings. day_low/day_high are the published bounds; where
# only one figure plus a sigma is given, the bounds are +/- one sigma.
Anchor = collections.namedtuple(
    'Anchor', 'name ma day_hours day_low day_high days_per_year radius source')

ANCHORS = (
    Anchor('Elatina-Reynella rhythmites', 620.0, 21.9, 21.5, 22.3, 400.0,
           0.965, 'Williams 2000, Rev. Geophys. 38:37'),
    Anchor('Hamersley banded iron', 2450.0, None, None, None, None,
           0.906, 'Williams 2000, Rev. Geophys. 38:37'),
    Anchor('Moodies Group tidal bundles', 3220.0, 12.9, 11.5, 13.9, 680.0,
           0.703, 'Eulenfeld & Heubeck 2023, arXiv 2207.05464'),
)

# Model, not measurement.
POST_IMPACT_DAY_HOURS = 5.0
MOON_AGE_RANGE_MA = (4520.0, 4360.0)

# Obliquity, degrees. None of these is a measurement at 4.0 Ga.
OBLIQUITY_NOW_DEG = 23.4
CANONICAL_POST_IMPACT_OBLIQUITY_DEG = 10.0
POST_LPT_OBLIQUITY_RANGE_DEG = (10.0, 15.0)
OBLIQUITY_AT_RADIUS_0_6_DEG = 20.0
HIGH_OBLIQUITY_THRESHOLD_DEG = 61.0
LPT_COMPLETE_MYR = 114.0

# Caimi et al. 2025, Chem. Sci., PMC12464751 - the protocol being transplanted.
CAIMI_CYCLE_HOURS = 24.0
CAIMI_EVAPORATION_HOURS = (8.0, 10.0)
CAIMI_REHYDRATION_MINUTES = 10.0
CAIMI_CYCLES = 10
CAIMI_LENGTH = 10

# Lunar distance now, for the tidal note.
MOODIES_RADIUS = 0.703

DAY_SWEEP = (24.0, 21.9, 12.9, 10.0, 5.0, 1.4)


def breakup_day_hours(radius=EARTH_RADIUS_M, gm=EARTH_GM):
    """Shortest day a body of this mass and radius can have and hold together.

    The limit where surface gravity equals the centripetal requirement at the
    equator. No tidal model, no impact model: just the planet.
    """
    seconds = 2.0 * math.pi * math.sqrt(radius ** 3 / gm)
    return seconds / SECONDS_PER_HOUR


def measured_anchors():
    """The anchors that actually carry a day length."""
    return tuple(a for a in ANCHORS if a.day_hours is not None)


def oldest_measured_day():
    """The oldest clock reading in the rock record."""
    return max(measured_anchors(), key=lambda a: a.ma)


def day_length_bracket(ma=POND_ERA_MA, assume_post_impact=False):
    """Bracket the day length at `ma` million years ago.

    Upper bound: lunar recession is monotonic, so the day at `ma` is no longer
    than the day at any younger time that has been measured. Lower bound:
    the breakup limit, or the standard post-impact figure if granted.
    """
    younger = [a for a in measured_anchors() if a.ma < ma]
    if not younger:
        raise ValueError(f'no measured anchor younger than {ma} Ma')
    high = min(a.day_high for a in younger)
    low = POST_IMPACT_DAY_HOURS if assume_post_impact else breakup_day_hours()
    return (low, high)


def daylight_hours(day_hours):
    """Hours of light in a day of this length, at equinox."""
    return day_hours / 2.0


def evaporation_fits(day_hours, evaporation_hours):
    """Does a drying phase of this length fit in the lit half of the day?"""
    return evaporation_hours <= daylight_hours(day_hours)


def evaporation_overrun(day_hours, evaporation_hours):
    """How many times too long the drying phase is for the available daylight.

    Below one, it fits.
    """
    return evaporation_hours / daylight_hours(day_hours)


def protocol_overrun(ma=POND_ERA_MA, **kwargs):
    """The Caimi drying window against the longest possible day at `ma`.

    Returns (low, high) overrun factors for the 8-hour and 10-hour ends of
    their window, measured against the most generous day in the bracket.
    """
    _, day = day_length_bracket(ma, **kwargs)
    return tuple(evaporation_overrun(day, e) for e in CAIMI_EVAPORATION_HOURS)


def cycles_per_year(day_hours):
    """Wet-dry cycles in a year, if one cycle is one day."""
    return HOURS_PER_YEAR / day_hours


def cycle_gift(day_hours):
    """Cycles gained per year relative to a 24-hour day."""
    return cycles_per_year(day_hours) / cycles_per_year(HOURS_PER_DAY_NOW)


def add_days_per_letter(day_hours, cycles=CAIMI_CYCLES, length=CAIMI_LENGTH):
    """Days of real time per letter, if a letter is added per cycle.

    Caimi reached a 10-mer in 10 cycles. On a shorter day those ten cycles
    take less time, so the chain grows faster in absolute terms.
    """
    span_hours = cycles * day_hours
    return (span_hours / HOURS_PER_DAY_NOW) / length


def ceiling_gift(day_hours):
    """How much the shorter day raises decay.length_ceiling.

    The ceiling goes as the square root of the growth rate, so a cycle k times
    shorter raises it by sqrt(k) - conditional on a letter per cycle.
    """
    return math.sqrt(HOURS_PER_DAY_NOW / day_hours)


def tidal_amplification(radius=MOODIES_RADIUS):
    """Tide-raising force relative to today at this fraction of lunar distance.

    Not used in any conclusion: Totani's ponds are inland.
    """
    return radius ** -3.0


def impact_precedes_pond_era(ma=POND_ERA_MA):
    """Was the Moon-forming impact over before the era the model is about?"""
    return min(MOON_AGE_RANGE_MA) > ma


def obliquity_settled_before(ma=POND_ERA_MA):
    """Had the high-obliquity branch resolved before `ma`?

    The Laplace Plane transition completes within LPT_COMPLETE_MYR of the
    impact, so compare against the latest proposed impact date.
    """
    return min(MOON_AGE_RANGE_MA) - LPT_COMPLETE_MYR > ma


def seasons_existed(ma=POND_ERA_MA):
    """Was there an annual insolation cycle at `ma`?

    True when the obliquity is nonzero in every surviving branch, which needs
    the high-obliquity branch to have resolved into the 10-15 degree range.
    """
    return obliquity_settled_before(ma) and min(POST_LPT_OBLIQUITY_RANGE_DEG) > 0.0


def seasonal_strength(ma=POND_ERA_MA):
    """Obliquity at `ma` as a fraction of today's, from the post-LPT bounds.

    A bound, not a measurement: there is no obliquity reading from 4.0 Ga.
    """
    del ma
    return tuple(d / OBLIQUITY_NOW_DEG for d in POST_LPT_OBLIQUITY_RANGE_DEG)


def unmeasured_at_pond_era():
    """What the pond era has no measurement of."""
    return ("Earth's rotation rate", "Earth's obliquity",
            'the diurnal temperature range', 'the length of the drying phase')


def _print_anchors():
    print('WHAT THE ROCK RECORD SAYS ABOUT THE DAY')
    print()
    print(f'{"record":32s} {"Ma":>6s} {"day (h)":>9s} {"bounds":>13s} '
          f'{"days/yr":>8s} {"a/a0":>6s}')
    for anchor in ANCHORS:
        day = '-' if anchor.day_hours is None else f'{anchor.day_hours:.1f}'
        bounds = ('-' if anchor.day_low is None
                  else f'{anchor.day_low:.1f}-{anchor.day_high:.1f}')
        per_year = ('-' if anchor.days_per_year is None
                    else f'{anchor.days_per_year:.0f}')
        print(f'{anchor.name:32s} {anchor.ma:6.0f} {day:>9s} {bounds:>13s} '
              f'{per_year:>8s} {anchor.radius:6.3f}')
    oldest = oldest_measured_day()
    print()
    print(f'The oldest clock reading in rock is {oldest.ma:.0f} Ma, '
          f'{POND_ERA_MA - oldest.ma:.0f} Myr')
    print(f'younger than the era prebiotic.py models. At {POND_ERA_MA:.0f} Ma '
          'there is no')
    print('measurement of the rotation rate at all.')


def _print_bracket():
    print()
    print('THE BRACKET THAT NEEDS NO TIDAL MODEL')
    print()
    breakup = breakup_day_hours()
    low, high = day_length_bracket()
    model_low, _ = day_length_bracket(assume_post_impact=True)
    print(f'Breakup limit from Earth\'s own mass and radius: '
          f'{breakup:.2f} h ({breakup * 60:.0f} min).')
    print('Lunar recession runs one way, so the day only lengthens: the pond')
    print(f'era is capped by the oldest measurement, {high:.1f} h.')
    print()
    print(f'  no model assumed      {low:.2f} to {high:.1f} hours')
    print(f'  post-impact granted   {model_low:.2f} to {high:.1f} hours')
    print(f'  the experiments use   {HOURS_PER_DAY_NOW:.1f} hours')


def _print_seasons():
    print()
    print('WERE THERE SEASONS')
    print()
    moon_low, moon_high = min(MOON_AGE_RANGE_MA), max(MOON_AGE_RANGE_MA)
    print(f'Moon-forming impact: {moon_high:.0f} to {moon_low:.0f} Ma '
          '(disputed range).')
    print(f'Laplace Plane transition runs its course in {LPT_COMPLETE_MYR:.0f} '
          'Myr, so the')
    print(f'high-obliquity branch (>{HIGH_OBLIQUITY_THRESHOLD_DEG:.0f} deg) is '
          f'over by {moon_low - LPT_COMPLETE_MYR:.0f} Ma.')
    print()
    print(f'  impact before the pond era   {impact_precedes_pond_era()}')
    print(f'  obliquity branch resolved    {obliquity_settled_before()}')
    print(f'  annual insolation cycle      {seasons_existed()}')
    weak, strong = seasonal_strength()
    print(f'  obliquity vs today           {weak:.2f} to {strong:.2f} '
          f'(bound, not measured)')
    print()
    print('So Totani\'s year-long destruction cycle survives the question. The')
    print('year was the same length in absolute time. What changed is the day.')


def _print_protocol():
    print()
    print('THE PROTOCOL AGAINST THE PLANET')
    print()
    _, day = day_length_bracket()
    lit = daylight_hours(day)
    print(f'Caimi dry the sample for {CAIMI_EVAPORATION_HOURS[0]:.0f} to '
          f'{CAIMI_EVAPORATION_HOURS[1]:.0f} h and call the slowness')
    print('of it the reason for the yield. The longest day the pond era can')
    print(f'have had is {day:.1f} h, which is {lit:.1f} h of light.')
    print()
    print(f'{"day (h)":>8s} {"light (h)":>10s} {"8 h dry":>10s} '
          f'{"10 h dry":>10s}  verdict')
    for day_hours in DAY_SWEEP:
        low, high = (evaporation_overrun(day_hours, e)
                     for e in CAIMI_EVAPORATION_HOURS)
        fits = evaporation_fits(day_hours, CAIMI_EVAPORATION_HOURS[1])
        verdict = 'fits' if fits else f'{low:.1f}-{high:.1f}x too long'
        print(f'{day_hours:8.1f} {daylight_hours(day_hours):10.1f} '
              f'{low:10.2f} {high:10.2f}  {verdict}')
    over_low, over_high = protocol_overrun()
    print()
    print('At the most generous pond-era day the drying phase overruns the')
    print(f'daylight by {over_low:.1f} to {over_high:.1f} times. It could dry '
          'faster - and fast drying')
    print('is the condition Caimi measured and reported as worse.')


def _print_gifts():
    print()
    print('WHAT THE SHORTER DAY GIVES BACK')
    print()
    print(f'{"day (h)":>8s} {"cycles/yr":>11s} {"vs 24 h":>9s} '
          f'{"d/letter":>10s} {"ceiling":>9s}')
    for day_hours in DAY_SWEEP:
        print(f'{day_hours:8.1f} {cycles_per_year(day_hours):11.0f} '
              f'{cycle_gift(day_hours):8.2f}x {add_days_per_letter(day_hours):10.3f} '
              f'{ceiling_gift(day_hours):8.2f}x')
    print()
    oldest = oldest_measured_day()
    print(f'At the oldest measured day, {oldest.day_hours:.1f} h: '
          f'{cycle_gift(oldest.day_hours):.1f}x the cycles and a')
    print(f'{ceiling_gift(oldest.day_hours):.2f}x better length ceiling. Both '
          'real, both counted, both')
    print('small against a factor raised to the power of the chain length.')
    print()
    print('The ceiling gift is conditional on a letter per cycle rather than')
    print('per hour. Caimi\'s own evaporation result says it is per hour.')


def _print_unmeasured():
    print()
    print('WHAT THE POND ERA HAS NO MEASUREMENT OF')
    print()
    for item in unmeasured_at_pond_era():
        print(f'  - {item}')
    print()
    print(f'Tides were about {tidal_amplification():.1f}x today\'s at 3.2 Ga '
          'and stronger before.')
    print('Not used in any conclusion here: Totani\'s ponds are inland.')


def main():
    """Print the clock audit."""
    _print_anchors()
    _print_bracket()
    _print_seasons()
    _print_protocol()
    _print_gifts()
    _print_unmeasured()


if __name__ == '__main__':
    main()
