""" sparsity.py - how sparse and how flat can a reward schedule get?

Slice 10. avida.py found that the published design of Lenski et al. (2003)
resolves only the two extremes of its own variable: pay for every stage toward
EQU, or pay for none. Its finding 2 showed the experiment cannot resolve
anything in between, because 0 successes in 50 populations is a floor rather
than a measurement. This module measures the range between the extremes on the
validated engine instead, where replicates are cheap.

Two axes, swept separately.

  SPARSITY: which intermediate stages are rewarded. Every subset is run, not a
  sample, so the surface is complete rather than illustrative.

  FLATNESS: how large the reward is per stage. Avida's schedule doubles with
  each NAND level, a 100% advantage per stage, which is enormous next to
  anything measured in biology. The question is how much of its effect survives
  shrinking that.

One structural point first, because it decides what counts as an intermediate.
The engine records the target the moment it appears, so a reward on the target
itself can never help it to be FOUND, only to be kept once found. The rewards
that bear on the search are therefore those on stages 1 to K-1, and the schedule
space is the 2^(K-1) subsets of those. In Avida's terms, the reward for EQU is
not part of the staircase that finds EQU.

WHAT THE SWEEP SHOWS, and it does not favour the objection this repository is
testing:

  1. The number of rewards is not the governing variable. Two rewards placed
     badly are worse than one placed well. Within a fixed number of rewards the
     spread is threefold, so where they sit matters as much as how many.
  2. No single-variable summary survives. The longest neutral run, the obvious
     candidate, fails: schedules with the same longest run differ threefold.
     Both are reported so the failure is visible rather than hidden.
  3. Removing ONE reward is cheap, which is why Avida's middle arm saw almost
     nothing. Each of the four ways to drop a single stage roughly triples the
     cost, and a tripled cost is still far inside any budget that the full
     schedule finishes in. That is exactly the shape of Avida's 36-environment
     arm, where single functions and pairs were withheld and 124 of 360
     populations still reached EQU, "only slightly less" than reward-all.
     Stripping the schedule right down is not cheap: the sparsest schedules cost
     over forty times the full one. Sparsity matters; removing a little of it
     does not.
  4. The result is robust to flatness, which is the finding that costs the
     objection most. A 1% advantage per stage, far below anything Avida grants
     and well inside what real populations experience, already multiplies the
     speed several-fold. Avida's doubling is more generous than it needed to be,
     but the effect does not depend on the generosity.

So the reward schedule cannot be dismissed as unrealistically strong or
unrealistically dense. What the gradient needs is not to be steep or complete.
It needs to exist. That pushes the question back onto whether a graded series of
separately rewarded intermediates exists in the real case, which is slice 7's
question (biology.py) and, for the arrival of the first working part, the open
one.

Run: python -m kaxis.sparsity
"""

import itertools
import random
import statistics
import sys

from kaxis import population

COORDINATION = 5          # Avida's EQU: a minimum of five NAND operations.
AVIDA_SELECTION = 1.0     # Its reward table doubles with each NAND level.
POP_SIZE = 1000
STEP_RATE = 5e-4
BUDGET = 20000
REPLICATES = 100
SELECTIONS = (0.0, 0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1.0, 2.0)


def ladder(coordination, rewarded, selection):
    """ :return: Per-class fitness of length coordination + 1.

    A class's fitness is (1 + selection) raised to the number of rewarded stages
    at or below it, so unrewarded stages are plateaus that selection cannot see
    and the population must cross by drift.

    :param rewarded: Stages that pay, as 1-based stage numbers.
    """
    return [(1.0 + selection) ** sum(1 for stage in rewarded if stage <= completed)
            for completed in range(coordination + 1)]


def searchable_stages(coordination):
    """ :return: Stages whose reward can affect the search, as a tuple.

    Stage `coordination` is excluded: the target is recorded on appearance, so
    paying for it cannot help it be found.
    """
    return tuple(range(1, coordination))


def all_schedules(coordination):
    """ :return: Every subset of the searchable stages, sparsest first. """
    stages = searchable_stages(coordination)
    return [subset
            for size in range(len(stages) + 1)
            for subset in itertools.combinations(stages, size)]


def neutral_runs(coordination, rewarded):
    """ :return: Lengths of the consecutive unrewarded stretches, in order.

    Reported because it is the obvious candidate for a one-number summary of a
    schedule, and because the sweep shows it is not sufficient.
    """
    runs = []
    current = 0
    for stage in range(1, coordination + 1):
        if stage in rewarded:
            if current:
                runs.append(current)
            current = 0
        else:
            current += 1
    if current:
        runs.append(current)
    return runs


def longest_run(coordination, rewarded):
    """ :return: The longest unrewarded stretch, or 0 if every stage pays. """
    runs = neutral_runs(coordination, rewarded)
    return max(runs) if runs else 0


def schedule_stats(rewarded, *, coordination=COORDINATION, selection=AVIDA_SELECTION,
                   pop_size=POP_SIZE, rate=STEP_RATE, budget=BUDGET,
                   replicates=REPLICATES, seed=0):
    # The knobs are all reported experiment parameters, so they are explicit
    # arguments rather than hidden state.
    # pylint: disable=too-many-arguments,too-many-positional-arguments
    """ :return: (fraction built within budget, mean generations among those built). """
    fitness = ladder(coordination, rewarded, selection)
    rng = random.Random(seed)
    times = [population.waiting_time(pop_size, (rate,) * coordination, rng,
                                     fitness=fitness, max_generations=budget)
             for _ in range(replicates)]
    built = [time for time in times if time < budget]
    return len(built) / replicates, (statistics.mean(built) if built
                                     else float('inf'))


def sparsity_sweep(*, coordination=COORDINATION, **knobs):
    """ :return: {rewarded stages: (fraction built, mean time)} for every subset. """
    return {rewarded: schedule_stats(rewarded, coordination=coordination, **knobs)
            for rewarded in all_schedules(coordination)}


def flatness_sweep(rewarded=None, *, coordination=COORDINATION,
                   selections=SELECTIONS, **knobs):
    """ :return: {selection per stage: (fraction built, mean time)}.

    Defaults to the full schedule, so the only thing varying is reward size.
    """
    rewarded = (searchable_stages(coordination) if rewarded is None else rewarded)
    return {selection: schedule_stats(rewarded, coordination=coordination,
                                      selection=selection, **knobs)
            for selection in selections}


def count_is_not_enough(sweep, coordination=COORDINATION):
    """ :return: ((few, few time), (many, many time)) where fewer rewards beat more.

    Searches the measured sweep for a pair where a schedule with strictly fewer
    rewards is strictly faster. Returns None if the sweep contains no such pair,
    which would withdraw finding 1 rather than hide it.
    """
    del coordination
    best = None
    for few, (_, few_time) in sweep.items():
        for many, (_, many_time) in sweep.items():
            if len(few) >= len(many) or few_time >= many_time:
                continue
            margin = many_time / few_time
            if best is None or margin > best[0]:
                best = (margin, (few, few_time), (many, many_time))
    return None if best is None else best[1:]


def run_is_not_enough(sweep, coordination=COORDINATION):
    """ :return: ((a, a time), (b, b time)) alike in count and run but far apart.

    The widest pair of schedules holding BOTH the number of rewards and the
    longest neutral run fixed, so neither can explain the gap between them.
    That is the evidence the one-number summary fails. None if no such pair
    exists, which would withdraw the claim rather than hide it.
    """
    best = None
    for first, (_, first_time) in sweep.items():
        for second, (_, second_time) in sweep.items():
            if first_time >= second_time or len(first) != len(second):
                continue
            if longest_run(coordination, first) != longest_run(coordination, second):
                continue
            margin = second_time / first_time
            if best is None or margin > best[0]:
                best = (margin, (first, first_time), (second, second_time))
    return None if best is None else best[1:]


def _label(rewarded):
    """ :return: A readable name for a schedule. """
    return 'none' if not rewarded else ','.join(str(stage) for stage in rewarded)


def _print_sparsity(sweep):
    """ Prints the complete schedule surface, sorted by cost. """
    print(f'1-2. Sparsity: every schedule, K = {COORDINATION}, '
          f'reward {AVIDA_SELECTION:.0%} per stage.')
    print(f"   {'rewarded':>10}  {'n':>2}  {'runs':>9}  {'built':>6}  {'mean gens':>10}")
    for rewarded, (fraction, time) in sorted(sweep.items(), key=lambda kv: kv[1][1]):
        runs = ','.join(str(run) for run in neutral_runs(COORDINATION, rewarded))
        shown = f'{time:.0f}' if time != float('inf') else 'not built'
        print(f'   {_label(rewarded):>10}  {len(rewarded):>2}  {runs or "-":>9}  '
              f'{fraction:>6.0%}  {shown:>10}')
    _print_counterexamples(sweep)


def _print_counterexamples(sweep):
    """ Prints the evidence that neither count nor longest run governs cost. """
    cheaper = count_is_not_enough(sweep)
    if cheaper is None:
        print('   No schedule with fewer rewards beat one with more: finding 1 '
              'does not hold here.')
    else:
        (few, few_time), (many, many_time) = cheaper
        print(f'   Count is not the variable: {len(few)} reward(s) at '
              f'[{_label(few)}] takes {few_time:.0f} generations,')
        print(f'   while {len(many)} at [{_label(many)}] takes {many_time:.0f}. '
              'More rewards, placed badly, is worse.')
    pair = run_is_not_enough(sweep)
    if pair is not None:
        (first, first_time), (second, second_time) = pair
        run = longest_run(COORDINATION, first)
        print(f'   Longest run is not the variable either: [{_label(first)}] and '
              f'[{_label(second)}] have the')
        print(f'   same number of rewards AND the same longest run of {run}, yet '
              f'take {first_time:.0f} and')
        print(f'   {second_time:.0f} generations, {second_time / first_time:.1f}x '
              'apart. Placement does the rest.')


def _print_flatness(sweep):
    """ Prints the cost against reward size for the full schedule. """
    flat = sweep.get(0.0, (0.0, float('inf')))[1]
    print(f'4. Flatness: the full schedule, reward size swept. '
          f'No gradient at all: {flat:.0f} generations.')
    print(f"   {'per stage':>10}  {'built':>6}  {'mean gens':>10}  "
          f"{'vs no gradient':>15}")
    for selection, (fraction, time) in sorted(sweep.items()):
        speedup = f'{flat / time:.1f}x' if time else '-'
        print(f'   {selection:>9.0%}  {fraction:>6.0%}  {time:>10.0f}  '
              f'{speedup:>15}')
    small = sweep.get(0.01)
    if small is not None:
        print(f'   A 1% advantage per stage already pays {flat / small[1]:.1f}x. '
              "Avida's doubling is more")
        print('   generous than it needed to be, but the effect does not rest on '
              'the generosity.')


def main():
    """ Prints the reward sparsity and flatness sweeps. """
    print(f'Reward schedule sweep: K = {COORDINATION}, pop = {POP_SIZE}, '
          f'step rate = {STEP_RATE}, {REPLICATES} runs each.')
    print(f'Searchable stages: {searchable_stages(COORDINATION)}. A reward on '
          'stage 5 cannot help stage 5 be found.')
    print()
    _print_sparsity(sparsity_sweep())
    print()
    _print_flatness(flatness_sweep())
    print()
    print('Reading. The reward schedule cannot be dismissed as unrealistically')
    print('dense or unrealistically steep: the result survives stripping most of')
    print('the rewards out and shrinking the rest a hundredfold. What it does not')
    print('survive is removing the gradient altogether. So the live question is')
    print('not how steep a gradient the real case offers but whether it offers one')
    print('at all, which is where biology.py left it and where, for the arrival of')
    print('a first working part, it remains open.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
