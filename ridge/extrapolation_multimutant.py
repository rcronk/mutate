""" extrapolation_multimutant.py - the preregistered check on whole proteins.

Runs the independence test of extrapolation_gfp.py on the three further green
fluorescent proteins of Gonzalez Somermeyer et al. (2022), under the rules of
PREREGISTRATION_extrapolation.md, fixed before that data was opened:

  - functional = at least one fifth (primary) or at least 60% (secondary) of
    the wild-type brightness;
  - a multi-mutant is predicted functional when every one of its mutations is
    functional as a single mutant, and only multi-mutants whose singles were
    all measured are counted;
  - over = predicted / observed functional fraction, by number of mutations;
  - prediction P2: over is at least 2x at six mutations with a 95% interval
    excluding 1, and is higher at six mutations than at three.

avGFP (Sarkisyan et al. 2016) is included under the same bars for comparison.
It was analysed before the preregistration, so it is marked exploratory.

Intervals are a bootstrap over the multi-mutant variants: each resample redraws
them with replacement. The preregistration also called for redrawing the single
mutants; that was dropped (see its Section 8) because a variant with six
mutations survives such a draw only about 6% of the time, which leaves too few
to estimate anything. Noise in the single-mutant calls is instead shown by the
column restricted to single mutants seen five or more times.
"""

import collections
import gzip
import os
import random
import sys

from ridge import extrapolation_gfp, fetch_restricted

SOMERMEYER = os.path.join(os.path.dirname(__file__), 'data', 'somermeyer2022_gfps.tsv.gz')
BARS = ((0.2, 'at least one fifth of wild type'),
        (0.6, 'at least 60% of wild type'))
RESAMPLES = 1000
WELL_MEASURED = 5
REGISTERED = ('amacGFP', 'cgreGFP', 'ppluGFP')
EXPLORATORY = 'avGFP'

Interval = collections.namedtuple('Interval', 'over low high')


def load_somermeyer(path=SOMERMEYER):
    """ :return: Dict from protein to {frozenset of mutations: (replicates, brightness)}.

    Brightness is linear. Variants touching a stop codon are left out.
    """
    proteins = collections.defaultdict(dict)
    with gzip.open(fetch_restricted.require(path), 'rt', encoding='utf-8') as handle:
        next(handle)
        for line in handle:
            gene, mutations, replicates, brightness = line.rstrip('\n').split('\t')
            if '*' in mutations:
                continue
            key = frozenset(mutations.split(':')) if mutations else frozenset()
            proteins[gene][key] = (int(replicates), float(brightness))
    return dict(proteins)


def load_all():
    """ :return: Dict from protein name to its variants, brightness linear. """
    proteins = load_somermeyer()
    proteins[EXPLORATORY] = {variant: (barcodes, 10 ** brightness) for variant, (
        barcodes, brightness) in extrapolation_gfp.load().items()}
    return proteins


def _eligible(data, threshold):
    """ :return: List of (mutation count, observed, predicted) per counted variant. """
    calls = extrapolation_gfp.single_calls(data, threshold)
    variants = []
    for variant, (_, brightness) in data.items():
        if len(variant) >= 2 and all(mutation in calls for mutation in variant):
            variants.append((min(len(variant), extrapolation_gfp.POOLED),
                             brightness >= threshold,
                             all(calls[mutation] for mutation in variant)))
    return variants


def _tally(variants):
    """ :return: Dict from mutation count to [observed, predicted] totals. """
    tallies = collections.defaultdict(lambda: [0, 0])
    for count, observed, predicted in variants:
        tallies[count][0] += observed
        tallies[count][1] += predicted
    return tallies


def _over(tallies):
    """ :return: Dict from mutation count to predicted / observed (None if 0). """
    return {count: (predicted / observed if observed else None)
            for count, (observed, predicted) in tallies.items()}


def bootstrap(data, threshold, *, resamples=RESAMPLES, seed=0):
    """ :return: Dict from mutation count to an Interval (over, 2.5%, 97.5%). """
    rng = random.Random(seed)
    variants = _eligible(data, threshold)
    draws = collections.defaultdict(list)
    for _ in range(resamples):
        resample = rng.choices(variants, k=len(variants))
        for count, value in _over(_tally(resample)).items():
            if value is not None:
                draws[count].append(value)
    result = {}
    for count, value in sorted(_over(_tally(variants)).items()):
        ordered = sorted(draws[count]) or [float('nan')]
        result[count] = Interval(value, ordered[int(0.025 * (len(ordered) - 1))],
                                 ordered[int(0.975 * (len(ordered) - 1))])
    return result


def verdict(intervals):
    """ :return: 'replicates' or 'does not replicate' for prediction P2. """
    three, six = intervals.get(3), intervals.get(6)
    if not three or not six or six.over is None:
        return 'does not replicate'
    passed = six.over >= 2.0 and six.low > 1.0 and six.over > three.over
    return 'replicates' if passed else 'does not replicate'


def _show(interval):
    """ :return: An Interval as text. """
    if interval.over is None:
        return 'none work'
    return f'{interval.over:5.2f}x ({interval.low:.2f}-{interval.high:.2f})'


def _ratio(row):
    """ :return: predicted / observed of a Row as text, or n/a. """
    return f'{row.predicted / row.observed:.2f}x' if row and row.observed else 'n/a'


def _print_condition(name, data, fraction, label, resamples):
    """ Prints one protein under one bar; returns its intervals. """
    threshold = fraction * data[frozenset()][1]
    rows = extrapolation_gfp.by_mutation_count(data, threshold)
    strict = extrapolation_gfp.by_mutation_count(data, threshold, min_barcodes=WELL_MEASURED)
    intervals = bootstrap(data, threshold, resamples=resamples)
    calls = extrapolation_gfp.single_calls(data, threshold)
    print()
    print(f'{name}; {label}; {len(calls)} single mutants, '
          f'{sum(calls.values()) / len(calls):.1%} tolerated')
    print('  mutations  variants  observed  predicted   over (95% interval)   '
          f'over, singles seen {WELL_MEASURED}+ times')
    for count, row in rows.items():
        print(f'  {count:8d}{"+" if count == extrapolation_gfp.POOLED else " "}  '
              f'{row.count:8d}  {row.observed:8.1%}  {row.predicted:9.1%}   '
              f'{_show(intervals[count]):20}   {_ratio(strict.get(count))}')
    return intervals


def main(resamples=RESAMPLES):
    """ Prints every protein and bar, then the P2 verdicts. """
    proteins = load_all()
    print('Independence against measurement, whole fluorescent proteins.')
    print('over = predicted / observed functional fraction. Above 1 is an overcount.')
    verdicts = []
    for name in REGISTERED + (EXPLORATORY,):
        for index, (fraction, label) in enumerate(BARS):
            intervals = _print_condition(name, proteins[name], fraction, label, resamples)
            if index == 0:
                verdicts.append((name, intervals))
    print()
    print('P2, primary bar (over >= 2x at six mutations, interval excludes 1,')
    print('and higher at six than at three):')
    for name, intervals in verdicts:
        status = verdict(intervals) if name in REGISTERED else 'exploratory'
        print(f'  {name:8}  three: {intervals[3].over:.2f}x   six: {intervals[6].over:.2f}x '
              f'({intervals[6].low:.2f}-{intervals[6].high:.2f})   {status}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
