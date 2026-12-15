""" extrapolation_scaling.py - does the extrapolation error grow with length?

extrapolation.py checked the mutate-and-extrapolate method (Axe 2004) on four
sites and found it roughly right at a lenient bar and an undercount at a strict
one. The open question was whether the error compounds as more sites are
included, since Axe extended 40 measured positions to 153.

Phillips et al. (2021) measured every one of the 2**16 = 65536 combinations of
the sixteen mutations separating a germline antibody (CR9114) from its mature,
broadly neutralising form, for binding to three influenza antigens. Each site
has two states here, not twenty, but there are sixteen sites, so the method can
be run at 4, 8, 12 and 16 sites on one dataset and the trend read off.

The method starts from a working protein, so the reference is the mature
antibody (all sixteen mutations present), which binds all three antigens. For a
chosen set of k sites, with the rest held at the mature state:

  - TRUE: the fraction of the 2**k combinations that are functional.
  - SITE BY SITE: each site's tolerance alone (1 if reverting it keeps function,
    else 1/2), multiplied over the k sites.
  - CLUSTERS OF FOUR: the k sites split into groups of four, each group's true
    functional fraction measured jointly, multiplied across groups. This is the
    closest analogue of Axe's four jointly randomised clusters.

Each figure is averaged (geometric mean of estimate / true) over many random
choices of sites and groupings. A ratio below 1 is an undercount of functional
sequences; above 1, an overcount.

Limits, stated: two states per site; an antibody binding site, not an enzyme
fold; the sixteen sites are the ones evolution actually changed, so they are
not a random sample of positions. Unmeasured genotypes count as non-functional.
"""

import csv
import gzip
import math
import os
import random
import sys

DATA = os.path.join(os.path.dirname(__file__), 'data', 'phillips2021_cr9114.csv.gz')
SITES = 16
ANTIGENS = ('h1', 'h3', 'fluB')
CLUSTER = 4
SIZES = (4, 8, 12, 16)


def load(path=DATA):
    """ :return: Dict from antigen to a list of 2**16 affinities (None if unmeasured).

    The list index is the genotype read as a binary number, first site highest.
    Affinity is -log10(Kd); the assay floor is the lowest value present.
    """
    tables = {antigen: [None] * (1 << SITES) for antigen in ANTIGENS}
    with gzip.open(path, 'rt', encoding='utf-8') as handle:
        for row in csv.DictReader(handle):
            index = int(row['genotype'], 2)
            for antigen in ANTIGENS:
                if row[antigen]:
                    tables[antigen][index] = float(row[antigen])
    return tables


def functional_table(affinities, threshold):
    """ :return: List of booleans, True where affinity is measured and >= threshold. """
    return [value is not None and value >= threshold for value in affinities]


def true_fraction(functional, sites, reference=(1 << SITES) - 1):
    """ :return: Functional fraction over every combination at `sites`.

    Sites are bit positions; all other sites stay at the reference state.
    """
    count = 0
    for combo in range(1 << len(sites)):
        genotype = reference
        for offset, site in enumerate(sites):
            if not (combo >> offset) & 1:
                genotype &= ~(1 << site)
        count += functional[genotype]
    return count / (1 << len(sites))


def site_by_site(functional, sites):
    """ :return: Product over sites of each site's tolerance measured alone. """
    estimate = 1.0
    for site in sites:
        estimate *= true_fraction(functional, (site,))
    return estimate


def clustered(functional, sites, cluster=CLUSTER):
    """ :return: Product of the jointly measured fraction of each group of sites. """
    estimate = 1.0
    for start in range(0, len(sites), cluster):
        estimate *= true_fraction(functional, sites[start:start + cluster])
    return estimate


def error_by_size(functional, *, samples=200, seed=0):
    """ :return: Dict from k to (mean true fraction, site ratio, cluster ratio).

    Ratios are geometric means of estimate / true over random site choices.
    """
    rng = random.Random(seed)
    result = {}
    whole = true_fraction(functional, list(range(SITES)))
    for size in SIZES:
        truths, site_logs, cluster_logs = [], [], []
        for _ in range(samples):
            # At full size the site set is fixed, but its split into clusters
            # is still random, so the grouping is resampled every time.
            sites = rng.sample(range(SITES), size)
            truth = whole if size == SITES else true_fraction(functional, sites)
            truths.append(truth)
            site_logs.append(math.log(site_by_site(functional, sites) / truth))
            cluster_logs.append(math.log(clustered(functional, sites) / truth))
        result[size] = (sum(truths) / samples,
                        math.exp(sum(site_logs) / samples),
                        math.exp(sum(cluster_logs) / samples))
    return result


def conditions(tables):
    """ :return: List of (label, functional table) for each antigen and bar. """
    mature = (1 << SITES) - 1
    rows = []
    for antigen in ANTIGENS:
        affinities = tables[antigen]
        floor = min(value for value in affinities if value is not None)
        if antigen != 'h1':
            rows.append((f'{antigen}, any detectable binding',
                         functional_table(affinities, floor + 1e-9)))
        rows.append((f'{antigen}, within tenfold of mature',
                     functional_table(affinities, affinities[mature] - 1.0)))
    return rows


def main():
    """ Prints how the extrapolation error changes with the number of sites. """
    print('Mutate-and-extrapolate against the truth, CR9114 antibody, 16 sites.')
    print('Ratio = estimate / true functional fraction. Below 1 is an undercount.')
    print()
    for label, functional in conditions(load()):
        print(f'{label}:')
        print('  sites   true fraction   site by site   clusters of four')
        for size, (truth, site_ratio, cluster_ratio) in error_by_size(functional).items():
            print(f'  {size:5d}   {truth:13.2e}   {site_ratio:11.2g}x   {cluster_ratio:15.2g}x')
        print()
    return 0


if __name__ == '__main__':
    sys.exit(main())
