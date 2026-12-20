""" computational_life.py - the gradient audit, third system: replicators from random code.

Slice 13. Slice 12 found Tierra starts from a hand-written ancestor. This module
audits the system that claims to start without one: Aguera y Arcas et al. (2024),
"Computational Life", arXiv 2406.19108 v2. It is a PREPRINT; no journal version
was found, and the only critiques found are blog posts (one written with an AI
assistant), which are not used as evidence here. Everything below is from the
paper's text, its figures' captions, and the authors' public code
(github.com/paradigms-of-intelligence/cubff, main.cc and common_language.h),
read directly.

What is measured, in the paper: random 64-byte programs in a soup of 131,072
tapes; each epoch pairs them at random, concatenates each pair, runs it, and
returns both halves. No ancestor, no fitness function. Roughly 40% of 1000 runs
produce a state transition (a replicator takes over) within 16k epochs.

Four findings, in the order they matter.

  1. THIS IS NOT A BLIND JUMP, AND THE ARITHMETIC SAYS SO. The code runs
     num_programs / 2 pair executions per epoch. 16k epochs of 65,536 pairs is
     about 1.07e9 executions, 30 bits of blind search. The replicator the authors
     print (Figure 4) has 16 instructions that must each be one exact byte value
     out of 256, 128 bits, plus a no-op filler. Chance alone cannot supply 128
     bits in 30. The paper itself says the replicators arise "mostly due to
     self-modification", and shows a staged cascade (a 'pre-replicator' copy
     loop, then a reversed replicator, then the working one). So the project's
     blind-jump limit is the WRONG bound for this substrate, and this module says
     so rather than apply it. Where heritable partial copying exists, a ratchet
     exists, and the thing to measure is what supplies the ratchet.

  2. WHAT SUPPLIES IT IS THE LANGUAGE. BFF was built by the authors from
     Brainfuck by "replacing input and output streams with operations to copy from
     one head to another", with code and data on the same tape. A copy primitive,
     loops and shared code/data tape are the machinery; the soup's pairing and
     concatenation rule is the delivery mechanism. In their Forth variant the
     instruction set "admits a trivial one-byte self-replicator", and they report
     they did not find one instruction set that works in both settings. These are
     chosen features, the analogue of a polymerase handed to the experiment.

  3. WHERE THE MACHINERY WAS NOT HANDED IN, NOTHING EMERGED. SUBLEQ: the smallest
     hand-written replicator is 60 bytes, 480 bits; its variant RSUBLEQ4 allows 25
     bytes, 200 bits. Neither emerged "even following billions of executions".
     The authors suggest replicator length "plays a critical role". Three
     languages are too few to fit a law; the ordering is what the data shows.

  4. A RANDOM START IS NOT THE SAME AS NO DESIGN. 3 of 1000 runs produced a state
     transition in 128 epochs, against 22% when one replicator was seeded, so the
     early transitions are not initial luck; the 60% that failed at 16k epochs are
     reported by the authors themselves. The replicator is still tuned to a
     language someone wrote.

What this does NOT show. It does not price a first replicator in chemistry, where
no designer supplied a copy instruction. It says that in a substrate where copy is
a primitive, a 128-bit replicator arises in about 1e9 executions, which is a
measurement of that substrate. It also leaves open how much of the 128 bits was
reached by ratcheting versus a shorter precursor not yet identified.

Run: python -m kaxis.computational_life
"""

import math
import sys

BYTE_BITS = 8.0
JUMP_LIMIT_BITS = 130.0

# Facts from the authors' code, read directly. (value, file, what)
CODE = {
    'programs': (128 * 1024, 'main.cc', 'FLAG num: number of programs to evolve'),
    'tape_bytes': (64, 'main.cc', 'static_assert(kSingleTapeSize == 64)'),
    'mutation_prob': (1.0 / (256 * 16), 'main.cc', 'FLAG mutation_prob'),
    'pairs_per_epoch_divisor': (2, 'common_language.h',
                                'num_indices = num_programs / 2; pairs (2i, 2i+1)'),
}

# (value or None, quote, where). Every quote was read in the source text.
PUBLISHED = {
    'claim': (None,
        'when random, non self-replicating programs are placed in an environment '
        'lacking any explicit fitness landscape, self-replicators tend to arise',
        'abstract'),
    'seeded': (None,
        'both Tierra and Avida are seeded with a hand-crafted self-replicator',
        'introduction'),
    'copy_primitive': (None,
        'replacing input and output streams with operations to copy from one head '
        'to another',
        'section 2'),
    'ten_of_256': (10,
        'only 10 are valid instructions',
        'section 2'),
    'self_modification': (None,
        'self-replicators arise mainly (or sometimes solely) due to self-modification',
        'introduction'),
    'forty_percent': (0.40,
        'which happens in 40% of the runs within 16k epochs',
        'section 2.1'),
    'sixty_fail': (0.60,
        'roughly 60% of the runs fail to produce self-replicators',
        'section 2.1'),
    'short_runs': (3,
        'happening only 3 times out of 1000',
        'section 2.1'),
    'seeded_takeover': (0.22,
        '22% of the time, a state transition happens',
        'section 2.1'),
    'no_noise': (None,
        'even without any background mutation, this state transition occurs with '
        'roughly the same frequency',
        'section 2.1'),
    'staged': (None,
        'The first self-replicator emerges in a complex rewrite event',
        'Figure 2 caption'),
    'trivial_forth': (1,
        'admits a trivial one-byte self-replicator',
        'section 3.1.1'),
    'no_ootb': (None,
        'we didn\u2019t find an instruction set that works',
        'section 3.1'),
    'subleq_60': (60,
        'The smallest hand-crafted self-replicator we managed to write with SUBLEQ '
        'is 60 bytes',
        'section 3.2'),
    'rsubleq_25': (25,
        'The following is a 25 byte self-replicator in RSUBLEQ4',
        'section 3.2'),
    'subleq_none': (None,
        'the soup remained in almost complete random uniformity even following '
        'billions of executions',
        'section 3.2'),
    'length_critical': (None,
        'We believe that such a length plays a critical role',
        'section 4'),
}

# The sanitised replicator printed in Figure 4, coding characters only.
FIGURE_4_REPLICATOR = '[[{.>]-]' + ']-]>.{[['

# Hand-written replicator lengths in bytes, by language, with whether it emerged.
LANGUAGES = (
    ('Forth (soup variant)', 1, True),
    ('BFF (Figure 4, coding characters)', len(FIGURE_4_REPLICATOR), True),
    ('RSUBLEQ4', 25, False),
    ('SUBLEQ', 60, False),
)


def pairs_per_epoch(programs=None):
    """ Pair executions per epoch, from the authors' code: one per two programs. """
    programs = CODE['programs'][0] if programs is None else programs
    return programs // CODE['pairs_per_epoch_divisor'][0]


def executions(epochs, programs=None):
    """ Total pair executions in a run of the given number of epochs. """
    return epochs * pairs_per_epoch(programs)


def bits_of(count):
    """ log2 of a count, the bits of blind search it could pay for. """
    return math.log2(count)


def exact_bits(length_bytes):
    """ Bits to name an exact byte string where each byte has one valid value. """
    return length_bytes * BYTE_BITS


def initial_soup_chance(length_bytes, programs=None, tape=None):
    """ Expected count of an exact string of this length in the initial soup. """
    programs = CODE['programs'][0] if programs is None else programs
    tape = CODE['tape_bytes'][0] if tape is None else tape
    positions = programs * (tape - length_bytes + 1)
    return positions * 2.0 ** -exact_bits(length_bytes)


def shortfall_bits(length_bytes, epochs):
    """ Bits the exact replicator needs beyond what the run's executions can pay. """
    return exact_bits(length_bytes) - bits_of(executions(epochs))


def main():
    """ Print the four findings. """
    out = sys.stdout
    runs = executions(16 * 1024)
    out.write('Computational Life (arXiv 2406.19108 v2, preprint), audited\n\n')
    out.write('1. Arithmetic, from the authors\' own code and paper:\n')
    out.write(f'   {CODE["programs"][0]} tapes of {CODE["tape_bytes"][0]} bytes; '
              f'{pairs_per_epoch():,} pair executions per epoch\n')
    out.write(f'   16k epochs = {runs:.3g} executions = {bits_of(runs):.1f} bits of '
              'blind search\n')
    out.write(f'   Figure 4 replicator: {len(FIGURE_4_REPLICATOR)} exact instructions '
              f'= {exact_bits(len(FIGURE_4_REPLICATOR)):.0f} bits\n')
    out.write(f'   shortfall if it were one blind jump: '
              f'{shortfall_bits(len(FIGURE_4_REPLICATOR), 16 * 1024):.0f} bits\n')
    out.write(f'   expected copies of it in the initial soup: '
              f'{initial_soup_chance(len(FIGURE_4_REPLICATOR)):.1e}\n')
    out.write('   so it is not a blind jump, and the 130-bit limit is not the right '
              'bound here.\n\n')
    out.write('2. What the language supplies:\n')
    for key in ('copy_primitive', 'ten_of_256', 'trivial_forth', 'no_ootb'):
        out.write(f'   "{PUBLISHED[key][1]}" [{PUBLISHED[key][2]}]\n')
    out.write('\n3. Replicator length against emergence (exact-byte upper bounds):\n')
    for name, length, emerged in LANGUAGES:
        out.write(f'   {name:36s} {length:3d} bytes {exact_bits(length):5.0f} bits  '
                  f'{"emerged" if emerged else "not observed"}\n')
    out.write('\n4. Random start is not no design:\n')
    for key in ('short_runs', 'seeded_takeover', 'sixty_fail'):
        out.write(f'   "{PUBLISHED[key][1]}" [{PUBLISHED[key][2]}]\n')
    out.write('\nPreprint. Lengths are hand-written upper bounds, not minima; '
              'three languages do not fit a law.\n')


if __name__ == '__main__':
    main()
