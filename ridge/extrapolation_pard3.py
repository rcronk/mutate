""" extrapolation_pard3.py - the independence test on an interface, three sites.

Section 9 of PREREGISTRATION_extrapolation.md, fixed before this was run:

  - functional = `W_ParE3` at least 0.2 (primary) or 0.6 (secondary) of wild type;
  - a variant with two or three substitutions is predicted functional when every
    substitution is functional alone; only variants whose singles were all
    measured are counted;
  - over = predicted / observed functional fraction, by number of substitutions;
  - prediction P3: over at three substitutions is at least 2.0, its 95%
    interval excludes 1, and over at three exceeds over at two.

Wild type DKE has `W_ParE3` = 1.0, so the bars are absolute fitness. The three
sites are the authors' coevolution-chosen specificity determinants, not a
random subset, and three sites cannot show how the overcount grows with the
number of mutations. The table must be fetched first:

    python3 -m ridge.fetch_restricted
"""

import sys

from ridge import extrapolation_gfp, extrapolation_multimutant, respecify

BARS = ((0.2, 'at least 0.2 of wild type'), (0.6, 'at least 0.6 of wild type'))
TOXIN = 0  # index of ParE3, the cognate toxin


def as_mutations(fitness):
    """ :return: Dict from frozenset of mutation names to (1, fitness).

    A mutation is wild-type residue, site 1-3, new residue, as in `D1I`. The
    count slot is 1 because this table has no barcode counts.
    """
    data = {}
    for variant, weights in fitness.items():
        key = frozenset(f'{wt}{site + 1}{new}' for site, (wt, new) in
                        enumerate(zip(respecify.WILD_TYPE, variant)) if wt != new)
        data[key] = (1, weights[TOXIN])
    return data


def _show(interval):
    """ :return: An Interval as text. """
    if interval.over is None:
        return 'none work'
    return f'{interval.over:5.2f}x ({interval.low:.2f}-{interval.high:.2f})'


def verdict(intervals):
    """ :return: 'replicates' or 'does not replicate' for prediction P3. """
    two, three = intervals.get(2), intervals.get(3)
    if not two or not three or three.over is None:
        return 'does not replicate'
    passed = three.over >= 2.0 and three.low > 1.0 and (two.over is not None
                                                        and three.over > two.over)
    return 'replicates' if passed else 'does not replicate'


def exploratory_counts(fitness, bar=0.5):
    """ :return: Dict from substitutions-from-wild-type to ParE2-functional count. """
    counts = {}
    for variant, weights in fitness.items():
        if weights[1] >= bar:
            distance = respecify.distance(respecify.WILD_TYPE, variant)
            counts[distance] = counts.get(distance, 0) + 1
    return dict(sorted(counts.items()))


def multiplicative_rows(data, cutoff):
    """ :return: Dict from substitutions to (variants, observed, predicted) fractions.

    EXPLORATORY, added after the preregistered result was seen. A variant is
    predicted functional when the PRODUCT of its singles' fitness is at least
    the bar, which allows small single losses to add up. If this matches the
    observations, the threshold rule's overcount was accumulation of small
    losses; if it does not, the singles do not combine multiplicatively.
    """
    calls = {next(iter(v)): w for v, (_, w) in data.items() if len(v) == 1}
    tally = {}
    for variant, (_, fit) in data.items():
        if len(variant) < 2 or any(m not in calls for m in variant):
            continue
        product = 1.0
        for mutation in variant:
            product *= calls[mutation]
        row = tally.setdefault(len(variant), [0, 0, 0])
        row[0] += 1
        row[1] += fit >= cutoff
        row[2] += product >= cutoff
    return {count: (n, seen / n, guess / n) for count, (n, seen, guess) in sorted(tally.items())}


def main(resamples=extrapolation_multimutant.RESAMPLES):
    """ :return: 0 on success, 1 if the table is not fetched. """
    try:
        fitness = respecify.load()
    except FileNotFoundError as error:
        print(error)
        return 1
    data = as_mutations(fitness)
    print('Independence against measurement, ParD3 on its cognate toxin ParE3, three sites.')
    print('over = predicted / observed functional fraction. Above 1 is an overcount.')
    results = []
    for index, (cutoff, label) in enumerate(BARS):
        rows = extrapolation_gfp.by_mutation_count(data, cutoff)
        intervals = extrapolation_multimutant.bootstrap(data, cutoff, resamples=resamples)
        calls = extrapolation_gfp.single_calls(data, cutoff)
        print(f'\n{label}; {len(calls)} single substitutions, '
              f'{sum(calls.values()) / len(calls):.1%} tolerated')
        print('  substitutions  variants  observed  predicted   over (95% interval)')
        for count, row in rows.items():
            print(f'  {count:13d}  {row.count:8d}  {row.observed:8.1%}  '
                  f'{row.predicted:9.1%}   {_show(intervals[count])}')
        if index == 0:
            results.append(intervals)
    print(f'\nP3, primary bar: {verdict(results[0])}')
    print('\nExploratory, added after seeing the above: product of the singles instead of')
    print('"every single functional". substitutions, variants, observed, predicted:')
    for cutoff, _ in BARS:
        for count, (n, seen, guess) in multiplicative_rows(data, cutoff).items():
            print(f'  bar {cutoff}: {count}  {n:5d}  {seen:6.1%}  {guess:6.1%}')
    print('\nExploratory: ParE2-functional (>= 0.5) variants by substitutions from wild type:')
    print(f'  {exploratory_counts(fitness)}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
