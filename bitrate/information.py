""" information.py - how many bits a genome holds about its environment.

The measure is functional information (Hazen and Szostak): I = -log2(F), where F
is the fraction of all possible sequences that function at least this well. It is
the same I = -log2(F) used in kaxis/biology.py, so numbers here are comparable.

The model genome is `length` two-state sites, and "function" is the number of
sites that match what the environment favours. A random genome matches half its
sites and holds about one bit (half of all sequences do as well). A genome that
matches every site is one sequence in 2**length, so it holds exactly `length`
bits. That makes the scale the intuitive one: a fully specified site is one bit.

Everything is exact integer arithmetic; nothing is approximated.
"""

import math


def tail_counts(length):
    """ :return: List t where t[m] is the number of sequences with >= m matches. """
    tails = [0] * (length + 2)
    for matches in range(length, -1, -1):
        tails[matches] = tails[matches + 1] + math.comb(length, matches)
    return tails[:length + 1]


class Scale:  # pylint: disable=too-few-public-methods
    """ Functional information for one genome length, with the table cached. """

    def __init__(self, length):
        self.length = length
        tails = tail_counts(length)
        self._bits = [length - math.log2(tail) for tail in tails]

    def bits(self, matches):
        """ :return: Functional information of a genome with `matches` matches.

        `matches` may be fractional (a population mean); the value is
        interpolated linearly between the two neighbouring exact values.
        """
        if matches <= 0:
            return self._bits[0]
        if matches >= self.length:
            return self._bits[self.length]
        low = int(matches)
        fraction = matches - low
        return self._bits[low] + fraction * (self._bits[low + 1] - self._bits[low])
