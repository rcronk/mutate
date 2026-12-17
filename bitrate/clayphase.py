""" clayphase.py - the clay does not concentrate; it multiplies by a constant.

reactive.py compares the nucleotide concentration Totani's own figures imply in
pond water, about 33 picomolar, against the 50 millimolar at which Caimi et al.
ran the experiment whose chain lengths the model extrapolates. The gap is about
1.5 billion-fold.

This module exists because that comparison had a hole in it, and the hole was
found by auditing our own argument rather than by anyone objecting. Totani's
justification for setting the reaction probability to unity is not about pond
water at all. His words are:

  "At the saturated clay-phase monomer concentration, the reaction rate is
  kappa ~ 1 h^-1, and thus p_r ~ 1 is reached within a few hours, which is
  much shorter than the hydrolysis time scale of activated monomers."

The clay phase is the ADSORBED phase. reactive.py measured the shortfall in the
AQUEOUS phase. Those are different quantities, and a mineral surface that binds
nucleotides and holds them while the water leaves is not covered by the
invariant in patches.py, which assumes solute stays in the water and therefore
prices every mechanism in sweep. Adsorption buys its sweep with binding energy,
and the invariant has no term for binding energy.

So the question is empirical: how much does a clay surface concentrate?

WHAT THE MEASUREMENTS SAY

Hashizume, van der Gaast and Theng 2010 (Clay Minerals 45:469) measured the
adsorption of RNA components by Mg-exchanged montmorillonite. From their
abstract, read at the publisher's record:

  "We have determined the adsorption of RNA components (adenine, cytosine,
  uracil, ribose and phosphate) by Mg2+-exchanged montmorillonite."

  "The isotherms for adenine, cytosine and uracil were of the C-type, the
  amount adsorbed increasing linearly with the equilibrium solute
  concentration."

  "The isotherm for phosphate was of the L-type. The plateau value of about
  0.012 mmol g-1 indicated that phosphate adsorbed on the edge surface of
  montmorillonite."

That first result decides the question, and it decides it against the rescue.

WHY A C-TYPE ISOTHERM SETTLES IT

In the Giles classification a C-type isotherm is constant partition: the amount
held per gram is proportional to what is left in solution,

    q = K_d * C

with no plateau in the measured range. Two things follow, and the second is the
one that matters.

First, there is no saturation to speak of. The phrase "the saturated clay-phase
monomer concentration" names a state these measurements do not reach for any of
the three bases. The only plateau measured is phosphate's, and it sits above
1.2 millimolar.

Second, and decisively: a constant of proportionality CANCELS IN A RATIO. Ask
how far the adsorbed loading in a Totani pond falls short of the adsorbed
loading in the laboratory, and the K_d divides out:

    q_pond / q_lab = (K_d * C_pond) / (K_d * C_lab) = C_pond / C_lab

The shortfall in the clay phase is the SAME NUMBER as the shortfall in the
aqueous phase. Moving the accounting onto the mineral surface, which is where
Totani's own justification lives, does not shrink the gap by one part in ten.
`loadings_agree_with_solution` checks this rather than asserting it.

This is why reactive.py's figure survives the audit. It survives for a reason
that was not stated there, and the reason is measured, not assumed: linearity.

WHAT THE CLAY DOES BUY

Something real, and worth saying plainly because it is the strongest form of
the counter-argument. Adsorption collects. With K_d around 0.02 litres per gram
a clay-rich sediment holds tens of grams per litre, and `collected_fraction`
shows that such a slurry takes most of the dissolved nucleotide out of the
water and onto a surface, where neighbours are nearer than they are in free
solution and where the surface itself is a catalyst - which is Ferris's whole
point, and it is not in dispute here.

But collection is not concentration. Taking every nucleotide out of a litre of
33 picomolar water and laying it on a gram of clay gives a loading of about
7e-13 moles per gram. The loading at which the adsorption was actually measured
is 8e-5 moles per gram. The surface is as empty, in proportion, as the water
was dilute, and for the same reason.

WHAT THIS DOES NOT CLAIM

That no patch of clay anywhere was ever crowded. The isotherms were measured in
stirred suspensions near equilibrium, which is the condition in which a
partition coefficient is a meaningful number at all. A drying film on a clay
floor is not that condition: water leaves, the solution above the surface
concentrates as it goes, and the adsorbed layer tracks it upward. That is a
real route, it is the one `patches.py` prices in sweep and time, and it is not
refuted by an equilibrium isotherm.

What this module settles is narrower and was the open question: whether moving
Totani's accounting into the phase his own justification names changes the
size of the shortfall. Measured, it does not. The clay is a catalyst and a
collector. It is not a concentrator.

THE SECOND-HAND NUMBERS

The isotherm types and the phosphate plateau are the authors' own words. The
paired loadings below are quoted from a later review by one of the same authors
(Hashizume 2015, Life 5:637, open access, read at source) because the 2010
article itself is behind a paywall and its Results section was NOT read. They
are marked [review] in `MEASURED` and no conclusion here rests on their exact
values - only on the isotherm type, which is primary.
"""

import collections
import math
import sys

from bitrate import reactive

# Hashizume, van der Gaast and Theng 2010, Clay Minerals 45:469, verbatim:
# "The isotherm for phosphate was of the L-type. The plateau value of about
# 0.012 mmol g-1 indicated that phosphate adsorbed on the edge surface".
PHOSPHATE_PLATEAU_MMOL_G = 0.012
# Hashizume 2015, Life 5:637, verbatim: the phosphate isotherm reaches "a
# plateau when the solute concentration exceeds 1.2 mmol.dm-3".
PHOSPHATE_PLATEAU_MMOL_L = 1.2

LITRES_PER_DM3 = 1.0

Loading = collections.namedtuple('Loading', 'molecule adsorbed solution ph source')

# Adsorbed amount in mmol/g against equilibrium solution in mmol/L. Every row is
# [review]: quoted by Hashizume 2015 from the primary studies, whose own Results
# sections were not read here.
MEASURED = (
    Loading('adenine', 0.08, 4.0, '7-8',
            'Hashizume, van der Gaast and Theng 2010 [review]'),
    Loading('cytosine', 0.15, 15.0, '7-8',
            'Hashizume, van der Gaast and Theng 2010 [review]'),
    Loading('uracil', 0.03, 18.0, '7-8',
            'Hashizume, van der Gaast and Theng 2010 [review]'),
    Loading('adenine, buffered', 0.18, 0.2, '6.7',
            'Winter and Zubay [review]'),
    Loading('adenine, model seawater', 0.08, 1.8, '8.6',
            'Winter and Zubay [review]'),
)

# The three bases whose isotherm the authors call C-type, i.e. constant
# partition with no plateau in the measured range.
C_TYPE = ('adenine', 'cytosine', 'uracil')

# A clay-rich pond floor. Not a measurement of any pond: a round figure used
# only to show what collection does and does not achieve.
SLURRY_G_PER_L = (1.0, 10.0, 100.0)


def partition_coefficient(item):
    """ :return: K_d in litres per gram, adsorbed per gram over what is left. """
    return item.adsorbed / item.solution


def kd_range():
    """ :return: (lowest, highest) measured partition coefficient, litres/gram. """
    values = [partition_coefficient(item) for item in MEASURED]
    return min(values), max(values)


def adsorbed_loading(solution_molar, kd):
    """ :return: Moles held per gram of clay, on a C-type isotherm.

    Constant partition: the loading is proportional to what is in solution, so
    this is a multiplication and nothing else.
    """
    return kd * solution_molar


def pond_loading(kd, monomers=reactive.TOTANI_BASELINE, **kwargs):
    """ :return: Moles per gram the clay would hold at Totani's pond strength. """
    return adsorbed_loading(reactive.concentration(monomers, **kwargs), kd)


def loading_shortfall(kd, monomers=reactive.TOTANI_BASELINE,
                      target=reactive.CAIMI_MOLAR, **kwargs):
    """ :return: How far the adsorbed loading falls short of the laboratory's. """
    return adsorbed_loading(target, kd) / pond_loading(kd, monomers, **kwargs)


def loadings_agree_with_solution(monomers=reactive.TOTANI_BASELINE, **kwargs):
    """ :return: True if the clay-phase shortfall equals the aqueous one.

    This is the claim the module exists to check. On a C-type isotherm the
    partition coefficient cancels in the ratio, so the answer should be True for
    every measured K_d, and the shortfall should be reactive.py's number.
    """
    aqueous = reactive.shortfall(monomers, **kwargs)
    for item in MEASURED:
        clay = loading_shortfall(partition_coefficient(item), monomers, **kwargs)
        if not math.isclose(clay, aqueous, rel_tol=1e-9):
            return False
    return True


def collected_fraction(grams_per_litre, kd):
    """ :return: Fraction of dissolved monomer the clay takes out of the water.

    Mass balance on a partition coefficient: q*m = K_d*C*m held on the solid,
    C*V left in the water, so the adsorbed share is K_d*m / (V + K_d*m).
    """
    held = kd * grams_per_litre
    return held / (1.0 + held)


def clay_needed_per_litre(fraction, kd):
    """ :return: Grams per litre that collect the given fraction of the monomer. """
    if not 0.0 < fraction < 1.0:
        raise ValueError('fraction must lie strictly between 0 and 1')
    return fraction / ((1.0 - fraction) * kd)


def loading_if_all_collected(grams_per_litre, monomers=reactive.TOTANI_BASELINE,
                             **kwargs):
    """ :return: Moles per gram if EVERY dissolved monomer in a litre adsorbs.

    The generous case, ignoring the isotherm: it is an upper bound on what
    collection alone can deliver, and it is still far below the laboratory.
    """
    return reactive.concentration(monomers, **kwargs) / grams_per_litre


def best_measured_loading():
    """ :return: The largest adsorbed loading in the measured set, moles/gram. """
    return max(item.adsorbed for item in MEASURED) / 1000.0


def collection_ceiling(grams_per_litre=1.0, **kwargs):
    """ :return: How far even total collection falls short of the measured loading. """
    return best_measured_loading() / loading_if_all_collected(grams_per_litre, **kwargs)


def phosphate_saturates_only_above():
    """ :return: (plateau loading in moles/gram, the molarity it needs).

    The one saturating isotherm measured, and the concentration it demands. It
    is phosphate, not the base, and the concentration is millimolar.
    """
    return PHOSPHATE_PLATEAU_MMOL_G / 1000.0, PHOSPHATE_PLATEAU_MMOL_L / 1000.0


def pond_reaches_phosphate_plateau(monomers=reactive.TOTANI_BASELINE, **kwargs):
    """ :return: True if a Totani pond is strong enough to saturate edge sites. """
    _, needed = phosphate_saturates_only_above()
    return reactive.concentration(monomers, **kwargs) >= needed


def plateau_shortfall(monomers=reactive.TOTANI_BASELINE, **kwargs):
    """ :return: How far the pond falls short of the only measured plateau. """
    _, needed = phosphate_saturates_only_above()
    return needed / reactive.concentration(monomers, **kwargs)


def unmeasured():
    """ :return: What this module could not settle, as plain sentences. """
    return (
        'the surface area of the clay in any of these studies (not reported)',
        'the solid-to-solution ratio used (not reported)',
        'any adsorption measurement below 50 micromolar, let alone picomolar',
        'the isotherm of an ACTIVATED nucleotide, which is what polymerises',
        'the adsorbed loading in a drying film, where equilibrium does not hold',
        'whether a crowded patch on a drying clay floor reaches saturation',
    )


def _print_isotherms():
    """ Prints what kind of isotherm was measured, which is the whole argument. """
    print('WHAT KIND OF ISOTHERM')
    print('Hashizume, van der Gaast and Theng 2010, their own abstract:')
    print('  "The isotherms for adenine, cytosine and uracil were of the')
    print('  C-type, the amount adsorbed increasing linearly with the')
    print('  equilibrium solute concentration."')
    print()
    print(f'C-type, i.e. constant partition, for: {", ".join(C_TYPE)}.')
    print('L-type, i.e. with a plateau, for phosphate alone.')
    print()


def _print_partition():
    """ Prints the measured loadings and the partition coefficient each implies. """
    print('THE MEASURED LOADINGS')
    print(f'  {"molecule":<26}{"mmol/g":>9}{"mmol/L":>9}{"K_d L/g":>11}  pH')
    for item in MEASURED:
        print(f'  {item.molecule:<26}{item.adsorbed:>9.3f}{item.solution:>9.1f}'
              f'{partition_coefficient(item):>11.4f}  {item.ph}')
    low, high = kd_range()
    print(f'\nK_d spans {low:.4f} to {high:.4f} litres per gram.')
    print('Every row is [review]: quoted by a later review, primary Results')
    print('sections not read. No conclusion here rests on their values.')
    print()


def _print_cancellation():
    """ Prints the result the module was written to test. """
    print('THE RATIO THE CLAY DOES NOT CHANGE')
    aqueous = reactive.shortfall()
    print(f'Aqueous shortfall, from reactive.py:          {aqueous:.3e}')
    print(f'  {"K_d used":<18}{"pond mol/g":>14}{"lab mol/g":>14}{"shortfall":>13}')
    for item in MEASURED:
        kd = partition_coefficient(item)
        print(f'  {kd:<18.4f}{pond_loading(kd):>14.3e}'
              f'{adsorbed_loading(reactive.CAIMI_MOLAR, kd):>14.3e}'
              f'{loading_shortfall(kd):>13.3e}')
    print()
    print(f'Clay-phase shortfall equals the aqueous one: '
          f'{loadings_agree_with_solution()}')
    print('The partition coefficient cancels in the ratio. Moving the')
    print("accounting onto the mineral surface, where Totani's own")
    print('justification lives, changes the shortfall by nothing at all.')
    print()


def _print_collection():
    """ Prints what adsorption does buy, which is collection rather than strength. """
    print('WHAT THE CLAY DOES BUY: COLLECTION, NOT CONCENTRATION')
    kd = partition_coefficient(MEASURED[0])
    print(f'At K_d = {kd:.3f} L/g (adenine, pH 7-8):')
    for grams in SLURRY_G_PER_L:
        print(f'  {grams:>6.0f} g clay per litre collects '
              f'{collected_fraction(grams, kd) * 100:>5.1f}% of the monomer')
    print(f'  collecting 90% needs {clay_needed_per_litre(0.9, kd):.0f} g/L')
    print()
    print('And if collection were perfect, ignoring the isotherm entirely:')
    for grams in SLURRY_G_PER_L:
        print(f'  every monomer in a litre onto {grams:>6.0f} g gives '
              f'{loading_if_all_collected(grams):.2e} mol/g')
    print(f'  the largest loading actually measured is '
          f'{best_measured_loading():.2e} mol/g')
    print(f'  so total collection onto 1 g is still short by '
          f'{collection_ceiling():.2e}')
    print()


def _print_plateau():
    """ Prints the one saturating isotherm and what it asks for. """
    print('THE ONLY PLATEAU MEASURED')
    loading, needed = phosphate_saturates_only_above()
    print(f'Phosphate, L-type: {loading:.1e} mol/g, reached only above '
          f'{needed:.1e} M.')
    print('That is phosphate on edge sites, not a base, and not a nucleotide.')
    print(f'A Totani pond sits at {reactive.concentration():.3e} M, short of')
    print(f'even that plateau by {plateau_shortfall():.3e}.')
    print(f'Pond reaches the plateau: {pond_reaches_phosphate_plateau()}')
    print()


def _print_unmeasured():
    """ Prints what the slice leaves open, including against its own conclusion. """
    print('WHAT THIS DOES NOT SETTLE')
    for item in unmeasured():
        print(f'  - {item}')
    print()
    print('The isotherms were measured near equilibrium in suspension. A')
    print('drying film is not that condition: the solution above the surface')
    print('concentrates as water leaves and the adsorbed layer tracks it up.')
    print('That route is real; patches.py prices it in sweep and in time.')
    print('What is settled is only that equilibrium adsorption, in the phase')
    print("Totani's own justification names, does not shrink the shortfall.")


def main():
    """ :return: 0, after printing the clay-phase audit. """
    _print_isotherms()
    _print_partition()
    _print_cancellation()
    _print_collection()
    _print_plateau()
    _print_unmeasured()
    return 0


if __name__ == '__main__':
    sys.exit(main())
