""" window.py - the blind-jump limit that applies to the flagellum.

threshold.py takes every cell that has ever lived (1e39 to 1e40, Crockford et
al. 2023) as the number of trials, giving a limit of about 130 to 133 bits. The
flagellum cannot use all of those trials. Selcuk et al. (2026, preprint, not
peer reviewed) infer it was already complete in the last bacterial common
ancestor, so only cells that lived before that ancestor count. This module
estimates how many that was.

Inputs, each from a source read at least in part:

  - START: life cannot predate the Moon-forming impact, 4.51 billion years ago
    (the maximum bound used by Moody et al. 2024, who date the last universal
    common ancestor to 4.2, interval 4.09 to 4.33).
  - END: the last bacterial common ancestor. Wang and Luo (2025) give 4.0 to
    3.5 billion years ago. A second study reported in search summaries gives
    4.5 to 4.3; it was not read, and 4.3 is used here as the early case because
    the early case in an earlier version of this module. It is dropped
    from the table because it predates the universal ancestor's central date,
    leaving no window; the cases below use the read source only.
  - RATE: modern gross primary production is about 250 Gt of carbon a year
    (Crockford et al. 2023, abstract). Lotem et al. (2025) find Archean
    productivity about 100-fold lower and cite earlier estimates of 1 to 3
    orders of magnitude lower.
  - CELLS PER GT: Crockford et al. give 1e11 to 1e12 Gt of carbon fixed in all
    and 1e39 to 1e40 cells, which is 1e28 cells per Gt. The paper's own
    conversion was not read (full text unavailable); this ratio is inferred
    here from the two ranges in its abstract.

The start of the window. Counting from the impact treats dividing cells as
present from the first moment, which they were not: selection on a flagellum
needs a cell that already divides. The earliest dated cell is the universal
ancestor, so the table is printed twice, once from the impact (the most
generous start) and once from that ancestor at 4.2. The cost of the later
start is about one bit, because the limit depends on the logarithm of the
time. What the later start leaves out is larger than what it removes:
everything a dividing cell needs had to arise in the 0.3 billion years or less
before it, and before there are cells this bookkeeping, which counts cells as
trials, does not apply at all.

What is assumed, and which way it leans. The whole window is given the
Archean rate, although the estimates are for a time roughly a billion years
later and the first biosphere, without photosynthesis of any kind, was probably
less productive still. Every cell is counted as a trial towards the flagellum,
though most lineages contribute nothing. Both lean towards a larger limit.
Deep dates carry wide uncertainty that the published intervals may understate.
"""

import collections
import math
import sys

from bitrate import machine, threshold

MOON_FORMING_IMPACT = 4.51
UNIVERSAL_ANCESTOR = 4.2
MODERN_GT_PER_YEAR = 250.0
CELLS_PER_GT = 1e28

Case = collections.namedtuple('Case', 'name ancestor reduction')

CASES = (Case('short window, low productivity', 4.0, 1000.0),
         Case('middle', 3.75, 100.0),
         Case('long window, high productivity', 3.5, 10.0))


def cells_before(ancestor, reduction, start=MOON_FORMING_IMPACT):
    """ :return: Cells that lived between start and the ancestor (ages in Gyr),

    with productivity lower than today's by the given factor.
    """
    years = (start - ancestor) * 1e9
    if years <= 0:
        raise ValueError('The ancestor must come after the start.')
    return years * MODERN_GT_PER_YEAR / reduction * CELLS_PER_GT


def _table(title, start):
    """ Prints the cases for one start of the window. """
    print(title)
    print('  case                              ancestor  rate     cells    limit  parts together')
    print('                                    (Gyr ago) (1/x)             (bits) ' +
          '  '.join(f'{bits:3d}b' for _, bits in machine.PART_BITS))
    for case in CASES:
        cells = cells_before(case.ancestor, case.reduction, start)
        limit = threshold.jump_limit(cells)
        fits = '  '.join(f'{machine.simultaneous_parts(limit, bits):4d}'
                         for _, bits in machine.PART_BITS)
        print(f'  {case.name:33} {case.ancestor:8.2f}  {case.reduction:5.0f}  '
              f'{cells:8.1e}  {limit:5.0f}  {fits}')
    print()


def main():
    """ Prints the limit for each case and what it does to the bookkeeping. """
    whole = threshold.jump_limit(threshold.CELLS_EVER[1])
    print(f'All cells ever: 1e{math.log10(threshold.CELLS_EVER[1]):.0f}, '
          f'limit {whole:.0f} bits.')
    print()
    for title, start in (('From the Moon-forming impact', MOON_FORMING_IMPACT),
                         ('From the universal ancestor, the first dated cell',
                          UNIVERSAL_ANCESTOR)):
        _table(f'{title} ({start} Gyr ago):', start)
    print()
    print('The window removes 5 to 16 bits from the limit and does not change how many')
    print('parts fit in one step under any of the rarity estimates.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
