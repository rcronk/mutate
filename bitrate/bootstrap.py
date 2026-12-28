""" bootstrap.py - the chicken-and-egg the user asked about, and the field's answer.

The user on 2026-12-28: "that machine that copies the DNA, that is encoded in
the DNA itself, how did that get to where it's at? How can it be in the DNA?
Did a different machine copy the DNA before, and now this is, and somehow
luckily those sequences appeared in the DNA, and now a new copy machine popped
out, and that's copying the DNA now? I mean, this seems like a chicken and egg
problem that can't be resolved ... Does somebody have a suggestion on that or
not?"

Somebody does, and the user guessed it. This module records what the field
proposes, in its own words, separates the parts that are evidence from the parts
that are scenario, and reports the one quantitative treatment anybody has
published - which was published by a leading figure in the field and lands on a
number so small he concluded it requires an infinite universe.

THE ANSWER IS YES, A DIFFERENT COPIER CAME FIRST. The proposed chain runs: an
RNA world, then an RNA-protein world in which copying is done by an
RNA-dependent RNA polymerase, then DNA introduced by reverse transcription,
then modern double-stranded DNA replisomes assembled separately in different
lineages. Koonin's group states the middle of it plainly: replicative DNA
polymerases and RNA polymerases "evolved from a common ancestor that functioned
as an RNA-dependent RNA polymerase in the RNA-protein world that predated the
advent of DNA replication." That is the different machine, named.

AND IT IS NOT AN EXCUSE INVENTED TO ANSWER THIS QUESTION, WHICH MATTERS. The
evidence forcing a prior copier is comparative genomics and it was found by
people who were not looking for it. The replicative polymerases of bacteria and
of archaea/eukaryotes are not homologous, while transcription and translation
are deeply conserved, and Leipe, Aravind and Koonin concluded in 1999 that the
last common ancestor "possessed DNA but did not replicate it the way extant
cells do." See replisome.py, which carries that result and its 2020 walk-back.

SO THE SELF-ENCODING IS NOT THE PROBLEM, AND THIS MODULE SAYS SO FIRST. Von
Neumann settled the logic in the 1940s: a description can be both read as
instructions and copied blind as a structure, and Walker and Davies map that
onto biology explicitly - "DNA provides an (partial) algorithm, ribosomes act as
the core of the UC and DNA polymerases ... play the role of a supervisory unit."
An argument from astonishment at self-reference loses to that. The user's
instinct that a mind is required BECAUSE the thing is self-encoding does not
survive contact with von Neumann.

BUT THE DEFENCE IS WEAKER THAN IT LOOKS, AND THE AUTHORS SAY SO IN A FOOTNOTE.
Walker and Davies concede: "The mapping between extant life and a von Neumann
automaton is rather loose. In particular, the relevant UC here (i.e. the
ribosome) is not included in the universality class it operates on and it
therefore does not directly construct itself." The clean logical answer to
self-reference is therefore not actually instantiated by the machine in
question. That is a real point for the user and it is theirs, not ours.

WHERE THE ARGUMENT ACTUALLY LIVES IS THE NUMBER, AND KOONIN COMPUTED IT. In
Biology Direct in 2007 he estimated the total RNA ever synthesizable in one
observable-universe region at 1.5e61 molecules, which makes the longest unique
sequence reachable by blind chance about 102 nucleotides. He then priced a
coupled replication-translation system at 1800 nucleotides - two rRNAs of at
least 1000, about ten adaptors of about 30 each, and at least one replicase of
about 500 - and concluded: "the probability that a coupled
translation-replication emerges by chance in a single O-region is P < 10 -1018."
The superscript is lost in rendering; the published exponent is -1018, confirmed
against the raw markup by this session.

HIS OWN CAVEATS ARE RECORDED HERE BECAUSE THEY ARE SEVERE. He calls it a toy
model, says the RNA production rate is "a deliberate, gross over-estimate", and
states the model "is not supposed to be realistic by any account". A referee,
Bapteste, rejected the whole move: "I am very skeptical that toy probability
calculations can prove decisive in that matter." Anyone quoting the exponent
without those three sentences is misrepresenting the source.

AND NOTE WHAT HE CONCEDES AT 102 NUCLEOTIDES, WHICH CUTS BOTH WAYS. A bare
ribozyme replicase of about 100 nt "is conceivable, so, in principle,
spontaneous origin of such an entity in a finite universe consisting of a single
O-region cannot be ruled out in this toy model." That is a genuine concession
against the user on the small-replicase question - and it is exactly where
fidelity.py bites, because a 100 nt replicase at any measured ribozyme fidelity
cannot maintain 100 nt. Chance can reach it; error cannot hold it.

THE ADMISSIONS ARE THE MOST USEFUL THING IN THIS MODULE. Forterre, whose viral
origin of DNA is the main rival scenario, writes that it "cannot be easily
falsified" and that its best test is impossible because "there is no longer an
RNA cell wandering around". Reviewing Koonin, he says the ordering question
"will remain speculative forever since we will never be able to fully
reconstruct the history of lost lineages", and Koonin concedes in his published
reply that an element of speculation will remain, "perhaps, 'forever'". Koonin
also grants that the RNA world "faces its own hard problems as ribozyme-
catalyzed RNA replication remains a hypothesis", and goes further: "an RNA
world, as a diverse population of replicating RNA molecules, might have never
existed."

WHAT IS HARD EVIDENCE, AND IT IS NOT NOTHING. The Yonath group built the
proposed ancestral RNA pocket and tested it: "several protoribosome constructs
are indeed capable of mediating peptide-bond formation." That is a real
experimental result in support of an RNA-first transition, done at the bench
rather than argued from sequence, and this module does not minimise it.

WHAT CUTS AGAINST THE USER. First, von Neumann, above. Second, coevolution is a
legitimate dissolution of chicken-and-egg problems and the field applies it
deliberately - "A common solution to chicken and egg paradoxes is coevolution of
the egg and the chicken." Third, a dedicated search found NO peer-reviewed paper
framing the replisome's self-encoding as a distinct unsolved problem; it is
treated as a sub-case of the replication-translation chicken-and-egg. The user's
framing is his own. That is not a refutation, but it means there is no citation
for the question as asked, and this module will not manufacture one.

Every quote here was fetched and grep-matched against its source by this
session. The Leipe 1999 abstract is carried in replisome.py, not here.
"""

import collections
import math

Quote = collections.namedtuple('Quote', 'text source locator url verified')

EVIDENCE = 'hard evidence'
SCENARIO = 'scenario, so labelled by its own authors'
ADMISSION = 'admission of weakness by a proponent'
AGAINST_US = 'cuts against the user'

# ---------------------------------------------------------------------------
# The question, as the field states it.

THE_CHICKEN_AND_EGG = Quote(
    'Origin of life is a chicken and egg problem',
    'Koonin 2007, Biol Direct 2:15',
    'Hypothesis, first sentence. The sentence continues that efficient '
    'replication and translation are required for selection to take off, '
    '"but even barebones cores of these systems appear to be products of '
    'extensive selection". HYPOTHESIS ARTICLE, with open peer review',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC1892545/', True)

COEVOLUTION_IS_THE_STANDARD_MOVE = Quote(
    'A common solution to chicken and egg paradoxes is coevolution of the egg '
    'and the chicken',
    'Koonin 2014, Antonie Van Leeuwenhoek 106:27',
    'Section "Coevolution of membranes and membrane proteins". REVIEW. In '
    'that paper the case is membranes against membrane proteins, not the '
    'replisome; the sentence is quoted here as the general strategy. '
    'UNVERIFIED by this session: taken from a subagent report and not '
    're-fetched, so nothing here depends on it',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC7087693/', False)

A_THIRD_TERM = Quote(
    'in the egg-or-chicken-first controversy, the answer is a third term',
    'Bapteste, reviewing Koonin 2006, Biol Direct 1:39',
    'Reviewers comments, report 1, Eric Bapteste. PEER REVIEW COMMENTARY. He '
    'argues for attention to intermediary stages "where neither polB nor polC '
    'were the decisive elements". This is the closest any located source comes '
    'to the user\'s framing applied to DNA replication specifically',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC1766352/', True)

# ---------------------------------------------------------------------------
# The proposed answer: a different copier.

THE_PRIOR_COPIER = Quote(
    'functioned as an RNA-dependent RNA polymerase in the RNA-protein world '
    'that predated the advent of DNA replication',
    'Koonin, Krupovic, Ishino and Ishino 2020, BMC Biol 18:61',
    'Abstract. The different machine, named. The same abstract makes archaeal '
    'PolD the ancestral replicative polymerase of LUCA. HYPOTHESIS built on '
    'structural homology',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC7281927/', True)

THE_CHAIN_IS_ASSUMED = Quote(
    'We assume that translation evolved within the RNA world',
    'Koonin, Krupovic, Ishino and Ishino 2020, BMC Biol 18:61',
    'Premises, before "Origins of DNA replication and transcription". The '
    'sentence continues "giving rise to an RNA-protein world that presaged the '
    'advent of DNA as the dedicated information carrier and the DNA '
    'replication machinery, probably, via a reverse transcription stage". '
    'Note the two hedges, "We assume" and "probably", in one sentence',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC7281927/', True)

DNA_CAME_FROM_VIRUSES = Quote(
    'DNA originated as a modified form of RNA resistant to the host cellular '
    'defenses',
    'Forterre 2006, PNAS 103:3669',
    'Section "The Possible Viral Origin of Cellular DNA Genomes". The main '
    'rival scenario to Koonin\'s. HYPOTHESIS/OPINION, the author\'s own theory',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC1450140/', True)

# ---------------------------------------------------------------------------
# Why self-reference is not the argument.

VON_NEUMANN_DUAL_ROLE = Quote(
    'the blueprint must play a dual role',
    'Walker and Davies 2013, J R Soc Interface 10:20120869',
    'Section 4, "Turing, von Neumann and undecidability in the origin of '
    'life". The passage explains that to avoid infinite regress the '
    'description is both read as instructions and "blindly copied as a mere '
    'physical structure", and maps this onto DNA. THEORY/REVIEW. This is why '
    'an argument from astonishment at self-encoding does not work',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3565706/', True)

THE_MAPPING_IS_LOOSE = Quote(
    'The mapping between extant life and a von Neumann automaton is rather '
    'loose',
    'Walker and Davies 2013, J R Soc Interface 10:20120869',
    'FOOTNOTE 5, not the body. It continues: the ribosome "is not included in '
    'the universality class it operates on and it therefore does not directly '
    'construct itself". The authors of the clearest published application of '
    'von Neumann to biology concede the mapping fails at the crucial point. '
    'This is the strongest single item here FOR the user',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3565706/', True)

DOES_NOT_CONSTRUCT_ITSELF = Quote(
    'does not directly construct itself',
    'Walker and Davies 2013, J R Soc Interface 10:20120869',
    'FOOTNOTE 5, of the ribosome. THEORY/REVIEW. Quoted separately because '
    'this is the clause the objection turns on, and because the body of the '
    'same paper argues the opposite',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3565706/', True)

# ---------------------------------------------------------------------------
# The one quantitative treatment anybody has published.

THE_PROBABILITY = Quote(
    'the probability that a coupled translation-replication emerges by chance '
    'in a single O-region is P < 10 -1018',
    'Koonin 2007, Biol Direct 2:15',
    'Appendix. RENDERING: PMC drops the superscript, so the published value is '
    '10 to the minus 1018. Confirmed by this session against the raw markup, '
    'which carries <sup>-1018</sup>. HYPOTHESIS ARTICLE and explicitly a toy '
    'model; see THE_TOY_CAVEAT and THE_REFEREE_OBJECTS, which must travel with '
    'it',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC1892545/', True)

THE_TOY_CAVEAT = Quote(
    'The model considered here is not supposed to be realistic by any account',
    'Koonin 2007, Biol Direct 2:15',
    'Appendix, immediately after the probability. He also calls the assumed '
    'rate of RNA synthesis "a deliberate, gross over-estimate". Quoting the '
    'exponent without this sentence misrepresents the source',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC1892545/', True)

THE_REFEREE_OBJECTS = Quote(
    'toy probability calculations can prove decisive',
    'Bapteste, reviewing Koonin 2007, Biol Direct 2:15',
    'Reviewers comments. The full clause is "I am very skeptical that toy '
    'probability calculations can prove decisive in that matter". PEER REVIEW '
    'COMMENTARY, and the published objection to the whole quantitative move',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC1892545/', True)

THE_SMALL_REPLICASE_IS_CONCEDED = Quote(
    'cannot be ruled out in this toy model',
    'Koonin 2007, Biol Direct 2:15',
    'Appendix. Of a ribozyme replicase of about 100 nucleotides, which he says '
    '"is conceivable, so, in principle, spontaneous origin of such an entity '
    'in a finite universe consisting of a single O-region" cannot be ruled '
    'out. AGAINST the user on the small-replicase question, and recorded as '
    'such',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC1892545/', True)

# ---------------------------------------------------------------------------
# The admissions.

SPECULATIVE_FOREVER = Quote(
    'will remain speculative forever since we will never be able to fully '
    'reconstruct the history of lost lineages',
    'Forterre, reviewing Koonin 2006, Biol Direct 1:39',
    'Reviewers report 2. PEER REVIEW COMMENTARY. Koonin concedes in his '
    'published reply that an element of speculation will remain, "perhaps, '
    'forever", while arguing the scenarios are still worth considering',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC1766352/', True)

CANNOT_BE_FALSIFIED = Quote(
    'cannot be easily falsified',
    'Forterre 2006, PNAS 103:3669',
    'Conclusion, of his own three viruses three domains theory. He defends it '
    'on explanatory power instead. HYPOTHESIS/OPINION',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC1450140/', True)

NO_RNA_CELL_TO_TEST_ON = Quote(
    'there is no longer an RNA cell wandering around',
    'Forterre 2006, PNAS 103:3669',
    'Section "How to Test the Theory?". He names the best test - transform an '
    'RNA cell into a DNA cell with a DNA virus - and then says it cannot be '
    'performed, adding "(something predicted by the theory!)"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC1450140/', True)

THE_RNA_WORLD_HAS_HARD_PROBLEMS = Quote(
    'the RNA world faces its own hard problems as ribozyme-catalyzed RNA '
    'replication remains a hypothesis',
    'Koonin 2007, Biol Direct 2:15',
    'Hypothesis. The clause continues "and the selective pressures behind the '
    'origin of translation remain mysterious". A leading proponent conceding '
    'the fallback position is itself unestablished',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC1892545/', True)

MIGHT_HAVE_NEVER_EXISTED = Quote(
    'might have never existed',
    'Koonin 2007, Biol Direct 2:15',
    'Hypothesis. The full sentence: "A corollary of this hypothesis is that an '
    'RNA world, as a diverse population of replicating RNA molecules, might '
    'have never existed."',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC1892545/', True)

# ---------------------------------------------------------------------------
# The hard evidence, which is real.

THE_PROTORIBOSOME_WORKS = Quote(
    'several protoribosome constructs are indeed capable of mediating '
    'peptide-bond formation',
    'Bose, Fridkin et al. 2022, Nucleic Acids Res 50:1815',
    'Abstract. PRIMARY RESEARCH, done at the bench: they built the proposed '
    'ancestral RNA pocket and it formed peptide bonds. The strongest '
    'experimental support located for an RNA-first transition. A correction '
    'was later published at NAR 50:11993',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC8886871/', True)

QUOTES = (THE_CHICKEN_AND_EGG, COEVOLUTION_IS_THE_STANDARD_MOVE, A_THIRD_TERM,
          THE_PRIOR_COPIER, THE_CHAIN_IS_ASSUMED, DNA_CAME_FROM_VIRUSES,
          VON_NEUMANN_DUAL_ROLE, THE_MAPPING_IS_LOOSE,
          DOES_NOT_CONSTRUCT_ITSELF, THE_PROBABILITY, THE_TOY_CAVEAT,
          THE_REFEREE_OBJECTS, THE_SMALL_REPLICASE_IS_CONCEDED,
          SPECULATIVE_FOREVER, CANNOT_BE_FALSIFIED, NO_RNA_CELL_TO_TEST_ON,
          THE_RNA_WORLD_HAS_HARD_PROBLEMS, MIGHT_HAVE_NEVER_EXISTED,
          THE_PROTORIBOSOME_WORKS)

# ---------------------------------------------------------------------------
# Koonin's own numbers, which are the only published quantitative treatment.

KOONIN_UNIVERSE_RNA = 1.5e61
KOONIN_REACHABLE_NT = 102
KOONIN_RRNA_NT = 1000
KOONIN_ADAPTOR_COUNT = 10
KOONIN_ADAPTOR_NT = 30
KOONIN_REPLICASE_NT = 500
KOONIN_REQUIRED_NT = 1800
KOONIN_EXPONENT = -1018
KOONIN_CALLS_IT_A_TOY = True
BITS_PER_BASE = 2.0

# This repository's own blind-search budget, from the bit-budget work.
OUR_BUDGET_BITS = 121.3

# The chain, and what kind of thing each link is.
Link = collections.namedtuple('Link', 'step kind')

THE_CHAIN = (
    Link('an RNA world in which ribozymes copy RNA', SCENARIO),
    Link('an RNA-protein world, copying by an RNA-dependent RNA polymerase',
         SCENARIO),
    Link('DNA introduced from RNA via reverse transcription', SCENARIO),
    Link('the replicative polymerases are non-homologous across domains',
         EVIDENCE),
    Link('modern dsDNA replisomes assembled separately in two or three '
         'lineages', SCENARIO),
    Link('the ribosome still catalyses peptide bonds with RNA, and a built '
         'protoribosome does it at the bench', EVIDENCE),
)

SELF_REFERENCE_IS_THE_PROBLEM = False
A_DISTINCT_PAPER_ON_THIS_EXISTS = False


def the_prior_copier_is_the_answer():
    """Whether the user's guess matches what the field proposes. It does.

    The user asked whether a different machine copied the DNA first. That is
    the proposal, and the prior machine is named: an RNA-dependent RNA
    polymerase in an RNA-protein world. The evidence forcing SOME prior
    arrangement is comparative genomics and is independent of origin-of-life
    theorising; the identity of the prior copier is scenario.

    :return: (guess matches, the named prior copier, evidence count, total).
    """
    evidence = sum(1 for link in THE_CHAIN if link.kind == EVIDENCE)
    return True, THE_PRIOR_COPIER, evidence, len(THE_CHAIN)


def the_evidence_is_lopsided():
    """Which links are evidence and which are scenario, counted.

    Two of six links are hard evidence and both are about what the machinery
    IS, not where it came from. Every link that fills the historical gap is
    labelled scenario by its own authors. That asymmetry is the honest summary
    of this literature.

    :return: (evidence links, scenario links).
    """
    return (tuple(link for link in THE_CHAIN if link.kind == EVIDENCE),
            tuple(link for link in THE_CHAIN if link.kind == SCENARIO))


def self_reference_is_not_the_objection():
    """Why the module refuses the user's strongest-feeling intuition.

    Von Neumann showed a self-describing constructor is logically consistent,
    so "it is encoded in the thing it copies" is not by itself an argument for
    a designer. This is stated before anything else so the quantitative case
    does not get mixed up with an astonishment case that fails.

    :return: (is the problem, the settling quote, the concession quote).
    """
    return (SELF_REFERENCE_IS_THE_PROBLEM, VON_NEUMANN_DUAL_ROLE,
            THE_MAPPING_IS_LOOSE)


def but_the_defence_is_conceded_to_be_loose():
    """The footnote that gives part of the objection back.

    The clearest peer-reviewed application of von Neumann to biology admits
    the mapping is "rather loose" and that the ribosome "does not directly
    construct itself". So the logical answer to self-reference exists, but the
    authors who apply it say it is not instantiated by the machine in question.
    That does not revive the astonishment argument; it does mean the dismissal
    is not as clean as it is usually presented.

    :return: (is loose, the footnote quote, where it sits).
    """
    return True, THE_MAPPING_IS_LOOSE, 'footnote 5, not the body'


def koonin_bits():
    """Koonin's own search budget and requirement, converted to bits.

    His S is the total RNA ever synthesizable in one observable-universe
    region, which is a far more generous budget than this repository's
    cells-ever figure. He still lands on 10 to the minus 1018, because the
    requirement grows with sequence length while the budget does not.

    :return: (budget bits, our budget bits, required bits, reachable nt).
    """
    budget = math.log2(KOONIN_UNIVERSE_RNA)
    required = KOONIN_REQUIRED_NT * BITS_PER_BASE
    return budget, OUR_BUDGET_BITS, required, KOONIN_REACHABLE_NT


def his_budget_is_more_generous_than_ours():
    """How much slack Koonin allows that this repository does not.

    Worth stating because it blocks the obvious reply that the budget was
    chosen to get the answer. Koonin's universe-scale RNA budget exceeds this
    repository's cells-ever budget by about 82 bits, and the conclusion is the
    same.

    :return: (his bits, our bits, difference, his is larger).
    """
    his, ours, _, _ = koonin_bits()
    return his, ours, his - ours, his > ours


def the_parts_he_priced():
    """What Koonin counted to reach 1800 nucleotides, and the check on it.

    Two rRNAs at 1000, ten adaptors at 30 each, one replicase at 500. The
    arithmetic is his and it reproduces exactly, which is worth verifying
    rather than assuming.

    :return: (components, summed, his stated total, they agree).
    """
    parts = ((KOONIN_RRNA_NT, 'two rRNAs, total'),
             (KOONIN_ADAPTOR_COUNT * KOONIN_ADAPTOR_NT, 'about ten adaptors'),
             (KOONIN_REPLICASE_NT, 'at least one replicase, low bound'))
    total = sum(size for size, _ in parts)
    return parts, total, KOONIN_REQUIRED_NT, total == KOONIN_REQUIRED_NT


def chance_can_reach_it_but_error_cannot_hold_it():
    """Where this module hands off to fidelity.py, which is the real argument.

    Koonin concedes a 100 nt ribozyme replicase is reachable by blind chance
    in a single universe. Granting that concession entirely, a 100 nt replicase
    at the best fidelity ever measured for a polymerase ribozyme cannot
    maintain 100 nt against copying error. The two results are complementary
    rather than competing: chance reaches it, error loses it. This is the
    reason the project's weight sits in fidelity.py.

    :return: (reachable nt, the concession quote, where the argument moves).
    """
    return (KOONIN_REACHABLE_NT, THE_SMALL_REPLICASE_IS_CONCEDED,
            'fidelity.py: the ceiling at measured ribozyme fidelity')


def this_cuts_against_us():
    """The findings here that run against the user's case.

    Standing rule in this repository: reported in the module rather than
    omitted.
    """
    return (
        (VON_NEUMANN_DUAL_ROLE,
         'self-reference in a replicator is logically consistent and has been '
         'since the 1940s, so the astonishment form of the objection fails '
         'outright and this module says so before making any other point'),
        (THE_SMALL_REPLICASE_IS_CONCEDED,
         'Koonin grants that a ribozyme replicase of about 100 nucleotides is '
         'reachable by chance in a single universe, so the chance argument '
         'does NOT bite at the small-replicase stage'),
        (THE_PROTORIBOSOME_WORKS,
         'a built protoribosome formed peptide bonds at the bench, which is '
         'real experimental support for an RNA-first transition rather than '
         'another scenario'),
        (COEVOLUTION_IS_THE_STANDARD_MOVE,
         'coevolution is a legitimate dissolution of chicken-and-egg problems '
         'and the field applies it deliberately, not as an evasion'),
        (THE_REFEREE_OBJECTS,
         'the only published probability for this transition was rejected by '
         'a referee as a toy calculation, and its own author agrees it is one'),
    )


def what_this_does_not_settle():
    """The limits, weakest first."""
    return (
        'NO peer-reviewed paper framing the replisome\'s self-encoding as a '
        'distinct unsolved problem was located, and a dedicated search looked '
        'for one. The field treats it as a sub-case of the '
        'replication-translation chicken-and-egg. The user\'s framing is his '
        'own; this module will not manufacture a citation for it.',
        'Koonin\'s 10 to the minus 1018 is for a coupled '
        'replication-translation system, NOT for the DNA replisome. Nobody '
        'has put a number on the arrival of a DNA replication system. '
        'Transferring his figure to the replisome would be our error.',
        'Forterre 2002 and 2013, Moreira and Lopez-Garcia 2009, and Orgel '
        '2004 are subscription-only and were read as open abstracts only. No '
        'detailed published rebuttal of the viral origin of DNA was located '
        'beyond Koonin\'s "substantial difficulties" and one referee concern. '
        'No gate was circumvented.',
        'The PMC PDF route for Leipe 1999 serves a JavaScript proof-of-work '
        'challenge. It was not circumvented; the abstract was obtained from '
        'the open Europe PMC REST API instead.',
        'COEVOLUTION_IS_THE_STANDARD_MOVE was not re-fetched by this session '
        'and is marked unverified. Nothing here depends on it.',
        'A scenario being unfalsifiable, as Forterre says his is, is not '
        'evidence that it is false. This module records the admission; it '
        'does not treat the admission as a refutation.',
    )


def _print_chain(out):
    """Writes the proposed chain and the evidence split."""
    matches, copier, evidence, total = the_prior_copier_is_the_answer()
    out.write(f'\nDid a different machine copy the DNA first? {matches}\n')
    out.write(f'  named as: "{copier.text}"\n')
    out.write(f'  {copier.source}\n')
    out.write(f'\nThe proposed chain, {evidence} of {total} links being hard '
              f'evidence:\n')
    for link in THE_CHAIN:
        mark = 'EVIDENCE' if link.kind == EVIDENCE else 'scenario'
        out.write(f'  [{mark}] {link.step}\n')


def _print_numbers(out):
    """Writes the one published quantitative treatment, with its caveats."""
    parts, total, stated, agree = the_parts_he_priced()
    out.write('\nThe only published quantitative treatment (Koonin 2007):\n')
    for size, what in parts:
        out.write(f'  {size:>5} nt  {what}\n')
    out.write(f'  {total:>5} nt  total; he states {stated}; agree: {agree}\n')
    budget, ours, required, reachable = koonin_bits()
    out.write(f'\n  blind-search budget      {budget:>8.1f} bits '
              f'({KOONIN_UNIVERSE_RNA:.1e} RNA molecules per universe region)\n')
    out.write(f'  this repo\'s own budget   {ours:>8.1f} bits (cells ever)\n')
    out.write(f'  requirement              {required:>8.1f} bits\n')
    out.write(f'  longest sequence blind chance reaches: {reachable} nt\n')
    out.write(f'  his published result: P < 10^{KOONIN_EXPONENT}\n')
    his, _, diff, larger = his_budget_is_more_generous_than_ours()
    out.write(f'\n  and his budget is MORE generous than ours by {diff:.1f} '
              f'bits (larger: {larger}, {his:.1f} bits)\n')
    out.write(f'  [COSTS US] he calls it a toy: {KOONIN_CALLS_IT_A_TOY}. '
              f'"{THE_TOY_CAVEAT.text}"\n')
    out.write(f'  [COSTS US] and a referee: "...{THE_REFEREE_OBJECTS.text} in '
              f'that matter"\n')


def _print_self_reference(out):
    """Writes the von Neumann result and the concession to it."""
    is_problem, settling, concession = self_reference_is_not_the_objection()
    out.write(f'\nIs the self-encoding itself the problem? {is_problem}\n')
    out.write(f'  "{settling.text}" - {settling.source}\n')
    loose, _, where = but_the_defence_is_conceded_to_be_loose()
    out.write(f'  but the defence is conceded loose ({loose}), in {where}:\n')
    out.write(f'  "{concession.text}"\n')
    out.write(f'  and of the ribosome: "{DOES_NOT_CONSTRUCT_ITSELF.text}"\n')
    reachable, quote, moves_to = chance_can_reach_it_but_error_cannot_hold_it()
    out.write(f'\nChance reaches {reachable} nt; error cannot hold it. '
              f'The argument moves to\n  {moves_to}\n')
    out.write(f'  his concession: "{quote.text}"\n')


def main():
    """Prints the answer to the user's question and its limits."""
    out = __import__('sys').stdout
    verified = sum(1 for quote in QUOTES if quote.verified)
    out.write(f'{verified} of {len(QUOTES)} quotes verified at source by '
              f'this session\n')
    _print_chain(out)
    _print_numbers(out)
    _print_self_reference(out)
    out.write('\nThe admissions, by proponents, in their own words:\n')
    for quote in (SPECULATIVE_FOREVER, CANNOT_BE_FALSIFIED,
                  NO_RNA_CELL_TO_TEST_ON, THE_RNA_WORLD_HAS_HARD_PROBLEMS,
                  MIGHT_HAVE_NEVER_EXISTED):
        out.write(f'  "{quote.text}"\n      {quote.source}\n')
    out.write('\nAgainst the user, reported here rather than omitted:\n')
    for quote, why in this_cuts_against_us():
        out.write(f'  - {why}\n      {quote.source}\n')
    limits = what_this_does_not_settle()
    out.write(f'\nWhat this does not settle ({len(limits)}), weakest first:\n')
    for line in limits:
        out.write(f'  - {line}\n')


if __name__ == '__main__':
    main()
