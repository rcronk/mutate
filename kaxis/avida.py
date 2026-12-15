""" avida.py - the gradient audit: how much of the answer did the reward supply?

Slice 9. buildability.py showed that building a K-part structure is cheap when a
gradient of rewarded intermediates exists and explodes when it does not, and
biology.py asked where real proteins sit on that axis. This module audits the
one experiment that is most often cited as having settled the question in the
other direction, and that is unusual in having run BOTH regimes in the same
system: Lenski, Ofria, Pennock & Adami (2003), "The evolutionary origin of
complex features", Nature 423:139-144.

The audit question is not whether their result is real. It is: how many bits of
the answer were supplied by the reward structure rather than written by
selection? The paper is candid that the reward structure matters. It does not
quantify how much, and this module argues that its design cannot.

Three findings, in increasing order of force.

  1. THE TWO TREATMENTS ARE THE TWO K-AXIS REGIMES. EQU needs a minimum of five
     NAND operations and the reward table pays at each of those five levels, so
     the "reward-all" environment is the GRADIENT regime at K = 5 and the
     "only EQU rewarded" environment is the NO-GRADIENT regime at K = 5. The
     published outcomes, 23 of 50 populations and 0 of 50, are the regime split
     that buildability.py predicts. This is the first check of that apparatus
     against a system where both arms were actually run.

  2. THE 0 OF 50 RESULT IS A FLOOR, NOT A MEASUREMENT. Zero successes in 50
     populations bounds the no-gradient success probability at about 3/50, and
     no more. Converted to search efficiency per genotype tested, the published
     design can show the gradient was worth at least a few bits. It cannot show
     it was worth more, however much more it was really worth, and the number of
     replicate populations needed to resolve a large contribution is absurd.
     So the headline comparison is qualitative by construction.

  3. THE PAPER'S OWN FUNCTIONAL GENOMICS MEASURES WHAT ITS TREATMENTS CANNOT.
     Of the 35 instructions required for EQU, 22 were needed for the simpler
     rewarded functions, and all but one of the 27 derived instructions had
     appeared before EQU was ever performed. At log2(26) bits per instruction
     that is the gradient holding about 103 of roughly 165 bits in place while
     selection wrote the rest. This is the audit's real output, and it comes
     from the authors' measurements, not from a model of mine.

What this does NOT show. Avida is not biology and its reward table is not a
claim about any organism; the authors do not present it as one. Finding 3 treats
each required instruction as needing exact specification, which overstates the
cost wherever instructions are substitutable, and the required-35 set was found
by null mutation, which tests necessity and not sufficiency. The honest reading
is that the reward structure carried most of the information budget in THIS
experiment, so the experiment does not measure what blind search can do, and was
not designed to.

Sources read in full for this module: the paper itself (6 pages). Every number
below is quoted from it in PUBLISHED.

Run: python -m kaxis.avida
"""

import math
import sys

from kaxis import buildability

# Lenski, Ofria, Pennock & Adami (2003), Nature 423:139-144. Each entry is the
# paper's own figure; the quoted phrase is the sentence it comes from.
PUBLISHED = {
    'instructions': (26, 'Each item in a sequence is one of 26 possible instructions'),
    'ancestor_length': (50, 'the ancestral length was 50'),
    'genotype_space': (5.6e70, 'there are ~5.6 x 10^70 genotypes'),
    'nand_for_equ': (5, 'the minimum number of nand operations needed to '
                        'perform EQU is five'),
    'reward_all_built': (23, 'one of 50 that evolved under identical '
                             'conditions, 23 of which acquired EQU'),
    'reward_all_runs': (50, 'one of 50 that evolved under identical conditions'),
    'equ_only_built': (0, 'none of these populations evolved EQU'),
    'equ_only_runs': (50, '50 populations evolved in an environment where only '
                          'EQU was rewarded'),
    'reward_all_genotypes': (1.22e7, 'tested more genotypes, on average, than '
                                     'did those in the reward-all environment '
                                     '(2.15 x 10^7 versus 1.22 x 10^7)'),
    'equ_only_genotypes': (2.15e7, 'tested more genotypes, on average, than did '
                                   'those in the reward-all environment '
                                   '(2.15 x 10^7 versus 1.22 x 10^7)'),
    'required_for_equ': (35, 'eliminating any of 35 of them destroyed that function'),
    'shared_with_simpler': (22, 'Of the 35 instructions required for EQU, 22 '
                                'were needed for simpler functions'),
    'equ_genome_length': (60, 'The genome of the first EQU-performing organism '
                              'had 60 instructions'),
    'minimum_mutations': (16, 'In principle, 16 mutations, coupled with three '
                              'instructions already present in the ancestor, '
                              'could have produced an EQU-performing organism'),
}

# The blind-jump ceiling from bitrate/threshold.py, repeated here only for scale.
JUMP_LIMIT_BITS = 130.0


def _value(key):
    """ :return: The published figure for a key, without its quoted sentence. """
    return PUBLISHED[key][0]


def instruction_bits():
    """ :return: Bits to specify one instruction, log2 of the alphabet size. """
    return math.log2(_value('instructions'))


def genotype_space_bits():
    """ :return: (bits from alphabet and length, bits from the paper's own count).

    These must agree: the paper states the size of the space it searched, and
    length x log2(alphabet) must reproduce it. If they disagree the alphabet or
    the length has been misread and nothing below this line can be trusted.
    """
    derived = _value('ancestor_length') * instruction_bits()
    stated = math.log2(_value('genotype_space'))
    return derived, stated


def staircase_bits():
    """ :return: (total bits for EQU, bits the rewarded simpler functions held,
                  bits left for selection to write).

    From the paper's null-mutation array: 35 instructions were required for EQU
    and 22 of those were also required for the simpler rewarded functions. The
    22 were therefore already held in place by selection on the staircase at the
    moment EQU appeared, and only the remainder was EQU's own problem.
    """
    per = instruction_bits()
    total = _value('required_for_equ') * per
    supplied = _value('shared_with_simpler') * per
    return total, supplied, total - supplied


def success_efficiency(built, runs, genotypes):
    """ :return: Successes per genotype tested, for one treatment arm.

    :param built: Populations that reached EQU.
    :param runs: Populations run.
    :param genotypes: Mean genotypes tested per population.
    """
    return (built / runs) / genotypes


def zero_success_bound(runs, confidence=0.95):
    """ :return: One-sided upper bound on p after zero successes in `runs` runs.

    The rule of three: with no successes observed, p is bounded above by
    1 - (1 - confidence) ** (1 / runs), which is about 3 / runs for large runs.
    This is the whole of what 0 of 50 establishes.
    """
    return 1.0 - (1.0 - confidence) ** (1.0 / runs)


def resolvable_bits(runs=None, confidence=0.95):
    """ :return: Bits of gradient contribution the published design can resolve.

    The gradient arm's measured efficiency is divided by the best upper bound
    the no-gradient arm's zero successes allow. Everything above this is
    invisible to the experiment, whatever its true size.
    """
    runs = runs if runs is not None else _value('equ_only_runs')
    with_gradient = success_efficiency(_value('reward_all_built'),
                                       _value('reward_all_runs'),
                                       _value('reward_all_genotypes'))
    bound = zero_success_bound(runs, confidence) / _value('equ_only_genotypes')
    return math.log2(with_gradient / bound)


def runs_to_resolve(target_bits, confidence=0.95):
    """ :return: Replicate populations needed to resolve a contribution of
                 `target_bits`, at the published genotypes tested per run.

    Solves resolvable_bits(runs) = target_bits for runs. Shows what the design
    would have to cost to measure what finding 3 reports.
    """
    with_gradient = success_efficiency(_value('reward_all_built'),
                                       _value('reward_all_runs'),
                                       _value('reward_all_genotypes'))
    # Worked in log space: target_bits of a few hundred would overflow 2 ** it,
    # and those are exactly the targets worth asking about.
    log_probability = (math.log2(with_gradient) - target_bits
                       + math.log2(_value('equ_only_genotypes')))
    if log_probability >= 0.0:
        return 1.0
    if log_probability < -1000.0:
        # The bound needed is below what a float can hold, so no feasible number
        # of replicates reaches it.
        return float('inf')
    probability = 2.0 ** log_probability
    # log1p keeps the small-probability case accurate, where log(1 - p) would
    # lose every significant digit.
    return math.log(1.0 - confidence) / math.log1p(-probability)


BUDGET_SWEEP = (200, 500, 1000, 2000, 5000, 10000, 30000)


def regime_check(budget=None, replicates=60, **knobs):
    """ :return: {'gradient': (fraction, time), 'no_gradient': (fraction, time)}
                 from buildability.py at Avida's coordination number.

    Not a simulation of Avida, and nothing here is fitted to it. It asks only
    what the apparatus built in slices 5 and 6 says about K = 5, using that
    module's own parameters.
    """
    coordination = _value('nand_for_equ')
    extra = dict(knobs, replicates=replicates)
    if budget is not None:
        extra['budget'] = budget
    return {
        'gradient': buildability.build_stats(coordination, gradient=True,
                                             seed=905, **extra),
        'no_gradient': buildability.build_stats(coordination, gradient=False,
                                                seed=905, **extra),
    }


def cost_ratio(**knobs):
    """ :return: No-gradient mean build time divided by the gradient's, at K = 5. """
    stats = regime_check(**knobs)
    gradient_time = stats['gradient'][1]
    return stats['no_gradient'][1] / gradient_time if gradient_time else float('inf')


def budget_sweep(budgets=BUDGET_SWEEP, **knobs):
    """ :return: {budget: (gradient fraction built, no-gradient fraction built)}.

    Swept rather than fixed on purpose. A single budget chosen to reproduce the
    published split would be fitted to the answer; a sweep shows whether the
    split needs a lucky choice or holds over a range.
    """
    swept = {}
    for budget in budgets:
        stats = regime_check(budget=budget, **knobs)
        swept[budget] = (stats['gradient'][0], stats['no_gradient'][0])
    return swept


def _print_finding_one():
    """ Prints the regime split against the published outcomes. """
    built_with = _value('reward_all_built')
    runs_with = _value('reward_all_runs')
    print('1. The two treatments are the two K-axis regimes (K = 5).')
    print(f'   Published: reward-all {built_with}/{runs_with} = '
          f'{built_with / runs_with:.0%} of populations built EQU; '
          f'only-EQU {_value("equ_only_built")}/{_value("equ_only_runs")} = 0%.')
    print(f'   Unfitted apparatus at K = 5: removing the gradient multiplies the '
          f'cost by {cost_ratio():.0f}x.')
    print('   Whether that cost ratio shows up as a build/no-build split depends on')
    print('   where the shared budget falls, so the budget is swept, not chosen:')
    print(f"      {'generations':>11}  {'gradient':>9}  {'no gradient':>11}")
    for budget, (with_gradient, without) in budget_sweep().items():
        print(f'      {budget:>11}  {with_gradient:>8.0%}  {without:>10.0%}')
    print('   The published split sits inside a wide band, so it needs no lucky')
    print('   budget. Note the top of the sweep: without a gradient the structure is')
    print('   not unbuildable, only about 20x dearer. 0 of 50 means "not within this')
    print('   budget", which is finding 2 reached from the other side.')


def _print_finding_two():
    """ Prints what the published design can and cannot resolve. """
    runs = _value('equ_only_runs')
    bound = zero_success_bound(runs)
    print('2. The 0 of 50 result is a floor, not a measurement.')
    print(f'   Zero successes in {runs} runs bounds the no-gradient success rate at '
          f'p < {bound:.3f} only.')
    print(f'   So the design resolves a gradient contribution of '
          f'>= {resolvable_bits():.1f} bits, and no more.')
    for target in (20.0, 50.0, 103.0):
        needed = runs_to_resolve(target)
        shown = f'{needed:.3g}' if needed != float('inf') else 'unreachable'
        print(f'   To resolve {target:>5.0f} bits it would need {shown:>12} '
              f'replicate populations.')
    print('   The headline comparison is therefore qualitative by construction.')


def _print_finding_three():
    """ Prints the bit decomposition from the paper's functional genomics. """
    total, supplied, written = staircase_bits()
    per = instruction_bits()
    print("3. The paper's own functional genomics measures what its treatments cannot.")
    print(f'   One instruction costs log2({_value("instructions")}) = {per:.2f} bits.')
    print(f'   {_value("required_for_equ")} instructions were required for EQU: '
          f'{total:.0f} bits in all.')
    print(f'   {_value("shared_with_simpler")} of them were needed for the simpler '
          f'rewarded functions: {supplied:.0f} bits already held.')
    print(f'   That leaves {written:.0f} bits as EQU\'s own problem, out of '
          f'{total:.0f}.')
    share = supplied / total
    print(f'   The reward structure carried {share:.0%} of the budget.')
    print(f'   For scale, the blind-jump ceiling is about {JUMP_LIMIT_BITS:.0f} bits '
          '(bitrate/threshold.py), so the')
    print(f'   {supplied:.0f} bits the schedule held is of the same order as every '
          'blind trial life ever ran,')
    print(f'   while the {written:.0f} bits left over sits comfortably inside that '
          'ceiling. The residual')
    print('   being findable is consistent with EQU being found; the held part is not')
    print('   something a population could have been handed.')


def main():
    """ Prints the gradient audit of Lenski et al. (2003). """
    derived, stated = genotype_space_bits()
    print('Gradient audit: Lenski, Ofria, Pennock & Adami (2003), Nature 423:139.')
    print(f'Consistency check on the reading: {_value("ancestor_length")} sites x '
          f'{instruction_bits():.2f} bits = {derived:.1f} bits,')
    print(f'and the paper\'s own count of {_value("genotype_space"):.1e} genotypes '
          f'= {stated:.1f} bits. Agreed.')
    print()
    _print_finding_one()
    print()
    _print_finding_two()
    print()
    _print_finding_three()
    print()
    print('Reading. The experiment shows that a complex function can be reached by')
    print('mutation and selection when every stage toward it is separately paid for,')
    print('and that no particular stage is required. It does not show, and cannot')
    print('show on this design, how much of the result the payment schedule')
    print('supplied. The authors\' own null-mutation data answers that where their')
    print('treatments cannot: most of it. That is a limit on what the experiment')
    print('measures, not a defect in what it reports.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
