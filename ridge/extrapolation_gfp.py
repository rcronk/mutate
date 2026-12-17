""" extrapolation_gfp.py - the independence step on a whole protein, 20 states.

extrapolation.py (four sites) and extrapolation_scaling.py (sixteen two-state
sites in an antibody) checked the mutate-and-extrapolate method on complete
landscapes. Both are small, and neither is a whole folded protein with all
twenty amino acids in play. No complete landscape of that kind exists, but
Sarkisyan et al. (2016) measured the fluorescence of about 50,000 variants of
green fluorescent protein (238 residues) carrying 1 to 15 random amino-acid
changes each, spread over the whole protein. That is a sample, not a complete
landscape, so the truth is known only for the variants measured.

The check: call each single mutation tolerated or not from its own measurement.
Independence then predicts a variant with several mutations works exactly when
every one of its mutations is tolerated alone. For every multi-mutant whose
single mutations were all measured, that prediction is compared with what the
variant actually did, grouped by how many mutations it carries.

  - OBSERVED: fraction of those variants that are functional.
  - PREDICTED: fraction whose mutations are all tolerated singly.
  - BROKEN: of the variants predicted to work, the fraction that do not.
  - RESCUED: of the variants predicted to fail, the fraction that work.

A second, small check mirrors Axe's jointly randomised clusters: a variant with
four mutations is predicted from two measured double mutants (its first two and
last two mutations by position) instead of from four singles.

Limits, stated: mutations are the ones error-prone PCR makes (mostly one DNA
letter), not all nineteen alternatives; most variants were seen with a single
barcode, so individual calls are noisy (MIN_BARCODES repeats the check on the
better-measured singles); one protein; the function is fluorescence, and the
starting point is the wild type, not a weakened variant as in Axe (2004).
Variants containing a stop codon are left out.
"""

import collections
import gzip
import os
import sys

from ridge import fetch_restricted

DATA = os.path.join(os.path.dirname(__file__), 'data', 'sarkisyan2016_gfp.tsv.gz')
# Log10 brightness. The wild type is 3.72 and dead variants sit near 1.3; the
# distribution is bimodal with almost nothing between 2.0 and 3.0.
BARS = ((2.5, 'above the dead cluster'),
        (3.0, 'in the bright cluster'),
        (3.5, 'close to wild type'))
MIN_BARCODES = (1, 5)
POOLED = 9  # Variants with this many mutations or more are reported together.

Row = collections.namedtuple('Row', 'count observed predicted broken rescued')


def load(path=DATA):
    """ :return: Dict from frozenset of mutations to (barcodes, brightness). """
    data = {}
    with gzip.open(fetch_restricted.require(path), 'rt', encoding='utf-8') as handle:
        next(handle)
        for line in handle:
            mutations, barcodes, brightness = line.rstrip('\n').split('\t')
            if '*' in mutations:
                continue
            key = frozenset(mutations.split(':')) if mutations else frozenset()
            data[key] = (int(barcodes), float(brightness))
    return data


def single_calls(data, threshold, min_barcodes=1):
    """ :return: Dict from mutation to True if tolerated when measured alone. """
    calls = {}
    for variant, (barcodes, brightness) in data.items():
        if len(variant) == 1 and barcodes >= min_barcodes:
            calls[next(iter(variant))] = brightness >= threshold
    return calls


def by_mutation_count(data, threshold, *, min_barcodes=1, pooled=POOLED):
    """ :return: Dict from number of mutations to a Row.

    Only variants whose every mutation has a single-mutant call are counted.
    """
    calls = single_calls(data, threshold, min_barcodes)
    tallies = collections.defaultdict(lambda: [0, 0, 0, 0, 0])
    for variant, (_, brightness) in data.items():
        if len(variant) < 2 or any(mutation not in calls for mutation in variant):
            continue
        predicted = all(calls[mutation] for mutation in variant)
        observed = brightness >= threshold
        tally = tallies[min(len(variant), pooled)]
        tally[0] += 1
        tally[1] += observed
        tally[2] += predicted
        tally[3] += predicted and not observed
        tally[4] += observed and not predicted
    return {count: _row(*tally) for count, tally in sorted(tallies.items())}


def _row(total, observed, predicted, broken, rescued):
    """ :return: Row of fractions from the raw tallies for one mutation count. """
    return Row(total, observed / total, predicted / total,
               broken / predicted if predicted else 0.0,
               rescued / (total - predicted) if total > predicted else 0.0)


def _position(mutation):
    """ :return: Residue index of a mutation written like SA108D. """
    return int(mutation[2:-1])


def from_doubles(data, threshold):
    """ :return: (count, observed fraction, predicted fraction) for 4-mutants.

    A variant with four mutations counts when its first two and its last two
    mutations (by position) were each measured as a double mutant. It is
    predicted to work when both doubles work.
    """
    total = observed = predicted = 0
    for variant, (_, brightness) in data.items():
        if len(variant) != 4:
            continue
        ordered = sorted(variant, key=_position)
        halves = frozenset(ordered[:2]), frozenset(ordered[2:])
        if all(half in data for half in halves):
            total += 1
            observed += brightness >= threshold
            predicted += all(data[half][1] >= threshold for half in halves)
    return total, observed / total, predicted / total


def main():
    """ Prints predicted against observed survival by number of mutations. """
    data = load()
    print('Independence against measurement, green fluorescent protein.')
    print(f'{len(data)} variants without stop codons. Wild-type brightness '
          f'{data[frozenset()][1]:.2f} (log10).')
    print('over = predicted / observed. Above 1, independence overcounts.')
    for threshold, label in BARS:
        for min_barcodes in MIN_BARCODES:
            calls = single_calls(data, threshold, min_barcodes)
            tolerated = sum(calls.values()) / len(calls)
            print()
            print(f'Functional = brightness >= {threshold} ({label}); single mutants '
                  f'with >= {min_barcodes} barcode(s):')
            print(f'  {len(calls)} single mutants, {tolerated:.1%} tolerated')
            print('  mutations  variants  observed  predicted   over   broken  rescued')
            rows = by_mutation_count(data, threshold, min_barcodes=min_barcodes)
            for count, row in rows.items():
                name = f'{count}+' if count == POOLED else f'{count} '
                over = row.predicted / row.observed if row.observed else float('inf')
                print(f'  {name:>9}  {row.count:8d}  {row.observed:8.1%}  '
                      f'{row.predicted:9.1%}  {over:5.2f}x  {row.broken:6.1%}  '
                      f'{row.rescued:7.1%}')
    print()
    print('Four mutations predicted from two measured double mutants:')
    for threshold, label in BARS:
        total, observed, predicted = from_doubles(data, threshold)
        print(f'  bar {threshold} ({label}): {total} variants, observed {observed:.1%}, '
              f'predicted {predicted:.1%}, over {predicted / observed:.2f}x')
    return 0


if __name__ == '__main__':
    sys.exit(main())
