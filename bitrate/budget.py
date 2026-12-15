""" budget.py - does the pipe deliver enough bits in the time available?

A plain multiplication, laid out so every input can be challenged:

    bits deliverable = generations available x bits per generation
    bits required    = functional sites x 2 bits per DNA base (an upper bound)

The rate is the contested input, so the table shows two published positions and
does not pick one:

  - WORDEN (1995, J. Theor. Biol. 176:137): about one bit per generation at
    most, usually a fraction of a bit. Our asexual runs reproduce this.
  - MACKAY (2003, Information Theory, Inference and Learning Algorithms, ch. 19):
    with recombination and additive fitness, about sqrt(G) bits per generation
    for G functional sites. Our sexual runs reproduce this too. Worden's 2022
    postscript (arXiv:2212.00430) accepts the mathematics and disputes that real
    fitness is additive, which is the gradient question of kaxis/ again.

The real-world inputs are estimates and are named as such:

  - E. coli K-12 genome: 4.64 million bases, taken as all functional.
  - Human genome: 3.1 billion bases, 8.2% under constraint (Rands et al. 2014,
    PLoS Genet. 10:e1004525; their range is 7.1% to 9.2%).
  - Microbial generations in 3.5 billion years: one per day at the fast end,
    one per hundred days at the slow end. Wild generation times are poorly
    known; this range is an assumption.
  - Human lineage since the chimpanzee split: about 6.5 million years at 25
    years a generation. Constrained sites that differ on the human side: about
    1.2% divergence, half of it on our lineage, within the constrained 8.2%.
    How many of those differences were put there by selection is not known and
    is the whole question for that row.

Run: python -m bitrate.budget
"""

import math
import sys

BITS_PER_BASE = 2.0
ECOLI_BASES = 4.64e6
HUMAN_BASES = 3.1e9
HUMAN_CONSTRAINED_FRACTION = 0.082
LIFE_YEARS = 3.5e9
SPLIT_YEARS = 6.5e6
HUMAN_GENERATION_YEARS = 25.0
HUMAN_CHIMP_DIVERGENCE = 0.012
WORDEN_BITS_PER_GENERATION = 1.0


def required_bits(functional_sites):
    """ :return: Upper bound on the information in `functional_sites` bases. """
    return functional_sites * BITS_PER_BASE


def mackay_rate(functional_sites):
    """ :return: MacKay's ideal sexual rate, sqrt(G) bits per generation. """
    return math.sqrt(functional_sites)


def scenarios():
    """ :return: List of (name, functional_sites, generations, sexual). """
    human_sites = HUMAN_BASES * HUMAN_CONSTRAINED_FRACTION
    split_sites = human_sites * HUMAN_CHIMP_DIVERGENCE / 2.0
    return [
        ('bacterium, 1 generation/day', ECOLI_BASES, LIFE_YEARS * 365.0, False),
        ('bacterium, 1 generation/100 days', ECOLI_BASES, LIFE_YEARS * 3.65, False),
        ('human genome, all of it, in human-length generations', human_sites,
         LIFE_YEARS / HUMAN_GENERATION_YEARS, True),
        ('human lineage since the chimpanzee split', split_sites,
         SPLIT_YEARS / HUMAN_GENERATION_YEARS, True),
    ]


def rows():
    """ :return: List of (name, required, generations, worden_ratio, mackay_ratio).

    A ratio is bits deliverable divided by bits required: above 1 the pipe is
    wide enough by this accounting, below 1 it is not. The MacKay ratio is None
    for asexual lineages, where his result does not apply.
    """
    table = []
    for name, sites, generations, sexual in scenarios():
        need = required_bits(sites)
        worden = generations * WORDEN_BITS_PER_GENERATION / need
        mackay = generations * mackay_rate(sites) / need if sexual else None
        table.append((name, need, generations, worden, mackay))
    return table


def main():
    """ Prints the budget table. """
    print('Bit budget: deliverable / required. Above 1 the pipe is wide enough.')
    print('Required is an upper bound (2 bits for every functional base).')
    print()
    print(f'  {"scenario":54} {"required":>9} {"generations":>12}'
          f' {"Worden":>9} {"MacKay":>9}')
    for name, need, generations, worden, mackay in rows():
        ideal = f'{mackay:9.3g}' if mackay is not None else f'{"n/a":>9}'
        print(f'  {name:54} {need:9.2g} {generations:12.2g} {worden:9.3g} {ideal}')
    print()
    print('Reading. Bacterial genomes fit easily at either rate. A whole human')
    print('genome does not fit at one bit per human-length generation, but nobody')
    print('proposes that: most of it was inherited from ancestors with fast')
    print('generations. The last row is the tight one: at Worden\'s rate the human')
    print('lineage could fix by selection only a fraction of the constrained sites')
    print('that differ, so either most of those differences are not adaptive, or')
    print('recombination widens the pipe as MacKay says. Rate alone does not say')
    print('whether a climbable path exists; that is the kaxis question.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
