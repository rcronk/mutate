""" digital_soup.py - the gradient audit, fifth system: a Z80 soup with a task test.

Slice 15. Cicala, Niklasson, Randazzo et al. (2026), "Coevolution of self-replication
and function in a digital primordial soup", arXiv 2607.09211 v2 (2 Sep 2026), Google
Paradigms of Intelligence. A PREPRINT: no journal version and no critique were found.
Read here in full from the arXiv PDF, the main text, Methods and the start of the
supplement. Figure 2D was read by eye from the rendered page, so timings taken from
it are approximate.

This was the unread candidate for a system where copying must be built from parts
that do not copy. It is the closest of the five so far, and it still is not one.

Five findings.

  1. THE ORIGIN HALF IS THE COMPUTATIONAL LIFE RESULT AGAIN, ON A DESIGNED CPU.
     Random 32-byte tapes run on an emulated Z80. Two tapes are concatenated and
     executed, and whatever the code writes into the other half survives. "Replication
     is never imposed by the system; it occurs only when the executed code, on its own,
     copies one program's bytes over the second program's memory region." The rule
     that the other half survives is the designed reproduction channel.

  2. THE FIRST REPLICATOR NEEDS NO COPY INSTRUCTION, BUT NEEDS A WRITE INSTRUCTION AND
     A HARNESS THAT AIMS IT. 'Load-Push' is a load of a 16-bit constant followed by a
     PUSH, repeated. When the constant is the code's own bytes, the program writes
     itself two bytes at a time. That is copying assembled from a constant-load and a
     store, neither of which copies. But PUSH is a designed store, the stack pointer
     starts at 0xFF, which wraps to the end of the 64-byte memory, so "stack writes
     grow backwards from the end of the memory", straight into the partner's half, and
     the period-2 pattern is its own operand. The harness picks where the writes land.
     Load-Push takes over at roughly 1e2 epochs (Figure 2D, by eye).

  3. THE LATER, COMPACT REPLICATORS USE A DESIGNED BLOCK-COPY INSTRUCTION, AND THE
     CONTROL DOES NOT REMOVE IT. LDIR (4 bytes with its setup) replaced Load-Push.
     The control removed LDIR, LDI and LDDR, and "a different replication mechanism
     based on the LDD instruction" emerged. LDD is the same block-copy family
     one byte at a time. No control removed every copy-capable instruction, so it shows
     substitution inside the supplied family and says nothing about building copying
     from non-copying parts.

  4. THE TASK PART IS A DESIGNED FITNESS TEST, AND THE ORIGIN IS INDEPENDENT OF IT.
     A program that evaluates the experimenter's polynomial on three sampled inputs
     goes from interaction probability 0.3 to 1.0. In the project's taxonomy that is
     DESIGNED fitness. It is not what produces replication: without tasks
     the Load-Push to LDIR transition was slowed "but did not prevent it". The
     'emergent curriculum' needs 32 experimenter-chosen polynomial tasks that are
     nested stepping stones (n, n^2, n^2+n, ...) and sparse mixing at a rate (0.05)
     the experimenters tuned; the paper's own limitation says the tasks are "relatively
     simple and drawn from the same class". Whether stepping stones exist in a task
     family that was not chosen to have them is not tested. The last sentence is MINE.
     A single-task population of 32 times the size solved "at most 15 of the simplest
     tasks", and the smoothed-fitness control made no difference.

  5. NO PRICE IS REPORTED, SO I BOUND IT. The paper gives no per-run emergence rate or
     bit cost. From its constants: 2^19 = 524,288 tapes of 256 bits. An UPPER bound on
     interactions to the Load-Push takeover is N/2 per epoch for 1e2 epochs, about 2.6e7,
     24.6 bits (the paper says about 56% of programs are selected each epoch, so it is
     lower). The exact byte string for LDIR plus its setup is 32 bits and for the LDD
     replicator 88 bits. At a fixed offset, one random tape matches the 4-byte LDIR
     string with chance 2^-32. These are my derivations, flagged as such, and they
     are floors for density because many byte strings do the same job.

What this does NOT show. It does not say copying cannot be assembled from parts that
do not copy; a processor with stores and constants is a different substrate from
chemistry, and no one has priced the chemical case. It also does not test the 'first
replicator' on a CPU without a store instruction aimed into a neighbour, which is
not a CPU.
"""

import math
import sys

TAPES = 2 ** 19          # 32 niches of 128 x 128, Table 1
TAPE_BYTES = 32
EPOCHS = 10 ** 6
MUTATION_PER_PROGRAM = 1 / 64
LOAD_PUSH_TAKEOVER_EPOCHS = 100     # read by eye from Figure 2D: approximate
LDIR_BYTES = 4           # 1E 20 ED B0, Methods 4.5
LDD_BYTES = 11           # Methods 4.5
LOAD_PUSH_MOTIF_BYTES = 2    # 01 C5, repeated 16 times
TASKS = 32
CNP = 0.05

PUBLISHED = {
    'not_imposed': (
        'never imposed',
        'Replication is never imposed by the system; it occurs only when the executed code, '
        "on its own, copies one program's bytes over the second program's memory region.",
        'Sec 2.1'),
    'push': (
        'push',
        "Because the Z80's PUSH instruction operates on 16-bit registers, each pair copies the "
        'program two bytes at a time',
        'Sec 2.3'),
    'ldir': (
        'ldir',
        'specialized Z80 block-copy instruction (LDIR) that automatically loops to copy a sequence',
        'Sec 2.3'),
    'removed': (
        'removed',
        'we ran control experiments where we removed LDIR and its close relatives (LDI and LDDR) '
        'from the language',
        'Sec 2.3'),
    'ldd': (
        'ldd',
        'a different replication mechanism based on the LDD instruction',
        'Sec 2.3'),
    'no_tasks': (
        'no tasks',
        'slowed the Load-Push-to-LDIR transition but did not prevent it'.replace('-', '\u2013', 2),
        'Sec 2.3'),
    'stack': (
        'stack',
        'so stack writes grow backwards from the end of the memory',
        'Sec 4.1'),
    'simple_tasks': (
        'simple tasks',
        'were, despite Z80 lacking a multiplication instruction, relatively simple and drawn '
        'from the same class',
        'Sec 3'),
    'single_task': (
        'single task',
        'these isolated populations failed to progress, solving at most 15 of the simplest tasks',
        'Sec 2.5'),
    'hand_designed': (
        'hand designed',
        'such curricula are typically hand-designed by an experimenter',
        'Sec 2.5'),
    'hardwired_better': (
        'hardwired better',
        'the modified system solves more of the harder tasks than the emergent self-replication '
        'system does',
        'Sec 2.6'),
    'inspected': (
        'inspected',
        'We identified these key instructions by manually inspecting our runs',
        'Sec 4.4'),
    'fitness': (
        'fitness',
        'This bias induces a fitness landscape',
        'Sec 2.2'),
}


def bits_of(x):
    """ Bits for a count or reciprocal chance x. """
    return math.log2(x)


def tape_bits():
    """ Bits in one tape. """
    return 8 * TAPE_BYTES


def exact_bits(nbytes):
    """ Bits to name one exact byte string. """
    return 8 * nbytes


def interactions_upper(epochs=LOAD_PUSH_TAKEOVER_EPOCHS):
    """ Upper bound on pair executions: every tape paired, N/2 pairs per epoch. """
    return TAPES // 2 * epochs


def fixed_offset_chance(nbytes):
    """ Chance a random tape holds one exact string at one given offset. """
    return 2.0 ** -(8 * nbytes)


def expected_in_initial_soup(nbytes, offsets=1):
    """ Expected tapes in the initial soup holding the string at some of `offsets`. """
    return TAPES * offsets * fixed_offset_chance(nbytes)


def mutation_events(epochs):
    """ Single-byte mutation events over `epochs`, at 1/64 per program per epoch. """
    return TAPES * MUTATION_PER_PROGRAM * epochs


def main():
    """ Print the findings. """
    out = sys.stdout
    out.write('Digital primordial soup (Z80, 2026), audited\n\n')
    out.write(f'1. {TAPES:,} tapes of {TAPE_BYTES} bytes ({tape_bits()} bits); '
              f'{EPOCHS:,} epochs; the other half of a pair survives by design.\n')
    out.write('2. Load-Push: constant-load plus PUSH, aimed by a stack pointer the harness sets.\n')
    out.write(f'   takeover at about {LOAD_PUSH_TAKEOVER_EPOCHS} epochs (Fig 2D, by eye); '
              f'interactions <= {interactions_upper():.2e} = '
              f'{bits_of(interactions_upper()):.1f} bits (upper bound, mine)\n')
    out.write('3. LDIR is a designed block copy; the control removed it and LDD, the same family, '
              'appeared.\n')
    out.write(f'   exact strings: LDIR {exact_bits(LDIR_BYTES)} bits, LDD {exact_bits(LDD_BYTES)} '
              f'bits, Load-Push motif {exact_bits(LOAD_PUSH_MOTIF_BYTES)} bits (floors)\n')
    out.write(f'   expected exact LDIR string at offset 0 in the initial soup: '
              f'{expected_in_initial_soup(LDIR_BYTES):.1e}\n')
    out.write(f'4. Tasks: {TASKS} experimenter-chosen polynomials; the origin does not depend on '
              'them.\n')
    out.write('5. Preprint; no critique or journal version found.\n')
    out.write('Two kinds of number: these are floors for density, not a measured price.\n')


if __name__ == '__main__':
    main()
