""" tierra.py - the gradient audit, second system: what did Tierra's designer supply?

Slice 12. Slice 9 audited Avida, whose reward table is a designed gradient. Tierra
is the opposite case and the one the project's standing objection says is the fair
one: its author states that "the simulator never imposed any explicit selection on
the creatures", so reproduction and death are the only data path. This module asks
what that experiment did and did not hand in, reading Ray (1991) at source and
the critics who measured or reviewed it.

Four findings, each from a quoted sentence or a transcribed table, none from a
model of mine.

  1. THERE IS NO REWARD TABLE, AND THE SELECTION RULES ARE STILL DESIGNED. Fitness
     is reproduction. But the reaper queue promotes creatures that execute
     error-generating instructions toward death and the slicer power decides
     whether selection favours large, small or neither. Both are settings chosen
     by the experimenter, and Ray reports that the regime changes the outcome
     ("a constant slice size selects for small creatures"). So the objection that
     a tester leads the test is NOT answered by the absence of a reward table; it
     is moved to the reaper and slicer. This module does not claim that moves the
     result, only that Ray's own description says the rules are set.

  2. THE ANCESTOR IS HAND-WRITTEN AND ALREADY REPLICATES. The paper says it
     "starts with hand-crafted organisms already capable of replication". The run
     begins with one 80-instruction creature in 5-bit instructions, 400 bits of
     genome. Standish, who measured Tierran organisms, gives the density of a
     60-instruction organism as 32^-60, 300 bits, and says that sampling for it
     would need "many more samples than there are nanoseconds in the history of
     the universe". Against the blind-jump limit used throughout this project the
     ancestor sits far outside, so Tierra measures what happens AFTER a
     replicator exists. Ray's 1991 paper contains no run started from random code.

  3. THE LANGUAGE IS DESIGNED FOR EVOLVABILITY. Ray says the instruction set
     includes "special features incorporated to enhance its evolvability", and
     that real machine codes are "brittle", viable programs being "virtually zero"
     of the possible ones. Addressing by template was chosen to cure that. So the
     substitution tolerance of the substrate, which slice 8's work treats as a
     variable, was set by the designer here.

  4. NOTHING MEASURED EXCEEDED THE ANCESTOR. Standish computed a complexity (C2,
     in instructions, two-hop neutral network) for 26 archetype organisms from a
     6e9-instruction size-neutral run. The ancestor, 0080aaa, has the highest
     value in the table. His own words: "no increase in organismal complexity was
     observed, although organism size did increase". His estimate is, in his
     words, "clearly an underestimate", the phenotype definition matters a great
     deal, and it is one run, so this is a floor under one definition and not a
     law. It still means the one measurement of information in Tierran organisms
     found the designer's contribution at the top.

What this does NOT show. Tierra's authors never claimed it models biology, and
the critics (Taylor, Rennard) list reasons it is not a fair model of life: matter
is created "out of thin air", interactions are limited to what the language
enables. Ray also states that parasites, hyper-parasites and sociality emerged;
those are real results and appear in the quotes. They are rearrangements and
deletions of an existing copy procedure, not new functions: the first parasite
arose from one bit-flip that made a creature compute its size as 45. Computational
systems that DO start from random programs exist and are not examined here.

Run: python -m kaxis.tierra
"""

import math
import sys

BITS_PER_INSTRUCTION = math.log2(32)
JUMP_LIMIT_BITS = 130.0
ANCESTOR = '0080aaa'
ANCESTOR_LENGTH = 80
ANCESTOR_NOPS = 48

# (value or None, quote, where). Every quote was read in the source text.
PUBLISHED = {
    'hand_crafted': (None,
        'starts with hand-crafted organisms already capable of replication',
        'Ray 1991, Introduction'),
    'engineered_over': (None,
        'engineering over the early history of life to design complex evolvable '
        'organisms',
        'Ray 1991, Introduction'),
    'ancestor_function': (None,
        'No functionality was designed into the ancestor beyond the ability to '
        'self-replicate',
        'Ray 1991, The Tierran Ancestor'),
    'nops': (48,
        'Fourty-eight of the 80 instructions in the ancestor are no-operations',
        'Ray 1991, The Tierran Ancestor'),
    'evolvability': (None,
        'special features incorporated to enhance its evolvability',
        'Ray 1991, Discussion'),
    'brittle': (None,
        'the ratio of viable programs to possible programs is virtually zero',
        'Ray 1991, Tierran Language (on real machine codes)'),
    'no_selection': (None,
        'the simulator never imposed any explicit selection on the creatures',
        'Ray 1991, Emergence'),
    'slicer': (None,
        'A constant slice size selects for small creatures',
        'Ray 1991, Time Sharing'),
    'reaper': (None,
        'algorithms which are fundamentally flawed to rise to the top of the '
        'queue and die',
        'Ray 1991, Mortality'),
    'no_random_start': (None,
        'inoculating the soup of 60,000 instructions with a single individual of '
        'the 80 instruction ancestral genotype',
        'Ray 1991, Results'),
    'standish_density': (60,
        'an organism having complexity of 60 instructions (300 bits)',
        'Standish 2002, section 3'),
    'standish_none': (None,
        'no increase in organismal complexity was observed, although organism '
        'size did increase through the run',
        'Standish 2002, abstract'),
    'standish_floor': (None,
        'clearly an underestimate of the amount of complexity',
        'Standish 2002, section 3'),
    'standish_ceiling': (None,
        'neither Tierra nor Avida exhibit open-ended evolution',
        'Standish 2002, section 5'),
    'taylor_thin_air': (None,
        'organisms could create copies of themselves "out of thin air,"',
        'Taylor 2014 (author preprint), Nature of the Ecosystem'),
    'taylor_stasis': (None,
        'each particular run of the system would eventually reach a state of '
        'stasis',
        'Taylor 2014 (author preprint), Evolution in Virtual Worlds'),
}

# Standish 2002, Table 1, transcribed: genotype, first appearance (millions of
# instructions), non-volatile site count, C2 (instructions). The source prints
# 0155aab's C2 as the integer 5.
ARCHETYPES = (
    ('0038aep', 5104, 21, 26.2362), ('0045aaa', 2, 34, 36.8368),
    ('0065aac', 3172, 29, 35.5448), ('0073aaa', 0, 63, 65.2125),
    ('0078aal', 59, 53, 63.0305), ('0078aan', 3556, 37, 43.5753),
    ('0080aaa', 0, 62, 69.9581), ('0080aea', 3, 57, 66.1046),
    ('0081aaj', 2989, 27, 32.7449), ('0128aad', 123, 21, 27.8352),
    ('0132abi', 289, 39, 50.0246), ('0134aae', 298, 41, 51.6064),
    ('0138aab', 190, 18, 25.9443), ('0138aai', 179, 18, 26.1733),
    ('0139aaa', 258, 47, 62.8791), ('0150aag', 55, 53, 62.8791),
    ('0155aab', 66, 4, 5.0), ('0157aaa', 66, 53, 62.9423),
    ('0182aaa', 402, 38, 49.1947), ('0186aah', 2536, 28, 41.2842),
    ('0194aag', 2461, 27, 42.7729), ('0198aad', 2434, 29, 39.3959),
    ('0218aab', 323, 48, 57.3709), ('0236aaa', 359, 48, 63.836),
    ('0260aae', 3310, 29, 35.8535), ('0397aab', 3321, 28, 34.2954),
)


def genome_bits(length=ANCESTOR_LENGTH):
    """ Bits in a genome of the given length, five bits per instruction. """
    return length * BITS_PER_INSTRUCTION


def c2_bits(c2_instructions):
    """ Standish's complexity, instructions, converted to bits. """
    return c2_instructions * BITS_PER_INSTRUCTION


def standish_density_bits():
    """ The 300 bits Standish gives for a 60-instruction organism. """
    return PUBLISHED['standish_density'][0] * BITS_PER_INSTRUCTION


def rank_by_c2(rows=ARCHETYPES):
    """ Archetypes sorted from most to least complex. """
    return sorted(rows, key=lambda row: row[3], reverse=True)


def ancestor_row(rows=ARCHETYPES):
    """ The ancestor's row in Standish's table. """
    return next(row for row in rows if row[0] == ANCESTOR)


def ancestor_is_top(rows=ARCHETYPES):
    """ True if no archetype has a larger C2 than the ancestor. """
    return rank_by_c2(rows)[0][0] == ANCESTOR


def best_after(start, rows=ARCHETYPES):
    """ The most complex archetype first seen after `start` million instructions. """
    later = [row for row in rows if row[1] > start]
    return max(later, key=lambda row: row[3]) if later else None


def excess_over_jump(bits, limit=JUMP_LIMIT_BITS):
    """ Bits beyond the blind-jump limit. """
    return bits - limit


def main():
    """ Print the four findings. """
    out = sys.stdout
    out.write('Tierra, audited: what the designer supplied (Ray 1991, Standish 2002)\n\n')
    out.write('1. Selection rules are set by the experimenter:\n')
    for key in ('no_selection', 'slicer', 'reaper'):
        out.write(f'   "{PUBLISHED[key][1]}" [{PUBLISHED[key][2]}]\n')
    out.write('\n2. The ancestor is hand-written and already replicates:\n')
    for key in ('hand_crafted', 'ancestor_function', 'no_random_start'):
        out.write(f'   "{PUBLISHED[key][1]}" [{PUBLISHED[key][2]}]\n')
    out.write(f'   raw genome size (not functional information): {ANCESTOR_LENGTH} x 5 '
              f'bits = {genome_bits():.0f} bits '
              f'({ANCESTOR_NOPS} of {ANCESTOR_LENGTH} are no-operation templates)\n')
    out.write(f'   Standish: 60 instructions = {standish_density_bits():.0f} bits; '
              f'blind-jump limit {JUMP_LIMIT_BITS:.0f}\n')
    out.write('\n3. The language was designed for evolvability:\n')
    for key in ('evolvability', 'brittle'):
        out.write(f'   "{PUBLISHED[key][1]}" [{PUBLISHED[key][2]}]\n')
    anc = ancestor_row()
    out.write('\n4. Standish Table 1 (26 archetypes, 6e9-instruction size-neutral run):\n')
    out.write(f'   ancestor {anc[0]}: C2 = {anc[3]:.2f} instructions = '
              f'{c2_bits(anc[3]):.0f} bits, top of table: {ancestor_is_top()}\n')
    later = best_after(100)
    out.write(f'   best first seen after 100 million instructions: {later[0]}, '
              f'C2 = {later[3]:.2f} ({c2_bits(later[3]):.0f} bits)\n')
    out.write(f'   ancestor beyond the blind-jump limit by '
              f'{excess_over_jump(c2_bits(anc[3])):.0f} bits (a floor: C2 is an '
              f'underestimate in the author\'s words)\n')
    out.write('\nOne run, one phenotype definition. No run started from random code '
              'is in Ray 1991.\n')


if __name__ == '__main__':
    main()
