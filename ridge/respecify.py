""" respecify.py - how far is it from one interface specificity to another?

The interface argument says parts must fit, and that fitting is expensive. The
only combinatorially complete, two-partner interface measurement this
repository can reach is Lite et al. 2020 (eLife 9:e60924, GEO GSE153897): all
8,000 (20 x 20 x 20) amino-acid combinations at three interface positions of
the antitoxin ParD3, each scored for neutralising its cognate toxin ParE3 and
the non-cognate ParE2 in a 10-hour bulk selection. Wild type is DKE, which
neutralises ParE3 and not ParE2.

What this measures is RE-SPECIFYING an interface that already works, between
toxins the authors describe as monophyletic sister taxa from a recent
duplication. It does not measure the arrival of a first interface between two
parts that never met, so it cannot say what that costs. It is reported here
because it is the nearest measurement there is, and because the answer runs
against the interface argument: specificity is common, and every single-step
path from one specificity to the other stays functional on one toxin or the
other.

The table is not in the repository (see ridge/fetch_restricted.py):

    python3 -m ridge.fetch_restricted
    python3 -m ridge.respecify
"""

import csv
import gzip
import itertools
import sys

from ridge import fetch_restricted

PATH = fetch_restricted.path_of(fetch_restricted.LITE)
WILD_TYPE = 'DKE'
SWITCHED = 'ILK'
SITES = 3
LIBRARY_SIZE = 20 ** SITES
THRESHOLDS = (0.2, 0.5, 0.8)
LOW = 0.2


def load(path=PATH):
    """ :return: dict from three-letter variant to (fitness on ParE3, on ParE2). """
    with gzip.open(fetch_restricted.require(path), 'rt', encoding='utf-8') as handle:
        return {row['Variant']: (float(row['W_ParE3']), float(row['W_ParE2']))
                for row in csv.DictReader(handle)}


def distance(first, second):
    """ :return: Number of positions at which two variants differ. """
    return sum(a != b for a, b in zip(first, second))


def functional(data, threshold, toxin):
    """ :return: Variants with fitness at least threshold on toxin 0 (ParE3) or 1 (ParE2). """
    return [v for v, w in data.items() if w[toxin] >= threshold]


def both(data, threshold):
    """ :return: Variants at least at threshold on both toxins (not specific). """
    return [v for v, w in data.items() if min(w) >= threshold]


def specific_for_e2(data, high=0.5, low=LOW):
    """ :return: Variants that neutralise ParE2 and not ParE3. """
    return [v for v, w in data.items() if w[1] >= high and w[0] < low]


def missing(data):
    """ :return: Number of the 8,000 possible variants not in the table. """
    return LIBRARY_SIZE - len(data)


def shortest_paths(start, end):
    """ :return: Every path of single substitutions from start to end, in order. """
    steps = [i for i in range(SITES) if start[i] != end[i]]
    result = []
    for order in itertools.permutations(steps):
        current, path = list(start), [start]
        for i in order:
            current[i] = end[i]
            path.append(''.join(current))
        result.append(path)
    return result


def path_floor(data, path):
    """ :return: Lowest, over the path, of the better fitness on either toxin.

    None if any step is a variant missing from the table.
    """
    if any(step not in data for step in path):
        return None
    return min(max(data[step]) for step in path)


def distances_to_switch(data, start=WILD_TYPE):
    """ :return: dict from substitutions-from-start to count of ParE2-specific variants. """
    counts = {}
    for variant in specific_for_e2(data):
        d = distance(start, variant)
        counts[d] = counts.get(d, 0) + 1
    return counts


def minimum_distance_to_switch(data, start=WILD_TYPE):
    """ :return: Fewest substitutions from start to any ParE2-specific variant. """
    return min(distance(start, v) for v in specific_for_e2(data))


def report(data):
    """ :return: Lines of the report. """
    lines = [f'{len(data)} of {LIBRARY_SIZE} variants measured '
             f'({missing(data)} missing)',
             f'wild type {WILD_TYPE}: ParE3 {data[WILD_TYPE][0]:.3f}, '
             f'ParE2 {data[WILD_TYPE][1]:.3f}',
             f'{SWITCHED}: ParE3 {data[SWITCHED][0]:.3f}, '
             f'ParE2 {data[SWITCHED][1]:.3f}', '']
    lines.append('fitness at or above    ParE3   ParE2   both')
    for t in THRESHOLDS:
        lines.append(f'{t:>19.1f}  {len(functional(data, t, 0)):6d}  '
                     f'{len(functional(data, t, 1)):6d}  {len(both(data, t)):5d}')
    lines.append('')
    lines.append(f'ParE2-specific variants (ParE2 >= 0.5, ParE3 < {LOW}): '
                 f'{len(specific_for_e2(data))}')
    counts = distances_to_switch(data)
    lines.append('by substitutions from wild type: ' + ', '.join(
        f'{d}: {counts[d]}' for d in sorted(counts)))
    lines.append('')
    lines.append(f'the {len(shortest_paths(WILD_TYPE, SWITCHED))} shortest paths '
                 f'{WILD_TYPE} -> {SWITCHED}, lowest step fitness on '
                 f'the better toxin at that step:')
    for path in shortest_paths(WILD_TYPE, SWITCHED):
        floor = path_floor(data, path)
        shown = 'unmeasured step' if floor is None else f'{floor:.2f}'
        lines.append(f'  {" > ".join(path)}   {shown}')
    return lines


def main(argv=None):
    """ :return: 0 on success. """
    del argv
    try:
        data = load()
    except FileNotFoundError as error:
        print(error)
        return 1
    print('\n'.join(report(data)))
    print('\nThis is re-specification of an existing interface between recent '
          'paralogs.\nIt does not measure the cost of a first interface.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
