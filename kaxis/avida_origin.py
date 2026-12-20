""" avida_origin.py - the gradient audit, fourth system: how rare is a replicator, measured.

Slice 14. Nitash, LaBar, Hintze & Adami (2017), "Origin of life in a digital
microcosm" (Phil Trans R Soc A, 2017; read here as the authors' arXiv v1,
1701.03993, 15 Jan 2017; the journal version's full text was not retrievable, only
its abstract record, so differences between the two are unchecked).

This is the one result in the audit that is an exhaustive count and not a sample:
all 26^8 = 208,827,064,576 genomes of the minimum replicator length in Avida were
run, and 914 replicated. No search, no seed, no reward. That makes it the cleanest
measured price of a replicator in a designed substrate, and the cleanest place to
see what the substrate itself contributes.

Four findings.

  1. THE MEASURED PRICE IS 27.8 BITS. 914 of 26^8 is a fraction of 4.4e-9, or 5.91
     'mers' (the authors' unit, log base 26), 27.8 bits. Their earlier sampled
     estimate (6 per 1e9) gives 5.81 mers, 27.3 bits, so the sample and the
     census agree. Far inside the project's 130-bit blind-jump limit, and the
     authors correctly say it is the information required for replication in
     THIS instruction set.

  2. THE INSTRUCTION SET ALREADY CONTAINS THE REPLICATION MACHINERY. The paper:
     "every single replicator contained at least the three instructions required
     for replication", h-alloc, h-copy and h-divide, which are single designed
     instructions. A random 8-instruction string over 26 contains all three with
     probability 1.43%, which is 6.1 bits. So of the 27.8 bits, 6.1 are merely
     holding the three machine instructions and 21.6 are arranging them. The
     split is MINE, derived from the paper's statement by inclusion-exclusion; it
     assumes the three are distinct members of the 26.

  3. THE SUBSTRATE SETS THE PRICE. Two kinds of number appear across the audit and
     they must not be mixed. DENSITY, the bits to find any replicator blind:
     Avida at length 8, 27.8 bits (this paper, exhaustive); Tierra's 80-instruction
     ancestor, about 350 bits (Standish, a floor; kaxis/tierra.py). EXACT COST of
     one chosen replicator, which is higher than the density of the same language:
     one byte, 8 bits, for the trivial Forth replicator; 128 bits for the BFF
     replicator printed; 200 and 480 bits for the shortest hand-written SUBLEQ
     variants (kaxis/computational_life.py). Each kind spans a wide range, set by
     what instructions the designer provided and how long the replicator must be.
     The numbers do not rank languages against each other; they show that 'the
     price of a replicator' has no single value outside a stated substrate.

  4. THE AUTHORS SAY WHAT THE RESULT IS ABOUT. Their abstract: using a
     computational system avoids "many of the uncertainties inherent in any
     biochemical system of self-replicators (while running the risk of ignoring a
     fundamental aspect of biochemistry)". They also find which replicator arises
     first constrains later evolution (fg-replicators evolve traits, hc-replicators
     did not), which is a result about Avida's architecture.

Checks on the paper's own numbers, all passed here: 26^8 is 2.09e11 (the
Discussion prints 2.8e11, a typo); the 50,000-year figure for a 15-instruction
hand-written replicator is 53,000 years at one billion sequences per second;
5.9 mers and 5.81 mers recompute.

What this does NOT show. It does not price a replicator in chemistry, where no
designer supplied alloc, copy and divide. It prices arrangement of supplied
machinery. It leaves untouched how longer replicators (the usual 15-instruction
ancestor) are priced: the paper cites earlier work for that and gives no new
number.

Run: python -m kaxis.avida_origin
"""

import math
import sys

INSTRUCTIONS = 26
LENGTH = 8
REPLICATORS = 914
SAMPLED_PER_BILLION = 6
REPLICATION_INSTRUCTIONS = 3
SECONDS_PER_YEAR = 365.25 * 86400

# (value or None, quote, where). Every quote was read in the source text.
PUBLISHED = {
    'exhaustive': (None,
        'We generated the exhaustive set of minimal-genome self-replicators',
        'abstract'),
    'caveat': (None,
        'running the risk of ignoring a fundamental aspect of biochemistry',
        'abstract'),
    'hand_written': (None,
        'Sequences used to seed evolution experiments in Avida are usually '
        'hand-written',
        'introduction'),
    'rare': (None,
        'viable self-replicators are rare in Avida, with their exact abundance '
        'dependent on their information content',
        'introduction'),
    'years': (50000,
        'it would take a thousand processors, executing a million sequences per '
        'second each in parallel, about 50,000 years of search',
        'introduction'),
    'found': (914,
        'we found 914 that could self-replicate',
        'results'),
    'minimal': (8,
        'establishing that L = 8 is the minimal self-replicator length in Avida',
        'results'),
    'three_instructions': (3,
        'every single replicator contained at least the three instructions '
        'required for replication',
        'results'),
    'first_replicator': (None,
        'the replication mechanism of the first replicator, determine the future '
        'evolution of novel traits in Avida',
        'discussion'),
}


def genomes(length=LENGTH, alphabet=INSTRUCTIONS):
    """ Number of genomes of a given length. """
    return alphabet ** length


def density(replicators=REPLICATORS, length=LENGTH, alphabet=INSTRUCTIONS):
    """ Fraction of genomes that replicate. """
    return replicators / genomes(length, alphabet)


def price_bits(replicators=REPLICATORS, length=LENGTH, alphabet=INSTRUCTIONS):
    """ -log2 of the density: the measured bits to find a replicator blind. """
    return -math.log2(density(replicators, length, alphabet))


def mers(replicators=REPLICATORS, length=LENGTH, alphabet=INSTRUCTIONS):
    """ The authors' unit: -log base `alphabet` of the density. """
    return -math.log(density(replicators, length, alphabet), alphabet)


def sampled_price_bits(per_billion=SAMPLED_PER_BILLION):
    """ The earlier sampled estimate, 6 replicators in a billion random genomes. """
    return -math.log2(per_billion / 1e9)


def exact_bits(length=LENGTH, alphabet=INSTRUCTIONS):
    """ Bits to name ONE specific genome exactly. """
    return length * math.log2(alphabet)


def multiplicity_bits(replicators=REPLICATORS):
    """ What there being many replicators saves: log2 of their number. """
    return math.log2(replicators)


def contain_all(required=REPLICATION_INSTRUCTIONS, length=LENGTH, alphabet=INSTRUCTIONS):
    """ Genomes containing every one of `required` distinct instructions. """
    return sum((-1) ** k * math.comb(required, k) * (alphabet - k) ** length
               for k in range(required + 1))


def contain_all_bits(**kwargs):
    """ Bits of merely holding all the required instructions. """
    return -math.log2(contain_all(**kwargs) / genomes(kwargs.get('length', LENGTH),
                                                       kwargs.get('alphabet', INSTRUCTIONS)))


def arrangement_bits(replicators=REPLICATORS):
    """ Bits left once the required instructions are present. """
    return -math.log2(replicators / contain_all())


def search_years(length, rate_per_second=1e9):
    """ Years to enumerate every genome of a length at the given rate. """
    return genomes(length) / rate_per_second / SECONDS_PER_YEAR


def main():
    """ Print the findings. """
    out = sys.stdout
    out.write('Nitash et al. 2017, audited: a measured price, and what it includes\n\n')
    out.write(f'1. {genomes():,} genomes of length {LENGTH}; {REPLICATORS} replicate\n')
    out.write(f'   density {density():.3e} = {mers():.2f} mers = {price_bits():.1f} bits '
              f'(sampled estimate: {sampled_price_bits():.1f} bits)\n')
    out.write(f'   naming one exactly: {exact_bits():.1f} bits; many replicators save '
              f'{multiplicity_bits():.1f}\n\n')
    out.write('2. The instruction set contains the machinery:\n')
    out.write(f'   "{PUBLISHED["three_instructions"][1]}"\n')
    out.write(f'   P(a random genome holds all three) = '
              f'{contain_all() / genomes():.2%} = {contain_all_bits():.1f} bits\n')
    out.write(f'   arranging them: {arrangement_bits():.1f} bits (split is derived, '
              'not the authors\')\n\n')
    out.write('3. The price depends on the substrate. Two kinds of number:\n')
    out.write(f'   density: Avida L=8 {price_bits():.1f} bits (measured, exhaustive); '
              'Tierra ancestor ~350 (Standish, a floor)\n')
    out.write('   exact cost of ONE chosen replicator: Forth 8, BFF printed 128, '
              'RSUBLEQ4 200, SUBLEQ 480 bits\n\n')
    out.write('4. The paper\'s own checks:\n')
    out.write(f'   15-instruction replicator, enumerating at 1e9 per second: '
              f'{search_years(15):,.0f} years (paper: "about 50,000")\n')
    out.write(f'   "{PUBLISHED["caveat"][1]}"\n')


if __name__ == '__main__':
    main()
