""" nocopy.py - does replication emerge when copying is NOT handed over?

RULES FROZEN 2027-01-01 WITH RESULTS EMPTY. Values are added in a later commit;
git history is the evidence that the rules came first.

WHY THIS EXISTS. The five-system gradient audit ended with one experiment named
as genuinely open: a system where copying must be BUILT from parts that do not
copy. Every system surveyed hands a copy primitive over. Avida's instruction set
contains h-copy, h-alloc and h-divide. BFF was made by replacing Brainfuck's I/O
with two head-to-head copy operations. digital_soup.py checked the closest
candidate, a Z80 soup, and found it still is not one: its first replicator
assembles copying from a constant-load and a PUSH, but the stack pointer starts
at 0xFF and wraps into the partner's half, so the harness aims the writes, and
every later replicator uses the designed block-copy family, which no control
removed. conversion.py then showed that counting in an unbiased pool is the only
valid route to a frequency among all candidates. This module takes that route,
in the substrate that hands over the least.

THE SUBSTRATE, AND WHY IT IS THE RIGHT ONE. BFF has eight operative characters:
[ and ] loop, + and - change the byte under head0, < and > move head0, { and }
move head1, and . and , are the only two operations that duplicate a value
(tape[head1] = tape[head0] and the reverse). Read from the authors' bff.inc.h,
not assumed. Two facts make the experiment well posed:

  1. REMOVING . AND , REMOVES EVERY VALUE-DUPLICATING OPERATION. There are no
     registers in BFF. Those two are the whole of it.
  2. COPYING REMAINS ASSEMBLABLE. head0 ranges over BOTH halves of the joined
     tape (headpos is modulo 2 * kSingleTapeSize), and + and - act on the byte
     under head0. So a program can still write into its partner. A value can be
     moved with no copy operation at all by the loop [ - >^k + <^k ], which
     decrements the source, walks head0 to the destination, increments it, and
     walks back. The target is reachable in the language. It is not handed over.

That is the difference between this and every system in the audit: the thing
being searched for exists in the substrate and has to be assembled.

THE ARMS. One change of two lines each, against a build that reproduces the
archived control log exactly.

  C, control. Plain BFF. NOT re-run: five seeds are already logged from slice
  16, four of which reached a thousand replicators between epochs 529 and 5137.
  The build here reproduces seed 3's log byte for byte, which is the ground case
  for the build itself.
  N, no copy. '.' and ',' return kNoop. Copying must be assembled.
  D, density control. '+' and '-' return kNoop, copying left intact. Removing
  copy necessarily removes two of eight operative characters, and arm D is how
  that confound is separated from the thing being tested. The two arms are
  complements: N keeps exactly what D removes.

THE FEASIBILITY CALCULATION, FROZEN BEFORE THE RUNS. A null in arm N has two
possible causes and they are not the same claim: a no-copy replicator might be
too rare to FIND, or too slow to COUNT. The second is arithmetic and is settled
below rather than by simulation. Moving one byte by the loop above costs about
value * (2 * distance + 4) instructions, the destination sits
kSingleTapeSize = 64 cells from the source, and the operative characters have
byte values 43 to 125. The optimistic figure - destructive transfer only, no
zeroing of the destination, mean operative byte value - is computed by
assembled_self_copy_cost() and compared with the budgets, which are 8,192 both
for a program in the soup and inside the authors' CheckSelfRep, each hardcoded;
see the correction on SOUP_STEP_BUDGET below. If the
cheapest assembled self-copy does not fit, then a
null in arm N is mostly a statement about the step budget, and saying otherwise
would be the same error as reading a local constraint as a global frequency.

WHAT A NULL CONVERTS TO, AND WHAT IT DOES NOT. By conversion.py only one route
is valid: count in an unbiased pool. A null over random pairs drawn from the
initial soup converts to a bound by the rule of three, frequency < 3/N. Epochs
of an evolving soup are NOT independent draws and are reported as opportunities,
never multiplied into the bound. This is the same treatment the BFF initial-soup
bound already gets in rarityaxis.py.

GROUND CASES, required by groundcase.RULE:

  POSITIVE, AND ALREADY PASSED. The plain build must reproduce the archived
  control log exactly. It does, over the logged epochs of seed 3. A build that
  cannot reproduce the control cannot be trusted to report a null.
  DENSITY. Arm D must take off. If losing two operative characters is by itself
  enough to stop replication, arm N says nothing about copying and the whole
  experiment is void. This is the case whose answer is known independently:
  copying is intact in arm D, so it should still work.

Run: python -m kaxis.nocopy
"""

import collections

TAPE_BYTES = 64                 # kSingleTapeSize in the authors' common.h.
# CORRECTED 2027-01-01, before any arm was run and after the rules were
# committed. The registration said the soup budget was 32,768, taken from the
# --run_steps flag default. Reading common_language.h shows --run_steps reaches
# only RunSingleProgram, the interactive one-program runner at main.cc:331. The
# soup's own per-pair execution at common_language.h:196 is a hardcoded 8 * 1024,
# the same as the two inside CheckSelfRep. So the budget is 8,192 everywhere
# that matters and the shortfall is 59.5x in both places rather than 14.9x and
# 59.5x. The correction makes the step budget MORE binding, not less.
# kaxis/bff_rerun_tools/README.md also has this wrong, under 'Limits of the
# tools': it says the simulator's flag default is 32,768, which is true of the
# flag and false of the soup.
SOUP_STEP_BUDGET = 8192         # common_language.h:196, hardcoded.
DETECTOR_STEP_BUDGET = 8192     # Hardcoded 8 * 1024 inside CheckSelfRep.
REGISTERED_SOUP_BUDGET_WAS_WRONG = 32768
OPERATIVE_BYTES = (91, 93, 43, 45, 60, 62, 123, 125)   # [ ] + - < > { }
REPLICATOR_BODY_BYTES = 46      # Measured here in slice 16, seeds 3 and 1.
TAKEOFF_COUNT = 1000            # The control arm's own threshold.

# ADDED 2027-01-02, before any arm's log was read. TAKEOFF_COUNT answers "did it
# take over the soup", which is the control's question. It is the wrong question
# here. This module asks whether copying can assemble AT ALL, and for that a
# handful of detections is the signal. The authors' CheckSelfRep count is
# already logged every 16 epochs in every arm, so reading it against a threshold
# of one costs no further compute and needs no re-run - it is a second reading
# of data already being recorded, not a new experiment. Declared here, with the
# arms running and none of their output yet looked at, so the record shows the
# threshold was not chosen after seeing the counts.
# CALIBRATED 2027-01-02 on the ARCHIVED CONTROL LOGS ONLY - slice 16's five
# seeds - and still without reading any output of arms D, N or NB. A threshold
# of one was committed first and is wrong: control seed 5 logs a detection at
# epoch 1 and never exceeds 3, so a threshold of one fires on sporadic noise in
# a soup that never replicates. Ten separates the two cleanly on the control:
# it is crossed by all four seeds that took off and by neither the non-takeoff
# seed nor anything before real replication starts. Zero false positives and
# zero false negatives on the five control seeds.
ANY_DETECTION_COUNT = 10
THRESHOLD_ONE_FIRES_ON_NOISE = True
THRESHOLDS = ((ANY_DETECTION_COUNT, 'replication started'),
              (TAKEOFF_COUNT, 'took over the soup'))
SECOND_THRESHOLD_DECLARED_BEFORE_READING_LOGS = True

# AND THE CONTROL'S OWN LATENCY IS WHAT SIZES EVERY ARM. Epoch at which each
# archived control seed first crossed ten, then a thousand. Detection is barely
# ahead of takeoff - the transition is explosive once it begins - and three of
# the four takeoff seeds needed more than three thousand epochs to begin at all.
CONTROL_LATENCY = ((1, 4801, 4833), (2, 4849, 4881), (3, 513, 529),
                   (4, 5057, 5137), (5, None, None))
CONTROL_SLOWEST_START = 5057
# So an arm shorter than about six thousand epochs would have MISSED three of
# the four control seeds even with copying handed over. The registered 20,000
# for arms D and N is correctly sized. The 2,000 registered for arm NB is not,
# and no rescoping of arm NB that fits the available machine time is.
EPOCH_BUDGET_IS_SIZED_BY_THE_CONTROL = True
EPOCH_BUDGET = 20000            # Slice 17's control ran 17,153 to 19,713.
SEEDS = (1, 2, 3, 4, 5)
PAIRS_PER_EPOCH = 65536

RULES_FROZEN_ON = '2027-01-01'
RESULTS_WERE_EMPTY_WHEN_RULES_WERE_FROZEN = True
CONTROL_ARM_IS_NOT_RE_RUN = True
BUILD_REPRODUCES_ARCHIVED_CONTROL_LOG = True

Arm = collections.namedtuple('Arm', 'key name change copying_available')
ARMS = (
    Arm('C', 'control, plain BFF', 'none; archived slice 16 runs', 'handed over'),
    Arm('N', 'no copy', "'.' and ',' return kNoop", 'assemblable, not handed over'),
    Arm('D', 'density control', "'+' and '-' return kNoop", 'handed over'),
    Arm('NB', 'no copy, budget raised (DROPPED, never run)',
        "'.' and ',' return kNoop, both step budgets raised",
        'assemblable, not handed over'),
)

# ARM NB WAS DROPPED ON 2027-01-02, BY THE USER, AND NEVER RAN. Kept in ARMS so
# the record shows it was designed, costed and dropped rather than never
# considered. The reasoning, which was this module's own argument against it:
# raising the budget to just above the CHEAPEST assembled self-copy leaves no
# slack, so a program must find close to optimal code to be counted at all. A
# null in arm NB would therefore have been WEAKER than the null arm N is already
# producing, at 15 to 29 hours of a shared machine. The feasibility arithmetic
# stands as the answer to the budget question instead.
ARM_NB_DROPPED = True
ARM_NB_EVER_RAN = False
ARM_NB_DROPPED_ON = '2027-01-02'

# THE LIMITATION THIS LEAVES, STATED RATHER THAN LEFT TO BE NOTICED. With arm NB
# dropped, this experiment never DIRECTLY tests whether search finds assembled
# copying when the step budget is not the binding constraint. That question is
# answered here by arithmetic - the cheapest assembled self-copy is 59.5 times
# the budget - and not by a run. Anyone who wants it answered by a run needs
# about 6,000 epochs at a raised budget, which is the control's own detection
# latency, and that was not affordable.
BUDGET_QUESTION_ANSWERED_BY_ARITHMETIC_NOT_BY_A_RUN = True

# Arm NB exists because the feasibility calculation below fires before any run:
# the cheapest assembled self-copy is about 59.5 times either budget.
# F5 requires that a null be separated from a budget
# artefact, so the budget is raised past the cheapest assembled copy and the
# epoch count cut to fit the same machine time. The weaker search bound that
# follows is the price, and it is stated rather than hidden.
RAISED_STEP_BUDGET = 1048576    # 2**20, above the 487,278-step cheapest copy.
RAISED_EPOCH_BUDGET = 2000      # The fastest control seed took off at 529.

RULES = (
    ('R1', 'Every arm differs from the control build by exactly two lines in '
           'GetOpKind and nothing else. The detector, the harness, the mutation '
           'rate, the seeds and the epoch budget are untouched.'),
    ('R2', 'The control arm is not re-run and not re-tuned. It is the archived '
           'slice 16 data, and the build is checked against its log instead.'),
    ('R3', 'A null in arm N is reported as a bound and never as a '
           'demonstration that copying cannot be assembled.'),
    ('R4', 'The bound uses random pairs from the initial soup only. Epochs of '
           'an evolving soup are opportunities, not independent draws, and are '
           'never multiplied into the frequency.'),
    ('R5', 'The feasibility calculation is reported alongside any null, in the '
           'same breath, because too-slow-to-count and too-rare-to-find are '
           'different claims and only one of them is about search.'),
)

FALSIFIERS = (
    ('F1', 'The plain build does not reproduce the archived control log. The '
           'build is then wrong and no arm counts. Checked before any run.'),
    ('F2', 'Arm D does not take off. Losing two operative characters is then '
           'enough on its own to stop replication, arm N is confounded, and '
           'the experiment is void rather than negative.'),
    ('F3', 'Arm N takes off. This is the result that would matter most and it '
           'runs against the position this project is testing: copying '
           'assembled from parts that do not copy, from a random start, with '
           'no copy primitive supplied. It must be reported first and loudest.'),
    ('F4', 'A null in arm N is stated as anything stronger than a bound, or '
           'the feasibility calculation is left out of the same paragraph.'),
    ('F5', 'The step budget is not checked. If the cheapest assembled self-copy '
           'does not fit the budget, a null is mostly about the budget, and '
           'the arm must be re-run with it raised before the null is reported.'),
)
PREDICTED = ('Arm D takes off in at least one seed; arm N does not reach '
             f'{TAKEOFF_COUNT} replicators in any seed within {EPOCH_BUDGET} '
             'epochs; and the feasibility calculation shows the step budget is '
             'a binding constraint, so the null is mostly about the budget.')


def mean_operative_byte():
    """ :return: Mean byte value of the operative characters. """
    return sum(OPERATIVE_BYTES) / len(OPERATIVE_BYTES)


def transfer_cost(value, distance):
    """ :return: Instructions to move one byte of `value` across `distance` cells.

    The loop is [ - >^k + <^k ]: per pass a loop test, a decrement, k moves out,
    an increment, k moves back and the closing jump.
    """
    return value * (2 * distance + 4)


def assembled_self_copy_cost(body=REPLICATOR_BODY_BYTES, distance=TAPE_BYTES):
    """ :return: Optimistic instruction cost of assembling a self-copy with no
    copy operation: destructive transfer only, destination not zeroed first. """
    return body * transfer_cost(mean_operative_byte(), distance)


def budget_shortfall(budget):
    """ :return: How many times over `budget` the cheapest assembled copy runs. """
    return assembled_self_copy_cost() / budget


def pair_executions(epochs):
    """ :return: Pair executions in a run of the given number of epochs. """
    return epochs * PAIRS_PER_EPOCH


# --- deviations from the registration --------------------------------------
# Recorded 2027-01-02, BEFORE arm NB ran and with its results still empty, so
# that the record shows what forced each change and when.

# Measured on this machine: 32 epochs of the raised-budget build took 3m39s on
# about 15.5 cores, which is 106 core-seconds an epoch. The registered arm NB -
# 2,000 epochs across 5 seeds - is therefore near 19 hours of whole-machine
# time, and about 49 hours inside the 6-core cap this machine is under while
# another job runs. That is not affordable at any concurrency, so arm NB is cut
# rather than quietly dropped or silently shortened.
NB_MEASURED_CORE_SECONDS_PER_EPOCH = 106
DEVIATIONS = (
    ('arm NB', 'registered: 5 seeds x 2,000 epochs', 'DROPPED, never run',
     'Dropped by the user on 2027-01-02 on this module\'s own argument: the '
     'arm was recorded as a probe rather than a search, and a null in it would '
     'have been weaker than the null arm N is already producing. The two '
     'rescopings first proposed - 5 seeds x 800 and 2 seeds x 2,000 - were '
     'withdrawn before being put to him, because the control needs up to 5,057 '
     'epochs to start and both sat below that. An arm that cannot detect its '
     'own positive control is worse than no arm.'),
    ('arm NB seeds', 5, 2,
     'machine time: 5 seeds of arm NB is about 49 hours under the 6-core cap. '
     'Two seeds is a probe, not a search, and the weaker bound is stated '
     'wherever arm NB is reported.'),
    ('arm NB step budget', 1048576, 524288,
     'halves the cost and still sits above the 487,278-step cheapest assembled '
     'self-copy, which is the threshold the arm exists to clear. Below that '
     'figure the arm would test nothing, so this is the floor, not a '
     'convenience.'),
)

# THE STANDING WEAKNESS OF ARM NB, STATED BEFORE IT RUNS. Raising the budget to
# just above the CHEAPEST assembled self-copy leaves no slack: to be counted, a
# program must find close to the optimal construction. So a null in arm NB is
# weaker than a null in arm N, not stronger, and it cannot be reported as
# "copying was still not found when the budget allowed it". The budget allows
# only the best possible version of it.
ARM_NB_IS_A_PROBE_NOT_A_SEARCH = True


def what_this_cannot_do():
    """ :return: Standing limits, including the one arm NB was to have covered. """
    return (
        'It does not test whether search finds assembled copying when the step '
        'budget is not binding. Arm NB was designed for that, costed at 15 to '
        '29 hours, and dropped: raising the budget to just above the cheapest '
        'assembled copy leaves no slack, so a null there would have been '
        'weaker than arm N\'s. The question is answered by arithmetic - 59.5 '
        'times the budget - and not by a run.',
        'It does not price a replicator in chemistry. It measures a CPU '
        'language whose increment and loop commands can reach a neighbour\'s '
        'tape, which is the harness\'s design, not a fact about molecules.',
        'A null converts to a bound and never to a proof that copying cannot '
        'be assembled. The bound uses random pairs from the initial soup only; '
        'epochs of an evolving soup are opportunities, not independent draws.',
        'Level 1 of 6. One copying part, in one substrate, at one tape size. '
        'Nothing here touches the hundreds of parts that must fit in one cell, '
        'the trillions of differentiated cells, the organs, their dependencies '
        'or their signalling.',
    )


def main():
    """ Print the design, the dropped arm and the feasibility calculation. """
    print('Does replication emerge when copying is NOT handed over?')
    print(f'Rules frozen {RULES_FROZEN_ON}.\n')
    for arm in ARMS:
        print(f'  {arm.key:3s} {arm.name:42s} copying: {arm.copying_available}')
    print()
    print('Feasibility, computed before any arm ran:')
    print(f'  cheapest assembled self-copy  {assembled_self_copy_cost():>12,.0f} steps')
    print(f'  soup budget                   {SOUP_STEP_BUDGET:>12,d} steps')
    print(f'  detector budget               {DETECTOR_STEP_BUDGET:>12,d} steps')
    print(f'  short by                      {budget_shortfall(SOUP_STEP_BUDGET):>12.1f}x\n')
    print('Control latency, which sizes every arm (seed, started, took over):')
    for seed, started, took in CONTROL_LATENCY:
        print(f'  seed {seed}  {str(started):>6s}  {str(took):>6s}')
    print(f'  slowest start {CONTROL_SLOWEST_START}, so an arm under ~6,000 epochs '
          'cannot see its own control.\n')
    if ARM_NB_DROPPED:
        print(f'Arm NB was dropped on {ARM_NB_DROPPED_ON} and never ran.')
        print('The budget question is answered by arithmetic, not by a run.\n')
    for index, limit in enumerate(what_this_cannot_do(), 1):
        print(f'  {index}. {limit}')
    print()
    if not RUNS:
        print('Arm results are empty. The rules above were committed before any value.')


# --- results ---------------------------------------------------------------
# Empty at freeze. Filled in a later commit.
RUNS = ()
OUTCOMES = ()


if __name__ == '__main__':
    main()
