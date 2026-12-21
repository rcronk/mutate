""" scale.py - specific fits at the scale of a real small cell.

Scale. Kuehner et al. 2009, Science 326:1235 (doi 10.1126/science.1176343), a screen of
Mycoplasma pneumoniae, one of the smallest self-replicating bacteria: "62 homomultimeric and
116 heteromultimeric soluble protein complexes"; the authors estimate "some 200 molecular
machines". Every complex needs at least one specific fit, so at least 178 fits. That is a
floor: large complexes need many, and membrane proteins were not screened. The screen's
pairwise data were cut at "more than 80%" accuracy, and no reanalysis of it was found or
read. It is a modern, reduced parasite, not a first cell. The flagellum figure is at least
23 fits (24 shared genes, joined as one object; only the count from Liu and Ochman 2007).

Fit. Bits per fit d = -log2 of the fraction of variants that bind a CHOSEN partner, from
binderdensity.py: 19.9, 26.6 or 33.2 bits (preprint; fold, positions and readout supplied,
so these are generous to chance). Nothing here measures the extra cost of not binding the
wrong partners, or of the precise geometry a moving machine needs.

The one unknown. g = the largest number of fits that must appear together before anything
is useful. The n fits are then n/g steps of g*d bits each, log2 cost about g*d + log2(n/g),
against 2^130 trials (threshold.py). With no useful intermediates g = n and the cost is n*d.

The result cuts both ways. Scale enters through g. If intermediates are small, going from
23 fits to 178 adds only about 3 bits, because steps add trials, not bits. If there are
none, the cost is n*d and scale is everything. This module does not say which.

Run: python3 -m bitrate.scale
"""

import math
import sys

from bitrate import threshold

FITS = (('flagellum core, at least', 23),
        ('small bacterium, soluble complexes, at least', 178))
BITS_PER_FIT = (19.9, 26.6, 33.2)


def limit_bits():
    """ log2 of the trials available. """
    return threshold.jump_limit(threshold.CELLS_EVER[0])


def cost_bits(fits, bits_per_fit, group):
    """ log2 trials to cover `fits` when `group` of them must appear together. """
    return group * bits_per_fit + math.log2(math.ceil(fits / group))


def largest_group(fits, bits_per_fit, limit):
    """ Largest group size whose whole chain fits inside `limit` bits (0 if none). """
    return max((g for g in range(1, fits + 1) if cost_bits(fits, bits_per_fit, g) <= limit),
               default=0)


def all_at_once_bits(fits, bits_per_fit):
    """ Cost with no useful intermediate. """
    return fits * bits_per_fit


def main():
    """ Print both ends and the threshold between them. """
    out = sys.stdout
    limit = limit_bits()
    out.write(f'Trials available: 2^{limit:.0f}\n')
    for name, fits in FITS:
        out.write(f'\n{name} {fits} fits\n')
        out.write('  bits/fit   no intermediates   largest group that may be required\n')
        for bits in BITS_PER_FIT:
            out.write(f'  {bits:>7}   {all_at_once_bits(fits, bits):>11,.0f} bits   '
                      f'{largest_group(fits, bits, limit)}\n')
    out.write('\nWhether intermediates that small exist is not answered here.\n')


if __name__ == '__main__':
    main()
