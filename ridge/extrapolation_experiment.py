""" extrapolation_experiment.py - the mutate-and-extrapolate method, checked.

Runs ridge/extrapolation.py on the three complete four-site landscapes and
prints the estimate beside the true count. See that module for the method and
its limits.

Run: python -m ridge.extrapolation_experiment
"""

import sys

from ridge import extrapolation, gb1, indirect_experiment, steroid, trpb

BARS = (0.1, 0.5, 1.0)


def results():
    """ :return: List of (landscape, bar, comparison dict). """
    rows = []
    lands = (('GB1 binding', gb1.load_gb1_landscape(indirect_experiment.GB1_DATA)),
             ('TrpB catalysis', trpb.load_trpb_landscape(indirect_experiment.TRPB_DATA)))
    for name, land in lands:
        for bar_fraction in BARS:
            rows.append((name, bar_fraction,
                         extrapolation.compare(land.values, land.wild_type, bar_fraction)))
    data = steroid.load_ancsr1(indirect_experiment.STEROID_DATA)
    called = {variant: float(variant in data.ere_active) for variant in data.ere.values}
    rows.append(('Steroid receptor (authors\' active call)', 1.0,
                 extrapolation.compare(called, data.ancestral_rh, 1.0)))
    return rows


def main():
    """ Prints estimate against truth. """
    print('Mutate-and-extrapolate against the true count, four sites.')
    print('"bar" is the fraction of the reference fitness that counts as functional.')
    print('Ratios below 1 mean the method UNDERCOUNTS functional sequences.')
    print()
    print(f'  {"landscape":40} {"bar":>4} {"true":>9} {"site by site":>14} {"in pairs":>14}')
    for name, bar_fraction, row in results():
        true = row['true']
        print(f'  {name:40} {bar_fraction:4.1f} {true:9.1e}'
              f' {row["site_by_site"] / true:13.2f}x {row["in_pairs"] / true:13.2f}x')
    return 0


if __name__ == '__main__':
    sys.exit(main())
