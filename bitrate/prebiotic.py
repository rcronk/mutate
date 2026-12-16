""" prebiotic.py - what counts as a trial before there are cells?

machine.py and window.py count cells as trials. Before the first dividing cell
that count does not exist. The one published calculation found and read that
counts trials for this stage is Totani (2020), "Emergence of life in an
inflationary universe", Scientific Reports 10:1671. It is reproduced here so
that its assumptions can be seen and varied. It is one author's model, not a
consensus, and he is an astronomer arguing that life is rare per planet but
inevitable in a large enough universe.

Totani's model. A trial is one RNA chain assembled by adding activated
nucleotides at random. Per habitable planet:

    chains of length l made = N_m * (t_d / t_c) * p_r**l / l!
    chance one is active     = N_ac / 4**l

with N_m = 1e25 activated nucleotides per cycle (he calls this "probably the
most uncertain parameter" and gives 7e37 as an upper limit), t_d = 0.5 billion
years, t_c = 1 year, p_r = 1, one habitable planet per ten stars, and every
active chain assumed to go on to evolve ("optimistic"). The 1/l! comes from
the random-addition model: long chains are rare because each must have been
extended l times. His results, reproduced by this module: one event per star
needs an active length of about 21; the 1e22 stars of the observable universe
reach 32; length 40 needs about 1e39 stars. For length 100 he prints 1e167,
which is what his large-length shortcut gives; his full formula as transcribed
here gives 1e185. The equations reached this module through garbled web text,
so that difference is unresolved and the length-100 figure is not relied on.

A measured number to put in. Gianni et al. (2026, Science) selected a
45-nucleotide ribozyme from random sequence that can make its own
complementary strand and a copy of itself from supplied three-letter pieces.
They estimate such folds at 9.5e-17 of random sequences, about 53 bits, and
conclude polymerase ribozymes are "more abundant in RNA sequence space than
previously thought". That replaces the model's 1/4**l with a measured value.

What the measured ribozyme is not. It was found among 1.2e13 chains made by
machine, improved through 18 rounds of selection and mutation by the
experimenters, and fed purified pieces. Its yield is about 0.2% after 72 days
frozen at -7 C, at about 94% accuracy per letter, with the two strands made in
separate reactions. A replicator that copies itself, whose copies copy
themselves, was not shown.

What the split shows. The cost has two parts: making a chain that long at all
(the l! term) and its having the right sequence. With the measured abundance,
the sequence part is small; nearly all of the improbability in this model is
in the supply of long chains by random addition. So the result depends on the
chemistry of chain supply, which is a model assumption here, not a
measurement. Totani notes that a much higher rate "cannot be excluded by this
work" and would "imply an unknown mechanism at work".

A measured supply to put in. The model's 1/l! is an assumption. Caimi et al.
(2025, ACS Central Science; article body read in full) dried and rewetted the
four 2',3'-cyclic nucleotides for ten days and measured the products: "up to
6% of 4-mer and 0.1% of 10-mer" by mass, nothing longer than 10. Their table
of earlier work (data/rna_polymerization.csv) shows the same ceiling: where
products were identified by mass, the longest are 10 to 12 letters; claims of
35 to 100 rest on gels, and two carry the notes "No subsequent replication"
and "no polymerization in ref conditions". Between 4 and 10 letters their
yield falls about twofold per added letter. Totani's 1/l! falls by a factor of
l per letter, so by 10 at length 10 and by 45 at length 45.

No experiment has measured the supply of 45-letter chains. This module
therefore extrapolates from the measured 10-mer yield at several rates of
decline per letter. At the measured twofold rate the verdict of the model
reverses: such a ribozyme is expected on a single planet. At tenfold it is not
expected in the observable universe. The answer is set by a number nobody has
measured beyond length 10.

Reasons the twofold extrapolation is optimistic, each from the paper: the
nucleotides were bought pure and used at 50 mM; "oligomer lengths were
significantly constrained due to increased hydrolysis"; the yield fell in
later cycles through "progressive degradation of the reactive cyclic
phosphates"; the links are a mixture of the natural 3'-5' and the unnatural
2'-5' (about 1:1 in earlier work they cite), which the abundance figure for
the ribozyme does not allow for; and the four-letter products at pH 10 were
not random but dominated by G. The model also assumes 1e25 fresh nucleotides
every year for half a billion years.

The loss term this module does not have. Every count here is cumulative: no
chain is ever destroyed, and a 45-mer made in year one is still counted as a
trial half a billion years later. Linkages are measured to be lost by two
reactions at once, and faster the more alkaline the water, which is how the
chains in these experiments were made. `decay.py` puts the loss term in and
finds that at the pH where chains demonstrably grow, they come apart faster
than the measured chemistry builds them. Read it alongside the figures above,
which are upper bounds for that reason.

Not used. Koonin (2007, Biology Direct) is reported to estimate 1.5e61 RNA
trials per observable universe and a chance below 1e-1018 for a
replication-translation system. Those numbers were seen only in a tool
summary; the appendix could not be read, so they are not in this module. Read
verbatim from his main text: "the prospects of a bona fide ribozyme replicase
remain dim" (written in 2007, before the 2026 result above).
"""

import collections
import math
import sys

MONOMERS_PER_CYCLE = 1e25
MONOMERS_UPPER_LIMIT = 7e37
CYCLES = 0.5e9
PLANETS_PER_STAR = 0.1
STARS_OBSERVABLE = 1e22
MEASURED_ABUNDANCE = 9.5e-17
MEASURED_LENGTH = 45
MEASURED_SUPPLY_LENGTH = 10
MEASURED_SUPPLY_MASS = 0.001
MEASURED_SHORT_LENGTH = 4
MEASURED_SHORT_MASS = 0.06
DECLINES = (2.0, 3.0, 5.0, 10.0)

# Pearce, Pudritz, Semenov and Henning (2017), a model of nucleobases
# delivered by meteorites to ponds of radius 1 to 10 m, 4.5 to 3.7 Gyr ago.
# The fragment mass is my reading of "up to a few mg of adenine"; the count
# of 72 fragments is their figure for a pond of radius 10 m.
POND_DEPOSITIONS = (1.0, 3840.0, 38400.0)
FRAGMENTS_PER_POND = 72.0
ADENINE_PER_FRAGMENT = 3e-3
ADENINE_MOLAR_MASS = 135.13
AVOGADRO = 6.022e23
POND_PEAK_ADENINE = 2e-6
LAB_CONCENTRATION = 0.05

# Pearce et al. (2022): adenine made on Earth from atmospheric hydrogen
# cyanide.  Peak 7.3 nM with seepage, limit 0.05 micromolar without, both
# for the early, reducing atmosphere at 4.4 Gyr; 0.2 pM for the later one.
# The number of bodies of water is from Pearce et al. (2017), equation S2,
# and the volume is that of their largest pond; both are generous.
MADE_ON_EARTH = (('late atmosphere', 0.2e-12), ('early, with seepage', 7.3e-9),
                 ('early, no seepage', 0.05e-6))
BODIES_OF_WATER = 4.864e7 * 0.8
POND_LITRES = math.pi * 10.0 ** 2 * 10.0 * 1000.0

Cost = collections.namedtuple('Cost', 'supply sequence trials')


def chains_per_planet(length, monomers=MONOMERS_PER_CYCLE, cycles=CYCLES):
    """ :return: log10 of chains of that length made on one planet. """
    return math.log10(monomers * cycles) - math.lgamma(length + 1) / math.log(10)


def sequence_chance(length, active=1.0):
    """ :return: log10 chance a chain is active, with that many active sequences. """
    return math.log10(active) - length * math.log10(4)


def stars_needed(length, *, chance=None, monomers=MONOMERS_PER_CYCLE):
    """ :return: log10 of the stars needed for one expected event.

    chance is the log10 chance a chain of that length is active; by default one
    sequence in 4**length, which is Totani's baseline.
    """
    if chance is None:
        chance = sequence_chance(length)
    per_star = math.log10(PLANETS_PER_STAR) + chains_per_planet(length, monomers) + chance
    return -per_star


def typical_length(log_stars, monomers=MONOMERS_PER_CYCLE):
    """ :return: The active length whose star count is nearest to that many stars. """
    length = 1
    while stars_needed(length + 1, monomers=monomers) <= log_stars:
        length += 1
    below = log_stars - stars_needed(length, monomers=monomers)
    above = stars_needed(length + 1, monomers=monomers) - log_stars
    return length if below <= above else length + 1


def stars_needed_approximate(length):
    """ :return: log10 stars by Totani's large-length shortcut, l lg l - lg C. """
    constant = math.log10(PLANETS_PER_STAR * MONOMERS_PER_CYCLE * CYCLES)
    return length * math.log10(length) - constant


def measured_decline():
    """ :return: Factor by which yield fell per added letter, lengths 4 to 10. """
    steps = MEASURED_SUPPLY_LENGTH - MEASURED_SHORT_LENGTH
    return (MEASURED_SHORT_MASS / MEASURED_SUPPLY_MASS) ** (1.0 / steps)


def extrapolated_chains(length, decline, monomers=MONOMERS_PER_CYCLE, cycles=CYCLES):
    """ :return: log10 of chains of that length per planet, extrapolating the

    measured 10-mer yield with the given fall in yield per added letter.
    """
    mass = math.log10(MEASURED_SUPPLY_MASS) \
        - (length - MEASURED_SUPPLY_LENGTH) * math.log10(decline)
    return math.log10(monomers * cycles) + mass - math.log10(length)


def expected_per_planet(length, decline, chance):
    """ :return: log10 of active chains expected on one planet. """
    return extrapolated_chains(length, decline) + chance


def mean_length(decline):
    """ :return: Mean chain length when chains fall by that factor per letter.

    For reversible chain growth the number of chains of length m at
    equilibrium is proportional to x**(m - 1) with x below one, and the mean
    length is 1 / (1 - x) (Higgs 2016, equations 21 and 25).  Here x is one
    over the decline.
    """
    return 1.0 / (1.0 - 1.0 / decline)


def pond_supply(depositions):
    """ :return: log10 of adenine molecules delivered to ponds, whole Hadean.

    An upper bound on nucleotides from this source: every molecule of the
    base is taken to become a nucleotide and to enter a chain.
    """
    grams = depositions * FRAGMENTS_PER_POND * ADENINE_PER_FRAGMENT
    return math.log10(grams / ADENINE_MOLAR_MASS * AVOGADRO)


def concentration_gap():
    """ :return: Laboratory nucleotide concentration over the pond peak. """
    pond = POND_PEAK_ADENINE * 1000.0 / ADENINE_MOLAR_MASS
    return LAB_CONCENTRATION / pond


def standing_stock(molar):
    """ :return: log10 of molecules in all ponds at once, at that molarity.

    A stock, not a supply: how often it is renewed is not known.
    """
    return math.log10(BODIES_OF_WATER * POND_LITRES * molar * AVOGADRO)


def critical_decline(length, chance, planets=0.0, supply=None):
    """ :return: Fall per letter at which one active chain is expected.

    :param planets: log10 of the planets searched.
    :param supply: log10 of nucleotides per planet; the model's by default.
    """
    if supply is None:
        supply = math.log10(MONOMERS_PER_CYCLE * CYCLES)
    spare = extrapolated_chains(length, 1.0, monomers=10 ** supply, cycles=1.0) \
        + chance + planets
    return 10 ** (spare / (length - MEASURED_SUPPLY_LENGTH))


def cost(length, chance):
    """ :return: Cost in bits: supplying the chain, its sequence, and the trials. """
    bits = math.log2(10)
    supply = math.lgamma(length + 1) / math.log(2)
    return Cost(supply, -chance * bits, math.log2(MONOMERS_PER_CYCLE * CYCLES))


def _made_on_earth():
    """ Prints the concentrations of adenine made on Earth. """
    print('Adenine made on Earth from atmospheric hydrogen cyanide (Pearce et al.')
    print('2022). Stock in all ponds at once; the renewal rate is not known:')
    print('  case                   concentration   below the laboratory   stock')
    for label, molar in MADE_ON_EARTH:
        print(f'  {label:22} {molar:10.1e} M    {LAB_CONCENTRATION / molar:10.0e}-fold'
              f'        1e{standing_stock(molar):.0f}')


def main():
    """ Prints the reproduction and the measured case. """
    print('Totani (2020) reproduced: longest active RNA expected once')
    for name, stars in (('one star', 0), ('one galaxy', 11), ('observable universe', 22)):
        print(f'  {name:20} 1e{stars:<3d} stars  length {typical_length(stars)}')
    print(f'  length 40 needs 1e{stars_needed(40):.0f} stars; length 100 needs '
          f'1e{stars_needed(100):.0f} (1e{stars_needed_approximate(100):.0f} by his shortcut)')
    print()
    measured = math.log10(MEASURED_ABUNDANCE)
    print(f'With the measured abundance of a {MEASURED_LENGTH}-letter polymerase ribozyme '
          f'({MEASURED_ABUNDANCE:.1e}):')
    for label, monomers in (('baseline supply', MONOMERS_PER_CYCLE),
                            ('upper-limit supply', MONOMERS_UPPER_LIMIT)):
        need = stars_needed(MEASURED_LENGTH, chance=measured, monomers=monomers)
        print(f'  {label:20} 1e{need:.0f} stars needed '
              f'(observable universe: 1e{math.log10(STARS_OBSERVABLE):.0f})')
    split = cost(MEASURED_LENGTH, measured)
    print()
    print(f'Where the cost lies for length {MEASURED_LENGTH}, in bits:')
    print(f'  making a chain that long by random addition  {split.supply:6.0f}')
    print(f'  its having an active sequence (measured)     {split.sequence:6.0f}')
    print(f'  trials on one planet (nucleotide-cycles)     {split.trials:6.0f}')
    print()
    print(f'Measured supply instead of the model (10-mers at '
          f'{MEASURED_SUPPLY_MASS:.1%} by mass, Caimi et al. 2025),')
    print(f'extrapolated to length {MEASURED_LENGTH}. Measured fall per letter, '
          f'lengths 4 to 10: {measured_decline():.1f}-fold.')
    print('  fall per letter   expected per planet   stars for one')
    for decline in DECLINES:
        per_planet = expected_per_planet(MEASURED_LENGTH, decline, measured)
        stars = max(0.0, -per_planet - math.log10(PLANETS_PER_STAR))
        print(f'  {decline:5.0f}-fold        1e{per_planet:<+6.0f}               1e{stars:.0f}')
    model = chains_per_planet(MEASURED_LENGTH) + measured
    print(f'  Totani model      1e{model:<+6.0f}               '
          f'1e{-model - math.log10(PLANETS_PER_STAR):.0f}')
    print('Nothing longer than 10 was measured, so every row is an extrapolation.')
    print()
    planets = math.log10(STARS_OBSERVABLE * PLANETS_PER_STAR)
    print('A constant fall per letter is what reversible chain growth predicts')
    print('(Higgs 2016). The fall at which one ribozyme is expected, and the mean')
    print('chain length that fall implies:')
    for label, searched in (('one planet', 0.0), ('observable universe', planets)):
        decline = critical_decline(MEASURED_LENGTH, measured, searched)
        print(f'  {label:20} {decline:4.1f}-fold   mean length {mean_length(decline):.2f}')
    print(f'  measured, 4 to 10    {measured_decline():4.1f}-fold   '
          f'mean length {mean_length(measured_decline()):.2f}')
    print()
    print('Supply from a pond model instead of the 1e25 nucleotides a year assumed')
    print('above (Pearce et al. 2017; adenine from meteorites, whole Hadean):')
    print('  depositions   molecules   fall per letter for one ribozyme')
    for depositions in POND_DEPOSITIONS:
        supply = pond_supply(depositions)
        decline = critical_decline(MEASURED_LENGTH, measured, supply=supply)
        print(f'  {depositions:9.0f}     1e{supply:<4.0f}      {decline:4.2f}-fold')
    print(f'  Totani baseline 1e{math.log10(MONOMERS_PER_CYCLE * CYCLES):<4.0f}      '
          f'{critical_decline(MEASURED_LENGTH, measured):4.2f}-fold')
    print(f'Peak pond concentration is {concentration_gap():.0f} times below the '
          f'{LAB_CONCENTRATION * 1000:.0f} mM used in the laboratory.')
    print()
    _made_on_earth()
    print()
    print(f'If chains of that length were simply available, about '
          f'1e{-measured:.0f} of them would be')
    print('enough to expect one such ribozyme. The model\'s verdict rests on the supply')
    print('term, which is an assumption about chemistry, not a measurement.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
