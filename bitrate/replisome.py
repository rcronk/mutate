""" replisome.py - the machine the user asked about, and where its argument is.

The user on 2026-12-27: "what about all the parts on the machine that copies DNA
forward on one side, and then backward on the other side and it has multiple arms
that extend out to connect and reconnect different parts of the DNA strand as it
goes? AND IT'S ENCODED in the very DNA it's copying!!!! Maybe we should take a
look at that machine."

This module is the look. fidelity.py carries the information argument, which is
the strong one. This module carries the machine itself: what it is made of, what
forces its asymmetry, and where it came from. Of the four questions asked, two
return results that help the user's case, one returns a result that actively
undercuts it, and one is simply unknown.

THE PARTS, COUNTED. The polymerase holoenzyme alone is "a complex of 10 distinct
proteins", reconstituted from purified subunits by Maki and Kornberg in 1988:
"The 10 distinctive polypeptides of DNA polymerase III holoenzyme, purified as
individual subunits or complexes, could be reconstituted to generate a polymerase
with the high catalytic rate of the isolated intact holoenzyme." The assembled
thing is "a complex of at least 17 subunits". The whole replisome is "at least 13
proteins". No source located gives a total for replisome plus lagging-strand
maturation, so this module refuses to state one; `PARTS_TOTAL_IS_SOURCED` is
False and the arithmetic that would produce 16 is marked as ours if used at all.

AND THE STOICHIOMETRY WAS WRONG UNTIL 2010, WHICH IS WORTH RECORDING. Every
textbook diagram showed two polymerases. Live-cell single-molecule counting found
three: "Active Escherichia coli replisomes contain three molecules of the
replicative polymerase, rather than the historically accepted two." The field
held a wrong parts count for the most-studied machine in molecular biology for
about thirty years, and the correction came from the same group and method that
measured flagellar stator turnover. The two- versus three-core question is still
open. See `the_parts_count_moved`.

THE ASYMMETRY IS FORCED, AND THE FORCING IS LOGICAL RATHER THAN GEOMETRIC. This
is the part of the user's question that holds up. Synthesis runs only 5-prime to
3-prime, the two template strands are antiparallel, so one strand must be built
backwards in pieces. O'Donnell's lab states the consequence in one sentence that
is the most useful thing located for this argument: "Semi-discontinuous
replication requires a whole set of proteins just to accomplish replication of
the discontinuous lagging strand, none of which were anticipated from the DNA
structure." They then name five - primase, single-strand binding protein, RNase,
a second polymerase, ligase - and add that clamps and clamp loaders were "Also
unanticipated from the DNA structure". A chemical constraint forces an entire
subsystem, and softness and thermal jitter do not dissolve a logical dependency
the way they dissolved the bearing argument. See `the_cascade`.

BUT THE PREMISE THAT CONSTRAINT IS A NECESSITY IS FALSE, AND THIS IS THE FINDING
THAT GOES AGAINST THE USER. There is a real 3-prime-to-5-prime polymerase. The
Thg1 family "catalyze an unprecedented reaction in biology: 3'-5' addition of
nucleotides to nucleic acid substrates", it is templated, it adds multiple
nucleotides, and relatives are found in bacteria, archaea and eukaryotes. Worse
for the argument, the two groups closest to it say in print that the standard
explanation for 5-prime-to-3-prime is weakened by their own result: the same
architecture does both directions, "an argument based purely on cell energetics
does not explain the predominance of 5'-3' addition in biology", and Kunkel's
review says flatly that "The polarity of replication may be an accident of
evolution." Any argument treating unidirectionality as logically necessary meets
Thg1 immediately. The contingent form survives; the necessary form does not. See
`unidirectionality_is_not_a_necessity`.

WHAT IS GENUINELY STRIKING, AND IT IS NOT WHAT WAS EXPECTED. The replicative
polymerases of bacteria and of archaea/eukaryotes are not homologous, while the
transcription and translation machinery is deeply conserved: "several core
components of the bacterial replication machinery are unrelated or only distantly
related to the functionally equivalent components of the archaeal/eukaryotic
replication apparatus. This is in sharp contrast to the principal proteins
involved in transcription and translation". Leipe, Aravind and Koonin drew the
conclusion in their title - "Did DNA replication evolve twice independently?" -
and in their abstract: the last common ancestor "possessed DNA but did not
replicate it the way extant cells do."

AND THE CROSS-DOMAIN HOMOLOGY RUNS THROUGH THE REPAIR ENZYMES. Koonin's group in
2020: the bacterial replicative polymerase PolC sits in a different fold family
from archaeal PolD and eukaryotic PolB, which "adopt different protein folds as
their catalytic cores", while "PolA, a distant homolog of PolB, is a bacterial
repair polymerase." The enzyme that copies is unrelated across domains; the
enzyme that repairs is related. That is the defensible form of the claim and it
is sharper than the loose version, because clamps, clamp loaders, ligases and
flap nucleases are replication components and ARE conserved. See `provenance`.

CAUTION ON THAT LAST POINT. Koonin's own group softened "non-homologous" to
"distant homolog" between 1999 and 2020, and the 2020 paper argues for a single
ancestral replicase, which is a retreat from evolving twice. Both statements are
recorded. Forterre 2013, the main proponent of the viral-origin alternative, was
not obtained.

THE SELF-REFERENCE IS REAL AND IS NOT BY ITSELF ABSURD. Brenner put it in Nature:
"Nowhere else are there such complicated systems, in which every organism
contains an internal description of itself." But von Neumann showed the logic is
consistent, and this module says so plainly, because an argument from
astonishment at self-reference loses to a 1940s mathematical result. No
peer-reviewed quantitative lower bound on the size of a self-replicator was
located; the figures circulating for von Neumann's construction and Langton's
loop come from a preprint and are marked UNVERIFIED here. The quantitative
version of the self-reference problem lives in fidelity.py, not here.

Every quote here was fetched and grep-matched against its source by this
session, except the two marked unverified, on which nothing depends. Where a
grep first failed it was a character-encoding artifact and the artifact is
recorded in the quote's locator.

Run: python3 -m bitrate.replisome
"""

import collections
import sys

Quote = collections.namedtuple('Quote', 'text source locator url verified')

HELPS = 'helps the machine argument'
HURTS = 'undercuts the machine argument'
UNKNOWN = 'not known either way'

# ---------------------------------------------------------------------------
# The parts.

TEN_DISTINCT_PROTEINS = Quote(
    'The 10 distinctive polypeptides of DNA polymerase III holoenzyme, purified '
    'as individual subunits or complexes, could be reconstituted to generate a '
    'polymerase with the high catalytic rate of the isolated intact holoenzyme',
    'Maki and Kornberg 1988, J Biol Chem 263:6561',
    'Abstract, first sentence. PRIMARY reconstitution. Read from the NCBI '
    'eutils abstract, not the article body, because the body is not open',
    'https://pubmed.ncbi.nlm.nih.gov/3283127/', True)

AT_LEAST_SEVENTEEN_SUBUNITS = Quote(
    'a complex of at least 17 subunits',
    'Jergic et al. 2013, EMBO J 32:1322',
    'Introduction, first paragraph. The sentence is already ambiguous between '
    'the two- and three-core models inside itself: "two (or three; McInerney '
    'et al, 2007) alpha-epsilon-theta cores, two (or three) beta-2 sliding '
    'clamps". PMC renders the subscripts with spaces',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3642676/', True)

THIRTEEN_PROTEINS = Quote(
    'at least 13 proteins that form a functional unit, the replisome',
    'Reyes-Lamothe, Possoz, Danilova and Sherratt 2008, Cell 133:90',
    'Introduction, second paragraph. A primary paper quoting a review, so the '
    'count is O\'Donnell\'s rather than a measurement made here',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC2288635/', False)

THREE_NOT_TWO = Quote(
    'contain three molecules of the replicative polymerase, rather than the '
    'historically accepted two',
    'Reyes-Lamothe, Sherratt and Leake 2010, Science 328:498',
    'Abstract. PRIMARY measurement by single-molecule counting in live cells, '
    'by the same group and method as the flagellar stator-turnover work in '
    'rotorstator.py. The textbook count was wrong for about thirty years',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC2859602/', True)

ONLY_TWO_CLAMPS = Quote(
    'Only two of the three sliding clamps are always associated with the core '
    'replisome',
    'Reyes-Lamothe, Sherratt and Leake 2010, Science 328:498',
    'Abstract. Recorded because it leaves the function of the third polymerase '
    'unsettled, which is still open in the 2024 review',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC2859602/', True)

SSB_VARIES = Quote(
    'with five to eleven tetramers per replisome',
    'Reyes-Lamothe, Sherratt and Leake 2010, Science 328:498',
    'Abstract, on single-strand binding protein. A twofold range in the copy '
    'number of one component of a machine usually drawn with fixed parts',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC2859602/', True)

# ---------------------------------------------------------------------------
# The cascade the constraint forces. This is the half that helps.

THE_CASCADE_QUOTE = Quote(
    'Semi-discontinuous replication requires a whole set of proteins just to '
    'accomplish replication of the discontinuous lagging strand, none of which '
    'were anticipated from the DNA structure',
    "Georgescu, Langston and O'Donnell 2015, DNA Repair 29:4",
    'Section 1, Introduction. A review and explicitly a proposal, by a top '
    'replisome lab. The following sentences name primase, single-strand '
    'binding protein, an RNase, a second polymerase and a ligase',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC4426064/', True)

CLAMPS_WERE_ALSO_UNEXPECTED = Quote(
    'Also unanticipated from the DNA structure is the requirement for DNA '
    'sliding clamps and their associated clamp loaders',
    "Georgescu, Langston and O'Donnell 2015, DNA Repair 29:4",
    'Section 1, immediately after the five activities. Recorded separately '
    'because clamps are the components that ARE conserved across domains, '
    'which makes them the awkward case for both sides',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC4426064/', True)

THE_CHEMICAL_CONSTRAINT = Quote(
    'all nucleotide precursors are 5',
    "Georgescu, Langston and O'Donnell 2015, DNA Repair 29:4",
    'Section 1. The full clause is "all nucleotide precursors are 5-prime '
    'activated, and this constrains the direction of DNA synthesis to one '
    'chemical direction, 5-prime-3-prime". VERIFIED after a first grep failed: '
    'the page uses U+2019 (right single quotation mark) for the prime, not an '
    'ASCII apostrophe, so a naive search for "5\' activated" returns nothing',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC4426064/', True)

DISCONTINUITY_MAY_BE_LATE = Quote(
    'may have been a late development',
    "Georgescu, Langston and O'Donnell 2015, DNA Repair 29:4",
    'Abstract. The full clause is "Evolution of the complicated process of '
    'semi-discontinuous DNA replication of antiparallel duplex DNA may have '
    'been a late development". The title begins "A proposal:", so this is '
    'explicitly speculation and is labelled as such',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC4426064/', True)

# ---------------------------------------------------------------------------
# The exception. This is the half that hurts, and it is reported in full.

THG1_RUNS_BACKWARDS = Quote(
    "catalyze an unprecedented reaction in biology: 3'-5' addition of "
    'nucleotides to nucleic acid substrates',
    'Hyde et al. 2010, PNAS 107:20305',
    'Abstract. PRIMARY structural paper. The page uses typographic primes; '
    'the text above is normalised to ASCII and matched after normalisation',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC2996709/', True)

ONE_NOTABLE_EXCEPTION = Quote(
    'there is one notable exception',
    'Hyde et al. 2010, PNAS 107:20305',
    'Introduction, first paragraph. The preceding clause concedes the rule: '
    '"Although the 5-prime to 3-prime direction has been adopted by all '
    'polymerases and transferases described to date"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC2996709/', True)

SAME_ARCHITECTURE_BOTH_WAYS = Quote(
    'The ability of the same structural architecture to catalyze both',
    'Hyde et al. 2010, PNAS 107:20305',
    'Abstract, final sentence, continuing "5-prime-3-prime and '
    '3-prime-5-prime reactions raises important questions concerning selection '
    'of the 5-prime-3-prime mechanism during the evolution of nucleotide '
    'polymerases." The authors themselves treat the prevalence as unexplained',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC2996709/', True)

ENERGETICS_DOES_NOT_EXPLAIN_IT = Quote(
    'an argument based purely on cell energetics does not explain the '
    'predominance of',
    'Hyde et al. 2010, PNAS 107:20305',
    'Discussion, final paragraph before Materials and Methods. The clause ends '
    '"5-prime-3-prime addition in biology". They add that Thg1 performs the '
    'reactivation step the proofreading rationale says is prohibitive',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC2996709/', True)

TEMPLATED_AND_WIDESPREAD = Quote(
    "display robust 3'-to-5' templated synthesis using various 5'-truncated "
    'tRNAs as templates',
    'Jackman, Gott and Gray 2012, RNA 18:886',
    'Body text, on bacterial and archaeal Thg1-like proteins. This is the '
    'quote that stops the exception being dismissed as a single quirky enzyme: '
    'it is templated, multi-nucleotide, and present in all three domains',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3334698/', True)

PROOFREADING_RATIONALE_DOUBTED = Quote(
    'casts some doubt on the',
    'Jackman, Gott and Gray 2012, RNA 18:886',
    'Body text. The full clause is "the ability of Thg1 polymerases to also '
    'catalyze 5-prime-phosphate activation casts some doubt on the '
    '\'proofreading\' rationale for 5-prime-to-3-prime polymerase evolution". '
    'The page uses curly quotes around proofreading, which is why the stored '
    'text stops short of it',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3334698/', True)

PROOFREADING_IS_THE_REASON = Quote(
    'then exonucleolytic proofreading would require recharging before the next '
    'synthesis step',
    'Lujan, Williams and Kunkel 2016, Trends Cell Biol 26:640',
    'Section "The asymmetry of DNA replication". This is the best statement of '
    'WHY the direction is what it is, and it is kept because it is the '
    'strongest version of the case the Thg1 result then weakens',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC4993630/', True)

AN_ACCIDENT_OF_EVOLUTION = Quote(
    'The polarity of replication may be an accident of evolution',
    'Lujan, Williams and Kunkel 2016, Trends Cell Biol 26:640',
    'Section "The asymmetry of DNA replication". From the Kunkel lab, which is '
    'the authority on replication fidelity. This single sentence is the '
    'strongest located against treating unidirectionality as necessary',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC4993630/', True)

# ---------------------------------------------------------------------------
# Provenance. The genuinely striking result.

NOT_HOMOLOGOUS = Quote(
    'non-homologous, such as replicative polymerases and primases',
    'Leipe, Aravind and Koonin 1999, Nucleic Acids Res 27:3389',
    'Abstract, the first of four conservation categories. The paper title is '
    '"Did DNA replication evolve twice independently?". Comparative genomics, '
    'not an experiment. PMC serves abstract only; the 2.2 MB PDF body was not '
    'read',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC148579/', True)

SHARP_CONTRAST = Quote(
    'This is in sharp contrast to the principal proteins involved in '
    'transcription and translation',
    'Leipe, Aravind and Koonin 1999, Nucleic Acids Res 27:3389',
    'Abstract. The contrast is the whole point: the machinery that reads and '
    'expresses the genome is universally conserved, the machinery that copies '
    'it is not',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC148579/', True)

LCA_DID_NOT_REPLICATE_THIS_WAY = Quote(
    'possessed DNA but did not replicate it the way extant cells do',
    'Leipe, Aravind and Koonin 1999, Nucleic Acids Res 27:3389',
    'Abstract. Their conclusion from the non-homology, and a strong claim: the '
    'modern replication apparatus postdates the last common ancestor',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC148579/', True)

EVOLVED_INDEPENDENTLY = Quote(
    'likely evolved independently in the bacterial and archaeal/eukaryotic '
    'lineages',
    'Leipe, Aravind and Koonin 1999, Nucleic Acids Res 27:3389',
    'Abstract, final clause. Note this is softened by the same group in 2020; '
    'see SINGLE_ANCESTRAL_REPLICASE',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC148579/', True)

CLAMPS_ARE_CONSERVED = Quote(
    'orthologous and highly conserved, such as clamp-loader ATPases',
    'Leipe, Aravind and Koonin 1999, Nucleic Acids Res 27:3389',
    'Abstract, the fourth category. Recorded because it is the correction to '
    'the loose version of this claim: clamps, clamp loaders, ligases and flap '
    'nucleases are replication components and they ARE conserved. Only the '
    'polymerases and primases are non-homologous',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC148579/', True)

DIFFERENT_FOLDS = Quote(
    'adopt different protein folds as their catalytic cores',
    'Koonin, Krupovic, Ishino and Ishino 2020, BMC Biology 18:61',
    'Section on polymerase families. Three families, not two: bacterial PolC, '
    'archaeal PolD, eukaryotic PolB. A review or opinion piece, by the author '
    'of the 1999 paper',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC7281927/', True)

REPAIR_IS_THE_HOMOLOGOUS_ONE = Quote(
    'PolA, a distant homolog of PolB, is a bacterial repair polymerase',
    'Koonin, Krupovic, Ishino and Ishino 2020, BMC Biology 18:61',
    'Section "DNA and RNA polymerases related to bacterial PolA", first '
    'sentence. This is the precise form of the striking fact: the cross-domain '
    'homology runs through the repair enzymes, not the replicases',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC7281927/', True)

SINGLE_ANCESTRAL_REPLICASE = Quote(
    'are unrelated among the 3 domains of life',
    'Koonin, Krupovic, Ishino and Ishino 2020, BMC Biology 18:61',
    'Introduction, first paragraph, prefaced by "it is astonishing that". But '
    'the same paper argues for a single ancestral replicase descending to '
    'archaeal PolD, which retreats from "evolved twice independently". Both '
    'positions are Koonin\'s, 21 years apart, and both are recorded',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC7281927/', True)

# ---------------------------------------------------------------------------
# Self-reference. Real, and not by itself an argument.

EVERY_ORGANISM_DESCRIBES_ITSELF = Quote(
    'Nowhere else are there such complicated systems, in which every organism '
    'contains an internal description of itself',
    'Brenner 2012, Nature 482:461',
    'Comment, not a research result, by a Nobel laureate. UNVERIFIED HERE: the '
    'published page was not fetched by this session and the quote comes from a '
    'subagent report of a course-hosted PDF. Nothing in this module depends on '
    'it',
    'https://www.nature.com/articles/482461a', False)

VON_NEUMANN_SEPARATED_THEM = Quote(
    'the description is separate from the universal constructor',
    'Brenner 2012, Nature 482:461',
    'Comment. UNVERIFIED HERE for the same reason. Recorded because it is the '
    'point that cuts AGAINST an argument from astonishment: self-description '
    'was shown to be logically consistent in the 1940s',
    'https://www.nature.com/articles/482461a', False)

QUOTES = (TEN_DISTINCT_PROTEINS, AT_LEAST_SEVENTEEN_SUBUNITS, THIRTEEN_PROTEINS,
          THREE_NOT_TWO, ONLY_TWO_CLAMPS, SSB_VARIES,
          THE_CASCADE_QUOTE, CLAMPS_WERE_ALSO_UNEXPECTED, THE_CHEMICAL_CONSTRAINT,
          DISCONTINUITY_MAY_BE_LATE,
          THG1_RUNS_BACKWARDS, ONE_NOTABLE_EXCEPTION, SAME_ARCHITECTURE_BOTH_WAYS,
          ENERGETICS_DOES_NOT_EXPLAIN_IT, TEMPLATED_AND_WIDESPREAD,
          PROOFREADING_RATIONALE_DOUBTED, PROOFREADING_IS_THE_REASON,
          AN_ACCIDENT_OF_EVOLUTION,
          NOT_HOMOLOGOUS, SHARP_CONTRAST, LCA_DID_NOT_REPLICATE_THIS_WAY,
          EVOLVED_INDEPENDENTLY, CLAMPS_ARE_CONSERVED, DIFFERENT_FOLDS,
          REPAIR_IS_THE_HOMOLOGOUS_ONE, SINGLE_ANCESTRAL_REPLICASE,
          EVERY_ORGANISM_DESCRIBES_ITSELF, VON_NEUMANN_SEPARATED_THEM)

# ---------------------------------------------------------------------------
# The numbers.

POL_III_DISTINCT_PROTEINS = 10
POL_III_SUBUNITS_AT_LEAST = 17
REPLISOME_PROTEINS_AT_LEAST = 13
POLYMERASE_CORES = (2, 3)
CORE_COUNT_SETTLED = False
SSB_TETRAMERS = (5, 11)
PARTS_TOTAL_IS_SOURCED = False

# The activities the lagging strand needs that the leading strand does not.
LAGGING_STRAND_ACTIVITIES = ('RNA primase', 'single-strand DNA binding protein',
                             'RNase to remove the primers',
                             'a polymerase to replace RNA with DNA',
                             'a ligase to seal the fragments')
ALSO_UNANTICIPATED = ('sliding clamps', 'clamp loaders')

# Okazaki fragment length, three measurements that disagree.
OKAZAKI_NT = ((650, 'in vivo at 22 C, Reyes-Lamothe 2010'),
              (1000, 'modern review value'),
              (2000, "Okazaki's own account, 1000-2000"))

THG1_EXISTS = True
THG1_IS_PROCESSIVE = False
THG1_ACTS_ON_DNA = False
IMPOSSIBILITY_CLAIM_FOUND = False

# Conservation categories from Leipe et al., in their order.
CONSERVATION = (('non-homologous', 'replicative polymerases and primases'),
                ('homologous domains, not orthologous',
                 'principal helicases, proofreading exonucleases'),
                ('orthologous but poorly conserved',
                 'sliding clamps, DNA ligases'),
                ('orthologous and highly conserved',
                 'clamp-loader ATPases, flap nucleases'))

SELF_REFERENCE_IS_ABSURD = False
MINIMAL_REPLICATOR_BOUND_FOUND = False


def the_parts(sourced_only=True):
    """What the machine is made of, with the counts that have sources.

    :param sourced_only: when True, refuses to return a replisome-plus-
        maturation total, because no source located states one. The arithmetic
        that would give 16 is ours, not anyone's, and this module does not
        publish it as a finding.
    """
    counts = {'Pol III distinct proteins': POL_III_DISTINCT_PROTEINS,
              'Pol III subunits, at least': POL_III_SUBUNITS_AT_LEAST,
              'replisome proteins, at least': REPLISOME_PROTEINS_AT_LEAST}
    if not sourced_only:
        counts['replisome plus maturation, OUR ARITHMETIC'] = None
    return counts, PARTS_TOTAL_IS_SOURCED


def the_parts_count_moved():
    """The two-to-three polymerase correction, and that it is still open.

    Recorded because it bears on how much weight a parts count can carry. The
    most-studied machine in molecular biology had a wrong subunit count in
    every textbook for about thirty years, and the current count is disputed.

    :return: (the core counts, whether settled, the quote).
    """
    return POLYMERASE_CORES, CORE_COUNT_SETTLED, THREE_NOT_TWO


def the_cascade():
    """What unidirectionality forces onto the lagging strand.

    The strongest material located for the user's machine argument, and it is
    a logical dependency rather than a geometric one: these activities have no
    function at all unless synthesis is unidirectional.

    :return: (the five activities, the two extras, the quotes).
    """
    return LAGGING_STRAND_ACTIVITIES, ALSO_UNANTICIPATED, (
        THE_CASCADE_QUOTE, CLAMPS_WERE_ALSO_UNEXPECTED, THE_CHEMICAL_CONSTRAINT)


def the_cascade_is_logical_not_geometric():
    """Why softness does not dissolve this the way it dissolved the bearing.

    bearing.py's objection died because compliance supplies the tolerance a
    rigid fit would need. A ligase has no counterpart to that: a fragment that
    is not sealed is not sealed, however soft the enzyme is. The dependency is
    on the existence of a function, not on the precision of a contact.
    """
    return True, (
        'thermal softness answers a tolerance objection; it does not answer a '
        'missing-function objection, because an activity that is absent is not '
        'made present by being compliant')


def unidirectionality_is_not_a_necessity():
    """The finding that undercuts the user's premise, reported in full.

    A real templated 3-prime-to-5-prime polymerase family exists in all three
    domains. The groups closest to it say the standard rationale for the
    prevailing direction is weakened by it, and Kunkel's lab calls the polarity
    a possible accident. So the cascade is forced by a CONTINGENT constraint,
    not a necessary one, and the argument must be stated that way.

    :return: (exists, processive, acts on DNA, impossibility claim found, quotes).
    """
    return (THG1_EXISTS, THG1_IS_PROCESSIVE, THG1_ACTS_ON_DNA,
            IMPOSSIBILITY_CLAIM_FOUND,
            (THG1_RUNS_BACKWARDS, SAME_ARCHITECTURE_BOTH_WAYS,
             ENERGETICS_DOES_NOT_EXPLAIN_IT, TEMPLATED_AND_WIDESPREAD,
             PROOFREADING_RATIONALE_DOUBTED, AN_ACCIDENT_OF_EVOLUTION))


def what_the_exception_does_not_show():
    """The limits of the Thg1 counterexample, which are real.

    It acts on RNA 5-prime ends, it is not processive, and no 3-prime-to-5-prime
    DNA replicase is known. So it defeats the claim that the direction is
    logically necessary without supplying an actual alternative replisome.
    """
    return (
        'Thg1 acts on RNA 5-prime ends, not on DNA',
        'it is not processive, and no processive reverse polymerase is known',
        'no 3-prime-to-5-prime DNA replicase exists anywhere',
        'so it breaks the necessity claim without providing an alternative route',
    )


def provenance():
    """Where the machine came from, as far as anyone knows.

    :return: (the four conservation categories, the quotes, the caution).
    """
    return CONSERVATION, (NOT_HOMOLOGOUS, SHARP_CONTRAST,
                          LCA_DID_NOT_REPLICATE_THIS_WAY, EVOLVED_INDEPENDENTLY,
                          DIFFERENT_FOLDS, REPAIR_IS_THE_HOMOLOGOUS_ONE), (
        'Koonin softened non-homologous to distant homolog between 1999 and '
        '2020 and now argues for a single ancestral replicase; Forterre 2013, '
        'the main viral-origin alternative, was not obtained')


def the_precise_form_of_the_striking_claim():
    """The defensible version, against the loose version that overstates it.

    Loose: replication machinery is not homologous, repair machinery is.
    Precise: the replicative POLYMERASES and PRIMASES are non-homologous across
    domains while the bacterial REPAIR polymerase shares a fold with the
    archaeal and eukaryotic replicases. Clamps, clamp loaders, ligases and flap
    nucleases are replication components and are conserved.
    """
    conserved = [what for category, what in CONSERVATION
                 if category.startswith('orthologous')]
    return (CLAMPS_ARE_CONSERVED, REPAIR_IS_THE_HOMOLOGOUS_ONE, tuple(conserved),
            'the non-homology is specific to polymerases and primases, and '
            'stating it more broadly than that is wrong')


def self_reference_is_real_but_not_an_argument():
    """Self-description exists and is not by itself absurd.

    Said plainly so that the repository does not lean on astonishment. Von
    Neumann showed a constructor can carry its own description. The
    quantitative question - how small such a thing can be, and whether it
    clears its own fidelity ceiling - is fidelity.py's, not this module's.
    """
    return (SELF_REFERENCE_IS_ABSURD, MINIMAL_REPLICATOR_BOUND_FOUND,
            (EVERY_ORGANISM_DESCRIBES_ITSELF, VON_NEUMANN_SEPARATED_THEM),
            'the astonishment is not evidence; the arithmetic in fidelity.py is')


def verdicts():
    """What each of the four questions returned, for the user's argument."""
    return (
        (HELPS, 'the cascade: a constraint forces five activities with no '
                'function outside it, and this is logical not geometric'),
        (HELPS, 'provenance: the replicative polymerases are not homologous '
                'across domains while the repair enzymes are'),
        (HURTS, 'unidirectionality: a real templated 3-prime-to-5-prime '
                'polymerase exists and the field calls the polarity a possible '
                'accident'),
        (UNKNOWN, 'origin of discontinuous replication: no paper is dedicated '
                  'to the question and only proposals exist'),
    )


def verified_quotes():
    """Quotes this session fetched and grep-matched itself."""
    return tuple(q for q in QUOTES if q.verified)


def unverified_quotes():
    """Quotes reported but not grep-matched here."""
    return tuple(q for q in QUOTES if not q.verified)


def nothing_depends_on_the_unverified():
    """Whether every unverified quote is dispensable.

    The two Brenner quotes and one count are unverified. The Brenner pair is
    rhetorical and the module's own position is that it proves nothing. The
    13-protein count is a review figure quoted inside a primary paper.
    """
    return all('Brenner' in q.source or 'Reyes-Lamothe, Possoz' in q.source
               for q in unverified_quotes())


def what_this_does_not_settle():
    """Lines naming the limits of this module."""
    return (
        'The premise the user\'s argument needs - that 5-prime-to-3-prime '
        'synthesis is necessary - is FALSE as a necessity claim. Thg1 is real, '
        'templated and present in all three domains, and three peer-reviewed '
        'sources say the prevalence of the standard direction is unexplained. '
        'Only the contingent form of the argument survives.',
        'No source located gives a total parts count for replisome plus '
        'lagging-strand maturation. Any such number would be our arithmetic '
        'over quoted lists and this module does not publish one.',
        'No paper is dedicated to the evolutionary origin of discontinuous '
        'replication. What exists is proposals inside broader reviews, one of '
        'which has "A proposal:" in its own title.',
        'Leipe et al. 1999 was read as an abstract only; PMC serves the body '
        'as a 2.2 MB PDF that was not retrieved. Forterre 2013 and Edgell and '
        'Doolittle 1997, the main alternatives, were not obtained. Molecular '
        'Biology of the Cell is behind a reCAPTCHA for automated clients. No '
        'gate was circumvented.',
        'The Brenner quotes are UNVERIFIED here and the module states that '
        'self-reference is not by itself an argument, so nothing rests on them.',
        'No peer-reviewed quantitative bound on the minimal size of a '
        'self-replicator was located. The figures circulating for von '
        'Neumann\'s construction and Langton\'s loop come from a preprint and '
        'are not recorded here as facts.',
        'Nothing here prices arrival. A forced cascade is a statement about '
        'what the parts are for, not about how they got there, and the only '
        'arithmetic in this project that bears on the copier itself is in '
        'fidelity.py.',
        'This is still level 1 of 6, and it is not even that: one machine '
        'inside one cell, with nothing said about the other hundreds of '
        'machines, the differentiated cells, the organs or the signalling.',
    )


def _print_parts(out):
    """Writes the parts counts and the correction."""
    counts, sourced = the_parts()
    out.write('The parts, counted, with sources:\n')
    for what, number in counts.items():
        out.write(f'  {what:<32} {number}\n')
    out.write(f'  a total for replisome plus maturation is sourced: {sourced}\n')
    cores, settled, quote = the_parts_count_moved()
    out.write(f'\n  the core count moved from {cores[0]} to {cores[1]} in 2010; '
              f'settled: {settled}\n')
    out.write(f'    "{quote.text}"\n')
    low, high = SSB_TETRAMERS
    out.write(f'  and one component varies {low} to {high} copies per replisome\n')


def _print_cascade(out):
    """Writes the forced cascade."""
    activities, extras, quotes = the_cascade()
    out.write(f'\nWhat unidirectionality forces ({HELPS}):\n')
    for activity in activities:
        out.write(f'  - {activity}\n')
    out.write(f'  plus, also unanticipated: {", ".join(extras)}\n')
    out.write(f'  "{quotes[0].text}"\n      {quotes[0].source}\n')
    _, why = the_cascade_is_logical_not_geometric()
    out.write(f'  why softness does not dissolve this: {why}\n')


def _print_exception(out):
    """Writes the counterexample that undercuts the premise."""
    exists, processive, on_dna, impossible, quotes = \
        unidirectionality_is_not_a_necessity()
    out.write(f'\nBUT THE PREMISE IS FALSE ({HURTS}):\n')
    out.write(f'  a templated 3-to-5 polymerase exists: {exists}; '
              f'processive: {processive}; acts on DNA: {on_dna}\n')
    out.write(f'  any claim of impossibility located: {impossible}\n')
    for quote in quotes[:3]:
        out.write(f'  "{quote.text[:84]}..."\n      {quote.source}\n')
    out.write('  what the exception does NOT show:\n')
    for line in what_the_exception_does_not_show():
        out.write(f'    - {line}\n')


def _print_provenance(out):
    """Writes the conservation categories and the precise claim."""
    categories, _, caution = provenance()
    out.write(f'\nProvenance ({HELPS}), the four categories:\n')
    for category, what in categories:
        out.write(f'  {category:<36} {what}\n')
    _, repair, conserved, precise = the_precise_form_of_the_striking_claim()
    out.write(f'\n  "{repair.text}"\n      {repair.source}\n')
    out.write(f'  the precise claim: {precise}\n')
    out.write(f'  conserved replication components: {len(conserved)} categories\n')
    out.write(f'  CAUTION: {caution}\n')


def main():
    """Prints the parts, the cascade, the exception, and the provenance."""
    out = sys.stdout
    _print_parts(out)
    _print_cascade(out)
    _print_exception(out)
    _print_provenance(out)

    absurd, bound, _, position = self_reference_is_real_but_not_an_argument()
    out.write(f'\nSelf-reference: absurd by itself: {absurd}; minimal-size '
              f'bound located: {bound}\n  {position}\n')

    out.write('\nVerdicts on the four questions asked:\n')
    for verdict, what in verdicts():
        out.write(f'  [{verdict}] {what}\n')

    out.write(f'\nVerified quotes: {len(verified_quotes())} of {len(QUOTES)}; '
              f'nothing depends on the rest: '
              f'{nothing_depends_on_the_unverified()}\n')
    limits = what_this_does_not_settle()
    out.write(f'\nWhat this does not settle, {len(limits)} items, the first '
              f'being the one that costs this module most:\n')
    for index, line in enumerate(limits, start=1):
        marker = 'COSTS US' if index == 1 else f'item {index}'
        out.write(f'  [{marker}] {line}\n')


if __name__ == '__main__':
    main()
