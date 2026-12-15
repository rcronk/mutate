""" machine.py - what blind trial can and cannot cover for a multi-part machine.

threshold.py asks whether one protein of a given rarity is within reach of
blind trial. A machine needs many proteins that also fit one another. This
module does the bookkeeping for that case, and nothing more: it adds bits.

If k parts are useless until all k are present, selection has nothing to act on
until then, so the k parts must be found by blind trial together and their bits
add. The largest blind jump life could have made is about 130 bits
(threshold.py), so the number of parts that can arrive together is

    simultaneous = floor(jump limit / bits per part)

and everything beyond that must be reached in steps, each of which is useful on
its own. The arithmetic therefore turns the question "could this machine arise
unguided?" into "does a chain of useful intermediates exist in which no step
needs more than `simultaneous` new parts?". The arithmetic cannot answer that
second question; only evidence about the particular machine can.

Inputs and where they come from:

  - Bits per part. Not measured for any flagellar protein. The published
    range for other proteins is used as scenarios (threshold.ESTIMATES): 37
    bits (Keefe and Szostak 2001, ATP binding, not catalysis), 76 bits (Taylor
    2001), 209 bits (Reidhaar-Olson and Sauer 1990) and 256 bits (Axe 2004).
  - Bits per interface, the extra cost of a part fitting its neighbours. No
    measured value is used. It is a stated assumption, shown at 0, 10 and 20
    bits, to show how the answer moves.
  - Parts. The flagellum: 24 genes found in all 41 flagellated species
    examined by Liu and Ochman (2007). That paper's evolutionary model is
    disputed; only its count of shared genes is used here.

A part reused from elsewhere in the cell does not cost its full bits again,
only whatever change makes it fit. How many flagellar parts were reused, and
from what, is disputed and is not assumed here.
"""

import math
import sys

from bitrate import threshold

FLAGELLUM_CORE_PARTS = 24
PART_BITS = (('Keefe and Szostak 2001', 37),
             ('Taylor 2001', 76),
             ('Reidhaar-Olson, Sauer 1990', 209),
             ('Axe 2004', 256))
INTERFACE_BITS = (0, 10, 20)


def all_at_once_bits(parts, part_bits, interface_bits=0):
    """ :return: Bits to find `parts` unrelated parts together by blind trial. """
    return parts * (part_bits + interface_bits)


def simultaneous_parts(limit_bits, part_bits, interface_bits=0):
    """ :return: Most parts blind trial can find together within `limit_bits`. """
    return int(limit_bits // (part_bits + interface_bits))


def fewest_steps(parts, per_step):
    """ :return: Fewest useful intermediate stages to assemble `parts`, or None.

    None means not even one part fits within the limit, so no stepwise path of
    new parts exists and every part would have to be reused from elsewhere.
    """
    if per_step < 1:
        return None
    return math.ceil(parts / per_step)


def main():
    """ Prints the bookkeeping for a 24-part machine. """
    limit = threshold.jump_limit(threshold.CELLS_EVER[1])
    parts = FLAGELLUM_CORE_PARTS
    print(f'Blind-trial limit: {limit:.0f} bits (1e40 cells, one try each).')
    print(f'Machine: {parts} parts that must fit one another.')
    print()
    print('  bits per part from          interface  all at once  parts that can   fewest useful')
    print('                              bits       (bits)       arrive together  stages needed')
    for name, part_bits in PART_BITS:
        for interface in INTERFACE_BITS:
            together = simultaneous_parts(limit, part_bits, interface)
            steps = fewest_steps(parts, together)
            print(f'  {name:27} {interface:9d}  {all_at_once_bits(parts, part_bits, interface):11d}'
                  f'  {together:15d}  {"none: reuse only" if steps is None else steps:>13}')
    print()
    print('Reading. All at once is out of reach under every scenario, by hundreds')
    print('to thousands of bits. Under the most generous figure, at most three')
    print('parts can arrive together, so at least eight separately useful stages')
    print('are needed. Under the mutate-and-extrapolate figures no new part fits')
    print('the limit at all, and every part would have to be reused from')
    print('something that already existed. Whether such stages or such reuse')
    print('existed is a question about the machine, not about this arithmetic.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
