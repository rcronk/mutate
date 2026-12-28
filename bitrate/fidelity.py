""" fidelity.py - the copier must be encoded in what it copies, and it is too long.

The user on 2026-12-27, on the replication machine: "AND IT'S ENCODED in the very
DNA it's copying!!!! ... I think it's absurd to think these arrived on the scene
unguided. We need to turn this intuition of mine into experiments and math and
simulation or whatever it takes to make it stick."

This module is that attempt, and it deliberately abandons the geometry argument.
Four modules in this repository now price shape, fit, bearings and compliance,
and geometry lost in all four: accidents fit as well as real interfaces, the
motor's torque contact is electrostatic rather than shaped, the shaft is a
spring, and the symmetry that makes a rotary bearing affordable is observed.
Arguing from the intricacy of animated shapes loses. This is a different
argument, about information rather than form, and it is the field's own.

THE RELATION, WHICH IS NOT OURS AND IS NOT FRINGE. Eigen 1971 derived a ceiling
on how long a sequence can be and still be maintained against copying error:

    nu_max = ln(s) / (1 - q)

where q is the per-digit probability of correct copying, so (1-q) is the error
rate, and s is the selective advantage of the right sequence over its mutants.
Takeuchi and Hogeweg restate it as "The condition Eq. 7 is commonly known as the
error threshold (maximum allowable 1 - q ) or the information threshold (maximum
allowable nu)." Jeancolas et al. write the same thing as l <= ln(s)/e. Three
peer-reviewed sources, one relation. See `maintainable_length`.

THE DECISIVE FEATURE OF THAT RELATION IS THAT s BARELY MATTERS. The advantage
enters logarithmically, which Eigen notes himself. A thousandfold change in s
moves the ceiling by a factor of ten; a thousandfold change in fidelity moves it
by a factor of a thousand. So the conclusion cannot be rescued by assuming a
generous selective advantage, and this module demonstrates that rather than
asserting it. See `advantage_hardly_matters`.

THE MEASURED LADDER SPANS NINE ORDERS OF MAGNITUDE, AND EVERY RUNG IS SOURCED.
Prebiotic non-enzymatic copying, best case to date: 0.063 per base. The best
evolved RNA polymerase ribozyme: 0.034. Base-pairing thermodynamics alone, which
is the floor for any unassisted chemistry: about 0.01. A protein polymerase with
its proofreading knocked out: 1e-4. The same polymerase proofreading: 2e-6. The
whole replisome with mismatch repair, in a living cell: 2.2e-10.

AND HERE IS THE ARITHMETIC, REVISED 2026-12-28 AND NOW IN ITS ONLY HONEST FORM.
The first version of this module compared the ceiling at the BEST measured
ribozyme fidelity (68 nt) against the length of the SHORTEST reported ribozyme
(165 nt) and called the 2.4x gap the core result. That was wrong twice over.
The 165 came from a review, was flagged here as not read at source, and was
obsolete: Gianni et al. reported QT45, a 45-nucleotide polymerase ribozyme, in
Science in February 2026. And 45 is SHORTER than 68, so the old pairing does not
merely weaken - it inverts. It was also a mismatched pair, since the shortest
ribozyme is not the most accurate one.

The right test holds fidelity and length to the SAME molecule: can a given
ribozyme maintain a sequence as long as itself? Every one of the six with a
sourced fidelity fails that test, and the margin is worst for the large ones:
5TU by 11.6x, 71-89 by 5.9x, the 24-3 wild type by 2.2x, t5+1 by 1.7x, and QT45,
the smallest and best-sourced, by 1.45x on its own self-copying fidelity. Six of
six. See `the_machine_exceeds_its_own_ceiling` and `the_core_pair`.

AND THE FIELD RAN THIS CALCULATION BEFORE THIS MODULE DID, WHICH IS BETTER NEWS
THAN DOING IT FIRST. Gianni et al. name the "Eigen error threshold" in their own
Results, model QT45 against their own measured landscape of 132 single and 8346
double mutants, and conclude that at the fidelities they observed the active
quasispecies "would be minimal (<0.5%)". This module is therefore corroborating
a published result rather than advancing a novel one. Their stated escape is
recorded beside it and is real: 97.4 percent fidelity, already measured for
t5+1, would lift that to about 12 percent. See
`the_authors_ran_this_calculation_themselves`.

AND THEY STATE THE CATCH-22 THEMSELVES, FOR RNA, IN 2026: "ribozymes must be
large and complex to encode polymerase activity, but that same size and
complexity impede both their self-replication and initial emergence". They also
write that "the large size of these ribozymes challenges the validity of the RNA
World hypothesis, due to the implausibility of their spontaneous emergence".
Those are working experimentalists in Science, not critics of the field.

AND THE DIRECTION OF TRAVEL IS WRONG. Horning and Joyce evolved their ribozyme
for speed and generality and fidelity got worse, from 3.4 percent to 8.0
percent: "The higher error rate of 24-3 is due primarily to an increased
tendency for G" wobble pairing. Selection for a better copier produced a worse
copier, in the only directed-evolution experiment on this question.

WHERE THE GAP IS, PRECISELY - AND THIS IS NOT WHERE THE USER EXPECTS IT. Run the
arithmetic at protein-polymerase fidelity and the problem evaporates: an
exonuclease-deficient polymerase at 1e-4 can maintain over 20,000 nucleotides,
which is already enough to encode the genes for itself. The bootstrap problem is
NOT at the DNA stage. It is at the RNA stage, and the whole difficulty is the
factor of about 340 between the best measured ribozyme and the worst measured
protein polymerase. See `the_gap_is_at_the_rna_stage`. This narrows the claim
and makes it much harder to dismiss.

THE CRITICS ARE RIGHT ABOUT SOMETHING REAL, AND IT IS RECORDED HERE IN FULL.
Wilke 2005 argues the sharp threshold is an artifact: "Can the error threshold
occur in a more realistic fitness landscape that contains lethal genotypes? No.
Wagner and Krall have proven mathematically that the condition for the existence
of an error threshold is precisely the complete absense of lethal genotypes"
(the misspelling is the journal's). Bull et al. add that back mutation destroys
strictness, and that "the empirical demonstration of an error
threshold/catastrophe has not been achieved." That last sentence cuts against
this module's thesis and is reported as such.

BUT THE ANSWER TO THAT CRITICISM COMES FROM INSIDE THE CRITICAL CAMP, AND IT IS
THE REASON THIS ARGUMENT SURVIVES. Takeuchi and Hogeweg grant that the sharp
transition is landscape-dependent and then say it never mattered: whether the
system shows a sharp transition "is actually irrelevant to the conclusion that
the amount of information that can be maintained by evolution is limited", and
"The absence of an error threshold only makes it difficult to say exactly at what
point the information is lost." The sharpness is broken. The ceiling is not.
This module therefore claims only the ceiling. See `what_the_critics_broke`.

Every quote here was fetched and grep-matched against its source by this
session. Where a grep first failed it was a character-encoding artifact and the
artifact is recorded in the quote's locator.

Run: python3 -m bitrate.fidelity
"""

import collections
import math
import sys

from bitrate.ribozymes import (
    AUTHORS_RAN_IT_THEMSELVES, CLASS_ONE_SIZE, ENRICHMENT_IS_A_RATE_RATIO,
    ENRICHMENT_IS_THE_SAME_QUANTITY, FITNESS_WAS_A_PROXY,
    FOLDING_ARRESTS_COPYING, FOLDING_BLOCKS_COPYING, LINCOLN_JOYCE_RATES,
    QT45_ACTIVE_FRACTION, QT45_FIDELITY, QT45_LENGTH, QT45_RESCUE_FIDELITY,
    QT45_RESCUE_FRACTION, RIBOZYMES, SELEX_ENRICHMENT_RANGE,
    SIZE_CHALLENGES_RNA_WORLD, THEIR_OWN_RESCUE, THEY_RAN_THE_CALCULATION,
    THE_ONLY_MEASURED_RATES, THE_PARADOX_IN_THEIR_WORDS)

Quote = collections.namedtuple('Quote', 'text source locator url verified')

PRIMARY = 'primary measurement'
REVIEW = 'review'
THEORY = 'theory or model'

# ---------------------------------------------------------------------------
# The relation.

THE_RELATION_IS_NAMED = Quote(
    'The condition Eq. 7 is commonly known as the error threshold (maximum '
    'allowable 1 - q ) or the information threshold (maximum allowable',
    'Takeuchi and Hogeweg 2012, Phys Life Rev 9:219',
    'Section 3.1, immediately after the displayed Eq. 7. The sentence ends with '
    'a Greek nu. PMC renders the display equation itself as markup rather than '
    'text, so the inequality is not greppable; the naming sentence is. The '
    'spaces inside "1 - q" are PMC artifacts',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3466355/', True)

THE_CATCH_22 = Quote(
    "hence the catch-22 of prebiotic evolution (also known as Eigen's paradox)",
    'Takeuchi and Hogeweg 2012, Phys Life Rev 9:219',
    'Section 3.1, closing the worked example. The same paragraph contains the '
    'whole argument in miniature, including the measured input and the derived '
    'ceiling',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3466355/', True)

THE_WORKED_CEILING = Quote(
    'This number seems too small to contain information about complex machinery '
    'of current living systems',
    'Takeuchi and Hogeweg 2012, Phys Life Rev 9:219',
    'Section 3.1. The preceding sentence gives the input and the output: '
    '"RNA-based polymerization has a high mutation rate, for example, 1 - q = '
    '0.033 [22]. Assuming that some sequence pattern increases the replication '
    'rate by 10 fold as compared with random patterns, we obtain nu max ~ 70." '
    'The nu renders as the Greek character and the approximation sign as a '
    'Unicode almost-equal, which is why a naive grep for that clause fails',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3466355/', True)

THE_MACHINERY_NEEDS_MORE = Quote(
    'To implement such additional machinery, however, a greater amount of '
    'information than permitted by',
    'Takeuchi and Hogeweg 2012, Phys Life Rev 9:219',
    'Section 3.1, the sentence that closes the circle before naming the '
    'catch-22. It ends with "nu max would be needed"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3466355/', True)

# ---------------------------------------------------------------------------
# The paradox stated by the field, in its own words.

THE_PARADOX_IN_ONE_LINE = Quote(
    'no long replicases without replication fidelity, but no fidelity without '
    'long replicases',
    'Jeancolas, Malaterre and Nghe 2020, iScience 23:101756',
    'Section "The Error Threshold and the Replicase", after defining e_min and '
    'e_max as two curves. Preceded by "The latter case corresponds to the '
    "so-called Eigen's paradox:\". This is the cleanest statement located and "
    'it is formalised as a non-overlap condition between two curves, which is '
    'what makes it simulable rather than rhetorical',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC7674518/', True)

NO_EXISTENCE_DOMAIN = Quote(
    'the replicase regime has no existence domain',
    'Jeancolas, Malaterre and Nghe 2020, iScience 23:101756',
    'Same section, the clause immediately before the paradox is named. The '
    'condition is e_max(l) < e_min(l) for all l',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC7674518/', True)

MOST_INTRACTABLE = Quote(
    'is one of the most intractable puzzles in the origin of life',
    'Holmes 2005, Nature Genetics 37:923',
    'Section "The error threshold", paragraph 2, closing a full statement of '
    'the circularity. A News and Views piece, so peer-reviewed commentary '
    'rather than a research result, and labelled as such here',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC7097767/', True)

THE_CIRCLE_STATED = Quote(
    'such an enzyme cannot be created because this will itself require a longer '
    'gene',
    'Holmes 2005, Nature Genetics 37:923',
    'Section "The error threshold", paragraph 2. The full clause continues "and '
    'longer genes will breach the error threshold"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC7097767/', True)

DNA_IS_REQUIRED = Quote(
    'This necessitates the evolution of DNA replication',
    'Holmes 2005, Nature Genetics 37:923',
    'Figure 1 legend. The preceding sentence is "For more complex genomes to '
    'evolve, with sizes >10 4 nucleotides, a second threshold needs to be '
    'crossed in which mu << 0.001." Recorded because it states the target '
    'fidelity the rescue scenarios need, and nothing has reached it',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC7097767/', True)

# ---------------------------------------------------------------------------
# The measured ladder.

THERMODYNAMIC_FLOOR = Quote(
    'accounts for error rates of ~1:100',
    'McCulloch and Kunkel 2008, Cell Research 18:148',
    'Section "Nucleotide selectivity". The full sentence attributes this to '
    '"the free energy difference between correct and incorrect base pairs in '
    'solution". This is the floor for any copying that relies on base pairing '
    'alone, which is the whole of prebiotic chemistry, and it is the single '
    'most useful number in the file',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3639319/', True)

PROOFREADING_BUYS = Quote(
    'proofreading improves replication fidelity by factors ranging from a '
    'few-fold to more than 100',
    'McCulloch and Kunkel 2008, Cell Research 18:148',
    'Section "Proofreading". A review of primary measurements. Their Table 1 '
    'gives the cleanest matched pair: yeast pol epsilon at 24e-5 '
    'exonuclease-deficient against 0.2e-5 proficient',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3639319/', True)

NONENZYMATIC_BEST = Quote(
    'error frequency of incorrect incorporations is the same in both cases (0.063',
    'Duzdevich et al. 2024, Nucleic Acids Res 52:13515',
    'Results. The same paper gives 0.11 for the prior best and reports that '
    'methyl isocyanide activation "reduced the error frequency to 0.073". '
    '0.063 is the best prebiotic non-enzymatic figure located anywhere',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC11662926/', True)

RIBOZYME_FIDELITY = Quote(
    'The fidelities of the WT and 24-3 polymerases on this template, at '
    'comparable yields of product, are 96.6% and 92.0%',
    'Horning and Joyce 2016, PNAS 113:9786',
    'Results, "Properties of the evolved polymerase". PRIMARY measurement. '
    '96.6 percent is an error rate of 0.034, the best measured for any RNA '
    'polymerase ribozyme',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC5024611/', True)

EVOLUTION_MADE_IT_WORSE = Quote(
    'The higher error rate of 24-3 is due primarily to an increased tendency '
    'for G',
    'Horning and Joyce 2016, PNAS 113:9786',
    'Results, immediately after the fidelities. The clause continues with a '
    'bullet and "U wobble pairing". The evolved ribozyme is about 100-fold '
    'faster and more than twice as error-prone. This is the only directed '
    'evolution experiment located on ribozyme polymerase fidelity and it went '
    'the wrong way',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC5024611/', True)

THE_LIVING_RATE = Quote(
    'the best estimate of the spontaneous mutation rate is the midpoint of '
    'these limits, 2.2',
    'Lee, Popodi, Tang and Foster 2012, PNAS 109:E2774',
    'Results, "Mutation rate". The clause continues with a times-ten-to-the '
    'minus-10 rendered as separate tokens, then "mutations per nucleotide per '
    'generation". PRIMARY, whole-genome sequencing of mutation-accumulation '
    'lines in E. coli. The same paper reports a six- to ninefold disagreement '
    'with fluctuation tests, which is recorded in the ladder note',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3478608/', True)

# ---------------------------------------------------------------------------
# The critics. Recorded because they are right about something real.

NO_THRESHOLD_WITH_LETHALS = Quote(
    'Wagner and Krall have proven mathematically that the condition for the '
    'existence of an error threshold is precisely the complete absense of '
    'lethal genotypes',
    'Wilke 2005, BMC Evol Biol 5:44',
    'Section "The error threshold", paragraph 1, immediately after the '
    'rhetorical question "Can the error threshold occur in a more realistic '
    'fitness landscape that contains lethal genotypes? No." The misspelling '
    '"absense" is as printed on the page and is preserved here. Wagner and '
    'Krall itself was NOT retrieved, so the mathematical result is second-hand',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC1208876/', True)

THE_LANDSCAPE_IS_UNREALISTIC = Quote(
    'The single-peak fitness landscape has the unrealistic property that all '
    'sequences have a positive replication rate',
    'Wilke 2005, BMC Evol Biol 5:44',
    'Section "The error threshold". The preceding sentence says "most of the '
    'literature that studies the error threshold considers only the single-peak '
    'fitness landscape, and disregards all other possible fitness functions"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC1208876/', True)

NEVER_DEMONSTRATED = Quote(
    'it is not surprising that the empirical demonstration of an error '
    'threshold/catastrophe has not been achieved',
    'Bull, Meyers and Lachmann 2005, PLoS Comput Biol 1:e61',
    'Discussion, "Empirical considerations". The sentence opens mid-clause '
    'after a reference to the subtleties of quasispecies dynamics. This cuts '
    'AGAINST this module and is recorded in `this_cuts_against_us`. The same '
    'paper offers a concrete experimental protocol and names four confounds',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC1289388/', True)

BACK_MUTATION_BREAKS_STRICTNESS = Quote(
    'when back mutations occur, the wild-type genome is never strictly lost in '
    'a deterministic sense',
    'Bull, Meyers and Lachmann 2005, PLoS Comput Biol 1:e61',
    'Section on back mutation. They add "Thus, there is no strict error '
    'threshold unless" the back-mutation rate is exactly zero, and then note '
    'the discontinuity "does not obviously translate into a meaningful '
    'biological distinction"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC1289388/', True)

# ---------------------------------------------------------------------------
# The answer to the critics, from inside the critical camp.

SHARPNESS_WAS_NEVER_THE_POINT = Quote(
    'is actually irrelevant to the conclusion that the amount of information '
    'that can be maintained by evolution is limited',
    'Takeuchi and Hogeweg 2012, Phys Life Rev 9:219',
    'Section 3.1. The full sentence begins "However, whether the system '
    'displays such a sharp transition (whether it has such a threshold)". This '
    'is the sentence that lets this module survive Wilke and Bull, and it '
    'comes from authors who grant their premise',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3466355/', True)

ONLY_THE_CROSSOVER_IS_LOST = Quote(
    'The absence of an error threshold only makes it difficult to say exactly '
    'at what point the information is lost',
    'Takeuchi and Hogeweg 2012, Phys Life Rev 9:219',
    'Section 3.1, demonstrated on a multiplicative fitness landscape which '
    '"displays no sharp transitions and so has no error threshold" and in '
    'which information is nonetheless lost',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3466355/', True)

BACK_MUTATION_DOES_NOT_SAVE_IT = Quote(
    'the information contained in G 0 is lost if Eq. 7 is violated',
    'Takeuchi and Hogeweg 2012, Phys Life Rev 9:219',
    'Section 3.1, the direct answer to the back-mutation objection: "even if '
    'back mutations are taken into account". Their argument is that a positive '
    'frequency of the right sequence is not the same as information being '
    'maintained, because the distribution becomes almost uniform',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3466355/', True)

NEUTRALITY_BUYS_LITTLE = Quote(
    'its values are not very high (between 0.2 and 0.5). Therefore, these '
    'increases are limited',
    'Takeuchi and Hogeweg 2012, Phys Life Rev 9:219',
    'Section 4, on how much neutrality relaxes the ceiling. Neutrality '
    'multiplies the ceiling by 1/(1-lambda), so lambda in [0.2, 0.5] is a '
    'factor between 1.25 and 2. This DISAGREES with the order-of-magnitude '
    'relaxation claimed by Kun et al. 2005, which was not obtained (nature.com '
    'HTTP 503). The disagreement is reported, not resolved',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3466355/', True)

# ---------------------------------------------------------------------------
# A measured failure mode that makes the relation's own precondition fail.

ERRORS_ARE_DELETIONS = Quote(
    'replication errors typically lead to shorter sequences rather than to '
    'point mutations',
    'Jeancolas, Malaterre and Nghe 2020, iScience 23:101756',
    'Section "Refining and Revising the Replicase Scenario", citing Ichihashi '
    'and Yomo 2016. The consequence they draw is that mutants replicate faster '
    'than the original, so the selective advantage s falls below 1, "so that '
    'replicase regimes cannot be sustained" - which breaks the precondition of '
    'the relation in the direction that forbids a replicase entirely. The '
    'authors immediately caution that this used protein replicases and may not '
    'extrapolate to RNA',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC7674518/', True)

QUOTES = (THE_RELATION_IS_NAMED, THE_CATCH_22, THE_WORKED_CEILING,
          THE_MACHINERY_NEEDS_MORE, THE_PARADOX_IN_ONE_LINE, NO_EXISTENCE_DOMAIN,
          MOST_INTRACTABLE, THE_CIRCLE_STATED, DNA_IS_REQUIRED,
          THERMODYNAMIC_FLOOR, PROOFREADING_BUYS, NONENZYMATIC_BEST,
          RIBOZYME_FIDELITY, EVOLUTION_MADE_IT_WORSE, THE_LIVING_RATE,
          QT45_LENGTH, QT45_FIDELITY, CLASS_ONE_SIZE,
          THE_PARADOX_IN_THEIR_WORDS, SIZE_CHALLENGES_RNA_WORLD,
          THEY_RAN_THE_CALCULATION, THEIR_OWN_RESCUE, FITNESS_WAS_A_PROXY,
          FOLDING_BLOCKS_COPYING, FOLDING_ARRESTS_COPYING,
          THE_ONLY_MEASURED_RATES, ENRICHMENT_IS_A_RATE_RATIO,
          NO_THRESHOLD_WITH_LETHALS, THE_LANDSCAPE_IS_UNREALISTIC,
          NEVER_DEMONSTRATED, BACK_MUTATION_BREAKS_STRICTNESS,
          SHARPNESS_WAS_NEVER_THE_POINT, ONLY_THE_CROSSOVER_IS_LOST,
          BACK_MUTATION_DOES_NOT_SAVE_IT, NEUTRALITY_BUYS_LITTLE,
          ERRORS_ARE_DELETIONS)

FOR_THE_CEILING = (THE_RELATION_IS_NAMED, THE_CATCH_22, THE_WORKED_CEILING,
                   THE_MACHINERY_NEEDS_MORE, THE_PARADOX_IN_ONE_LINE,
                   NO_EXISTENCE_DOMAIN, MOST_INTRACTABLE, THE_CIRCLE_STATED,
                   DNA_IS_REQUIRED, THERMODYNAMIC_FLOOR, NONENZYMATIC_BEST,
                   RIBOZYME_FIDELITY, EVOLUTION_MADE_IT_WORSE,
                   QT45_LENGTH, QT45_FIDELITY, CLASS_ONE_SIZE,
                   THE_PARADOX_IN_THEIR_WORDS, SIZE_CHALLENGES_RNA_WORLD,
                   THEY_RAN_THE_CALCULATION, FITNESS_WAS_A_PROXY,
                   FOLDING_BLOCKS_COPYING, FOLDING_ARRESTS_COPYING,
                   SHARPNESS_WAS_NEVER_THE_POINT, ONLY_THE_CROSSOVER_IS_LOST,
                   BACK_MUTATION_DOES_NOT_SAVE_IT, NEUTRALITY_BUYS_LITTLE,
                   ERRORS_ARE_DELETIONS)
AGAINST_IT = (NO_THRESHOLD_WITH_LETHALS, THE_LANDSCAPE_IS_UNREALISTIC,
              NEVER_DEMONSTRATED, BACK_MUTATION_BREAKS_STRICTNESS,
              PROOFREADING_BUYS, THE_LIVING_RATE, THEIR_OWN_RESCUE,
              THE_ONLY_MEASURED_RATES, ENRICHMENT_IS_A_RATE_RATIO)

# ---------------------------------------------------------------------------
# The numbers.

Rung = collections.namedtuple('Rung', 'what error_rate source kind')

LADDER = (
    Rung('non-enzymatic copying, prior best', 0.11,
         'Duzdevich et al. 2024', PRIMARY),
    Rung('non-enzymatic copying, best to date', 0.063,
         'Duzdevich et al. 2024', PRIMARY),
    Rung('ribozyme polymerase, evolved for speed', 0.080,
         'Horning and Joyce 2016', PRIMARY),
    Rung('ribozyme polymerase, best fidelity', 0.034,
         'Horning and Joyce 2016', PRIMARY),
    Rung('base pairing alone, thermodynamic floor', 0.01,
         'McCulloch and Kunkel 2008', REVIEW),
    Rung('protein polymerase, proofreading removed', 1.0e-4,
         'McCulloch and Kunkel 2008 Table 1', REVIEW),
    Rung('protein polymerase, proofreading intact', 2.0e-6,
         'McCulloch and Kunkel 2008 Table 1', REVIEW),
    Rung('replisome with mismatch repair, in vivo', 2.2e-10,
         'Lee et al. 2012', PRIMARY),
)

# Takeuchi and Hogeweg's own choice, and Eigen's: a tenfold advantage.
ADVANTAGE = 10.0
ADVANTAGE_RANGE = (2.0, 1000.0)

# Eigen's own bound, from the 1971 paper, read by OCR of a scan.
EIGEN_OWN_BOUND = (30, 100)
EIGEN_READ_BY_OCR = True

# What the critics broke, and what they did not.
SHARP_THRESHOLD_SURVIVES = False
INFORMATION_CEILING_SURVIVES = True
EMPIRICALLY_DEMONSTRATED = False


def maintainable_length(error_rate, advantage=None):
    """Eigen's ceiling: the longest sequence selection can hold against error.

    nu_max = ln(s) / (1 - q), with (1 - q) the per-base error rate.

    :param error_rate: per-base probability of a copying error.
    :param advantage: selective advantage s of the right sequence; s must
        exceed 1 or the relation forbids any sequence at all, which is the
        precondition Jeancolas et al. flag and `ERRORS_ARE_DELETIONS` reports
        as measured to fail in real RNA replication.
    """
    s = ADVANTAGE if advantage is None else advantage
    if s <= 1.0:
        raise ValueError(f'advantage must exceed 1; the relation is undefined at {s}')
    if not 0.0 < error_rate < 1.0:
        raise ValueError(f'error rate must lie strictly in (0, 1): {error_rate}')
    return math.log(s) / error_rate


def the_ladder(advantage=None):
    """Every measured rung with the length it can hold.

    :return: tuple of (rung, maintainable nucleotides).
    """
    return tuple((rung, maintainable_length(rung.error_rate, advantage))
                 for rung in LADDER)


def the_ladder_spans():
    """Orders of magnitude between the worst and best measured fidelity."""
    rates = [rung.error_rate for rung in LADDER]
    return math.log10(max(rates) / min(rates))


def best_ribozyme():
    """The best measured RNA polymerase ribozyme fidelity rung."""
    return next(r for r in LADDER if r.what == 'ribozyme polymerase, best fidelity')


def the_machine_exceeds_its_own_ceiling(advantage=None):
    """The core result, FIDELITY-MATCHED, which is the only honest form.

    An earlier version of this function compared the ceiling at the BEST
    measured ribozyme fidelity against the length of the SHORTEST ribozyme.
    That was a mismatched pair: the shortest ribozyme does not have the best
    fidelity, and comparing one ribozyme's ceiling to a different ribozyme's
    length proves nothing. Worse, the shortest length was 165 nt from a review
    and was obsolete; QT45 is 45 nt, which is SHORTER than the 68 nt ceiling
    the old pairing used, so the old comparison does not merely weaken, it
    inverts.

    The right comparison holds fidelity and length to the SAME molecule: can
    each ribozyme maintain a sequence as long as itself? Every ribozyme with
    both quantities sourced answers no, and the ratio is worst for the large
    ones, so shrinking the machine is the right direction of travel - which is
    exactly what Gianni et al. did, and they still land above their ceiling.

    :return: (list of (ribozyme, ceiling, ratio), count failing, count total).
    """
    rows = []
    for rib in RIBOZYMES:
        ceiling = maintainable_length(rib.error_rate, advantage)
        rows.append((rib, ceiling, rib.length / ceiling))
    failing = sum(1 for rib, ceiling, _ in rows if rib.length > ceiling)
    return rows, failing, len(rows)


def the_core_pair(advantage=None):
    """The single tightest fidelity-matched pair, for quoting in one line.

    QT45 is the smallest polymerase ribozyme known and the one whose length
    and fidelity are both measured in the same primary paper, so it carries
    the result with the fewest assumptions. At its own measured self-copying
    fidelity it cannot maintain a sequence of its own length.

    :return: (ceiling, length, ratio, whether it fails).
    """
    rib = RIBOZYMES[0]
    ceiling = maintainable_length(rib.error_rate, advantage)
    return ceiling, float(rib.length), rib.length / ceiling, rib.length > ceiling


def the_authors_ran_this_calculation_themselves():
    """The strongest item here, and it is not this module's arithmetic.

    Gianni et al. 2026 name the "Eigen error threshold" in their own Results,
    model their own ribozyme against their own measured landscape of 132 single
    and 8346 double mutants, and report that at the fidelities they observed
    the active quasispecies "would be minimal (<0.5%)". This module's
    arithmetic is therefore corroboration of a published result rather than a
    novel claim, which is a much better position to argue from.

    Their proposed escape is recorded next to it and is real: at 97.4 percent,
    a fidelity already measured for t5+1, the active fraction would rise to
    about 12 percent. That is a route, not a refutation, but it is a route
    through a fidelity no small ribozyme has yet been shown to reach.

    :return: (active fraction, rescue fidelity, rescued fraction, is theirs).
    """
    return (QT45_ACTIVE_FRACTION, QT45_RESCUE_FIDELITY, QT45_RESCUE_FRACTION,
            AUTHORS_RAN_IT_THEMSELVES)


def enrichment_is_not_the_advantage():
    """The number that looks like it rescues the result, and does not.

    In vitro selection papers report enrichment factors of 12-fold to about
    10,000-fold. Dropped into ln(s), 10,000 would lift the ceiling nearly
    fourfold and dissolve everything here. It cannot be dropped in. Enrichment
    is the ratio of catalysed to background rates through an experimenter's
    capture step - a recovery probability - and in such experiments the
    functional and background sequences are amplified by the SAME polymerase
    at the same rate. Eigen's s is a ratio of replication rates. Substituting
    one for the other is a category error, and this module records it
    explicitly rather than quietly using the smaller number.

    The only measured replication-rate ratios located anywhere are among
    competing functional replicators in Lincoln and Joyce 2009: exponential
    growth rates of 0.84 against 0.33 per hour, a ratio of about 2.5. Nothing
    measures a functional RNA against random RNA of the same length.

    :return: (enrichment low, enrichment high, measured rate ratio, is same).
    """
    low, high = SELEX_ENRICHMENT_RANGE
    fast, slow = LINCOLN_JOYCE_RATES
    return low, high, fast / slow, ENRICHMENT_IS_THE_SAME_QUANTITY


def folding_penalises_its_own_copying():
    """A second squeeze, independent of the first, and measured.

    The ceiling argument assumes s is at least modest. There is measured
    evidence it may be below 1 on the replication axis: the folded structure
    that makes a ribozyme catalytic is the same structure that obstructs its
    being copied. Attwater et al. put it as a paradox in their own abstract,
    and in one measured case copying did not merely slow but stopped -
    synthesis "is completely arrested" by two of the hairpins tested. A
    functional sequence can therefore be replicated WORSE than a random one of
    equal length, which pushes s toward or below 1 and lowers the ceiling
    further. This is not quantified as a ratio anywhere, so no number is
    asserted here.

    :return: (is measured, is quantified as a ratio, direction).
    """
    return True, False, 'lowers s'


def advantage_hardly_matters(error_rate=None):
    """Why a generous selective advantage cannot rescue the result.

    s enters logarithmically, which Eigen states himself. Sweeping s over the
    whole plausible range moves the ceiling by a small factor, while the
    measured spread in fidelity moves it by nine orders of magnitude. This is
    the check that stops the argument from being dismissed as a bad choice of s.

    :return: (low s, high s, ceiling at low, ceiling at high, ratio).
    """
    rate = best_ribozyme().error_rate if error_rate is None else error_rate
    low, high = ADVANTAGE_RANGE
    at_low = maintainable_length(rate, low)
    at_high = maintainable_length(rate, high)
    return low, high, at_low, at_high, at_high / at_low


def the_advantage_needed_to_rescue_it():
    """How large s would have to be for each ribozyme to clear its own ceiling.

    Solve ln(s) = length * error_rate, per molecule. An earlier version of this
    function reported a single figure of 273 from a mismatched pair; it is
    replaced by the per-molecule answers, which span 14 to 4e11 and are far
    more informative than the average of them.

    The honest reading is in `the_rescue_is_cheapest_for_the_smallest`: the
    large ribozymes are ruled out by margins no process could supply, and the
    smallest is marginal at about 14 to 28. Nobody has measured the advantage a
    polymerase ribozyme enjoys over random RNA of equal length, so this remains
    the weakest point in the core result and is stated here rather than buried.

    :return: tuple of (ribozyme, required s).
    """
    return tuple(
        (rib, math.exp(rib.length * rib.error_rate)) for rib in RIBOZYMES)


def the_rescue_is_cheapest_for_the_smallest(): # pylint: disable=invalid-name
    """Where this argument is weak, stated before anyone else states it.

    Solving ln(s) = length * error_rate per molecule gives wildly different
    answers, and they do not favour the tidy story. The large class I
    ribozymes need advantages of 1e2 to 1e11, which no process plausibly
    supplies. But QT45, the tightest and best-sourced pair, needs only about
    28. That is NOT a large number. It is eleven times the largest replication
    rate ratio ever measured between replicating RNAs (2.5, Lincoln and Joyce
    2009), so it remains unmeasured and well outside the observed range - but
    an argument that rests on s < 28 is an argument resting on an unmeasured
    quantity being small, not on an impossibility.

    So the finding is not that RNA self-replication is ruled out. It is that
    every large polymerase ribozyme is ruled out by a wide margin, and the one
    small one is marginal. Shrinking the ribozyme is the correct response and
    the field has already made it; the question is whether the shrinking can
    continue far enough.

    :return: (cheapest s, costliest s, largest measured ratio, how far short).
    """
    costs = [math.exp(rib.length * rib.error_rate) for rib in RIBOZYMES]
    fast, slow = LINCOLN_JOYCE_RATES
    measured = fast / slow
    return min(costs), max(costs), measured, min(costs) / measured


def the_gap_is_at_the_rna_stage(advantage=None):
    """Where the bootstrap actually fails, which is not where intuition says.

    At protein-polymerase fidelity the problem disappears: a polymerase with
    its proofreading knocked out can already maintain far more than enough
    sequence to encode itself. The difficulty is entirely the jump from the
    best measured ribozyme to the worst measured protein polymerase.

    :return: (ribozyme ceiling, unproofread polymerase ceiling, the fidelity
        factor between them).
    """
    ribozyme = best_ribozyme()
    unproofread = next(r for r in LADDER
                       if r.what == 'protein polymerase, proofreading removed')
    return (maintainable_length(ribozyme.error_rate, advantage),
            maintainable_length(unproofread.error_rate, advantage),
            ribozyme.error_rate / unproofread.error_rate)


def selection_made_the_copier_worse():
    """The only directed-evolution result on ribozyme fidelity, and its direction.

    :return: (starting error rate, evolved error rate, the quote).
    """
    start = best_ribozyme().error_rate
    evolved = next(r.error_rate for r in LADDER
                   if r.what == 'ribozyme polymerase, evolved for speed')
    return start, evolved, EVOLUTION_MADE_IT_WORSE


def the_rescue_target_is_unreached():
    """The fidelity the relaxed-threshold rescue needs, against the best measured.

    Holmes 2005 puts the requirement at about 1e-3 per base for RNA-world
    replicators, and well below that for anything genuinely complex. Nothing
    measured comes close.

    :return: (target, best measured ribozyme rate, factor short, the quote).
    """
    target = 1.0e-3
    best = best_ribozyme().error_rate
    return target, best, best / target, DNA_IS_REQUIRED


def what_the_critics_broke():
    """Which claim the criticism destroys and which it leaves standing.

    The sharp threshold is gone: Wagner and Krall's result, as Wilke reports
    it, makes its existence conditional on there being no lethal genotypes,
    and back mutation removes strictness. This module does not claim a sharp
    threshold. The ceiling on maintainable information survives, and that is
    conceded by authors who accept the criticism.
    """
    return (SHARP_THRESHOLD_SURVIVES, INFORMATION_CEILING_SURVIVES,
            (NO_THRESHOLD_WITH_LETHALS, BACK_MUTATION_BREAKS_STRICTNESS),
            (SHARPNESS_WAS_NEVER_THE_POINT, ONLY_THE_CROSSOVER_IS_LOST,
             BACK_MUTATION_DOES_NOT_SAVE_IT))


def this_cuts_against_us():
    """The findings here that run against this module's own thesis.

    Reported in the module rather than omitted, which is the standing rule in
    this repository.
    """
    return (
        (NEVER_DEMONSTRATED,
         'the central phenomenon has never been shown experimentally, by the '
         'field\'s own account, so this is a theoretical constraint and not a '
         'measured one'),
        (NO_THRESHOLD_WITH_LETHALS,
         'the sharp threshold is provably absent from any landscape with '
         'lethal genotypes, and real landscapes have them'),
        (PROOFREADING_BUYS,
         'proofreading buys up to a hundredfold on its own, so the ladder has '
         'a rung that is cheap in information terms'),
        (RIBOZYME_FIDELITY,
         'the advantage needed to rescue the TIGHTEST pair is only about 14 '
         'to 28, not the 273 an earlier version of this module reported from '
         'a mismatched pair. 28 is about eleven times the largest replication '
         'rate ratio ever measured between replicating RNAs, so it is outside '
         'the observed range, but it is not a large number and nobody has '
         'measured the actual advantage. This is the single weakest link in '
         'the core result'),
        (THEIR_OWN_RESCUE,
         'the authors of the paper this module leans on name a concrete '
         'escape: a fidelity of 97.4 percent, already measured for t5+1, '
         'would lift the active fraction from under 0.5 percent to about 12. '
         'The ceiling is not claimed to be unreachable, only unreached'),
        (QT45_LENGTH,
         'the smallest polymerase ribozyme shrank from 165 nt to 45 nt in a '
         'single paper, which is the direction that dissolves this argument. '
         'The field is moving the number the argument depends on, fast, and '
         'the authors say explicitly that polymerase ribozymes "are more '
         'abundant in RNA sequence space than previously thought"'),
        (ENRICHMENT_IS_A_RATE_RATIO,
         'enrichment factors up to 10,000-fold exist in the selection '
         'literature. They are the wrong quantity, and this module says so, '
         'but anyone arguing the other side will reach for them and the '
         'distinction has to be defended rather than assumed'),
    )


def neutrality_disagreement():
    """The one place two reviews give incompatible numbers for the same rescue.

    :return: (low factor, high factor, whether Kun was obtained, the quote).
    """
    return 1.0 / (1.0 - 0.5), 1.0 / (1.0 - 0.2), False, NEUTRALITY_BUYS_LITTLE


def verified_quotes():
    """Quotes this session fetched and grep-matched itself."""
    return tuple(q for q in QUOTES if q.verified)


def both_sides_are_recorded():
    """The for and against sets, which must together cover every quote."""
    return FOR_THE_CEILING, AGAINST_IT


def what_this_does_not_settle():
    """Lines naming the limits of this module."""
    return (
        'The error threshold has never been demonstrated experimentally. Bull '
        'et al. say so in print and this module quotes them. Everything here '
        'is a measured fidelity fed into a theoretical relation.',
        'Eigen 1971 was read by OCR of a scan hosted at MIT, and the OCR '
        'mangles Greek letters and numerals badly. His own 30-to-100-digit '
        'bound is reported from that OCR and should be treated as weaker than '
        'the modern restatements, which were read from clean text.',
        'Kun, Santos and Szathmary 2005, the primary for the relaxed error '
        'threshold and the strongest single rescue, was NOT obtained: '
        'nature.com returned HTTP 503. Its claim is known here only through '
        'Holmes 2005 describing it. No gate was circumvented.',
        'RESOLVED 2026-12-28 and it cost us: the 165-nucleotide figure was '
        'obsolete as well as unsourced. QT45 at 45 nt is read at source here. '
        'The comparison was rebuilt fidelity-matched and survives, but the '
        'margin on the tightest pair is 1.45x, not 2.4x.',
        'The exact lengths of 71-89, t5+1 and the 24-3 wild type are NOT '
        'sourced here. The bottom of the sourced class I range (150 nt) is '
        'used as a floor for all three, which understates their true lengths '
        'and therefore understates how badly they fail. 5TU\'s 255 nt is a '
        'sourced floor derived from "5TU is more than 5 times larger than '
        'QT51" plus QT51 at 51 nt, and that arithmetic is ours.',
        'Wagner and Krall, the mathematical result that the critics rest on, '
        'was not retrieved. It is reported here only as Wilke describes it.',
        'STILL OPEN AND NOW THE WHOLE BALL GAME: the selective advantage a '
        'polymerase ribozyme has over random RNA of equal length has never '
        'been measured. A dedicated search on 2026-12-28 found no such '
        'measurement in any system. The tightest pair here needs it to be '
        'below about 28, which is only eleven times the largest replication '
        'rate ratio ever measured between replicating RNAs. The argument '
        'rests on an unmeasured quantity being small.',
        'Mills, Peterson and Spiegelman 1967 PNAS, the one real replicating '
        'system where relative fitness was measured by design, is scan-only '
        'on PMC with no body text served. The widely repeated "15x faster" '
        'figure for Spiegelman\'s monster could not be traced to any source '
        'and is treated here as unsourced. No gate was circumvented.',
        'ACCESS CHECKED 2026-12-28 and the news is good but narrow. The 1967 '
        'PNAS paper is PMC335620, DOI 10.1073/pnas.58.1.217, and Europe PMC '
        'reports hasPDF=Y with the PDF marked "Free". Automated fetches of '
        'both the Europe PMC render route and pnas.org return a Cloudflare '
        'managed challenge, which is a bot check and not a paywall; it was '
        'not circumvented. A person in a browser should get it at no cost. '
        'Nothing here needs to be bought to close that gap.',
        'BUYING THE BIEBRICHER KINETICS PAPERS WOULD PROBABLY NOT SUPPLY s, '
        'and the free PubMed abstracts are what say so. The 1985 paper '
        '(Biochemistry 24:6550-6560, DOI 10.1021/bi00344a037) does define a '
        'selection value and calls it "calculable from measurable kinetic '
        'parameters", but its abstract scopes it to "competition and '
        'selection among self-replicating RNA species" and to "the fecundity '
        'of the species, i.e., their overall replication rates". That is a '
        'ratio among templates that all replicate, which is the same '
        'category as Lincoln and Joyce and not the functional-versus-random '
        'ratio Eigen\'s s requires. The 1983 paper is a kinetic model and '
        'the 1984 paper is plus-minus asymmetry. Priced at roughly 48 US '
        'dollars each [summary, unverified: pubs.acs.org returns 403 to '
        'every automated client, so the figure comes from a search summary '
        'of an ACS membership page and was not read at source].',
        'THE QBETA SYSTEM CARRIES ITS OWN ARTIFICIALITY and that may matter '
        'more than any number in it. Qbeta replicase is a template-specific '
        'protein enzyme: it copies Qbeta RNA and its variants and not '
        'arbitrary sequence. Any advantage of "functional" over "random" RNA '
        'measured in that system is conferred by a pre-existing, highly '
        'specific protein that no prebiotic process is known to supply. A '
        'number taken from it would not transfer to a replicase-free world. '
        'This is recorded as a limit on the target, not as a result.',
        'A ceiling on maintainable length is not a probability. Nothing here '
        'computes how likely any particular replicase is to arise; it computes '
        'whether one could be kept once it existed. Those are different '
        'questions and only the second is addressed.',
        'This is still level 1 of 6. One replicase is not a cell, a cell is '
        'not a differentiated tissue, and nothing here touches the levels '
        'above it.',
    )


def _print_ladder(out):
    """Writes the measured fidelity ladder and its ceilings."""
    out.write(f'The measured ladder, and what each rung can hold '
              f'(s = {ADVANTAGE:.0f}):\n')
    out.write(f'  {"":<42} {"error rate":>11}  {"nt held":>14}\n')
    for rung, ceiling in the_ladder():
        out.write(f'  {rung.what:<42} {rung.error_rate:>11.2e}  '
                  f'{ceiling:>14,.0f}\n')
    out.write(f'  span: {the_ladder_spans():.1f} orders of magnitude\n')


def _print_core(out):
    """Writes the central result, fidelity-matched, and the robustness checks."""
    rows, failing, total = the_machine_exceeds_its_own_ceiling()
    out.write('\nTHE CORE RESULT, fidelity-matched: can each ribozyme hold a '
              'sequence as long as itself?\n')
    for rib, ceiling, ratio in rows:
        mark = 'EXCEEDS' if rib.length > ceiling else 'within'
        floor = '>' if rib.length_floor else ' '
        out.write(f'  {rib.name[:44]:<44} {floor}{rib.length:>4} nt  '
                  f'ceiling {ceiling:>5.1f}  {ratio:>5.2f}x  {mark}\n')
    out.write(f'  {failing} of {total} exceed the length their own measured '
              f'fidelity can maintain\n')
    ceiling, length, ratio, fails = the_core_pair()
    out.write(f'\n  tightest and best-sourced pair, QT45: {length:.0f} nt '
              f'against a {ceiling:.1f} nt ceiling, {ratio:.2f}x, fails: '
              f'{fails}\n')
    _print_their_own_calculation(out)
    _print_advantage_sweep(out)
    _print_rescue(out)
    start, evolved, quote = selection_made_the_copier_worse()
    out.write(f'\n  and selecting for a better copier made it worse: '
              f'{start:.3f} to {evolved:.3f} per base\n')
    out.write(f'    "{quote.text}[.U wobble pairing]"\n')


def _print_their_own_calculation(out):
    """Writes the result the authors of the source paper reached themselves."""
    active, resc_q, resc_f, theirs = the_authors_ran_this_calculation_themselves()
    out.write(f'\n  AND THE AUTHORS RAN IT THEMSELVES (theirs: {theirs}): '
              f'active quasispecies {active:.1%} at the\n  measured '
              f'fidelities, rising to {resc_f:.0%} at {resc_q:.1%} - their '
              f'stated escape, and it is a real one\n')


def _print_advantage_sweep(out):
    """Writes the check that the result is not an artefact of the chosen s."""
    low, high, at_low, at_high, factor = advantage_hardly_matters()
    out.write(f'\n  the advantage cannot rescue the large ones: s from '
              f'{low:.0f} to {high:.0f} moves the ceiling\n')
    out.write(f'  from {at_low:.0f} to {at_high:.0f} nt, a factor of '
              f'{factor:.1f}, against nine orders of magnitude in fidelity\n')


def _print_rescue(out):
    """Writes the rescue costs, the category error, and the folding penalty."""
    cheap, dear, measured, short = the_rescue_is_cheapest_for_the_smallest()
    out.write(f'\n  [COSTS US] s needed to rescue spans {cheap:.0f} to '
              f'{dear:.3g}. The cheapest is {cheap:.0f}, only\n      '
              f'{short:.1f}x the largest ratio ever MEASURED between '
              f'replicating RNAs ({measured:.1f}).\n      The large ribozymes '
              f'are hopeless; the smallest is merely unmeasured.\n')
    e_low, e_high, rate_ratio, same = enrichment_is_not_the_advantage()
    out.write(f'\n  and the number that looks like a rescue is the wrong '
              f'quantity: SELEX enrichment\n  runs {e_low:.0f}x to '
              f'{e_high:,.0f}x, but it is a recovery ratio, not a replication '
              f'ratio\n  (same quantity: {same}). Measured replication ratio: '
              f'{rate_ratio:.1f}x.\n')
    measured_f, quantified, direction = folding_penalises_its_own_copying()
    out.write(f'\n  and folding penalises its own copying (measured: '
              f'{measured_f}, quantified: {quantified}): {direction}\n')


def _print_narrowing(out):
    """Writes where the gap actually is, and the rescue target."""
    ribozyme, polymerase, factor = the_gap_is_at_the_rna_stage()
    out.write('\nWHERE THE GAP IS, which is not where intuition puts it:\n')
    out.write(f'  best ribozyme holds              {ribozyme:>12,.0f} nt\n')
    out.write(f'  unproofread protein polymerase   {polymerase:>12,.0f} nt  '
              f'(already enough to encode itself)\n')
    out.write(f'  the whole difficulty is the {factor:.0f}x fidelity jump '
              f'between those two rows\n')
    target, best, short, _ = the_rescue_target_is_unreached()
    out.write(f'\n  the relaxed-threshold rescue needs {target:.0e} per base; '
              f'best measured is {best:.3f},\n      a factor of {short:.0f} short, '
              f'and nothing has reached it\n')


def main():
    """Prints the ladder, the core result, the narrowing, and both sides."""
    out = sys.stdout
    _print_ladder(out)
    _print_core(out)
    _print_narrowing(out)

    sharp, ceiling_ok, broke, survived = what_the_critics_broke()
    out.write(f'\nWhat the critics broke: sharp threshold survives {sharp}, '
              f'information ceiling survives {ceiling_ok}\n')
    for quote in broke:
        out.write(f'  AGAINST: "{quote.text[:88]}..."\n')
    for quote in survived:
        out.write(f'  ANSWER:  "{quote.text[:88]}..."\n')

    out.write('\nAgainst this module, reported here rather than omitted:\n')
    for quote, why in this_cuts_against_us():
        out.write(f'  - {why}\n      {quote.source}\n')

    low, high, kun, _ = neutrality_disagreement()
    out.write(f'\nNeutrality rescue: {low:.2f}x to {high:.2f}x by one review, an '
              f'order of magnitude by another\n')
    out.write(f'  (the second was not obtained: {kun})\n')

    for_it, against = both_sides_are_recorded()
    out.write(f'\nVerified quotes: {len(verified_quotes())} of {len(QUOTES)}; '
              f'for the ceiling {len(for_it)}, against it {len(against)}\n')
    out.write('\nWhat this does not settle:\n')
    for line in what_this_does_not_settle():
        out.write(f'  - {line}\n')


if __name__ == '__main__':
    main()
