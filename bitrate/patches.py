""" patches.py - subdividing the pond does not concentrate anything.

reactive.py works out that Totani's baseline feedstock, spread through the
ponds he specifies, sits at 33 picomolar, and that reaching the 50 millimolar
Caimi et al. used by evaporation alone means drying one metre of water down to
0.65 nanometres - a film two or three water molecules thick, at which the
nucleotides cover two per cent of the pond floor.

That is a fair objection to raise against: no real pond dries into a uniform
sub-nanometre film. Real water retreats into puddles, cracks, pores and rings,
and leaves its solute piled unevenly. The uniform film is a spherical cow.

This module replaces it with the geometry the objection asks for, and the
result is not the one the objection expects. Subdividing the pond changes
nothing at all, for a reason that is exact rather than approximate. What
remains is a transport requirement, and stating it in those terms is both more
honest and considerably harder to satisfy than the film was.

WHY SUBDIVISION CHANGES NOTHING

Concentration is intensive. Take the pond's 5.1e11 litres of 33 picomolar
solution and split it into a thousand puddles, or a trillion; every puddle is
still 33 picomolar. Split it unevenly and every puddle is still 33 picomolar.
`subdivided_concentration` returns the same number for any count and any
division, and a test asserts it. Nothing about dividing a volume raises the
concentration in any part of it.

So the shortfall of 1.5e9 is invariant under every rearrangement of the water
that conserves solute. It cannot be dissolved by drawing a different picture of
the pond.

WHY RE-WETTING A DRY DEPOSIT CHANGES NOTHING EITHER

The next move is the right one: let the pond dry out completely, depositing all
its nucleotides on the floor, and then let a small puddle form on top of the
deposit. Surely that puddle is concentrated.

Work it out. Call the floor area A, the deposit N molecules spread over it, and
let a puddle of depth d form over a fraction f of the floor, dissolving the
deposit beneath it. The puddle holds N*f molecules in a volume f*A*d, so its
concentration is

    (N * f) / (f * A * d)  =  N / (A * d)

and f has cancelled. The area of the puddle is irrelevant. A puddle covering
the whole pond and a puddle the size of a fingernail reach exactly the same
concentration, and it depends on one thing only: how deep the puddle is.

`redissolved_concentration` computes it, and a test asserts that the covered
fraction does not appear in the answer.

WHAT IS LEFT: A TRANSPORT REQUIREMENT

The only way a puddle beats N/(A*d) is if solute reaches it from outside its
own footprint. That is a real mechanism - retreating water does drag solute
inward, and coffee rings exist - so the question becomes quantitative: how far
must the solute travel?

Define the critical depth as the depth at which a puddle sitting on its own
deposit is already at the target concentration. For Totani's baseline against
Caimi's 50 mM it is 0.65 nanometres, the same number reactive.py gets by
evaporation, which is a useful cross-check and a test asserts it.

Then the sweep ratio - the factor by which a puddle must beat its own footprint
- is just

    sweep = depth / critical depth

Nothing else. A puddle one millimetre deep, which is about the shallowest thing
anyone would still call a puddle, needs to gather the deposit from 1.5 million
times its own area. A one-square-centimetre puddle a millimetre deep must
collect, with no losses, every nucleotide deposited on 154 square metres of
pond floor.

Equivalently, and this is the cleanest way to say it: at any instant no more
than one part in 1.5 million of the pond floor may be wet, and all of the
pond's nucleotides must be in that part. For the 510 square kilometres Totani
specifies, that is 332 square metres of millimetre-deep water holding the
entire planet's pond feedstock.

AND TRANSPORT HAS A CLOCK

The requirement above is a statement about distance, and distance costs time.
The catchment radius for a one-square-centimetre puddle a millimetre deep is
about seven metres. Molecular diffusion covers seven metres of water in
roughly a thousand years - `diffusion_time_years` does the arithmetic - which
is not a drying cycle, and is a long time next to the chain half-lives decay.py
computes.

So diffusion cannot do it. Only bulk flow can move solute seven metres in a
day, and bulk flow means water running across the pond floor towards the
puddle. That is a describable process. It is also one in which the water is
arriving rather than leaving, which is the opposite phase of the cycle from the
drying the chemistry needs, and nobody has measured how much solute it delivers.

THE ONE MECHANISM THAT GENUINELY BEATS THE FOOTPRINT

There is a process that does raise a puddle above N/(A*d) without needing
anything to travel: a terminal puddle. Water runs in at whatever concentration
the pond has, evaporates from the puddle, and leaves its solute behind. Salt
pans work exactly this way, and so does every evaporite on Earth.

It has a price, and the price is time. To raise the puddle by a factor of
1.5e9 its own volume of water must pass through it 1.5e9 times over. The area
cancels again, so the duty is a property of the depth and the climate alone:

    days = depth * shortfall / evaporation rate

`evaporative_sweep_days` computes it. A millimetre-deep puddle in a climate
evaporating ten millimetres a day - which is a hot, dry, windy pan, well above
the Dead Sea's four - needs about 420,000 years of uninterrupted inflow and
evaporation to reach 50 mM. A one-micron film needs 420 years. Over any of
those spans decay.py gives a 45-mer a half-life measured in days, and Totani's
own model destroys the feedstock annually.

THE INVARIANT UNDERNEATH ALL OF IT

Each of these geometries is the same equation wearing different clothes. What
a puddle achieves is always

    concentration * depth = areal density * sweep

The areal density is fixed by how much material fell on the pond. So every
mechanism is only a way of buying sweep, and each has its own currency:
subdivision buys none at all, re-wetting buys none, diffusion buys it with
centuries of travel time, bulk flow buys it with a collection efficiency
nobody has measured, and evaporation buys it with hundreds of thousands of
years. The shortfall does not shrink when the picture gets more realistic. It
changes units.

WHAT THIS DOES AND DOES NOT SETTLE

It does not show that no patch anywhere ever reached 50 mM. Evaporation fronts
really do concentrate solute, and a pond floor really does have cracks and
pores that hold water after the surface has gone. Some of those will have been
far richer than average.

What it shows is that the richness has to be supplied, that the factor needed
is 1.5 million at a millimetre and 1,500 even at a micron-thick film, that
diffusion is a thousand times too slow to deliver it, that evaporation
delivers it only over geological time, and that whatever does deliver it has
to do so again on every cycle the chain needs rather than once. None of those
has been measured, and the trial-count models set all of them to one.

The spherical cow was the weaker claim. Replacing it with real geometry does
not rescue the scenario; it renames the shortfall as a transport factor of the
same size and adds a clock to it.
"""

import math

from bitrate import reactive

# Diffusivity of AMP in water, m^2/s. Quoted verbatim from Jalal, Bhattacharya
# & Metzler (arXiv 1707.06663, read at source here): "The diffusion coefficient
# of D_AMP ~ 0.75 * 10^-5 cm^2 s^-1 was measured for a nucleotide adenosine
# monophosphate (AMP) in aqueous solution [37]." Their reference 37 is Wang,
# Kriegs & Wiegand, J. Phys. Chem. B 116:7463 (2012), "Thermal diffusion of
# nucleotides", which is behind a subscription and has not been read here; the
# figure is therefore secondary, and no temperature is stated with it.
#
# This is faster than the 5e-10 first assumed in this module, and faster is the
# value that works against the argument made here, so it is the one used.
# `diffusion_time_years` takes the number as an argument so the sensitivity can
# be seen: the conclusion has about five orders of magnitude of margin.
NUCLEOTIDE_DIFFUSIVITY_M2_S = 7.5e-10

SECONDS_PER_YEAR = 3.15576e7
SECONDS_PER_DAY = 86400.0

# Depths worth asking about, metres: a pond, a shallow pool, a puddle, a
# rain film, a thin film, a wetted surface, and the critical depth itself.
DEPTH_SWEEP = (1.0, 1e-2, 1e-3, 1e-4, 1e-6, 1e-8)

# Evaporation rates, metres per day. The Dead Sea runs near 4e-3; anything
# above 1e-2 is already an extreme hot, dry, windy pan.
EVAPORATION_SWEEP_M_DAY = (1e-3, 4e-3, 1e-2, 3e-2)
EXAMPLE_EVAPORATION_M_DAY = 1e-2

# A small puddle, for the catchment and travel-time example.
EXAMPLE_PUDDLE_AREA_M2 = 1e-4
EXAMPLE_PUDDLE_DEPTH_M = 1e-3


def areal_density(monomers=reactive.TOTANI_BASELINE,
                  fraction=reactive.POND_FRACTION):
    """Molecules per square metre of pond floor, once the water has gone."""
    return monomers / reactive.pond_area_m2(fraction)


def number_density(molar):
    """Molecules per cubic metre at a given molarity."""
    return molar * reactive.AVOGADRO * reactive.LITRES_PER_M3


def subdivided_concentration(puddles, monomers=reactive.TOTANI_BASELINE,
                             **kwargs):
    """Concentration in each of `puddles` equal parts of the pond.

    Here to be asserted against, not to be used: the answer does not depend on
    `puddles`, because concentration is intensive. Splitting a solution does
    not concentrate it.
    """
    if puddles < 1:
        raise ValueError('need at least one puddle')
    share = monomers / puddles
    litres = reactive.pond_volume_litres(**kwargs) / puddles
    return share / (reactive.AVOGADRO * litres)


def redissolved_concentration(depth, monomers=reactive.TOTANI_BASELINE,
                              covered_fraction=1.0, sweep=1.0,
                              fraction=reactive.POND_FRACTION):
    """Molarity of a puddle of depth `depth` sitting on its own dry deposit.

    `covered_fraction` is accepted and deliberately unused in the result: the
    algebra cancels it, and a test asserts that it does. `sweep` is the factor
    by which the puddle gathers solute from beyond its own footprint, which is
    the only thing that can raise the answer.
    """
    if not 0.0 < covered_fraction <= 1.0:
        raise ValueError('covered fraction must be in (0, 1]')
    per_m2 = areal_density(monomers, fraction) * sweep
    per_m3 = per_m2 / depth
    return per_m3 / (reactive.AVOGADRO * reactive.LITRES_PER_M3)


def critical_depth(monomers=reactive.TOTANI_BASELINE,
                   target=reactive.CAIMI_MOLAR, **kwargs):
    """Depth at which a puddle on its own deposit is already at `target`.

    Equal to the film depth reactive.drying_needed arrives at by evaporation,
    which is a cross-check rather than a coincidence: they are the same fact.
    """
    return areal_density(monomers, **kwargs) / number_density(target)


def sweep_ratio(depth, **kwargs):
    """How many times its own footprint a puddle of this depth must gather.

    This is the whole of the geometry: depth over critical depth.
    """
    return depth / critical_depth(**kwargs)


def catchment_area_m2(depth, puddle_area=EXAMPLE_PUDDLE_AREA_M2, **kwargs):
    """Floor area whose deposit must end up in a puddle of this size."""
    return puddle_area * sweep_ratio(depth, **kwargs)


def catchment_radius_m(depth, puddle_area=EXAMPLE_PUDDLE_AREA_M2, **kwargs):
    """Radius of that catchment, taken as a circle."""
    return math.sqrt(catchment_area_m2(depth, puddle_area, **kwargs) / math.pi)


def max_wet_fraction(depth, **kwargs):
    """Largest fraction of the pond floor that may be wet at this depth.

    Above this fraction there is not enough solute on the floor to reach the
    target, however the water is arranged.
    """
    return 1.0 / sweep_ratio(depth, **kwargs)


def max_wet_area_m2(depth, fraction=reactive.POND_FRACTION, **kwargs):
    """That fraction as an area, over all the ponds on the planet."""
    return (reactive.pond_area_m2(fraction)
            * max_wet_fraction(depth, fraction=fraction, **kwargs))


def diffusion_time_years(distance_m, diffusivity=NUCLEOTIDE_DIFFUSIVITY_M2_S):
    """Time for molecular diffusion to carry solute `distance_m`."""
    return distance_m ** 2 / (2.0 * diffusivity) / SECONDS_PER_YEAR


def flow_speed_needed_m_s(distance_m, within_days=1.0):
    """Bulk flow speed that would carry solute that far inside one cycle."""
    return distance_m / (within_days * SECONDS_PER_DAY)


def sweep_with_loss(depth, efficiency, **kwargs):
    """Sweep ratio needed when only `efficiency` of the catchment arrives."""
    if not 0.0 < efficiency <= 1.0:
        raise ValueError('efficiency must be in (0, 1]')
    return sweep_ratio(depth, **kwargs) / efficiency


def evaporative_sweep_days(depth=EXAMPLE_PUDDLE_DEPTH_M,
                           rate=EXAMPLE_EVAPORATION_M_DAY,
                           monomers=reactive.TOTANI_BASELINE,
                           target=reactive.CAIMI_MOLAR, **kwargs):
    """Days a terminal puddle must run to reach `target` by inflow and drying.

    The one mechanism that genuinely beats the footprint limit: water arrives
    at the ambient pond concentration, evaporates from the puddle, and leaves
    its solute behind. To raise the puddle to `target` the puddle's own volume
    of water must pass through it `target / ambient` times over.

    The puddle's area cancels, so this is a property of the depth and the
    climate alone: time = depth * shortfall / evaporation rate.
    """
    ambient = reactive.concentration(monomers, **kwargs)
    return depth * (target / ambient) / rate


def evaporative_sweep_years(**kwargs):
    """The same duty in years."""
    return evaporative_sweep_days(**kwargs) * SECONDS_PER_DAY / SECONDS_PER_YEAR


def monolayer_fraction_of_deposit(monomers=reactive.TOTANI_BASELINE, **kwargs):
    """The dry deposit as a fraction of a close-packed monolayer.

    Same quantity as reactive.monolayers, recomputed from the areal density as
    a cross-check.
    """
    return areal_density(monomers, **kwargs) / reactive.MONOLAYER_PER_M2


def _print_subdivision():
    print('SUBDIVIDING THE POND')
    print()
    print('Concentration is intensive, so splitting the water does nothing.')
    print()
    print(f'{"puddles":>20s} {"litres each":>14s} {"molarity":>12s}')
    for puddles in (1, 1000, 10 ** 9, 10 ** 15):
        litres = reactive.pond_volume_litres() / puddles
        print(f'{puddles:20,d} {litres:14.3e} '
              f'{subdivided_concentration(puddles):12.3e}')
    print()
    print(f'The shortfall against Caimi\'s {reactive.CAIMI_MOLAR * 1e3:.0f} mM '
          f'stays at {reactive.shortfall():.2e} however the')
    print('water is divided. No picture of the pond changes this number.')


def _print_redissolution():
    print()
    print('DRYING OUT AND RE-WETTING')
    print()
    print('Let the pond dry completely, then let a puddle form on the deposit.')
    print('The puddle holds N*f molecules in f*A*d of water, so f cancels and')
    print('only the depth is left.')
    print()
    print(f'{"covered":>12s} {"depth (m)":>12s} {"molarity":>12s}')
    for covered in (1.0, 1e-3, 1e-9):
        molar = redissolved_concentration(EXAMPLE_PUDDLE_DEPTH_M,
                                          covered_fraction=covered)
        print(f'{covered:12.0e} {EXAMPLE_PUDDLE_DEPTH_M:12.0e} {molar:12.3e}')
    print()
    print('A fingernail of water and a pond-wide sheet of the same depth reach')
    print('the same concentration. Puddle geometry is not the variable.')


def _print_depths():
    print()
    print('WHAT DEPTH COSTS')
    print()
    critical = critical_depth()
    print(f'Critical depth, at which the deposit alone makes '
          f'{reactive.CAIMI_MOLAR * 1e3:.0f} mM: {critical:.3e} m')
    print(f'reactive.py reaches {reactive.drying_needed()[1]:.3e} m by '
          'evaporation. Same fact.')
    print()
    print(f'{"depth (m)":>11s} {"molarity":>11s} {"sweep needed":>14s} '
          f'{"wet floor":>12s} {"wet area (m2)":>14s}')
    for depth in DEPTH_SWEEP:
        print(f'{depth:11.0e} {redissolved_concentration(depth):11.3e} '
              f'{sweep_ratio(depth):14.3e} {max_wet_fraction(depth):12.3e} '
              f'{max_wet_area_m2(depth):14.3e}')
    print()
    print(f'The dry deposit is {monolayer_fraction_of_deposit() * 100:.2f}% of '
          'a monolayer, spread over')
    print(f'{reactive.pond_area_m2() / 1e6:.0f} square kilometres as isolated '
          'molecules. Transport has to find them.')


def _print_transport():
    print()
    print('WHAT TRANSPORT HAS TO DO')
    print()
    area = catchment_area_m2(EXAMPLE_PUDDLE_DEPTH_M)
    radius = catchment_radius_m(EXAMPLE_PUDDLE_DEPTH_M)
    print(f'A {EXAMPLE_PUDDLE_AREA_M2 * 1e4:.0f} cm2 puddle '
          f'{EXAMPLE_PUDDLE_DEPTH_M * 1e3:.0f} mm deep must gather the deposit '
          f'from {area:.1f} m2,')
    print(f'a catchment {radius:.1f} m in radius, with nothing lost on the way.')
    print()
    print(f'{"distance (m)":>13s} {"diffusion":>16s} {"flow for 1 day":>16s}')
    for distance in (1e-3, 1e-2, 1e-1, 1.0, radius):
        years = diffusion_time_years(distance)
        speed = flow_speed_needed_m_s(distance)
        print(f'{distance:13.3e} {years:13.3e} yr {speed:13.3e} m/s')
    print()
    print(f'Diffusion needs {diffusion_time_years(radius):.0f} years to cross '
          f'{radius:.1f} m. A drying cycle is hours.')
    print('So the sweep is not diffusive. It needs water running across the')
    print('floor towards the puddle - which is the filling phase, not the')
    print('drying phase, and its solute delivery has not been measured.')


def _print_terminal():
    print()
    print('THE ONE MECHANISM THAT BEATS THE FOOTPRINT')
    print()
    print('Water flows in at the ambient concentration and evaporates, leaving')
    print('its solute. The puddle\'s own volume must pass through it once per')
    print('factor of concentration gained - so the area cancels and only the')
    print('depth and the climate are left.')
    print()
    print(f'{"depth (m)":>11s}', end='')
    for rate in EVAPORATION_SWEEP_M_DAY:
        print(f'{rate * 1e3:>10.0f} mm/d', end='')
    print()
    for depth in DEPTH_SWEEP:
        print(f'{depth:11.0e}', end='')
        for rate in EVAPORATION_SWEEP_M_DAY:
            years = evaporative_sweep_years(depth=depth, rate=rate)
            print(f'{years:10.2e} yr', end='')
        print()
    print()
    example = evaporative_sweep_years()
    print(f'A puddle {EXAMPLE_PUDDLE_DEPTH_M * 1e3:.0f} mm deep in a '
          f'{EXAMPLE_EVAPORATION_M_DAY * 1e3:.0f} mm/day climate needs '
          f'{example:,.0f} years of')
    print('uninterrupted inflow and evaporation to reach 50 mM. Over that')
    print('time decay.py gives a 45-mer a half-life of days.')


def _print_losses():
    print()
    print('AND IT HAS TO BE EFFICIENT')
    print()
    print(f'{"efficiency":>12s} {"sweep needed":>16s}')
    for efficiency in (1.0, 0.5, 0.1, 0.01):
        print(f'{efficiency:12.2f} '
              f'{sweep_with_loss(EXAMPLE_PUDDLE_DEPTH_M, efficiency):16.3e}')
    print()
    print('And once is not enough: the chain needs the state restored on every')
    print('cycle, so the sweep has to be a steady condition, not an accident.')


def main():
    """Print the geometry audit."""
    _print_subdivision()
    _print_redissolution()
    _print_depths()
    _print_transport()
    _print_terminal()
    _print_losses()


if __name__ == '__main__':
    main()
