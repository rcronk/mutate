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

AND HERE IS THE ARITHMETIC, WHICH IS THE POINT OF THE MODULE. At the best
fidelity any RNA polymerase ribozyme has ever been measured to achieve, the
longest maintainable sequence is about 68 nucleotides. The smallest RNA
polymerase ribozyme anyone has reported is 165 nucleotides. The machine is about
two and a half times longer than the longest sequence it is able to maintain.
That is not an analogy or an intuition; it is two measured numbers and one
peer-reviewed relation. See `the_machine_exceeds_its_own_ceiling`.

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
                   SHARPNESS_WAS_NEVER_THE_POINT, ONLY_THE_CROSSOVER_IS_LOST,
                   BACK_MUTATION_DOES_NOT_SAVE_IT, NEUTRALITY_BUYS_LITTLE,
                   ERRORS_ARE_DELETIONS)
AGAINST_IT = (NO_THRESHOLD_WITH_LETHALS, THE_LANDSCAPE_IS_UNREALISTIC,
              NEVER_DEMONSTRATED, BACK_MUTATION_BREAKS_STRICTNESS,
              PROOFREADING_BUYS, THE_LIVING_RATE)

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

# Szostak, Wasik and Blazewicz 2016: "the smallest reported up-to-date
# RNA-dependent polymerase ribozyme is 165 nucleotides long".
SMALLEST_POLYMERASE_RIBOZYME = 165
RIBOZYME_LENGTH_SOURCE = 'Szostak, Wasik and Blazewicz 2016, PLoS Comput Biol 12:e1004853'
RIBOZYME_LENGTH_READ_AT_SOURCE = False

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
    """The core result: ceiling at ribozyme fidelity against ribozyme length.

    Two measured quantities and one peer-reviewed relation. At the best
    fidelity any RNA polymerase ribozyme has been measured to achieve, the
    longest maintainable sequence is shorter than the shortest such ribozyme
    anyone has reported. The machine cannot hold its own description.

    :return: (ceiling in nucleotides, ribozyme length, ratio, whether it fails).
    """
    ceiling = maintainable_length(best_ribozyme().error_rate, advantage)
    length = float(SMALLEST_POLYMERASE_RIBOZYME)
    return ceiling, length, length / ceiling, length > ceiling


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
    """How large s would have to be for the ribozyme to clear its own ceiling.

    Solve ln(s) = length * error_rate. The answer is about 273, and this is
    the weakest point in the core result, so it is stated plainly rather than
    buried. A 273-fold replication advantage over random sequence is large,
    but it is NOT absurd, and nobody has measured the actual advantage a
    polymerase ribozyme enjoys over random RNA. If that number turns out to
    exceed 273 the central comparison here dissolves. An earlier draft of this
    module called the figure absurd; that was wrong and the correction stands
    recorded in `this_cuts_against_us`.
    """
    rate = best_ribozyme().error_rate
    return math.exp(SMALLEST_POLYMERASE_RIBOZYME * rate)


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
         'the selective advantage needed to close the central gap is about '
         '273-fold, which is large but not impossible, and nobody has measured '
         'what advantage a polymerase ribozyme actually has over random RNA. '
         'This is the single weakest link in the core result'),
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
        'The 165-nucleotide figure for the smallest polymerase ribozyme comes '
        'from a review and was not read at its own primary source, so the '
        'length side of the central comparison is weaker than the fidelity '
        'side.',
        'Wagner and Krall, the mathematical result that the critics rest on, '
        'was not retrieved. It is reported here only as Wilke describes it.',
        'The selective advantage a polymerase ribozyme has over random RNA '
        'has not been measured by anything located here. The core comparison '
        'needs it to be below about 273 and nothing establishes that.',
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
    """Writes the central result and the robustness checks."""
    ceiling, length, ratio, fails = the_machine_exceeds_its_own_ceiling()
    out.write('\nTHE CORE RESULT, from two measured numbers and one relation:\n')
    out.write(f'  ceiling at the best measured ribozyme fidelity   {ceiling:>8.0f} nt\n')
    out.write(f'  smallest reported RNA polymerase ribozyme        {length:>8.0f} nt\n')
    out.write(f'  the machine is {ratio:.1f}x longer than it can hold; '
              f'fails: {fails}\n')
    low, high, at_low, at_high, factor = advantage_hardly_matters()
    out.write(f'\n  and the advantage cannot rescue it: s from {low:.0f} to '
              f'{high:.0f} moves the ceiling\n')
    out.write(f'  from {at_low:.0f} to {at_high:.0f} nt, a factor of {factor:.1f}, '
              f'against nine orders of magnitude in fidelity\n')
    out.write(f'  s needed for the ribozyme to clear its own ceiling: '
              f'{the_advantage_needed_to_rescue_it():,.0f} - large, but NOT '
              f'absurd,\n      and unmeasured: the weakest link here\n')
    start, evolved, quote = selection_made_the_copier_worse()
    out.write(f'\n  and selecting for a better copier made it worse: '
              f'{start:.3f} to {evolved:.3f} per base\n')
    out.write(f'    "{quote.text}[.U wobble pairing]"\n')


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
