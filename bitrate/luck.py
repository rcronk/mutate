""" luck.py - how many bits can arrive before anything reproduces?

Before the first replicator there is no heredity, so selection delivers nothing:
the pipe measured in experiment.py is closed. The only way information can
appear is by trying sequences at random. Trying T independent random sequences
finds, on average, a target that one sequence in T satisfies, which by
I = -log2(F) is a target of log2(T) bits. So the bits obtainable by luck are
just log2 of the number of trials.

The number of trials on the early Earth is not known. It is built here from four
factors, each an ASSUMPTION stated in the open, at a modest and a generous value:

    trials = water volume (litres)
             x random polymers per litre
             x times each polymer is replaced per year
             x years available

Because the answer is a logarithm, even wild disagreement about the inputs moves
it little: a millionfold error in the trial count is twenty bits.

The requirement, the functional information of the simplest thing that copies
itself, has not been measured by anyone. What is known brackets it loosely:

  - Keefe and Szostak (2001, Nature 410:715) found four families of ATP-binding
    proteins in a library of 6e12 random 80-residue proteins, the basis of the
    usual "about one in 1e11" figure: about 37 bits for one simple binder.
  - The best RNA polymerase ribozymes made in the laboratory are about 150 to
    300 nucleotides long and still cannot copy a molecule of their own length
    (tC19Z, under 200 nucleotides, extends a primer by up to 95). If every
    nucleotide of such a molecule had to be exactly right it would be 2 bits per
    nucleotide; the true figure is lower, since many sequences work, and how
    much lower is the open question.

So this module reports the luck budget, and the longest fully specified RNA that
budget could find, and leaves the comparison stated but not decided.

It ignores two things that cut in opposite directions: chemistry is not uniform
(some sequences form far more readily than others, which could help or hurt),
and a replicator needs more than one molecule (substrates, a compartment).

Run: python -m bitrate.luck
"""

import math
import sys

AVOGADRO = 6.022e23
OCEAN_LITRES = 1.4e21
KEEFE_SZOSTAK_BITS = -math.log2(1e-11)
BITS_PER_NUCLEOTIDE = 2.0
POLYMERASE_RIBOZYME_NUCLEOTIDES = (150, 300)

# name: (litres of water, molar concentration of random polymers,
#        replacements per year, years)
SCENARIOS = {
    'modest': (OCEAN_LITRES * 1e-3, 1e-9, 1.0, 1e8),
    'generous': (OCEAN_LITRES, 1e-6, 365.0, 5e8),
}


def trials(litres, molar, turnover_per_year, years):
    """ :return: Number of random polymers ever tried. """
    return litres * molar * AVOGADRO * turnover_per_year * years


def luck_bits(trial_count):
    """ :return: Bits of functional information findable in that many trials. """
    return math.log2(trial_count)


def longest_exact_rna(bits):
    """ :return: Nucleotides of fully specified RNA that many bits can buy. """
    return bits / BITS_PER_NUCLEOTIDE


def main():
    """ Prints the luck budget. """
    print('Luck budget: bits obtainable by random trial alone, before any')
    print('replicator exists and so before selection can act.')
    print()
    print(f'  {"scenario":10} {"trials":>9} {"bits":>6}   longest fully specified RNA')
    for name, inputs in SCENARIOS.items():
        count = trials(*inputs)
        bits = luck_bits(count)
        print(f'  {name:10} {count:9.1e} {bits:6.0f}   {longest_exact_rna(bits):.0f} nucleotides')
    print()
    print(f'  One simple ATP binder (Keefe and Szostak): {KEEFE_SZOSTAK_BITS:.0f} bits.'
          ' Fits easily.')
    low, high = POLYMERASE_RIBOZYME_NUCLEOTIDES
    print(f'  Laboratory RNA polymerase ribozymes: {low} to {high} nucleotides, so up to')
    print(f'  {low * BITS_PER_NUCLEOTIDE:.0f} to {high * BITS_PER_NUCLEOTIDE:.0f} bits if every'
          ' nucleotide had to be exact, and they do not')
    print('  yet copy themselves. Their true functional information is lower and')
    print('  has not been measured.')
    print()
    print('Reading. Luck alone supplies roughly 135 to 170 bits. A first replicator')
    print('found by luck must need no more than that: about 70 to 85 exactly')
    print('specified nucleotides, or a longer molecule that tolerates many')
    print('substitutions. Whether any self-copying system is that simple is not')
    print('known. This is the unclosed gap, stated as a number.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
