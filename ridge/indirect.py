""" indirect.py - accessibility when paths are allowed to take detours.

paths.py counts only DIRECT paths: between a start and a target that differ at k
sites, the k! orderings that change each of those sites once, straight to the
target's amino acid. That is Weinreich's (2006) method and it is the right one
for a two-state landscape.

A real protein site has twenty states, not two. A population blocked on every
direct path can still step to a third amino acid at some site, or change a site
that will later change back, and reach the target the long way round. Wu et al.
(2016), the source of the GB1 data, reported that such indirect paths bypass
many of the valleys that block direct ones. An accessibility figure that ignores
them overstates the barrier, so this module measures them.

The question asked of each target is now: is there ANY sequence of
single-substitution steps from the start to the target, of any length, through
measured variants, along which fitness never falls? That is answered for every
target at once by one breadth-first sweep outward from the start.

Two step rules are reported, because the generous one is not the realistic one:

  - ANY AMINO ACID: a step may change one site to any of the other nineteen.
  - SINGLE NUCLEOTIDE: a step may change one site only to an amino acid one DNA
    letter away under the standard genetic code. A real point mutation can do
    no more, and this removes about two thirds of the steps.

Unmeasured variants are treated as impassable, which counts against
accessibility. Measurement noise is not modelled, here or in paths.py.
"""

import collections
import itertools

_BASES = 'TCAG'
_CODON_AMINO = ('FFLLSSSSYY**CC*W'
                'LLLLPPPPHHQQRRRR'
                'IIIMTTTTNNKKSSRR'
                'VVVVAAAADDEEGGGG')
AMINO_ACIDS = 'ACDEFGHIKLMNPQRSTVWY'


def _single_nucleotide_neighbours():
    """ :return: Dict from amino acid to the amino acids one DNA letter away. """
    codons = [''.join(triple) for triple in itertools.product(_BASES, repeat=3)]
    code = dict(zip(codons, _CODON_AMINO))
    near = {amino: set() for amino in AMINO_ACIDS}
    for codon, amino in code.items():
        if amino == '*':
            continue
        for position in range(3):
            for base in _BASES:
                other = code[codon[:position] + base + codon[position + 1:]]
                if other not in ('*', amino):
                    near[amino].add(other)
    return {amino: ''.join(sorted(others)) for amino, others in near.items()}


SINGLE_NUCLEOTIDE = _single_nucleotide_neighbours()
ANY_AMINO_ACID = {amino: AMINO_ACIDS.replace(amino, '') for amino in AMINO_ACIDS}


def reachable(values, start, *, moves=None, strict=False, allowed=None):
    """ Finds every variant reachable from `start` without losing fitness.

    :param values: Dict from variant string to fitness
    :param start: The starting variant
    :param moves: Dict from amino acid to the amino acids one step away
        (default ANY_AMINO_ACID)
    :param strict: Require fitness to rise at every step, not merely not fall
    :param allowed: If given, a set of variants; the fitness rule is replaced by
        "every variant on the path is in this set"
    :return: Dict from each reachable variant to the fewest steps that reach it
    """
    moves = ANY_AMINO_ACID if moves is None else moves
    steps = {start: 0}
    queue = collections.deque([start])
    while queue:
        current = queue.popleft()
        score = values[current]
        for site, amino in enumerate(current):
            for other in moves[amino]:
                candidate = current[:site] + other + current[site + 1:]
                if candidate in steps or candidate not in values:
                    continue
                if allowed is not None:
                    passable = candidate in allowed
                elif strict:
                    passable = values[candidate] > score
                else:
                    passable = values[candidate] >= score
                if passable:
                    steps[candidate] = steps[current] + 1
                    queue.append(candidate)
    return steps
