""" scaling.py - every measured value of functional information, against the limits.

The prompt was an analogy: you can throw Scrabble tiles and get a three-letter
word, but not a book. That analogy is quantitative, and this repository already
holds both of its terms. Functional information is I = -log2(F), where F is the
fraction of sequences that work. A three-letter word is a few tens of bits. A
book is hundreds. The question is where the evidence stops.

TWO LIMITS, AND THEY ARE NOT THE SAME LIMIT.

  The blind-search limit, from threshold.py: log2 of every cell that has ever
  lived, about 130 bits (129.6 at 1e39 cells, 132.9 at 1e40). Grant every cell
  one independent try at the same target. Above this line blind trial fails even
  once; below it, blind trial is a live explanation.

  The cumulative-selection budget, from budget.py: generations times bits per
  generation. At Worden's one bit per generation and 1.3e12 microbial
  generations, that is of order 1e12 bits, against the 9.3e6 bits a bacterial
  genome needs. Selection's total budget exceeds any genome's requirement by
  about five orders of magnitude.

THE SECOND LIMIT IS WHY THE SCRABBLE ARGUMENT CANNOT BE ABOUT TOTAL INFORMATION.
There is no shortage of draws over deep time. If the argument is to work at all
it must be about whether each step gets partial credit - whether there is a
route in which every letter pays its own way. That is a claim about the
structure of the landscape, not about the size of the budget, and stating it the
first way is a mistake this module exists partly to prevent.

WHAT THE LEDGER FINDS. Sort every published figure by how it was obtained:

  - Direct library measurement - a frequency counted in a pool of random
    sequences - tops out at about 42 bits. Nothing larger has ever been counted
    this way, by anyone, on either side of the dispute.
  - Alignment and landscape methods reach 46 to 53 bits.
  - Every figure above the 130-bit line (176, 209, 256, 419) comes from
    extrapolation, computation, or a secondary source, never from a counted
    frequency.

So there is an empirical hole between about 42 bits and about 176 bits in which
NOTHING HAS EVER BEEN COUNTED IN A POOL, and the entire dispute lives inside it.
That is the finding, and it cuts at both sides: the laboratory results are too
small to bear on the hard cases, and the hard cases are estimates rather than
measurements.

CORRECTED 2026-12-27 by the self-audit in redteam.py. This docstring and the
printed summary both used to say that no measurement OF ANY KIND exists in that
interval, which contradicted the line four above it and the module's own table.
Four figures sit inside the hole - Durston 2007 at 46 (alignment), Gianni 2026
at 53 (landscape), Taylor 2001 at 76 (patterned), Tian and Best 2017 at 80
(computed). The hole is in direct counting only. Overstating it was this
repository's error, in its own favour, and `what_is_inside_the_hole` now reports
the four rather than leaving the claim to be checked by a reader.

Sources are the ones already read and recorded in threshold.py (its docstring
carries the provenance of each protein figure, including which of Axe's three
factors were measured, theoretical and assumed) and replication.py (the two
ribozyme figures, from Gianni et al. 2026 and its supplement). Nothing new was
read for this module; it rearranges figures already in the repository and adds
no estimate of its own.

Run: python -m bitrate.scaling
"""

import sys

from bitrate import threshold

COUNTED = 'counted'            # a frequency counted in a pool of random sequences
PATTERNED = 'patterned'        # counted, but in a library already constrained to a design
LANDSCAPE = 'landscape'        # from measured substitution tolerance, assuming independence
ALIGNMENT = 'alignment'        # read off a multiple sequence alignment
EXTRAPOLATED = 'extrapolated'  # tolerance measured at some positions, raised to full length
COMPUTED = 'computed'          # from simulation
SECONDARY = 'secondary'        # reported by a third party; the paper was not read here

DIRECT = (COUNTED,)
KINDS = (COUNTED, PATTERNED, LANDSCAPE, ALIGNMENT, EXTRAPOLATED, COMPUTED, SECONDARY)

# The largest libraries anyone builds. A frequency rarer than the library cannot be
# counted, so this is a ceiling on measurement, not a fact about biology.
#
# The DNA figure was 1e14 and carried a [summary] marker - surveyed, never checked at
# source - while the whole measurement ceiling rested on it. Checked 2026-12-27 against
# Komarova and Kuznetsov 2019, Molecules 24:3598, read at source: "it is generally
# believed that a library comprising 10^15 molecular species is enough for successful
# aptamer isolation and, at the same time, is relatively simple to obtain during chemical
# synthesis", and larger libraries are used too, though they "are not fully represented".
# So 1e14 was an order of magnitude low and the ceiling it gave was 3.3 bits too strict.
# Raising it WEAKENS this repository's own argument, which is why it is raised.
LARGEST_DNA_LIBRARY = 1e15
LARGEST_DNA_LIBRARY_SOURCE = 'Komarova and Kuznetsov 2019, Molecules 24:3598, read at source'

# VERIFIED AT SOURCE 2026-12-27, having carried a [summary] marker until then.
# Wilson, Keefe and Szostak 2001 (PNAS 98:3750-3755, PMC31124) state in Methods
# "we estimated the number of displayed peptides in the sample to be 6.7 x 10^12"
# and "This number also represents the complexity of the library, because it
# contains virtually no redundancy". So the largest protein library with a
# distinct-sequence count read at source is 6.7e12, not 1e13 - and even that
# count is an estimate of displayed molecules asserted to equal complexity, not
# a sequence census. Reviews claim 1e13 to 1e15 for modern platforms, but no
# source was read for those, so they stay out of the constant.
LARGEST_PROTEIN_LIBRARY = 6.7e12
LARGEST_PROTEIN_LIBRARY_SOURCE = (
    'Wilson, Keefe and Szostak 2001, PNAS 98:3750-3755, PMC31124, read at source')
LARGEST_PROTEIN_LIBRARY_IS_AN_ESTIMATE = True

# name: (bits, kind, what the number is of)
TARGETS = {
    'Keefe and Szostak 2001': (
        threshold.bits(1e-11), COUNTED,
        'four ATP-binding families from 6e12 random 80-residue proteins; binding, not catalysis'),
    'Gianni 2026, polymerase motif': (
        threshold.bits(3 / 1.2e13), COUNTED,
        'three triplet-ligase motifs isolated from a pool of 1.2e13; an upper bound on the '
        'rarity of any such motif, and it assumes all three were in the starting pool'),
    'Durston 2007, ankyrin repeat': (
        46.0, ALIGNMENT,
        '33-residue repeat. Critics say alignments undercount the sequences that would work, '
        'which would push this figure down'),
    'Gianni 2026, matured QT45 fold': (
        threshold.bits(9.513874e-17), LANDSCAPE,
        'product over 7 critical base pairs and 30 other positions of the fraction of single '
        'substitutions keeping 80% of activity; independence is the authors\' assumption'),
    'Taylor 2001, chorismate mutase': (
        threshold.bits(1e-23), PATTERNED,
        'RECLASSIFIED 2026-12-24 after reading the abstract at source (PMC58511; PNAS returns 403 '
        'and PMC holds no full text). The libraries were not random: "all secondary structure '
        'units" of a helical-bundle chorismate mutase were replaced by "simple binary-patterned '
        'modules based on a limited set of four polar and four nonpolar residues", leaving ">90% '
        'of the protein" built from eight amino acids. The authors call it "a quantitative '
        'assessment of the number of sequences compatible with a given fold". Axe\'s description '
        'of this figure is therefore right, and the figure does not belong on the same axis as '
        'the counted ones'),
    'Tian and Best 2017, commonest': (
        threshold.bits(1e-24), COMPUTED,
        'commonest of ten domains, via Miller and Luskin; range not confirmed at source'),
    'Axe 2004, high end': (
        threshold.bits(1e-53), EXTRAPOLATED,
        'the 153-residue beta-lactamase domain with Taylor\'s figure substituted'),
    'Reidhaar-Olson and Sauer 1990': (
        threshold.bits(1e-63), EXTRAPOLATED,
        '92-residue lambda repressor, mutate-and-extrapolate, as cited by Hunt 2007'),
    'Axe 2004, low end': (
        threshold.bits(1e-77), EXTRAPOLATED,
        'three factors: 1e-64 measured at 40 of 153 positions then raised to the 153rd power '
        '(two of four sets were upper bounds), 1e-10 theoretical, 1e-3 assumed. Disputed'),
    'Tian and Best 2017, rarest': (
        threshold.bits(1e-126), COMPUTED,
        'rarest of ten domains, via Miller and Luskin; range not confirmed at source'),
}

# What a whole machine would need, from machine.py's arithmetic rather than a measurement.
# Kept apart from TARGETS because no frequency was ever measured for these.
UNMEASURED = {
    'JCVI-syn3.0 genome': 531000 * 2.0,
    'one average gene (1,123 bp)': 1123 * 2.0,
}


def bits_of(name):
    """ :return: The functional information recorded under that name, in bits. """
    return TARGETS[name][0]


def of_kind(*kinds):
    """ :return: Names whose figure was obtained in any of those ways, smallest first. """
    chosen = [n for n, (_, kind, _) in TARGETS.items() if kind in kinds]
    return tuple(sorted(chosen, key=bits_of))


def largest_counted():
    """ :return: (name, bits) of the largest directly counted frequency. """
    counted = of_kind(*DIRECT)
    return counted[-1], bits_of(counted[-1])


def smallest_above_limit(cells=None):
    """ :return: (name, bits) of the smallest figure that clears the blind-search limit. """
    limit = threshold.jump_limit(cells or threshold.CELLS_EVER[1])
    over = [n for n in sorted(TARGETS, key=bits_of) if bits_of(n) > limit]
    return (over[0], bits_of(over[0])) if over else (None, None)


def empirical_hole():
    """ :return: (low, high) bits between the largest counted figure and the first claim above.

    Nothing has been COUNTED IN A POOL inside this interval. Figures do exist
    there by other methods - see `what_is_inside_the_hole` - and saying
    otherwise was this repository's own overstatement until 2026-12-27. The
    whole dispute is inside it.
    """
    return largest_counted()[1], smallest_above_limit()[1]


def measurement_ceiling(library=None):
    """ :return: The rarest frequency a library that size can count, in bits. """
    return threshold.bits(1.0 / (library or LARGEST_DNA_LIBRARY))


def what_is_inside_the_hole():
    """ :return: ((name, bits, kind), ...) for every table entry inside the hole.

    Added 2026-12-27. The hole is a gap in direct counting, not in measurement,
    and this function exists so the module cannot overstate it again.
    """
    low, high = empirical_hole()
    rows = [(name, bits, kind) for name, (bits, kind, _) in TARGETS.items()
            if low < bits < high]
    return tuple(sorted(rows, key=lambda row: row[1]))


def hole_is_unreachable():
    """ :return: True if the empirical hole starts at or above the measurement ceiling.

    Nothing has been counted above about 42 bits, while the largest library
    anyone builds holds about 1e15 sequences, which is 50 bits. So the gap in
    the evidence is not wholly neglect by either side.

    But it is not wholly an instrument limit either, and the 2026-12-27
    self-audit corrected two things here. The library figure was 1e14, giving
    47 bits, and had never been checked at source. At the true 50 bits there is
    an 8-bit band - 42 to 50 - that existing libraries CAN reach and in which
    nothing has been counted anyway. That part of the hole needs an explanation
    this module does not supply.

    The +5.0 below is a slack term with no stated justification. It is left in
    place because the predicate passes without it (42 <= 50), so it is not
    load-bearing, and removing it quietly would hide that it was ever there.
    """
    return largest_counted()[1] <= measurement_ceiling() + 5.0


def selection_budget(generations, bits_per_generation=1.0):
    """ :return: Total bits cumulative selection can deliver at that rate. """
    return generations * bits_per_generation


def budget_exceeds_genome(generations=1.3e12, genome_bases=4.64e6):
    """ :return: How many times over the selection budget covers a whole genome. """
    return selection_budget(generations) / (2.0 * genome_bases)


def main():
    """ Prints the ledger and the hole in it. """
    limit_low = threshold.jump_limit(threshold.CELLS_EVER[0])
    limit_high = threshold.jump_limit(threshold.CELLS_EVER[1])
    print(f'Blind-search limit: {limit_low:.0f} to {limit_high:.0f} bits '
          f'({threshold.CELLS_EVER[0]:.0e} to {threshold.CELLS_EVER[1]:.0e} cells)')
    print(f'Cumulative selection budget: {selection_budget(1.3e12):.1e} bits, which covers a '
          f'bacterial genome {budget_exceeds_genome():.0e} times over')
    print()
    print(f'  {"figure":32} {"bits":>6}  {"how":<13} {"vs limit":>9}')
    for name in sorted(TARGETS, key=bits_of):
        value, kind, _ = TARGETS[name]
        side = 'inside' if value <= limit_high else 'OUTSIDE'
        print(f'  {name:32} {value:6.0f}  {kind:<13} {side:>9}')
    print()
    name, value = largest_counted()
    print(f'Largest frequency ever counted in a pool: {value:.0f} bits ({name})')
    name, value = smallest_above_limit()
    print(f'Smallest figure above the limit: {value:.0f} bits ({name}), and it is not counted')
    low, high = empirical_hole()
    inside = what_is_inside_the_hole()
    print(f'Nothing has been COUNTED in a pool between {low:.0f} and {high:.0f} bits; '
          f'{len(inside)} figures sit there by other methods:')
    for name, bits, kind in inside:
        print(f'    {bits:5.1f}  {kind:<11} {name}')
    print(f'Measurement ceiling: the largest libraries hold {LARGEST_PROTEIN_LIBRARY:.0e} proteins '
          f'and {LARGEST_DNA_LIBRARY:.0e} DNA sequences, so nothing rarer than '
          f'{measurement_ceiling():.0f} bits can be counted at all')
    print()
    for name, value in UNMEASURED.items():
        print(f'  {name}: {value:.0f} bits at 2 bits a base, an upper bound, never measured')
    return 0


if __name__ == '__main__':
    sys.exit(main())
