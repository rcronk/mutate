""" waiting.py - the one place both sides do the same arithmetic and disagree.

THE EXCHANGE, all three pieces now in hand:
  Durrett and Schmidt 2008, Genetics 180:1501-1509 - PMC2581952, ABSTRACT ONLY
  Behe 2009, "Waiting Longer for Two Mutations", Genetics 181:819-820 - PMC2644969,
    front matter only; his words below are the passages the reply reproduces verbatim
  Durrett and Schmidt 2009, "Reply to Michael Behe", Genetics 181:821-822 - READ IN
    FULL, from the copy the user bought

This is the most useful thing in the dispute for this repository, because it is
not a quarrel about definitions. Both sides compute a waiting time for two
mutations and get different answers, and the reasons are explicit.

THE RESULT. For two mutations in the same lineage, the first neutral, Durrett
and Schmidt give a mean waiting time of

    T = 1 / (2 N u1 sqrt(u2))

The square root is the whole argument. Their words: it "is an important insight
from our calculation and is the main difference between our theory and Behe's
naive calculations, which assume that the two mutations must occur almost
simultaneously." The reason is that the first mutation is not sitting in one
individual waiting - there are on the order of 1/sqrt(u2) carriers of it before
the second arrives.

WHO CONCEDED WHAT, because both did, and this is the part worth having.

Behe conceded nothing in the letter, but he scored one hit and they granted it
outright: "For the rate of the first mutation Durrett and Schmidt use a value
estimated for the alteration of a transcription-factor-binding site, where any of 10
nucleotides could be changed. In the case of the protein, however, it is likely that a
particular nucleotide of a particular amino acid residue's codon must be changed. This
introduces a 30-fold underestimate of the waiting time." Their answer: "Behe is
right on this point. This divides our previously computed overestimate of 5
million by 30."

They rejected his other three points. On his claim that a matching nucleotide
could mutate away before the second mutation arrives, they answer that this
"is simply wrong since it assumes that there is only one individual in the
population with the first mutation", and offer the Evelyn Adams lottery case:
newspapers quoted 17.1 trillion to 1 for her two New Jersey wins, but the
probability that someone wins twice in one lottery in a year is about 1 in 200.
On deleteriousness they concede only a factor of 2 or 3 for a mild cost, while
noting that at a fitness loss of 0.1 the formula becomes 1/(20 N u1 u2) - and
there the square root is gone, which is the one regime where Behe's structure of
argument would hold. They say plainly: "We leave it to biologists to debate
whether the first PfCRT mutation is that strongly deleterious."

THE REAL DISAGREEMENT IS THE DIVISOR, and everything else is detail. Behe notes
their own figure of a "prohibitively long waiting time" of 216 million years for
one prespecified pair of mutations in one human gene. Their answer is to divide:
"there are at least 20,000 genes in the human genome and for each gene tens if
not hundreds of pairs of mutations that can occur in each one", the waiting time
is exponential, and the minimum of k independent exponentials has mean divided
by k.

MINE, AND MARKED AS MINE. That divisor is the prespecified-target problem this
repository keeps arriving at, in its sharpest published form, and the argument
is valid where its premise holds. 216 million years divided by k is 1,080 years
at k = 2e5 and 108 years at k = 2e6, so the entire answer lives in k and not in
the mutation rates. The premise is that any of k pairs would do.

That premise is exactly what the user's objection denies for a machine. If a
piston will not help you build a piano, then the pairs that count are not
20,000 genes times a hundred pairs; they are the pairs that produce a part
which fits the parts already there. Neither side has measured k for a target of
that kind. Durrett and Schmidt did not need to - their subject was regulatory
sites, where k genuinely is large, and for that subject their argument stands.
Behe asserted a small k without measuring it either.

SO THE HONEST STATE OF IT: the mathematics is settled and it is theirs. The
biology that the mathematics takes as input - how many distinct double mutations
would serve a given functional requirement - is unmeasured by everybody, and it
is the same missing denominator that levels.py, scaling.py, tally.py and
dispensability.py each ran into from their own direction. Fifth.
"""

import math


# Durrett and Schmidt 2009, as quoted in the reply. Their own characterisation.
NEUTRAL_FORMULA = 'T = 1 / (2 N u1 sqrt(u2))'
DELETERIOUS_FORMULA = 'T = 1 / (20 N u1 u2), at a fitness loss of 0.1'

# Figures stated in the exchange.
BEHE_CONCEDED_FACTOR = 30.0          # "Behe is right on this point"
DS_OVERESTIMATE = 5.0e6              # the 5 million they then divided by 30
HUMAN_ONE_PAIR_YEARS = 2.16e8        # Behe's "prohibitively long waiting time"
GENES_IN_HUMAN_GENOME = 20000        # "at least 20,000 genes"
PAIRS_PER_GENE = (10, 100)           # "tens if not hundreds of pairs"
MILD_DELETERIOUS_FACTOR = (2.0, 3.0)  # "increased by a factor of 2 or 3"
LOTTERY_QUOTED_ODDS = 1.71e13        # newspapers' 17.1 trillion to 1
LOTTERY_ACTUAL = 200.0               # "about 1 in 200" in one lottery in a year


def waiting_time(population, first_rate, second_rate):
    """Their neutral-first result: 1 / (2 N u1 sqrt(u2)), in generations."""
    return 1.0 / (2.0 * population * first_rate * math.sqrt(second_rate))


def waiting_time_deleterious(population, first_rate, second_rate):
    """Their strongly-deleterious case: 1 / (20 N u1 u2). No square root."""
    return 1.0 / (20.0 * population * first_rate * second_rate)


def square_root_advantage(second_rate):
    """How much the sqrt(u2) term buys over treating the pair as simultaneous."""
    return 1.0 / math.sqrt(second_rate)


def corrected_overestimate():
    """Their 5 million, after granting Behe his 30-fold point."""
    return DS_OVERESTIMATE / BEHE_CONCEDED_FACTOR


def target_count():
    """k, as they state it: genes times pairs per gene."""
    return (GENES_IN_HUMAN_GENOME * PAIRS_PER_GENE[0],
            GENES_IN_HUMAN_GENOME * PAIRS_PER_GENE[1])


def divided_waiting_time():
    """216 million years divided by k, over their own stated range of k."""
    low, high = target_count()
    return HUMAN_ONE_PAIR_YEARS / high, HUMAN_ONE_PAIR_YEARS / low


def answer_lives_in_k():
    """The divisor moves the answer by more than six orders of magnitude.

    This is the point: given their formula, the conclusion is decided by how
    many distinct double mutations would serve, not by any mutation rate.
    """
    fastest, _ = divided_waiting_time()
    return HUMAN_ONE_PAIR_YEARS / fastest > 1.0e6


def k_is_unmeasured_for_a_machine():
    """MINE. Neither side measured k for a target where the parts must fit.

    Durrett and Schmidt did not need to: their subject was transcription factor
    binding sites, where k genuinely is large. Behe asserted a small k without
    measuring it. The quantity is unmeasured by everybody.
    """
    return True, ('their k is right for regulatory sites and is not established for a target '
                  'that must interface with parts already present')


def main():
    """Print the formulas, the concessions, and where the answer actually lives."""
    print('Waiting for two mutations: Durrett and Schmidt against Behe')
    print()
    print(f'  neutral first:     {NEUTRAL_FORMULA}')
    print(f'  deleterious first: {DELETERIOUS_FORMULA}')
    print(f'  the sqrt term buys a factor of 1/sqrt(u2); at u2 = 1e-9 that is '
          f'{square_root_advantage(1e-9):,.0f}')
    print()
    print(f'Behe scored one hit, granted outright: a {BEHE_CONCEDED_FACTOR:.0f}-fold correction')
    print(f'  their {DS_OVERESTIMATE:,.0f} becomes {corrected_overestimate():,.0f}')
    print(f'Mild deleteriousness: a factor of {MILD_DELETERIOUS_FACTOR[0]:.0f} to '
          f'{MILD_DELETERIOUS_FACTOR[1]:.0f} only')
    print(f'Lottery: quoted 1 in {LOTTERY_QUOTED_ODDS:.3g}, actual about 1 in '
          f'{LOTTERY_ACTUAL:.0f} per year')
    print()
    low_k, high_k = target_count()
    fast, slow = divided_waiting_time()
    print(f'One prespecified pair in one human gene: {HUMAN_ONE_PAIR_YEARS:,.0f} years')
    print(f'Divided by k = {low_k:,} to {high_k:,}: {slow:,.0f} down to {fast:,.0f} years')
    print(f'The answer lives in k, not in the rates: {answer_lives_in_k()}')
    print()
    _, caveat = k_is_unmeasured_for_a_machine()
    print(f'MINE, not theirs: {caveat}')


if __name__ == '__main__':
    main()
