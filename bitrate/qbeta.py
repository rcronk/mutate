""" qbeta.py - what happened when somebody claimed RNA appeared from nothing.

Written 2026-12-28 after the user asked whether the 1986 Nature paper
"Template-free RNA synthesis by Qbeta replicase" was worth buying. The answer
is no, and the reason is worth more than the paper.

There was a twenty-year argument about whether Qbeta replicase can make
replicating RNA with no template added. Sumper and Luce claimed it in 1975 and
ruled out contamination in five numbered ways. Hill and Blumenthal said in 1983
that it was contamination after all. Biebricher, Eigen and Luce answered in
1986 that it was not. Chetverin, Chetverina and Munishkin settled it in 1991:
the synthesis is template directed, and the template comes out of the air in
the room.

That settlement matters to this project twice over, and the two cuts go in
opposite directions. Both are recorded here, because recording only the
congenial one is how a project like this goes wrong.

FOR THE PROJECT. A famous result, published in Nature by a Nobel laureate's
group, defended through one published rebuttal, turned out to be airborne
contamination. It is the cleanest case study this project has of an
origin-of-life experiment that took its own cleanliness for granted. Nobody
faked anything; the controls were simply not as tight as five numbered
arguments made them look.

AGAINST THE PROJECT, and this is the part that costs us. While chasing the
contamination, Chetverin's group sequenced one of the "spontaneous" products.
RQ135 is 135 nucleotides, it is built entirely of segments matching 23S
ribosomal RNA and the lambda phage origin of replication, it has nothing in
common with the Qbeta genome, and it is replicated as fast as the best known
Qbeta variant. A maximally efficient template assembled itself out of unrelated
pre-existing sequence by recombination. That is the user's "do the parts fit
together" question answered in the affirmative, in a real experiment, and it
should not be softened.

What keeps RQ135 from settling anything larger is recorded in
what_this_does_not_settle: being an efficient template is being recognised and
copied by a pre-existing, highly specific protein enzyme. RQ135 catalyses
nothing. It is a binding site, not a machine.

Every quote below was fetched from the NLM E-utilities API as the
publisher-deposited author abstract. Abstracts were read at source; bodies were
not, and each quote says so.
"""

import collections

Quote = collections.namedtuple(
    'Quote', 'text source locator url abstract_at_source body_read')

# ---------------------------------------------------------------- the claim

THE_ORIGINAL_CLAIM = Quote(
    'Highly purified coliphage Qbeta replicase when incubated without added '
    'template synthesizes self-replicating RNA species in an autocatalytic '
    'reaction.',
    'Sumper and Luce 1975, PNAS 72:162-166',
    'Abstract, opening sentence. PRIMARY. The abstract then offers five '
    'numbered grounds for ruling out contamination.',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC432262/', True, False)

CONTAMINATION_WAS_RULED_OUT = Quote(
    'Contamination of the enzyme by traces of RNA templates was ruled out by '
    'the following experimental results',
    'Sumper and Luce 1975, PNAS 72:162-166',
    'Abstract. PRIMARY. This is the sentence the whole dispute turns on, and '
    'it was wrong.',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC432262/', True, False)

THE_ADAPTED_RNA_CLAIM = Quote(
    'Manipulation of conditions during the lag phase results in the production '
    'of RNA structures that are adapted to the particular incubation '
    'conditions applied (e.g., RNA resistant to nuclease attack or resistant '
    'to inhibitors or even RNAs "addicted to the drug," in the sense that they '
    'only replicate in the presence of a drug like acridine orange).',
    'Sumper and Luce 1975, PNAS 72:162-166',
    'Abstract, ground 5. PRIMARY. Note how strong the claim is: not merely '
    'that RNA appeared, but that it appeared pre-adapted to the conditions.',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC432262/', True, False)

AN_INSTRUCTION_MECHANISM = Quote(
    'RNA species obtained in different experiments under optimal incubation '
    'conditions show very similar fingerprint patterns, suggesting the '
    'operation of an instruction mechanism.',
    'Sumper and Luce 1975, PNAS 72:162-166',
    'Abstract, closing. PRIMARY. Reproducibility was read as instruction. The '
    'same reproducibility is what a common contaminant would produce.',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC432262/', True, False)

# ------------------------------------------------------------ the objection

THE_OBJECTION = Quote(
    'We show that the resulting highly purified enzyme will not synthesize '
    'detectable RNA in the absence of added template.',
    'Hill and Blumenthal 1983, Nature 301:350-352',
    'Abstract. PRIMARY. Their method removes ribosomal protein S1 by column '
    'chromatography in low urea.',
    'https://doi.org/10.1038/301350a0', True, False)

THE_OBJECTION_RESTORED_IT = Quote(
    'the ability to perform a reaction kinetically indistinguishable from the '
    'de novo synthesis reaction can be restored to the highly purified enzyme '
    'by adding a heat-stable, alkali-labile component of Q beta replicase '
    'preparations',
    'Hill and Blumenthal 1983, Nature 301:350-352',
    'Abstract. PRIMARY. Heat-stable and alkali-labile is a description of '
    'RNA. They did not merely remove the effect, they added it back.',
    'https://doi.org/10.1038/301350a0', True, False)

THE_OBJECTION_CONCLUDED = Quote(
    'Thus our findings suggest that, in the novo reaction, Q beta replicase is '
    'replicating previously undetected contaminating RNA molecules.',
    'Hill and Blumenthal 1983, Nature 301:350-352',
    'Abstract, closing. PRIMARY. "in the novo" is a typographical error in the '
    'deposited abstract, reproduced here verbatim.',
    'https://doi.org/10.1038/301350a0', True, False)

THE_STAKES_WERE_UNDERSTOOD = Quote(
    'The question of whether Q beta replicase can polymerize replicatable RNA '
    'molecules, without instruction from a template, has important '
    'evolutionary implications.',
    'Hill and Blumenthal 1983, Nature 301:350-352',
    'Abstract. PRIMARY. Both sides knew what was at stake.',
    'https://doi.org/10.1038/301350a0', True, False)

# --------------------------------------------------------------- the answer

THE_REBUTTAL = Quote(
    'We now present evidence that, under the conditions required for de novo '
    'synthesis, Q beta replicase prepared according to their method is also '
    'capable of de novo synthesis.',
    'Biebricher, Eigen and Luce 1986, Nature 321:89-91',
    'Abstract. PRIMARY. This is the paper the user asked about buying.',
    'https://doi.org/10.1038/321089a0', True, False)

CONTAMINATION_EXCLUDED_AGAIN = Quote(
    'Kinetic analysis of the de novo processes distinguished it from '
    'template-instructed synthesis and excluded an assumption of '
    'self-replicating RNA contamination.',
    'Biebricher, Eigen and Luce 1986, Nature 321:89-91',
    'Abstract. PRIMARY. "Excluded" is the word, and it did not hold.',
    'https://doi.org/10.1038/321089a0', True, False)

RANDOM_OLIGONUCLEOTIDES = Quote(
    'Furthermore, we show that Q beta replicase condenses nucleoside '
    'triphosphates to more or less random oligonucleotides.',
    'Biebricher, Eigen and Luce 1986, Nature 321:89-91',
    'Abstract, closing. PRIMARY. This part was not what Chetverin overturned. '
    'A template-independent condensing activity producing random oligomers is '
    'a different claim from the appearance of a replicator.',
    'https://doi.org/10.1038/321089a0', True, False)

THEIR_OWN_HEDGE = Quote(
    'In the absence of extraneously added template, standard preparations of Q '
    'beta replicase spontaneously synthesize RNA in vitro, possibly as a '
    'result of RNA contamination.',
    'Biebricher, Eigen and Luce 1986, Nature 321:89-91',
    'Abstract, opening sentence. PRIMARY. They open by conceding that the '
    'standard preparations are contaminated, and rest the paper on their '
    'special purifications.',
    'https://doi.org/10.1038/321089a0', True, False)

# ----------------------------------------------------------- the settlement

THE_SETTLEMENT = Quote(
    'Here, we show that this spontaneous RNA synthesis by Q beta replicase is '
    'template directed. The immediate source of template RNA can be the '
    'laboratory air',
    'Chetverin, Chetverina and Munishkin 1991, J Mol Biol 222:3-9',
    'Abstract. PRIMARY. DOI 10.1016/0022-2836(91)90729-p. Cited 76 times. '
    'OpenAlex reports oa_status closed, so the body was not read.',
    'https://doi.org/10.1016/0022-2836(91)90729-p', True, False)

THE_SETTLEMENT_IS_PRACTICAL = Quote(
    'there are ways to eliminate, or at least substantially reduce, the '
    'harmful effects of spontaneous synthesis',
    'Chetverin, Chetverina and Munishkin 1991, J Mol Biol 222:3-9',
    'Abstract. PRIMARY. "Harmful" is their word for the phenomenon that had '
    'been published as a result.',
    'https://doi.org/10.1016/0022-2836(91)90729-p', True, False)

THE_AUTHOR_SCARE_QUOTES_IT = Quote(
    'uncovering the nature of the "template-free" RNA synthesis by Qbeta '
    'replicase',
    'Chetverin 2018, Biochemistry (Moscow) 83:S19-S32',
    'Abstract, listing the group\'s results. REVIEW. The scare quotes around '
    'template-free are the review author\'s own.',
    'https://doi.org/10.1134/s0006297918140031', True, False)

# ------------------------------------------- what it cost us on the way out

THE_RECOMBINANT = Quote(
    'A very efficient replicase template has been isolated from the products '
    'of spontaneous RNA synthesis in an in vitro Q beta replicase reaction '
    'that was incubated in the absence of added RNA. This template was named '
    'RQ135 RNA because it is 135 nucleotides in length.',
    'Munishkin et al. 1991, J Mol Biol 221:463-472',
    'Abstract, opening. PRIMARY. DOI 10.1016/0022-2836(91)80067-5. Cited 69 '
    'times. OpenAlex reports oa_status closed, so the body was not read.',
    'https://doi.org/10.1016/0022-2836(91)80067-5', True, False)

THE_PARTS_IT_WAS_MADE_OF = Quote(
    'Its sequence consists entirely of segments that are homologous to '
    'ribosomal 23 S RNA and the phage lambda origin of replication. The '
    'sequence segments are unrelated to the sequence of Q beta bacteriophage '
    'genomic RNA.',
    'Munishkin et al. 1991, J Mol Biol 221:463-472',
    'Abstract. PRIMARY. Two unrelated donors, neither of them the virus.',
    'https://doi.org/10.1016/0022-2836(91)80067-5', True, False)

IT_WORKED_AS_WELL_AS_THE_BEST = Quote(
    'Nonetheless, this natural recombinant is replicated in vitro at a rate '
    'equal to the most efficient of the known Q beta RNA variants.',
    'Munishkin et al. 1991, J Mol Biol 221:463-472',
    'Abstract. PRIMARY. Not merely functional. Equal to the best.',
    'https://doi.org/10.1016/0022-2836(91)80067-5', True, False)

FUNCTION_WAS_NOT_CONFINED_TO_THE_VIRUS = Quote(
    'Apparently, the structural properties that ensure recognition of an RNA '
    'template by Q beta replicase are not confined to viral RNA, but can '
    'appear as a result of recombination among other RNAs that usually occur '
    'in cells.',
    'Munishkin et al. 1991, J Mol Biol 221:463-472',
    'Abstract, closing. PRIMARY. This is the strongest single sentence '
    'against this project that the session found, and it is quoted in full.',
    'https://doi.org/10.1016/0022-2836(91)80067-5', True, False)

RECOMBINATION_NEEDS_NO_DNA = Quote(
    'Extensive nonhomologous recombinations occur between the 5\' and 3\' '
    'fragments of a replicable RNA in a cell-free system composed of pure '
    'Qbeta phage replicase and ribonucleoside triphosphates, providing direct '
    'evidence for the ability of RNAs to recombine without DNA intermediates '
    'and in the absence of host cell proteins.',
    'Chetverin et al. 1997, Cell 88:503-513',
    'Abstract, opening. PRIMARY. OpenAlex reports oa_status bronze with a '
    'free PDF at cell.com; the automated fetch returned a Cloudflare managed '
    'challenge, which was not circumvented, so the body was not read.',
    'https://doi.org/10.1016/s0092-8674(00)81890-5', True, False)

# ------------------------------------------------- a fitness actually measured

FITNESS_TO_A_TENTH_OF_A_PERCENT = Quote(
    'The velocity of each wave provides an accurate (+/- 0.1%) noninvasive '
    'measure of fitness for the RNA species currently growing in its front.',
    'McCaskill and Bauer 1993, PNAS 90:4191-4195',
    'Abstract. PRIMARY. Read on the PMC landing page, PMC46472, which serves '
    'front matter and page images only; the body was not read.',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC46472/', True, False)

WAVES_WITHOUT_ADDED_RNA = Quote(
    'The traveling waves that arise spontaneously without added RNA provide a '
    'model system for major evolutionary change.',
    'McCaskill and Bauer 1993, PNAS 90:4191-4195',
    'Abstract, closing. PRIMARY. Published two years after Chetverin traced '
    'the spontaneous waves to airborne template; this module does not know '
    'whether the body addresses that.',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC46472/', True, False)

QUOTES = (
    THE_ORIGINAL_CLAIM, CONTAMINATION_WAS_RULED_OUT, THE_ADAPTED_RNA_CLAIM,
    AN_INSTRUCTION_MECHANISM, THE_OBJECTION, THE_OBJECTION_RESTORED_IT,
    THE_OBJECTION_CONCLUDED, THE_STAKES_WERE_UNDERSTOOD, THE_REBUTTAL,
    CONTAMINATION_EXCLUDED_AGAIN, RANDOM_OLIGONUCLEOTIDES, THEIR_OWN_HEDGE,
    THE_SETTLEMENT, THE_SETTLEMENT_IS_PRACTICAL, THE_AUTHOR_SCARE_QUOTES_IT,
    THE_RECOMBINANT, THE_PARTS_IT_WAS_MADE_OF, IT_WORKED_AS_WELL_AS_THE_BEST,
    FUNCTION_WAS_NOT_CONFINED_TO_THE_VIRUS, RECOMBINATION_NEEDS_NO_DNA,
    FITNESS_TO_A_TENTH_OF_A_PERCENT, WAVES_WITHOUT_ADDED_RNA)

FOR_US = (THE_SETTLEMENT, THE_SETTLEMENT_IS_PRACTICAL,
          THE_AUTHOR_SCARE_QUOTES_IT, CONTAMINATION_WAS_RULED_OUT,
          CONTAMINATION_EXCLUDED_AGAIN)

AGAINST_US = (THE_RECOMBINANT, THE_PARTS_IT_WAS_MADE_OF,
              IT_WORKED_AS_WELL_AS_THE_BEST,
              FUNCTION_WAS_NOT_CONFINED_TO_THE_VIRUS,
              RECOMBINATION_NEEDS_NO_DNA)

# ------------------------------------------------------------------- the data

Paper = collections.namedtuple('Paper', 'year cite doi position access')

CLAIM = 'claims RNA appeared without a template'
DENIAL = 'says it was contamination'
UNRELATED = 'neither, but bears on the question'

FREE = 'free'
CLOSED = 'closed'
BOT_BLOCKED = 'free but bot-blocked to automated clients'

THE_DISPUTE = (
    Paper(1975, 'Sumper and Luce, PNAS 72:162-166',
          '10.1073/pnas.72.1.162', CLAIM, BOT_BLOCKED),
    Paper(1983, 'Hill and Blumenthal, Nature 301:350-352',
          '10.1038/301350a0', DENIAL, CLOSED),
    Paper(1986, 'Biebricher, Eigen and Luce, Nature 321:89-91',
          '10.1038/321089a0', CLAIM, CLOSED),
    Paper(1991, 'Chetverin, Chetverina and Munishkin, J Mol Biol 222:3-9',
          '10.1016/0022-2836(91)90729-p', DENIAL, CLOSED),
    Paper(1991, 'Munishkin et al., J Mol Biol 221:463-472',
          '10.1016/0022-2836(91)80067-5', UNRELATED, CLOSED),
    Paper(1993, 'McCaskill and Bauer, PNAS 90:4191-4195',
          '10.1073/pnas.90.9.4191', UNRELATED, BOT_BLOCKED),
    Paper(1997, 'Chetverin et al., Cell 88:503-513',
          '10.1016/s0092-8674(00)81890-5', UNRELATED, BOT_BLOCKED),
    Paper(2018, 'Chetverin, Biochemistry (Moscow) 83:S19-S32',
          '10.1134/s0006297918140031', DENIAL, CLOSED))

THE_CLAIM_STOOD_FOR_YEARS = 1991 - 1975
ROUNDS_BEFORE_IT_FELL = 3
RQ135_LENGTH = 135
RQ135_DONORS = ('23S ribosomal RNA', 'phage lambda origin of replication')
RQ135_DONOR_COUNT = 2
RQ135_IS_CATALYTIC = False
NATURE_PRICE_USD = 32.0
NATURE_PRICE_VERIFIED = False
WORTH_BUYING = False


def the_claim_was_overturned():
    """Who said what, and which side the record landed on."""
    claims = tuple(p for p in THE_DISPUTE if p.position == CLAIM)
    denials = tuple(p for p in THE_DISPUTE if p.position == DENIAL)
    last = max(THE_DISPUTE, key=lambda p: p.year)
    settled_by = min(
        (p for p in THE_DISPUTE if p.position == DENIAL and p.year > 1983),
        key=lambda p: p.year)
    return claims, denials, settled_by, last


def how_long_it_took():
    """The claim's run, and how many published rounds it survived."""
    return THE_CLAIM_STOOD_FOR_YEARS, ROUNDS_BEFORE_IT_FELL


def the_answer_was_in_the_air():
    """The settlement, in one quote, with no softening."""
    return THE_SETTLEMENT, THE_SETTLEMENT_IS_PRACTICAL


def this_cuts_against_us():
    """What the episode costs this project. Read this before quoting it."""
    return (
        'RQ135 is a real counterexample to the claim that functional '
        'sequence cannot assemble from unrelated parts. It is 135 '
        'nucleotides, built from two unrelated donors, and it replicates as '
        'fast as the best known variant. No part of this project predicts '
        'that and it should be stated before the contamination story.',
        'Recombination, not point mutation, is what built it. This project '
        'has mostly priced point mutation. Recombination searches a '
        'different space and the arithmetic here does not cover it.',
        'The contamination finding is a point about one laboratory '
        'phenomenon, not about the RNA world. Nothing in it shows that '
        'replicating RNA cannot arise; it shows that this particular '
        'demonstration did not show that it can.',
        'Biebricher, Eigen and Luce were not careless. They answered a '
        'published objection with new experiments. Being wrong after that is '
        'ordinary science, and citing it as a scandal would be dishonest.',
        'The template-independent condensation to "more or less random '
        'oligonucleotides" in the 1986 paper was not what Chetverin '
        'overturned, and this module does not claim it was.')


def what_this_does_not_settle():
    """The limits, including the one that keeps RQ135 from being a machine."""
    return (
        'RQ135 is a template, not a catalyst. Being an efficient template '
        'means being recognised and copied by Qbeta replicase, a '
        'pre-existing, highly specific protein enzyme that no prebiotic '
        'process is known to supply. RQ135 catalyses nothing and constructs '
        'nothing. It is a binding site that a sophisticated machine happens '
        'to accept, which is a weaker thing to have arisen than a machine.',
        'The donors were real cellular and viral RNA. 23S ribosomal RNA and '
        'the lambda origin of replication are themselves products of a long '
        'history. Recombining them is not starting from random sequence.',
        'No body text was read for any paper in this module. Every quote is '
        'the publisher-deposited author abstract from the NLM E-utilities '
        'API. Six of the eight papers are closed access and two more are '
        'free but behind Cloudflare managed challenges, none of which were '
        'circumvented.',
        'Whether the McCaskill and Bauer wave fitnesses can supply the '
        'selective advantage this project needs is unknown. Their abstract '
        'reports fitness to +/- 0.1 percent, but as with Biebricher and with '
        'Lincoln and Joyce it is a ratio among RNA species that all '
        'replicate, not a functional-versus-random ratio.',
        'Nothing here touches whether Qbeta replicase itself could arise. It '
        'is assumed throughout, by every paper in the dispute.',
        'This is still level 1 of 6, and RQ135 is below level 1: one '
        'template is not one functional part, let alone a cell.')


def should_we_buy_it():
    """The user's actual question, answered."""
    reasons = (
        'Its central claim was overturned five years later by Chetverin, '
        'Chetverina and Munishkin, who traced the template to laboratory air.',
        'Chetverin\'s own 2018 review lists "uncovering the nature of the '
        '\'template-free\' RNA synthesis" among his group\'s results, with '
        'the scare quotes in the original.',
        'The abstract is free and already gives the paper\'s whole argument, '
        'including its opening concession that standard preparations are '
        'contaminated.',
        'The one claim in it that was not overturned, condensation to random '
        'oligonucleotides, is not a claim this project needs.')
    return WORTH_BUYING, NATURE_PRICE_USD, NATURE_PRICE_VERIFIED, reasons


def what_to_read_instead():
    """Cheaper and more useful, in order."""
    return (
        ('Munishkin et al. 1991, J Mol Biol 221:463-472',
         'RQ135. The strongest thing against us, so read it first.', CLOSED),
        ('Chetverin, Chetverina and Munishkin 1991, J Mol Biol 222:3-9',
         'The settlement itself.', CLOSED),
        ('Sumper and Luce 1975, PNAS 72:162-166',
         'The original claim in full, PMC432262.', BOT_BLOCKED),
        ('Chetverin et al. 1997, Cell 88:503-513',
         'The recombination mechanism. OpenAlex says bronze open access.',
         BOT_BLOCKED))


def _print_dispute():
    """The chain, in order."""
    claims, denials, settled_by, last = the_claim_was_overturned()
    years, rounds = how_long_it_took()
    print('THE DISPUTE')
    for paper in THE_DISPUTE:
        print(f'  {paper.year}  {paper.cite[:56]:<56} {paper.position}')
    print()
    print(f'  claims: {len(claims)}   denials: {len(denials)}')
    print(f'  settled by: {settled_by.cite} ({settled_by.year})')
    print(f'  last word:  {last.cite} ({last.year})')
    print(f'  the claim stood {years} years and survived '
          f'{rounds} published rounds')
    print()


def _print_settlement():
    """The answer, quoted."""
    print('THE ANSWER')
    for quote in the_answer_was_in_the_air():
        print(f'  "{quote.text}"')
        print(f'    -- {quote.source}')
    print()


def _print_cost():
    """What it costs us, before anyone quotes the congenial half."""
    print('WHAT IT COSTS US')
    print(f'  RQ135: {RQ135_LENGTH} nt, {RQ135_DONOR_COUNT} unrelated '
          f'donors, catalytic: {RQ135_IS_CATALYTIC}')
    for donor in RQ135_DONORS:
        print(f'    donor: {donor}')
    print(f'  "{FUNCTION_WAS_NOT_CONFINED_TO_THE_VIRUS.text}"')
    print(f'    -- {FUNCTION_WAS_NOT_CONFINED_TO_THE_VIRUS.source}')
    print()
    for item in this_cuts_against_us():
        print(f'  - {item}')
    print()


def _print_verdict():
    """Buy it or not."""
    worth, price, verified, reasons = should_we_buy_it()
    print('SHOULD WE BUY THE 1986 PAPER?')
    print(f'  worth buying: {worth}   price: ~{price:.0f} USD '
          f'(verified: {verified})')
    for reason in reasons:
        print(f'  - {reason}')
    print()
    print('READ INSTEAD')
    for cite, why, access in what_to_read_instead():
        print(f'  {cite[:58]:<58} {access}')
        print(f'    {why}')
    print()


def main():
    """Print the episode."""
    print(__doc__.strip().splitlines()[0])
    print()
    _print_dispute()
    _print_settlement()
    _print_cost()
    _print_verdict()
    print('WHAT THIS DOES NOT SETTLE')
    for item in what_this_does_not_settle():
        print(f'  - {item}')


if __name__ == '__main__':
    main()
