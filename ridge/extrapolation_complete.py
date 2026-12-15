""" extrapolation_complete.py - the preregistered check on complete landscapes.

Runs the mutate-and-extrapolate comparison of extrapolation_scaling.py on every
complete two-state landscape named in PREREGISTRATION_extrapolation.md, under
the rules fixed there before the data was opened:

  - the reference is a working endpoint of the landscape;
  - binding data: functional = within tenfold of the reference affinity
    (primary), or any binding above the assay floor (secondary, only where the
    data has a floor);
  - brightness data: functional = at least one fifth (primary) or at least 60%
    (secondary) of the reference brightness;
  - unmeasured variants are left out of both the truth and the estimate;
  - prediction P1: at full size the site-by-site estimate is within 0.1x to
    10x of the truth under the primary bar.

The CR9114 landscape is included for comparison. It was analysed before the
preregistration, so it is marked exploratory and does not count towards P1.

A landscape of n sites is a list of 2**n values indexed by the genotype read as
a binary number (first site highest), None where unmeasured.
"""

import collections
import csv
import gzip
import math
import os
import random
import sys

DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
CLUSTER = 4
SAMPLES = 200
TENFOLD = 1.0           # In log10 affinity units.
FLOOR_SHARE = 0.01      # A floor exists if this share of variants sits at the minimum.
BRIGHTNESS_BARS = ((0.2, 'at least one fifth of reference'),
                   (0.6, 'at least 60% of reference'))
P1_RANGE = (0.1, 10.0)

Dataset = collections.namedtuple('Dataset', 'name file column kind reference registered')
DATASETS = (
    Dataset('Omicron spike, ACE2', 'moulana2022_omicron.csv.gz', 'ace2', 'binding', 'ones', True),
    Dataset('Omicron spike, ACE2', 'moulana2022_omicron.csv.gz', 'ace2', 'binding', 'zeros', True),
    Dataset('Fluorescent protein, red', 'poelwijk2019_fp.csv.gz', 'red', 'brightness', 'ones',
            True),
    Dataset('Fluorescent protein, blue', 'poelwijk2019_fp.csv.gz', 'blue', 'brightness', 'zeros',
            True),
    Dataset('CR6261 antibody, H1', 'phillips2021_cr6261.csv.gz', 'h1', 'binding', 'ones', True),
    Dataset('CR6261 antibody, H9', 'phillips2021_cr6261.csv.gz', 'h9', 'binding', 'ones', True),
    Dataset('CR9114 antibody, H1', 'phillips2021_cr9114.csv.gz', 'h1', 'binding', 'ones', False),
    Dataset('CR9114 antibody, H3', 'phillips2021_cr9114.csv.gz', 'h3', 'binding', 'ones', False),
    Dataset('CR9114 antibody, B', 'phillips2021_cr9114.csv.gz', 'fluB', 'binding', 'ones', False),
)
# The germline end of the antibodies does not bind, so only the Omicron
# landscape has a second working endpoint to use as a secondary reference.

Result = collections.namedtuple(
    'Result', 'truth site site_low site_high cluster cluster_low cluster_high')


def load(path, column):
    """ :return: List of 2**n values for `column`, None where unmeasured. """
    with gzip.open(path, 'rt', encoding='utf-8') as handle:
        rows = [(row['genotype'], row[column]) for row in csv.DictReader(handle)]
    values = [None] * (1 << len(rows[0][0]))
    for genotype, cell in rows:
        if cell:
            values[int(genotype, 2)] = float(cell)
    return values


def site_count(values):
    """ :return: Number of sites in a landscape of 2**n values. """
    return len(values).bit_length() - 1


def call(values, threshold):
    """ :return: List of True / False by threshold, None where unmeasured. """
    return [None if value is None else value >= threshold for value in values]


def floor_of(values):
    """ :return: The assay floor, or None if the data does not pile up at one. """
    measured = [value for value in values if value is not None]
    lowest = min(measured)
    if measured.count(lowest) >= FLOOR_SHARE * len(measured):
        return lowest
    return None


def bars(values, kind, reference):
    """ :return: List of (label, calls) for the preregistered bars, primary first. """
    level = values[reference]
    if kind == 'brightness':
        return [(label, call(values, fraction * level)) for fraction, label in BRIGHTNESS_BARS]
    rows = [('within tenfold of reference', call(values, level - TENFOLD))]
    floor = floor_of(values)
    if floor is not None:
        rows.append(('any binding above the floor', call(values, floor + 1e-9)))
    return rows


def true_fraction(calls, sites, reference):
    """ :return: Functional share of the measured combinations at `sites`.

    Sites are bit positions; every other site stays at the reference state.
    """
    working = measured = 0
    for combo in range(1 << len(sites)):
        genotype = reference
        for offset, site in enumerate(sites):
            if (combo >> offset) & 1:
                genotype ^= 1 << site
        if calls[genotype] is not None:
            measured += 1
            working += calls[genotype]
    return working / measured


def site_by_site(calls, sites, reference):
    """ :return: Product over sites of each site's tolerance measured alone. """
    return math.prod(true_fraction(calls, (site,), reference) for site in sites)


def clustered(calls, sites, reference, cluster=CLUSTER):
    """ :return: Product of the jointly measured fraction of each group of sites. """
    return math.prod(true_fraction(calls, sites[start:start + cluster], reference)
                     for start in range(0, len(sites), cluster))


def sizes_for(total):
    """ :return: Subset sizes 4, 8, 12 that fit, then the full set. """
    return [size for size in (4, 8, 12) if size < total] + [total]


def _summary(ratios):
    """ :return: (geometric mean, 5th percentile, 95th percentile). """
    ordered = sorted(ratios)
    mean = math.exp(sum(math.log(ratio) for ratio in ordered) / len(ordered))
    return mean, ordered[int(0.05 * (len(ordered) - 1))], ordered[int(0.95 * (len(ordered) - 1))]


def error_by_size(calls, reference, *, samples=SAMPLES, seed=0):
    """ :return: Dict from subset size to a Result of estimate / true ratios.

    Ratios are summarised over `samples` random subsets (and groupings) as a
    geometric mean with the 5th and 95th percentiles.
    """
    total = site_count(calls)
    rng = random.Random(seed)
    whole = true_fraction(calls, list(range(total)), reference)
    result = {}
    for size in sizes_for(total):
        truths, site_ratios, cluster_ratios = [], [], []
        for _ in range(samples):
            sites = rng.sample(range(total), size)
            truth = whole if size == total else true_fraction(calls, sites, reference)
            truths.append(truth)
            site_ratios.append(site_by_site(calls, sites, reference) / truth)
            cluster_ratios.append(clustered(calls, sites, reference) / truth)
        result[size] = Result(sum(truths) / samples, *_summary(site_ratios),
                              *_summary(cluster_ratios))
    return result


def reference_index(values, which):
    """ :return: Genotype index of the all-ones or all-zeros endpoint. """
    return len(values) - 1 if which == 'ones' else 0


def analyse(dataset, *, samples=SAMPLES):
    """ :return: List of (bar label, {size: Result}) for one dataset, primary first. """
    values = load(os.path.join(DATA_DIR, dataset.file), dataset.column)
    reference = reference_index(values, dataset.reference)
    return [(label, error_by_size(calls, reference, samples=samples))
            for label, calls in bars(values, dataset.kind, reference)]


def verdict(result):
    """ :return: 'holds' or 'fails' for prediction P1 on a full-size Result. """
    low, high = P1_RANGE
    return 'holds' if low <= result.site <= high else 'fails'


def main():
    """ Prints every dataset and bar, then the P1 verdicts. """
    print('Mutate-and-extrapolate against the truth on complete landscapes.')
    print('Ratio = estimate / true functional fraction; (5th to 95th percentile')
    print('over random site choices). Below 1 is an undercount.')
    verdicts = []
    for dataset in DATASETS:
        status = 'preregistered' if dataset.registered else 'exploratory'
        end = 'all mutations' if dataset.reference == 'ones' else 'no mutations'
        for index, (label, by_size) in enumerate(analyse(dataset)):
            print()
            print(f'{dataset.name}; reference = {end}; {label} [{status}]')
            print('  sites   true fraction   site by site            clusters of four')
            for size, row in by_size.items():
                print(f'  {size:5d}   {row.truth:13.2e}   '
                      f'{row.site:6.2f}x ({row.site_low:.2f}-{row.site_high:.2f})   '
                      f'{row.cluster:6.2f}x ({row.cluster_low:.2f}-{row.cluster_high:.2f})')
            if index == 0:
                full = by_size[max(by_size)]
                verdicts.append((dataset, end, full))
    print()
    print('P1, primary bar, full size (site by site within 0.1x to 10x):')
    for dataset, end, full in verdicts:
        status = verdict(full) if dataset.registered else 'exploratory'
        print(f'  {dataset.name:28} {end:14} {full.site:8.2f}x  {status}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
