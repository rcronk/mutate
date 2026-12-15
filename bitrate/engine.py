""" engine.py - a population accumulating information under selection.

The question is the width of the pipe. Selection can only act through who
leaves offspring, which is a small number per individual per generation. How
many bits per generation can that deliver into a genome, and how many bits can
it hold there against mutation?

The model is chosen to be the EASIEST case for selection, so the measured rate
is an upper limit and nobody can say the landscape was made hard:

  - `length` two-state sites, each independently better in one state. Every
    single correct site is rewarded on its own: a perfect gradient, K = 1
    everywhere, no coordination required. Real landscapes can only be worse.
  - Truncation selection, the most efficient form: the best `survive_fraction`
    of the population are the parents, everyone else dies.
  - The population starts random: half the sites right by chance, zero
    information about the environment.
  - Mutation flips each site with probability `mutation_rate` per generation.
    A flip at a correct site destroys information; that is the entropy side.
  - Asexual (children are mutated clones) or sexual (each child takes each site
    from one of two parents at random: free recombination).

The favoured state is written as 1 at every site. That loses nothing, since the
sites are symmetric, and it is not a target the population is told about:
selection sees only each genome's total score, never which sites are right.

Genomes are Python integers used as bit strings, so recombination and counting
are single machine-speed operations. Sampling is the stdlib `random`, seeded.
"""

import math
import random


def _poisson(mean, rng):
    """ :return: A Poisson(mean) draw (Knuth's method; mean is small here). """
    limit = math.exp(-mean)
    count = 0
    product = rng.random()
    while product > limit:
        count += 1
        product *= rng.random()
    return count


def _mutate(genome, length, flips_mean, rng):
    """ :return: The genome with a Poisson number of random sites flipped. """
    for _ in range(_poisson(flips_mean, rng)):
        genome ^= 1 << rng.randrange(length)
    return genome


def select(population, survive_fraction):
    """ :return: The best `survive_fraction` of the population, by matches. """
    keep = max(1, int(round(len(population) * survive_fraction)))
    ranked = sorted(population, key=int.bit_count, reverse=True)
    return ranked[:keep]


def breed(parents, pop_size, length, mutation_rate, sexual, rng):
    # Every argument is a reported experiment parameter.
    # pylint: disable=too-many-arguments,too-many-positional-arguments
    """ :return: The next generation, `pop_size` mutated children of `parents`. """
    flips_mean = length * mutation_rate
    full = (1 << length) - 1
    children = []
    for _ in range(pop_size):
        child = rng.choice(parents)
        if sexual:
            other = rng.choice(parents)
            mask = rng.getrandbits(length)
            child = (child & mask) | (other & (full ^ mask))
        if flips_mean > 0.0:
            child = _mutate(child, length, flips_mean, rng)
        children.append(child)
    return children


def mean_matches(population):
    """ :return: Mean number of correct sites per genome. """
    return sum(genome.bit_count() for genome in population) / len(population)


def run(pop_size, length, survive_fraction, mutation_rate, sexual, generations,
        seed=0):
    # Every argument is a reported experiment parameter.
    # pylint: disable=too-many-arguments,too-many-positional-arguments
    """ :return: Mean matches per genome at generation 0, 1, ..., generations.

    Measured on the newborn population each generation, before selection, so the
    figure is what was actually inherited, not what selection is about to keep.
    """
    rng = random.Random(seed)
    population = [rng.getrandbits(length) for _ in range(pop_size)]
    history = [mean_matches(population)]
    for _ in range(generations):
        parents = select(population, survive_fraction)
        population = breed(parents, pop_size, length, mutation_rate, sexual, rng)
        history.append(mean_matches(population))
    return history
