""" levels.py - functional information at each level of biological organisation.

The prompt sharpened the Scrabble analogy: a book is not merely a long word. It
has character arcs, plots, correspondence to reality, models of other minds. The
levels are not the same kind of thing as the letters, and the specification at
each level is not the sum of the specifications below it.

That is a real claim and it can be put against the evidence, because for some
levels a frequency has actually been counted. This module lists every level where
anyone has counted one, in order, and marks where the counting stops.

WHAT IT FINDS, AND IT GOES AGAINST THE ARGUMENT THIS REPOSITORY IS TESTING.
Every level that has been measured is cheap, and the cheapest of all is the one
that looks most like a plot: regulation.

    turning transcription on        about 3 bits
    a random ORF with a phenotype   about 14 to 16 bits
    binding a small molecule        about 37 bits
    an interface to a given target  20 to 33 bits, where one was found at all
    a catalytic ribozyme motif      about 42 bits

Nothing above about 42 bits has ever been counted at any level (scaling.py:
the largest libraries hold about 1e14 sequences, which is 47 bits). So the
levels the analogy is really about - parts that must fit together, coordinated
regulation, a system that matches its environment - have no measured value at
all. Not a high one. None.

THE REASON IS STRUCTURAL, AND IT CUTS BOTH WAYS. Every assay in the list selects
for a function that produces a selectable phenotype in one step, inside a cell
that already works. There is no assay for "a system of coordinated parts",
because such a system produces no phenotype until it is already assembled, which
is the user's own point about the flagellum restated in experimental terms. So:

  - For the mainstream: the measured cheapness of promoters and random ORFs
    cannot be extended upward. Those are the levels an assay can reach, and the
    reason they are the only ones measured is that they are the only ones
    measurable.
  - For this repository's argument: the expensive levels are unmeasured, not
    measured-and-found-expensive. An unfalsified claim is not a confirmed one,
    and nothing here licenses a number for them.

HAS ANYONE BUILT AN ASSAY FOR A MULTI-PART FUNCTION? Asked directly, and the
answer is: one, and only for rewiring. Guet et al. 2002 built a combinatorial
library of gene networks in E. coli and read their logic behaviour, which is a
genuine multi-part assay - but the parts were "well-characterized genetic
elements", LacI, TetR and lambda CI with their promoters, and only the wiring
varied. Thirteen topologies among thirty sequenced networks, with the authors
noting that "connectivity of a network does not uniquely determine its
behavior". Their own evolutionary reading is rearrangement rather than
origination: such changes "may be achieved in evolution by natural combinatorial
mechanisms like transposition, recombination, or gene duplication". So the one
multi-part assay in existence presupposes the parts.

WHY NO ASSAY REACHES THE ORIGINATION CASE, in one line of arithmetic (mine, from
binderdensity.py's measured per-interface range of 20 to 33 bits, assuming the
interfaces are independent, which is not established). Two interfaces that must
appear together cost 40 to 66 bits; three cost 60 to 100. The largest library
anyone can build counts 47 bits. So a screen for two simultaneous interfaces is
already at the edge of possibility and one for three is past it. The assay does
not exist because its library cannot be built. That is a limit on what can be
known, and it is the same limit from both directions.

ONE PIECE OF EVIDENCE FOR SELECTION BIAS IN WHAT GETS MEASURED. In the one
systematic interface survey in this repository (binderdensity.py, 96 targets),
no binder was found for 42 of the 96 within 1e10 variants. Nearly half the
targets were already past the measurable range, and those are the ones that do
not become published density figures.

Sources, and how each was read:
  - Yona, Alm and Gore 2018, Nat Commun 9:1530 (PMC5906472), READ AT SOURCE.
    Forty random 103-base sequences put in place of the lac promoter, selected
    by growth on lactose. "10 +/- 5% were already active without any mutation
    (4/40)"; 57.5 +/- 8% gained activity from a single mutation inside the
    random sequence; evolved promoters reached wild-type expression; the
    activating mutations increase similarity to the -10 TATAAT and -35 TTGACA
    elements; and "these stepwise mutations show no signs of epistasis, as their
    contribution to the expression level is largely additive". Growth was the
    assay, so the provenance is REPRODUCTIVE in the sense of kaxis/provenance.py
    - one of very few such figures anywhere in this repository.
  - Taylor, Walter, Kast and Hilvert 2001, PNAS 98:10596, ABSTRACT ONLY at
    source (PMC58511 carries no full text; pnas.org returns 403). Enough to
    settle its classification: the libraries were binary-patterned, not random.
  - Guet, Elowitz, Hsing and Leibler 2002, Science 296:1466, READ AT SOURCE
    (publisher PDF via the authors' institute). Quoted above. Also recorded: the
    construction method introduced up to three mutations in some plasmids and
    "in at least three cases, this altered the behavior of the networks".
  - Hurt et al. 2003, PNAS 100:12271, on the infeasibility of randomising every
    contact of a three-finger protein at once: [summary] only. PMC carries the
    abstract alone and the publisher refuses this setup, so the figure quoted in
    search results is NOT used anywhere here. The arithmetic above is derived
    from this repository's own measured interface range instead.
  - Fuqua and Wagner 2026, Sci Adv 12(22):eaec2554 [summary]: 17,129 random
    sequences assayed, about 14.6% encoding a promoter against about 19.0% of
    91,866 genomic sequences. NOT read at source; recorded, not relied on.
  - Random-ORF screens [summary]: rescue from the MazF ribonuclease, about
    2,000 hits from about 1e8 random genes; antiphage protection, about 4,500
    from about 1e8 semi-random sequences. NOT read at source. The implied
    frequencies are about 2e-5 and 4.5e-5. Recorded as the order of magnitude
    only, and both screens select for one phenotype in a working cell.

Run: python -m bitrate.levels
"""

import sys

from bitrate import scaling, threshold

MEASURED = 'measured'
PARTS_GIVEN = 'assayed, but the parts were given'
NO_ASSAY = 'no assay exists'

# Measured interface costs, from binderdensity.py's 96-target survey.
INTERFACE_BITS = (19.9, 33.2)

# level: (bits, status, source and what the number is of)
LEVELS = (
    ('turning transcription on', 3.3, MEASURED,
     'Yona 2018, read at source: 4 of 40 random 103-base sequences were active promoters with no '
     'mutation at all, and a single mutation sufficed for most of the rest'),
    ('a random ORF with a selectable phenotype', 15.6, MEASURED,
     'MazF rescue, about 2,000 hits in about 1e8 random genes [summary]; the antiphage screen '
     'gives about 14.4 bits on the same basis'),
    ('an interface to a given target', 26.6, MEASURED,
     'binderdensity.py: 20 to 33 bits across 96 targets - but only for the 54 where a binder was '
     'found at all. For the other 42 none appeared in 1e10 variants'),
    ('binding a small molecule', 36.5, MEASURED,
     'Keefe and Szostak 2001: four ATP-binding families in 6e12 random 80-residue proteins'),
    ('a catalytic motif', 41.9, MEASURED,
     'Gianni 2026: three triplet-ligase motifs in a pool of 1.2e13'),
    ('rewiring parts that already work', None, PARTS_GIVEN,
     'Guet et al. 2002, read at source: a library of networks "composed of well-characterized '
     'genetic elements" - LacI, TetR, lambda CI and their promoters - in which only the '
     'connectivity varied. 13 topologies among 30 networks sequenced, with diverse logic '
     'behaviours, and "connectivity of a network does not uniquely determine its behavior". The '
     'closest thing to a multi-part assay that exists, and the parts are presupposed. The authors '
     'own evolutionary framing is rearrangement, not origination: such changes "may be achieved '
     'in evolution by natural combinatorial mechanisms like transposition, recombination, or '
     'gene duplication"'),
    ('parts that must fit together as a machine', None, NO_ASSAY,
     'machine.py multiplies part cost by part count, which assumes independence and is arithmetic '
     'rather than measurement. No frequency has been counted for an assembled multi-part function'),
    ('coordinated regulation of many genes', None, NO_ASSAY,
     'promoter assays measure whether transcription starts, not whether it starts at the right '
     'time in the right amount relative to other genes. Nothing counts the latter'),
    ('a system that matches its environment', None, NO_ASSAY,
     "the level the analogy is actually about. No assay produces a selectable phenotype for it, "
     'so no frequency exists to count'),
)


def simultaneous_interface_bits(parts):
    """ :return: (low, high) bits to specify that many interfaces at once.

    Mine, from binderdensity.py's measured per-interface range. Assumes the
    interfaces are independent, which is the same assumption machine.py makes and
    is not established; if they are not independent the figure could go either
    way.
    """
    return tuple(parts * each for each in INTERFACE_BITS)


def parts_beyond_measurement():
    """ :return: (at_high_cost, at_low_cost) parts whose joint interfaces pass the ceiling.

    This is why no multi-part assay exists, in one line. At the dear end of the
    measured interface range two simultaneous interfaces already exceed what the
    largest library can count; at the cheap end three do. A screen for a
    multi-part function cannot be built because its library cannot be built.
    """
    ceiling = scaling.measurement_ceiling()
    dear = next(n for n in range(1, 50) if n * INTERFACE_BITS[1] > ceiling)
    cheap = next(n for n in range(1, 50) if n * INTERFACE_BITS[0] > ceiling)
    return dear, cheap


def measured_levels():
    """ :return: The levels with a counted figure, cheapest first. """
    return tuple(row for row in LEVELS if row[2] == MEASURED)


def unmeasured_levels():
    """ :return: The levels where no assay exists. """
    return tuple(row for row in LEVELS if row[2] == NO_ASSAY)


def dearest_measured():
    """ :return: (level, bits) of the most expensive level anyone has counted. """
    rows = measured_levels()
    best = max(rows, key=lambda row: row[1])
    return best[0], best[1]


def all_measured_below_ceiling():
    """ :return: True if every counted level sits under the library ceiling.

    It does, and that is the finding: the levels are not ordered by difficulty,
    they are ordered by what an assay can reach.
    """
    ceiling = scaling.measurement_ceiling()
    return all(row[1] <= ceiling for row in measured_levels())


def cheapest_is_regulation():
    """ :return: True if the cheapest measured level is the regulatory one.

    Recorded because it is the single most counter-intuitive number here: the
    level that looks most like a plot is the one that costs almost nothing.
    """
    return measured_levels()[0][0] == 'turning transcription on'


def main():
    """ Prints the levels and where counting stops. """
    ceiling = scaling.measurement_ceiling()
    limit = threshold.jump_limit(threshold.CELLS_EVER[1])
    print(f'Measurement ceiling {ceiling:.0f} bits; blind-search limit {limit:.0f} bits')
    print()
    for level, value, status, _ in LEVELS:
        shown = f'{value:5.1f} bits' if value is not None else '    no number'
        print(f'  {level:44} {shown}   {status}')
    print()
    dear, cheap = parts_beyond_measurement()
    print(f'Simultaneous interfaces past the {scaling.measurement_ceiling():.0f}-bit ceiling: '
          f'{dear} at {INTERFACE_BITS[1]:.0f} bits each, {cheap} at {INTERFACE_BITS[0]:.0f} each')
    print()
    level, value = dearest_measured()
    print(f'Most expensive level ever counted: {value:.0f} bits ({level})')
    print(f'Every counted level is under the ceiling: {all_measured_below_ceiling()}')
    print(f'The cheapest measured level is regulation: {cheapest_is_regulation()}')
    print(f'Levels with no assay at all: {len(unmeasured_levels())} of {len(LEVELS)}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
