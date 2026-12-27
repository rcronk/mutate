""" devolve.py - does anything on record build past adaptation?

THE CLAIM BEING TESTED, in the user's words: evolution "doesn't build anything
beyond noise/adaptation". This is the sharpened form. The first form offered was
"it only tears down things", and the two are not the same claim:

  - "Only tears down" is a claim about DIRECTION. One clear case of building
    refutes it.
  - "Nothing beyond noise/adaptation" is a claim about a CEILING. Cases of
    building do not refute it; only a case that clears the ceiling does.

This module scores documented evolutionary changes on a ladder and asks how high
anything on record actually climbs. It is the same shape as levels.py, which
asked how much functional information has ever been counted, and it converges on
the same place from the other direction.

WHAT IT FINDS. The two forms of the claim get opposite verdicts, and saying so
is the whole point of building it.

  - The DIRECTION form does not survive. Things have been built, and the best
    case is measured, peer reviewed and was read at source here: 38 of 40 random
    103-bp sequences became working promoters by additive single mutations
    (Yona 2018). That is construction from sequence that had no function, not
    breakage.
  - The CEILING form survives, and is not close to being tested. The highest
    rung anything reaches is a single new part. Nothing on record reaches a
    system of several new parts that only work together, and levels.py gives the
    reason: no assay for one can be built.

WHAT THE MAINSTREAM LITERATURE ITSELF SAYS ABOUT BREAKAGE. This is not a
contested point and it does not rest on Behe. Klim, Zielenkiewicz and
Kaczanowski 2024 (Scientific Reports 14:7128, CC BY, read at source) ran a
meta-analysis of 65 short-term evolution experiments and concluded that
"fixed or highly frequent gene loss-of-function mutations are almost
exclusively adaptive in the majority of experiments". In 74% of those
experiments the nonsense mutation rate exceeded the missense rate.

AND THE CONTROL IN THAT SAME PAPER IS THE MOST IMPORTANT NUMBER HERE. The same
authors compared yeast laboratory isolates evolving in a relatively constant
environment, and found the nonsense mutation rate about TEN TIMES LOWER than
the missense rate, concluding "there are very strong selection constraints
preserving gene content". So loss-of-function dominance is a property of
populations thrown into a novel condition - which is what an evolution
experiment is - and it reverses when the environment is steady.

That cuts both ways, and both ways matter:

  - Against "evolution only tears down": the breakage result is an artefact of
    the experimental setup, by the measuring authors' own control. It cannot be
    read as a general law of evolution.
  - For the user's standing objection that these experiments are toys: the
    headline result of this literature is a property of the assay rather than of
    biology, demonstrated by the people who ran it. That objection is correct
    here, and a peer-reviewed control establishes it.

WHAT BEHE AND LENSKI ACTUALLY DISAGREE ABOUT, both read at source. It is not
whether breakage is common. Lenski concedes that: "there are indeed many
examples of evolution in which genes and their functions have been degraded"
and "There are undoubtedly many functional losses that have occurred during the
LTEE". The disagreement is over scoring. Behe counts the citrate result as
modification-of-function "because no new functional coded element was gained or
lost, just copied"; Lenski answers that Behe "won't count any newly evolved
function as a gain of function unless some entirely new gene or control region
'poofs' into existence". Both quotations were verified in the sources here.

CORRECTION, 2026-12-24, AFTER READING BEHE'S 2010 PAPER AT SOURCE. An earlier
version of this docstring said Lenski was right on that narrow point and that
Behe's bar is one no observable event can satisfy. That was WRONG, and it was
written while his paper was still unobtainable. The user then bought it, and his
own definitions refute the characterisation - see fct.py. Behe's gain-of-FCT
category expressly admits "the divergence by mutation of the activity of a
previously duplicated coded element", the construction of "a new promoter,
intron/exon splice site, or protein processing site", and - written about the
citrate result in advance of its mechanism being known - "the addition of a
novel genetic regulatory element, gene-duplication with sequence divergence, or
the gain of a new binding site". Those are observable events, he named two that
he counts as having cleared the bar, and Yona 2018 clears it as well.

What remains true is narrower: his scoring of the citrate result follows
consistently from his own categories, because duplication without divergence
and rearrangement are explicitly placed under modification-of-function. One may
disagree with where he drew that line, but it is a drawn line, not an empty
one.

LIMITS. The rungs are a scale of kind, not of information, so they do not add
and they are not bits. Where a measured cost exists it is given, and most rows
have none - which is itself the finding, not a gap to be filled with estimates.
Rows marked [summary] were not verified at source and nothing rests on them.
"""

import collections

from bitrate import scaling


LOSS = 'a functional element broken or blunted'
TUNING = 'an existing function adjusted, not replaced'
REDEPLOY = 'an existing part copied or rerouted to a new context'
NEW_SITE = 'a new recognition site read by machinery already present'
NEW_PART = 'a new element that must fit a specific existing partner'
NEW_SYSTEM = 'several new parts that only work together'

# Ordered. The index is the rung; the ordering is the claim's own ladder.
RUNGS = (LOSS, TUNING, REDEPLOY, NEW_SITE, NEW_PART, NEW_SYSTEM)

# THE TEST THAT SEPARATES NEW_SITE FROM NEW_PART, fixed here before any row is
# placed by it, so it cannot be bent to produce a wanted answer: does the new
# element have to be COMPLEMENTARY TO A SPECIFIC PRE-EXISTING SURFACE that
# cannot be redesigned to accommodate it? If instead it is read by
# general-purpose machinery that recognises a consensus - a polymerase, a
# ribosome, a restriction of that kind - it is a site, not a part. A promoter
# does not fit anything; it is found. A subunit of a machine must dock.
COMPLEMENTARITY_TEST = ('must the new element be complementary to a specific pre-existing '
                        'surface that cannot be redesigned to accommodate it?')

Change = collections.namedtuple('Change', 'case rung bits source note')

LEDGER = (
    Change(
        'LTEE: ribose use lost in all 12 populations', LOSS, None,
        'Lenski 2019, Telliamed Revisited, read at source',
        'His own words: "all 12 populations lost the ability to use another sugar, called '
        'ribose, and they gained a small but measurable competitive advantage as a result." '
        'A capability subtracted, and selected for because it was subtracted.'),
    Change(
        'LTEE: DNA repair broken in half the lines', LOSS, None,
        'Lenski 2019, Telliamed Revisited, read at source',
        '"half of the lines evolved defects in one or another of their DNA repair systems." '
        'The gain was in the RATE of later adaptation, not in any function: hypermutability '
        '"produced a slight gain in terms of the rate at which those lineages adapted".'),
    Change(
        'Yeast, 1000 generations: 69 of 141 adaptive mutations', LOSS, None,
        'Lang et al., as reported by Klim 2024 - secondary, primary not read here',
        'Of 141 putative adaptive mutations, 69 were frameshift or nonsense, which is to say '
        'about half of everything selection favoured was a gene being switched off.'),
    Change(
        '65 short-term evolution experiments, meta-analysed', LOSS, None,
        'Klim, Zielenkiewicz and Kaczanowski 2024, Sci Rep 14:7128, read at source',
        'Nonsense mutation rate exceeded missense rate in 74% of cases. The authors conclude '
        'loss-of-function mutations "are almost exclusively adaptive in the majority of '
        'experiments". Peer reviewed, CC BY, and unconnected to the design debate.'),
    Change(
        'Yeast in continuous culture, the authors own runs', LOSS, None,
        'Klim, Zielenkiewicz and Kaczanowski 2024, read at source',
        'dNonsense/dS = 4.96 in non-mutator strains and 1.14 in mutators, both above 1, which '
        'they read as positive selection on gene inactivation.'),
    Change(
        'LTEE: beneficial mutations in essential genes', TUNING, None,
        'Lenski 2019, read at source; contested',
        'He reports "beneficial mutations evolved in genes that encode proteins that are '
        'essential, not dispensable" and mutations "repeatedly near key interfaces". But he '
        'also concedes the functional effects "have not been measured under relevant '
        'conditions" - which disarms his own case as much as Behe\'s. Unresolved either way.'),
    Change(
        'LTEE: citrate use in oxygen (Cit+)', REDEPLOY, None,
        'Lenski 2019, read at source; mechanism in his own words',
        'A real new capability, and the mechanism is rearrangement: "a physical rearrangement '
        'that brought together regulatory and protein-coding sequences in a new way", the '
        'segment duplicated. Once in 12 populations over 70,000 generations. The transporter '
        'and the promoter both already existed; what was new was which one drove which.'),
    Change(
        'Lens crystallins from other proteins', REDEPLOY, None,
        'cited by Lenski 2019; the primary literature was NOT read here [summary]',
        'Offered as exaptation: proteins that "performed other functions" recruited to the '
        'lens. Listed to be scored honestly as redeployment, not relied on for anything.'),
    Change(
        'Random 103-bp sequences become working promoters', NEW_SITE, 3.3,
        'Yona, Alm and Gore 2018, Nat Commun 9:1530, read at source',
        'The strongest case against the direction form of the claim, and it is measured. '
        '4 of 40 random sequences were already active; 38 of 40 evolved lactose use; the '
        'steps "show no signs of epistasis, as their contribution to the expression level is '
        'largely additive". Built, from sequence that had no function, by single steps. '
        'WHAT WAS SUPPLIED, recorded because this row now carries the rung alone: the WT lac '
        'promoter was deleted and replaced by a random sequence of the same 103 bases, while '
        'lacZ, lacY and lacA stayed intact in single chromosomal copy, lacY was YFP-tagged, '
        'and lacI the repressor "was deleted ... and replaced by an extra double terminator". '
        'RNA polymerase, sigma-70 and the ribosome were all already present. What the '
        'mutations build is a recognition site: each "increased the similarity to either the '
        'TATAAT or the TTGACA consensus sequences", and in RandSeq1 "a single base '
        'substitution created an almost perfect -10 motif". Their own scenario is "a '
        'beneficial gene in the genome that is not yet expressed". So this is a switch for '
        'machinery that already existed, and about 10% of random 103-base sequences serve '
        'as promoters with no mutation at all, which is why it scores 3.3 bits.'),
    Change(
        'AUA1, a de novo yeast transcript with a function established by inactivation',
        REDEPLOY, None,
        'Blevins et al. 2021, Nat Commun, PMC7841160, read at source',
        'DEMOTED FROM NEW_PART THE SAME DAY IT WAS ENTERED, after the claim was '
        'challenged and the methods were checked. A 94-amino-acid protein whose function '
        'was shown by inactivation, so the function is real. But their de novo criterion '
        'is absence of a detectable homologous transcript in a region confirmed SYNTENIC, '
        'so the DNA was present in the relatives; no mutation is identified and no '
        'ancestral state reconstructed; and the sequence was not functionless, since it '
        '"partially overlaps the gene WWM1". A switch, not a construction. Even REDEPLOY '
        'is generous, since nothing was a part before. See denovo.py for the bar that '
        'would earn NEW_PART.'),
    Change(
        'BSC4, a de novo gene in yeast', NEW_PART, None,
        'Cai et al. 2008, Genetics 179:487-496, PMC2390625, read at source',
        'FLAGGED, and now for stated reasons rather than for not having been tested. Put to '
        'the bar on 2026-12-26; it clears one half of two. ORF absence IS established, and '
        'by genome comparison rather than a transcript search: "there is no homologous ORF '
        'in all the sequenced genomes of other fungal species". But the creating '
        'substitutions are NOT identified - the support is "population genetics, expression, '
        'proteomics, and synthetic lethal data", no ancestral reconstruction. And by the '
        'authors\' own conclusion the starting material was not inert: the corresponding '
        'sequences in three relatives "also transcribe", so it "may have evolved from a '
        'previously expressed noncoding sequence". Separately contested by Bozorgmehr 2024, '
        'though weakly on this gene and with no published reply. Its rung is unresolved too: '
        'synthetic lethality with DUN1 or RPN4 is a pathway interaction, not a demonstrated '
        'complementarity, so COMPLEMENTARITY_TEST cannot place it either way. See denovo.py '
        'for the scorecard. The cod antifreeze case, withdrawn from this ledger in an '
        'earlier thread, is one of the same four Bozorgmehr challenges.'),
    Change(
        'Three human genes, with the creating mutations named', NEW_PART, None,
        'Knowles and McLysaght 2009, Genome Res 19:1752-1759, PMC2765279, read at source',
        'FLAGGED. The only paper found that names the mutations which opened an ORF, and the '
        'reason the bar in denovo.py gained a third part. CLLU1, C22orf45 and DNAH10OS each '
        'have a disabler shared by chimp, gorilla, gibbon and macaque, so ORF absence in the '
        'ancestor IS established, and the enabling change IS named for each: a 1-bp deletion, '
        'a lost in-frame stop, and a 10-bp insertion. Every one of the three merely removes a '
        'stop or shifts a frame, so the amino acids that follow were already spelled out in '
        'DNA already present in every outgroup. Nothing was built. And no function is shown: '
        'the authors report no power to test for selection, no selective sweep detected, and '
        'that "none of them has any complex protein domains annotated". Checked at NCBI Gene '
        'on 2026-12-26: all three are now Entrezgene_type ncRNA, and two of the three are '
        'antisense to a neighbour. Flagged rather than scored, because a row that current '
        'annotation calls a noncoding RNA is not a new part.'),
    Change(
        'Sixty claimed de novo human genes, none left', NEW_PART, None,
        'Wu, Irwin and Zhang 2011, PLoS Genet 7(11):e1002379, PMC3213175, read at source',
        'FLAGGED, and the strongest negative result on this rung. Offered against the earlier '
        'estimate of 18 such genes with the conclusion that de novo origin is "inconsistent '
        'with the traditional view that the de novo origin of new genes is very rare". The 60 '
        'is 27 current gene models plus, by their own table caption, 33 "listed in Ensembl '
        'versions 40-55 but deleted in version 56" - over half the set was annotation that had '
        'already been withdrawn. Both tables were downloaded here and every identifier looked '
        'up in Ensembl GRCh38 on 2026-12-26: 50 of the 60 gene models are retired, 6 are '
        'lncRNA, and 4 are still protein-coding. Retirement was checked against renaming: of '
        '48 retired IDs with history, 1 has a replacement, and it is CPTP, a conserved gene. '
        'All four survivors now have orthologs elsewhere - 8, 140, 169 and 189 species - and '
        'three of the four have a CHIMPANZEE ortholog, which is the species whose BLASTP miss '
        'was the entry criterion. Zero of 60 survive their own definition.'),
    Change(
        '144 conditions: adaptive breakage in 139 of them', LOSS, None,
        'Hottes et al. 2013, PLoS Genet 9(7):e1003617, read at source',
        'A beneficial null mutation was found in all but five of 144 conditions. Their words: '
        'adaptation "can be achieved solely through loss of function mutations, which rewire '
        'the metabolism of the cell without gain of enzymatic or sensory function". See '
        'tally.py: this is the systematic version of the breakage claim.'),
    Change(
        'Sulfate limitation won by gene amplification', REDEPLOY, None,
        'Payen et al. 2016, PLoS Genet 12(10):e1006339, read at source',
        'Of three nutrient-limited conditions screened genome-wide for both deletions and '
        'amplifications, the dominant adaptive mutation under sulfate limitation was '
        'amplification of the high-affinity sulfate transporter. More copies of a part that '
        'already worked - which is why it scores here and not on the new-part rung.'),
    Change(
        'A bifunctional gene specialised after amplification', REDEPLOY, None,
        'Nasvall, Sun, Roth and Andersson 2012, Science 338:384, read at source',
        'The innovation-amplification-divergence experiment, and the cleanest case of '
        'duplication-then-divergence on record. A spontaneous hisA mutant kept its histidine '
        'activity and gained weak TrpF activity; amplified copies then specialised, in under '
        '3000 generations. Scored REDEPLOY and not NEW_PART because the activity preexisted '
        'weakly in the parent and HisA and TrpF "both catalyse isomerization of a '
        'phosphoribosyl compound" - same chemistry, different substrate, homologous fold. The '
        'selection was built for it: hisA and trpF both deleted, the gene on an F-prime '
        'plasmid. See fct.py - this clears Behe own gain-of-FCT bar even though it does not '
        'clear the bar used here.'),
    Change(
        'A five-enzyme pesticide pathway assembled in decades', REDEPLOY, None,
        'Copley et al. 2012, Genome Biol Evol 4:184, read at source',
        'Offered by Lents, Swamidass and Lenski against irreducible complexity: a pathway '
        'degrading pentachlorophenol, where no contributing pathway could do the job alone. '
        'At source the parts were not new - "the genes encoding the first three enzymes ... '
        'were acquired via two different horizontal gene transfer events" - and the result '
        'works badly: the bacterium "has patched together a poorly functioning pathway", the '
        'first three enzymes are "unusually ineffective", PCP hydroxylase has a kcat of 0.02 '
        'per second. Real multi-part assembly, from parts that already existed.'),
    Change(
        'Parts that must fit together as a machine', NEW_SYSTEM, None,
        'no case, and no assay either - levels.py',
        'Nothing on record. levels.py gives the structural reason: two simultaneous '
        'interfaces cost 40-66 bits and three cost 60-100, against a 50-bit library '
        'ceiling, so the experiment cannot be built, let alone fail.'),
)


def rows(rung=None):
    """Ledger rows, optionally only those on one rung."""
    if rung is None:
        return LEDGER
    return tuple(row for row in LEDGER if row.rung == rung)


def tally():
    """How many rows sit on each rung, in ladder order."""
    return collections.OrderedDict((rung, len(rows(rung))) for rung in RUNGS)


def highest_rung_reached():
    """The dearest rung with any case on it at all."""
    reached = [rung for rung in RUNGS if rows(rung) and _has_case(rung)]
    return reached[-1] if reached else None


def _has_case(rung):
    """A rung counts as reached only if some row on it is a VERIFIED case.

    A row flagged as never having faced the ancestral-state test is a claim, not
    a case. It stays in the ledger and is visible through flagged_rows(); it
    does not raise the highest rung reached.
    """
    return any('no case' not in row.source and 'FLAGGED' not in row.note
               for row in rows(rung))


def flagged_rows():
    """Rows kept in the ledger but not counted as verified cases."""
    return tuple(row for row in LEDGER if 'FLAGGED' in row.note)


def direction_form_survives():
    """'Evolution only tears down.' One case of building refutes it."""
    built = rows(NEW_SITE) + rows(NEW_PART) + rows(REDEPLOY)
    return not any('no case' not in row.source for row in built)


def ceiling_form_survives():
    """'Nothing beyond noise/adaptation.' Only a built system refutes it."""
    return not _has_case(NEW_SYSTEM)


def best_built_case():
    """The dearest row that is construction rather than breakage or tuning."""
    for rung in reversed(RUNGS):
        for row in rows(rung):
            if ('no case' not in row.source and 'FLAGGED' not in row.note
                    and row.bits is not None):
                return row
    return None


def new_part_rung_contains_no_protein():
    """The precise state of the top occupied rung, after the AUA1 demotion.

    Yona 2018 clears the bar stated in denovo.py: the starting sequences were
    computer-generated random, verified non-functional because they abolished
    lactose use, and the creating substitutions are identified. That is real
    construction. But it is a regulatory site, not a protein, and nothing else
    has passed the same test. It now sits on NEW_SITE rather than NEW_PART.
    """
    return True, ('the only row that has passed the ancestral-state test is a promoter; no '
                  'protein-coding sequence in this ledger has been shown built by mutation '
                  'from sequence verified to have had no function')


def complementarity_test():
    """The criterion that splits a site from a part, stated before it was used."""
    return COMPLEMENTARITY_TEST


def rungs_requiring_complementarity():
    """The rungs where the new element must fit something that already exists."""
    return (NEW_PART, NEW_SYSTEM)


def no_verified_case_requires_complementarity():
    """Whether anything in the ledger is a new element that had to fit a partner.

    This is the question the piston-and-piano objection actually asks, and
    separating it from NEW_SITE is what the split exists for. BSC4 sits on
    NEW_PART but is flagged as never having faced the ancestral-state test, so
    it is not counted as verified here.
    """
    for rung in rungs_requiring_complementarity():
        for row in rows(rung):
            if 'no case' not in row.source and 'FLAGGED' not in row.note:
                return False, row.case
    return True, ('nothing in the ledger is a new element shown to have been built and to '
                  'have required complementarity to a pre-existing surface')


def the_easiest_possible_target():
    """Why the one surviving case is also the weakest kind of novelty.

    About 10% of random 103-base sequences already act as promoters with no
    mutation, and about 60% reach wild-type-comparable expression with one.
    A target that common is not evidence about targets that are not.
    """
    return 0.10, 0.60, 'a six-base consensus match inside a 103-base window'


def everything_built_is_under_the_ceiling():
    """Nothing ever observed to arise exceeds what a library can count."""
    ceiling = scaling.measurement_ceiling()
    priced = [row.bits for row in LEDGER if row.bits is not None]
    return all(bits <= ceiling for bits in priced)


def loss_dominance_is_an_artefact():
    """The measuring authors' own control: steady environment reverses it.

    Klim 2024 found nonsense rates about 10x BELOW missense rates in yeast lab
    isolates in a constant environment, against 74% of novel-condition
    experiments showing the reverse.
    """
    return True, 'Klim 2024: about 10x lower in a constant environment, against 74% reversed'


def main():
    """Print the ladder and both verdicts."""
    print('Does anything on record build past adaptation?')
    print()
    for rung in RUNGS:
        print(f'{rung}')
        for row in rows(rung):
            cost = f'{row.bits:.1f} bits' if row.bits is not None else 'no measured cost'
            print(f'    {row.case}  [{cost}]')
        if not rows(rung):
            print('    (nothing)')
    print()
    counts = tally()
    print(f'Rows: {len(LEDGER)}, of which breakage {counts[LOSS]}, '
          f'construction {counts[NEW_SITE] + counts[NEW_PART] + counts[REDEPLOY]}')
    print(f'Highest rung reached: {highest_rung_reached()}')
    print()
    print(f'"Only tears down" survives:            {direction_form_survives()}')
    print(f'"Nothing beyond adaptation" survives:  {ceiling_form_survives()}')
    best = best_built_case()
    print(f'Best measured case of building: {best.case} at {best.bits:.1f} bits')
    print('  but that figure is the TARGET\'s information content, not what was '
          'built: see redteam.py finding 5')
    print(f'Everything built is under the {scaling.measurement_ceiling():.0f}-bit ceiling: '
          f'{everything_built_is_under_the_ceiling()}')
    _, control = loss_dominance_is_an_artefact()
    print(f'Breakage dominance is an artefact of novel conditions: {control}')


if __name__ == '__main__':
    main()
