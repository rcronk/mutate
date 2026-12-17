""" reactive.py - the playground is the right size; the material in it is too thin.

prebiotic.py reproduces Totani's trial count. decay.py adds the loss term he
left out. This module asks the question neither does: of all the water in which
these trials are supposed to happen, how much of it is in the state the
chemistry actually requires, and for how much of the time?

The answer matters because the trial count is a product. If any factor in it is
assumed to be one when it is measurably less, every figure downstream inherits
the error, and the factor that carries the most weight is raised to the power of
the chain length.

WHAT TOTANI ACTUALLY ASSUMES

He does not count all the water on Earth. This was checked, and the common
objection is wrong (Totani 2020, Sci Rep 10:1671, PMC6997386, read at source
here; quotations verbatim):

  "Carbonaceous meteorites contain nucleobases with a mass fraction of 10^-7,
  and they are deposited into warm little ponds which cover a fraction of
  10^-6 on the Earth surface."

A millionth of Earth's surface, taken one metre deep: about 510 square
kilometres of pond on the whole planet. He also destroys the raw material on
schedule, which is why his cycle is a year:

  "These nucleobases survive for 1 yr, i.e., a seasonal cycle before they are
  destroyed by UV radiation or seepage."

So the venue is restricted and the feedstock is renewed, not double-counted.
That part of the accounting is sound.

WHERE IT BREAKS

The quantity he needs is defined as

  "N_m is the number of activated monomers participating in a cycle of
  polymerization on a planet"

and the quantity he derives is the number of nucleobases delivered into ponds.
Those are different quantities. Nothing in the derivation establishes that a
delivered nucleobase is activated, concentrated, or at a pH where the reaction
runs. `concentration` computes what his own figures imply: 10^25 nucleobases
in 510 square kilometres of metre-deep pond is about 33 picomolar, roughly
1.5 billion times below the 50 millimolar at which Caimi et al. 2025 ran the
experiment that produced the chain lengths prebiotic.py extrapolates from.

Drying cannot close that gap, and `drying_needed` says why. Reaching 50 mM by
evaporation alone takes a 1.5e9-fold reduction in volume: a metre of water
down to 0.65 nanometres, thinner than one layer of molecules. Drying to
completion instead leaves the material as a residue on the pond floor, and
`monolayers` puts that at about 2% of a single molecular layer at his
baseline - the nucleotides mostly sitting alone rather than touching, which is
the one arrangement in which they cannot react with each other. His
alternative Earth-made figure of 10^27 reaches about two monolayers.

THE FACTOR THAT CARRIES THE RESULT

The production rate is

  r_p = N_m * p_r**l / l! / t_c

where p_r is defined as

  "p_r = kappa t is the reaction probability with a monomer up to the time t"

and then

  "The baseline value of p_r is set to unity in the following analysis."

Set to unity, and raised to the power of the chain length. For a 45-letter
target, p_r = 0.5 costs a factor of 3.5e13; p_r = 0.1 costs 1e45. His own
justification for unity is conditional in two ways he does not carry forward:

  "At the saturated clay-phase monomer concentration, the reaction rate is
  kappa ~ 1 h^-1, and thus p_r ~ 1 is reached within a few hours, which is
  much shorter than the hydrolysis time scale of activated monomers."

  "Aqueous monomer concentration needs to be higher than a certain level to
  keep kappa large enough for p_r ~ 1, and this may be achieved at some points
  during a cycle, for example, by variable amount of water expected in dry-wet
  cycles around warm little ponds."

Saturated, on clay, at some points during a cycle. The model then applies it to
every monomer in every pond at all times.

THE PHASE THIS MODULE COMPARED, AND WHY IT TURNS OUT TO BE THE RIGHT ONE

"Clay-phase" means the ADSORBED phase, and the shortfall computed below is in
the AQUEOUS phase. That was an open hole in this argument until `clayphase.py`
checked it. The answer is that the two phases give the same number, and the
reason is measured rather than assumed: Hashizume, van der Gaast and Theng 2010
report that adenine, cytosine and uracil on montmorillonite give C-type
isotherms, "the amount adsorbed increasing linearly with the equilibrium solute
concentration". Constant partition means the coefficient cancels in a ratio, so
the adsorbed loading in a pond falls short of the adsorbed loading in the
laboratory by exactly the factor the solutions do. The clay collects and it
catalyses; it does not concentrate. See `clayphase.py` for the arithmetic and
for what that argument still does not settle. He is explicit that the number can
fall - "If activated monomers are lost earlier by some other processes (e.g.
hydrolysis), p_r would be smaller than unity" - and does not estimate it.

WHAT IS MISSING ENTIRELY

No pH. The ponds in this model do not have one, and the chemistry is not
indifferent to it. Caimi et al. measured, in the same paper that supplies the
chain lengths:

  "All nucleotides and mixtures exhibited only negligible oligomerization at
  pH 6, while the reaction efficiency increased at alkaline pH values."

The modelled early ocean is pH 6.6 (Krissansen-Totton, Arney & Catling 2018,
PNAS; read at source): "the pH of Earth's ocean has evolved monotonically from
6.6 +0.6 -0.4 at 4.0 Ga (2 sigma)". Their ponds are not the ocean, and
alkaline lakes exist, so this is not a refutation - it is a filter with no
number in it. `cascade` reports it as unmeasured rather than guessing.

No decay of the chain. He checks hydrolysis of the monomers and never of the
polymer. That is the hole decay.py fills.

WHAT THIS MODULE CLAIMS

Only this: the trial count is a product of factors, three of which (alkaline
fraction, productive fraction of the cycle, saturated-patch fraction) are set
to one without measurement, and one of which is raised to the power of the
chain length. The concentration arithmetic is the firm part, since it uses
only figures both authors state. The filters are named and left empty, because
the honest answer to "how much of a drying pond is at saturation" is that
nobody has measured it.

WHAT IT DOES NOT CLAIM

That the filters are small. Drying does not spread solutes evenly: retreating
water leaves rings, cracks and pores where material piles up locally, and that
is presumably what the scenario intends. An average of 2% of a monolayer does
not show that no patch anywhere reaches saturation. It shows that the model
assumes the productive state everywhere and always, and that the burden of
measuring it has not been discharged by anyone whose work was read here.
"""

import collections
import math
import sys

AVOGADRO = 6.02214076e23
EARTH_AREA_M2 = 5.100656e14
LITRES_PER_M3 = 1000.0

# Totani 2020, verbatim: ponds "cover a fraction of 10^-6 on the Earth
# surface", depth "1 m", nucleobase mass fraction 10^-7 in meteorites.
POND_FRACTION = 1e-6
POND_DEPTH_M = 1.0
TOTANI_BASELINE = 1e25
TOTANI_METEORITE_LOW = 1e20
TOTANI_EARTH_MADE = 1e27
TOTANI_UPPER_LIMIT = 7e37

# Caimi et al. 2025, verbatim: "bought pure sodium salts at 50 mM"; the
# reaction was "negligible" at pH 6 and optimal at pH 10-11.
CAIMI_MOLAR = 50e-3
CAIMI_PH_LOW, CAIMI_PH_HIGH = 10.0, 11.0
NEGLIGIBLE_PH = 6.0

# Pearce et al. 2022, as recorded in PREBIOTIC_AUDIT.md: peak adenine made on
# Earth, peak delivered by meteorite, and the laboratory's own range.
EARTH_MADE_MOLAR = 7.3e-9
METEORITE_PEAK_MOLAR = 10.6e-6
LAB_RANGE_MOLAR = (400e-6, 100e-3)

# Krissansen-Totton et al. 2018, verbatim: "6.6 +0.6 -0.4 at 4.0 Ga (2 sigma)".
OCEAN_PH_4GA = 6.6
OCEAN_PH_SIGMA = (0.4, 0.6)

# A nucleotide covers roughly 1 nm^2, so a packed layer is about 1e18 per m^2.
# This is an order-of-magnitude figure, not a measurement.
MONOLAYER_PER_M2 = 1e18
# Diameter of a water molecule, for saying when a film stops being a solution.
WATER_DIAMETER_M = 2.8e-10

TARGET_LENGTH = 45

SUPPLIES = (('Totani meteorite, low', TOTANI_METEORITE_LOW),
            ('Totani baseline', TOTANI_BASELINE),
            ('Totani Earth-made', TOTANI_EARTH_MADE),
            ('Totani upper limit', TOTANI_UPPER_LIMIT))

Filter = collections.namedtuple('Filter', 'name assumed measured note')

# The factors the trial count multiplies by one. `measured` is None where no
# measurement was found; that is the finding, not a placeholder to fill in.
FILTERS = (
    Filter('ponds, not all water', 1e-6, 1e-6,
           'stated and used: "cover a fraction of 10^-6 on the Earth surface"'),
    Filter('feedstock renewed yearly', 1.0, 1.0,
           'stated and used: destroyed by UV or seepage in 1 yr'),
    Filter('alkaline enough to react', 1.0, None,
           'no pH in the model; "negligible oligomerization at pH 6"'),
    Filter('in the productive part of the cycle', 1.0, None,
           '"may be achieved at some points during a cycle"'),
    Filter('at a saturated patch', 1.0, None,
           'clay-phase checked in clayphase.py: same shortfall, C-type isotherm'),
    Filter('chain survives being built', 1.0, None,
           'no polymer hydrolysis; see decay.py'),
)


def pond_volume_litres(fraction=POND_FRACTION, depth=POND_DEPTH_M):
    """ :return: Litres of pond on the whole planet, from Totani's figures. """
    return EARTH_AREA_M2 * fraction * depth * LITRES_PER_M3


def pond_area_m2(fraction=POND_FRACTION):
    """ :return: Square metres of pond on the whole planet. """
    return EARTH_AREA_M2 * fraction


def concentration(monomers=TOTANI_BASELINE, **kwargs):
    """ :return: Molarity of that many nucleobases spread through the ponds. """
    return (monomers / AVOGADRO) / pond_volume_litres(**kwargs)


def shortfall(monomers=TOTANI_BASELINE, target=CAIMI_MOLAR, **kwargs):
    """ :return: How many times below the laboratory that concentration is. """
    return target / concentration(monomers, **kwargs)


def drying_needed(monomers=TOTANI_BASELINE, target=CAIMI_MOLAR, **kwargs):
    """ :return: (volume reduction, remaining depth in metres) to reach target.

    Evaporation removes water and does not add monomers, so reaching a target
    concentration means reducing the volume by exactly the shortfall.
    """
    reduction = shortfall(monomers, target, **kwargs)
    depth = kwargs.get('depth', POND_DEPTH_M)
    return (reduction, depth / reduction)


def monolayers(monomers=TOTANI_BASELINE, **kwargs):
    """ :return: Layers of molecules left if the ponds dry to completion. """
    return (monomers / pond_area_m2(**kwargs)) / MONOLAYER_PER_M2


def film_molecules_thick(monomers=TOTANI_BASELINE, **kwargs):
    """ :return: The remaining film's thickness in water-molecule diameters.

    A water molecule is about 0.28 nm across. Below a few diameters there is no
    bulk solution left, so a molarity stops describing anything.
    """
    _, depth = drying_needed(monomers, **kwargs)
    return depth / WATER_DIAMETER_M


def is_bulk_solution(monomers=TOTANI_BASELINE, **kwargs):
    """ :return: True if reaching the target leaves enough water to be a
    solution at all, taken as ten molecular diameters. """
    return film_molecules_thick(monomers, **kwargs) >= 10.0


def retention_cost(retention, length=TARGET_LENGTH):
    """ :return: Factor by which p_r below one reduces the count, as p_r**l. """
    if retention <= 0.0:
        return float('inf')
    return retention ** -float(length)


def retention_bits(retention, length=TARGET_LENGTH):
    """ :return: The same cost in bits, which is how prebiotic.py reports. """
    if retention <= 0.0:
        return float('inf')
    return -length * math.log2(retention)


def unmeasured():
    """ :return: The filters set to one with no measurement behind them. """
    return tuple(f for f in FILTERS if f.measured is None)


def measured_product():
    """ :return: Product of the filters that do have a measurement. """
    product = 1.0
    for item in FILTERS:
        if item.measured is not None:
            product *= item.measured
    return product


def _print_venue():
    """ Prints what the trial count is a count of. """
    print('What Totani counts. Not all the water on Earth: "warm little ponds')
    print('which cover a fraction of 10^-6 on the Earth surface", one metre deep.')
    print(f'  pond area on the whole planet   {pond_area_m2() / 1e6:,.0f} km2')
    print(f'  pond volume                     {pond_volume_litres():.2e} L')
    print('That restriction is sound, and the common objection that these models')
    print('count every drop on the planet is wrong. The problem is what is in it.')


def _print_concentration():
    """ Prints the concentration gap and what drying would have to do. """
    print('How dilute that is, from his figures and Caimi et al.\'s 50 mM:')
    print('  supply                  nucleobases   concentration   below lab   dried')
    for label, monomers in SUPPLIES:
        molar = concentration(monomers)
        print(f'  {label:22}  {monomers:.0e}      {molar:9.2e} M   '
              f'{shortfall(monomers):8.1e}x  {monolayers(monomers):8.2e} layers')
    reduction, depth = drying_needed()
    print()
    print(f'At the baseline, reaching 50 mM by evaporation needs a '
          f'{reduction:.1e}-fold')
    print(f'reduction in volume: one metre of water down to {depth * 1e9:.2f} '
          f'nanometres,')
    print(f'a film about {film_molecules_thick():.1f} water molecules thick. '
          f'That is not a solution')
    print(f'({is_bulk_solution()}): it is a damp surface. And the two figures are '
          f'the same fact,')
    print(f'because at that thickness the nucleotides present cover only '
          f'{monolayers():.1%} of')
    print('the floor - mostly isolated molecules, the one arrangement in which')
    print('they cannot react with each other.')
    print()
    print('So the material is either too dilute or too sparse, and drying moves it')
    print('from one to the other without ever passing through the laboratory\'s')
    print('condition, which is 50 mM of bulk solution.')


def _print_supply_routes():
    """ Prints the two supply routes against what the laboratory uses. """
    low, high = LAB_RANGE_MOLAR
    print('Why nucleobases get imported from space, in the advocates\' own')
    print('numbers (Pearce et al. 2022). Neither route reaches the chemistry:')
    print(f'  made on Earth, reducing atmosphere  {EARTH_MADE_MOLAR:9.1e} M'
          f'   {low / EARTH_MADE_MOLAR:8.0e}x below lab')
    print(f'  delivered by meteorite, peak        {METEORITE_PEAK_MOLAR:9.1e} M'
          f'   {low / METEORITE_PEAK_MOLAR:8.0e}x below lab')
    print(f'  weakest laboratory condition        {low:9.1e} M')
    print(f'  strongest laboratory condition      {high:9.1e} M')
    print(f'Import buys a factor of '
          f'{METEORITE_PEAK_MOLAR / EARTH_MADE_MOLAR:,.0f} against a shortfall of '
          f'{low / METEORITE_PEAK_MOLAR:,.0f},')
    print('and the delivered peak lasts days where the Earth-made one lasts')
    print('a hundred million years. The import relocates the problem.')


def _print_retention():
    """ Prints the leverage of the one parameter set to unity. """
    print('The parameter that carries the result. p_r enters as p_r**l, and for')
    print(f'l = {TARGET_LENGTH} the baseline value is set to unity with no '
          f'measurement:')
    print('   p_r    cost at length 45        in bits')
    for retention in (1.0, 0.9, 0.5, 0.1, 0.01):
        print(f'  {retention:4.2f}   {retention_cost(retention):18.2e}   '
              f'{retention_bits(retention):8.1f}')
    print('His own conditions for unity are "the saturated clay-phase monomer')
    print('concentration" and "at some points during a cycle". The model applies')
    print('it to every monomer in every pond at all times.')


def _print_cascade():
    """ Prints the filters, measured and not. """
    print('The filters the trial count multiplies by one:')
    print('  factor                                 assumed   measured   note')
    for item in FILTERS:
        shown = f'{item.measured:.0e}' if item.measured is not None else 'none'
        print(f'  {item.name:36}  {item.assumed:6.0e}   {shown:>8}   {item.note[:44]}')
    print()
    print(f'{len(unmeasured())} of {len(FILTERS)} factors are set to one with no '
          f'measurement behind them.')
    print('That is the finding. The empty ones are not placeholders to be filled')
    print('with a guess; the honest value of "how much of a drying pond is at')
    print('saturation" is that nobody read here has measured it.')


def main():
    """ Prints the venue, the concentration gap and the empty filters. """
    _print_venue()
    print()
    _print_concentration()
    print()
    _print_supply_routes()
    print()
    _print_retention()
    print()
    _print_cascade()
    print()
    print('Counter-argument, stated because it is the strong one: drying does not')
    print('spread solutes evenly. Rings, cracks and pores concentrate material')
    print('locally, which is presumably what the scenario intends. An average of')
    print('2% of a monolayer does not prove no patch reaches saturation. It shows')
    print('the model assumes the productive state everywhere and always.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
