""" threshold.py - the largest blind jump the whole history of life can afford.

The design argument, put as arithmetic. Where selection gives partial credit it
can find a target cheaply (experiment.py). Where it gives none, where nothing
works until a whole new part is right, the only way across is blind trial, and
blind trial is limited by how many organisms have ever lived.

    Crockford et al. (2023, Current Biology 33:4741) estimate that 1e39 to 1e40
    cells have lived on Earth.

Grant every one of them a fresh, independent try at the same jump. That is far
more than is realistic, so it is an upper bound. Then:

    largest single blind jump  = log2(cells)                  about 130 bits
    blind jumps of F rarity that fit in history = cells x F

So the whole question becomes one number: how rare is a working protein among
random sequences? If new protein families are commoner than about 1 in 1e40,
blind trial can supply them. If they are rarer, it cannot, not even once, and
some other source (a gradient through working intermediates, or design) is
required. This is a claim that can be wrong in either direction.

The published estimates of that rarity do not agree. They differ by more than
sixty orders of magnitude, and they straddle the threshold:

  - Keefe and Szostak (2001, Nature 410:715): four ATP-binding families from
    6e12 random 80-residue proteins, the basis of "about 1 in 1e11". Measures
    binding, not catalysis.
  - Taylor et al. (2001, PNAS 98:10596): not read. As described by Axe (2004),
    about 1 in 1e24 for a chorismate mutase among sequences that already keep
    the natural enzyme's pattern of water-loving and water-avoiding positions
    and all its active-site residues. If that description is right, the
    figure is not a fraction of random sequences, and the entry below (from a
    secondary source) understates the rarity it implies.
  - Axe (2004, J. Mol. Biol. 341:1295), read in full: "in the range of one in
    1e77 to one in 1e53" for a 153-residue beta-lactamase domain's function by
    any fold. Built from three factors. Measured: 1e-64, from pass rates of
    four ten-position randomisations of a deliberately weakened enzyme (two of
    the four are upper bounds; no working variant was found for one set),
    averaged to 0.38 per position and raised to the 153rd power. Theoretical:
    1e-10 for sequences with any fold-like pattern (Lau and Dill 1990).
    Assumed: 1e-3 for folds suited to the job. The 1e-53 end replaces the
    measured factor with Taylor's figure scaled to 153 residues. Function
    means catalysis by a folded active site; a weaker resistance found at a
    lower threshold, with "very low" sequence constraints, is excluded by
    design. The method is disputed.
  - Durston et al. (2007, Theor. Biol. Med. Model. 4:47): functional bits read
    from alignments of 35 protein families, for example 46 for the 33-residue
    ankyrin repeat. Critics say alignments undercount the sequences that would
    work, which would make these figures too high.

  - Reidhaar-Olson and Sauer (1990, Proteins 7:306): about 1 in 1e63 for the
    92-residue lambda repressor, by the same mutate-and-extrapolate approach as
    Axe. Figure as cited by Hunt (2007).
  - Tian and Best (2017, Biophys. J. 113:1719): a computed estimate for ten
    domains, reported by Miller and Luskin (2023) as ranging from 1 in 1e24 to
    1 in 1e126. The range was not confirmed against the paper.

The split is by method. Starting from random sequence and selecting for a
simple function gives 1e-10 to 1e-15. Starting from a working protein, measuring
how many substitutions it tolerates, and extrapolating gives 1e-63 and beyond.

The module does not choose among them. It shows what each one implies.

Run: python -m bitrate.threshold
"""

import math
import sys

CELLS_EVER = (1e39, 1e40)

# name: (rarity as a fraction of random sequences, what was measured)
ESTIMATES = {
    'Keefe and Szostak 2001': (1e-11, 'ATP binding, 80 residues'),
    'Durston 2007, ankyrin': (2.0 ** -46, '33-residue repeat, from alignment'),
    'Taylor 2001': (1e-23, 'chorismate mutase (secondary source; see note)'),
    'Reidhaar-Olson, Sauer 1990': (1e-63, 'lambda repressor, 92 residues (via Hunt 2007)'),
    'Axe 2004': (1e-77, 'beta-lactamase domain, 153 residues, his low end'),
    'Axe 2004, high end': (1e-53, 'same, using the chorismate mutase figure'),
    'Tian and Best 2017, low': (1e-24, 'commonest of ten domains (via Miller, Luskin)'),
    'Tian and Best 2017, high': (1e-126, 'rarest of ten domains (via Miller, Luskin)'),
}


def per_residue_tolerance(rarity, residues):
    """ :return: The per-position acceptance that gives `rarity` over `residues`.

    Axe's 1e-64 is 0.38 raised to the 153rd power: a per-position average measured
    on 40 positions and extended to all 153. Putting every estimate on that
    footing shows how much of the disagreement is protein length and how much is
    the measured tolerance itself.
    """
    return rarity ** (1.0 / residues)


def bits(rarity):
    """ :return: Functional information of a target that rare, in bits. """
    return -math.log2(rarity)


def jump_limit(cells):
    """ :return: Largest blind jump, in bits, that many trials can find once. """
    return math.log2(cells)


def affordable_jumps(cells, rarity):
    """ :return: Expected number of blind finds of that rarity in that many trials. """
    return cells * rarity


def main():
    """ Prints the threshold and what each published rarity implies. """
    low, high = CELLS_EVER
    print('The largest blind jump life could have made, granting every cell that')
    print('ever lived one independent try:')
    print(f'  {low:.0e} cells: {jump_limit(low):.0f} bits     {high:.0e} cells:'
          f' {jump_limit(high):.0f} bits')
    print()
    print('What each published estimate of protein rarity implies. "Finds" is how')
    print(f'many times blind trial would hit such a target in {high:.0e} tries.')
    print()
    print(f'  {"estimate":24} {"rarity":>8} {"bits":>5} {"finds":>9}   measured')
    for name, (rarity, what) in ESTIMATES.items():
        print(f'  {name:24} {rarity:8.0e} {bits(rarity):5.0f}'
              f' {affordable_jumps(high, rarity):9.0e}   {what}')
    print()
    print('Reading. The estimates fall on both sides of the threshold, and the')
    print('side depends on the method: selection from random libraries lands far')
    print('inside it, extrapolation from the mutational tolerance of an existing')
    print('protein lands far outside. The two methods have never been applied to')
    print('the same protein and function.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
