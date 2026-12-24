""" supplied.py - the copier experiments, through the do-nothing test.

`PREBIOTIC_AUDIT.md` already carries the instrument: White and Rimmer (2024,
Accounts of Chemical Research) define "do-nothing prebiotic chemistry" as
testing reactions "either with no interference from a chemist" "or with the
interference of the chemist minimized and carefully accounted for". Both sides
accept that standard, so an intervention counted here is counted against a
criterion the field set, not against a preference of this repository.

Seven copier papers were read in this thread and none of them had been put
through it. This module is that ledger: one row per intervention, each scored
by what the paper itself offers.

THE SCALE. For each thing the experimenter did, is there a natural early-Earth
process that would have done the same?

  SHOWN   - the experiment used the natural process itself, not a stand-in for
            it. Freezing a sample is freezing; sea ice and winter ponds freeze
            without a chemist. What the process acts on is scored separately,
            on its own row.
  CITED   - the paper names a natural process that would do the same and cites
            work on it, but the experiment used a laboratory stand-in. Bottled
            HCl and KOH for the pH swings of a geothermal field is this case.
  SUPPLIED- the paper offers no natural process that would do the same. The
            evolved ribozyme, the triphosphorylated triplets, and the synthetic
            buffers and detergents are this case.

Two papers in the thread are theory, not experiment (Kun, Santos and Szathmary
2005; Hubai and Kun 2016). They supply no reagents, so the scale above does not
apply to them. What a theory paper supplies is parameters, and those are
recorded in PARAMETERS below with the same question asked of each: was the value
measured, or chosen?

WHAT THE LEDGER SHOWS, STATED BEFORE THE COUNTS. The result is not uniform, and
the uniform version of the objection ("a chemist set it up") does worse than the
narrow one. The physical half of every one of these experiments - freezing,
eutectic concentration, heating, drying, pH cycling - has real natural
candidates, several of them cited by the authors themselves, and none of it
carries sequence information. The molecular half - the catalyst and its
substrates - has none, in any of the four experiments. That is where the
objection lands, and it lands harder for being narrower.

AGAINST THIS REPOSITORY'S ARGUMENT, and it must be said first. Attwater et al.
2025 write "Although we had not set out to investigate prebiotic RNA
replication scenarios" **[read]**. Scoring them against the do-nothing standard
therefore measures prebiotic relevance, which is not the question they set
themselves; it is not a finding against the work. The same paper concedes a
point about the earlier work in this very ledger - "the availability of
specific RNA primers is unlikely in a prebiotic context" **[read]** - and then
removes the primer, which is the field correcting itself by its own standard.
Nothing here says these experiments are badly done. They are the best anyone
has, and the ledger is about what they would still need.

Sources, all read in the papers' own text in this thread (see TRACKING.md
updates 5 through 5 update 7 for how each was obtained):
  - Attwater, Wochner, Holliger 2013, Nat Chem 5:1011 (author manuscript).
  - Gianni et al. 2026, Science 391:1022, and its Supplementary Text.
  - Attwater et al. 2025, Nat Chem (doi 10.1038/s41557-025-01830-y), accepted
    manuscript from the UCL repository.
  - Duzdevich et al. 2024, Nucleic Acids Res (PMC11662926).
  - Kun, Santos, Szathmary 2005, Nat Genet 37:1008 (full text).
  - Hubai and Kun 2016, J Theor Biol (full text).
Wochner et al. 2011, Science 332:209 is abstract only and is not scored.
"""

import collections

SHOWN = 'shown'
CITED = 'cited'
SUPPLIED = 'supplied'
VERDICTS = (SHOWN, CITED, SUPPLIED)

Intervention = collections.namedtuple('Intervention', 'paper item verdict note')

TC9Y = 'Attwater 2013 (tC9Y)'
QT45 = 'Gianni 2026 (QT45)'
TPR = 'Attwater 2025 (closed cycle)'
NONENZ = 'Duzdevich 2024 (nonenzymatic)'

LEDGER = (
    # --- Attwater 2013: the most accurate copier measured, 97.4% per nucleotide.
    Intervention(TC9Y, 'the catalyst', SUPPLIED,
                 'tC9Y derived by in-vitro selection from the R18 polymerase, itself from a '
                 'class I ligase ribozyme; no natural source offered for any of the three'),
    Intervention(TC9Y, 'nucleoside triphosphates', SUPPLIED,
                 '125 uM of each NTP in the selection buffer; activation chemistry not '
                 'addressed in this paper'),
    Intervention(TC9Y, 'the primer', SUPPLIED,
                 'extension starts from a supplied primer. Attwater 2025 later writes that '
                 '"the availability of specific RNA primers is unlikely in a prebiotic context"'),
    Intervention(TC9Y, 'the template', SUPPLIED,
                 '"favourable" repeat templates with a tethering sequence, low in secondary '
                 'structure and G; the 4-of-5 copied came from a pool already through four '
                 'rounds of in-ice selection for copyability by this polymerase'),
    Intervention(TC9Y, '200 mM MgCl2', SUPPLIED,
                 'no natural concentration cited; MgCl2 was replaced by MgSO4 "to enhance '
                 'activity in some frozen reactions", an experimenter\'s choice'),
    Intervention(TC9Y, '50 mM Tris-HCl pH 8.3', SUPPLIED,
                 'a synthetic buffer, holding a pH the paper does not trace to any setting'),
    Intervention(TC9Y, 'the ice phase', SHOWN,
                 'freezing to -7 C; the paper calls ice "one of a range of heterogeneous '
                 'prebiotic media (including aerosols, lipidic membranes and porous rock)"'),

    # --- Gianni 2026: the self-copying ribozyme, 45 nt, 94.1% fidelity.
    Intervention(QT45, 'the catalyst', SUPPLIED,
                 'the matured QT45 fold, which the authors themselves estimate at 9.5e-17 of '
                 'random sequences (53 bits, recomputed from their supplement in '
                 'replication.py); they offer no process that would find it'),
    Intervention(QT45, 'the starting pool', SUPPLIED, '1.2e13 random chains made by machine'),
    Intervention(QT45, 'selection and mutagenesis', SUPPLIED,
                 '18 rounds; clones mutagenised 24% per base and re-selected; active members '
                 'recovered through a biotinylated primer on streptavidin'),
    Intervention(QT45, 'triplet substrates', SUPPLIED,
                 'purified 5-triphosphorylated triplets; no prebiotic route to them in the paper'),
    Intervention(QT45, 'CHES-KOH pH 9', SUPPLIED,
                 'a synthetic buffer, and a different one from the Tris-HCl pH 8.3 in which the '
                 'related 5TU ribozyme had been evolved'),
    Intervention(QT45, 'the eutectic ice phase', SHOWN,
                 'frozen 72 days, for a yield the paper calls "slow and low-yielding" '
                 '(0.24%); the freezing itself needs no chemist, the 72 days of it do'),
    Intervention(QT45, 'the templates', SUPPLIED,
                 'a designed handful: a 24-nt mixed template covering 8 of 16 triplet junctions, '
                 '4/6/8 bp stem-loops, a 33-nt hammerhead, and its own complement'),
    Intervention(QT45, 'the two strands', SUPPLIED,
                 'made in separate reactions; the cycle was not closed in this paper'),

    # --- Attwater 2025: the first closed, exponential cycle among the papers read.
    Intervention(TPR, 'the catalyst', SUPPLIED,
                 'the 5TU/t1 heterodimer, which the paper itself calls "an artificial '
                 'heterodimeric ribozyme"; 0.5 uM in the reaction'),
    Intervention(TPR, 'fresh catalyst each dilution', SUPPLIED,
                 'serial dilution into fresh ribozyme and substrate mix every fourth cycle; '
                 'the cycle is closed for the template, not for the catalyst'),
    Intervention(TPR, 'all 64 triplet substrates', SUPPLIED,
                 '2.5 uM of each (>12 uM per triplet for cooperative invasion of hairpins); '
                 'triphosphorylated, purified, no prebiotic route offered'),
    Intervention(TPR, 'acidification and neutralisation', CITED,
                 'HCl to pH <=3 then KOH, done from bottles; the authors cite geothermal fields, '
                 'evaporation-condensation cycles, thermophoretic pH gradients, and Mariani 2018 '
                 'on pH-driven strand separation "under prebiotically plausible conditions"'),
    Intervention(TPR, 'heating to 80 C', CITED,
                 'cited as "present in modern geothermal fields"; a heat block was used'),
    Intervention(TPR, 'flash-freezing and -7 C', SHOWN,
                 'the authors note flash-freezing is "present in modern geothermal fields" and '
                 'cite freeze-thaw cycles promoting RNA folding'),
    Intervention(TPR, 'serial dilution', SUPPLIED,
                 'done to clear accumulated K+ and Cl-; no natural flow regime is modelled, and '
                 'the same step is what resupplies the catalyst'),
    Intervention(TPR, '0.1 M MgCl2 and Tween-20', SUPPLIED,
                 '0.001-0.05% of a synthetic detergent; no natural counterpart offered'),
    Intervention(TPR, 'Tris-HCl and CHES-KOH buffers', SUPPLIED,
                 'synthetic buffers, and the pH swing is imposed on top of them'),
    Intervention(TPR, 'GC-rich templates', SUPPLIED,
                 'AU-rich triplets on 40% GC templates cannot beat reannealing; 50% GC gives a '
                 'mix. The composition that works was chosen, not found'),

    # --- Duzdevich 2024: no evolved catalyst at all, which is the point of including it.
    Intervention(NONENZ, 'no catalyst', SHOWN,
                 'nonenzymatic throughout: the one system here that needs no evolved ribozyme, '
                 'and the reason it belongs in the ledger'),
    Intervention(NONENZ, 'activation chemistry', CITED,
                 'methyl isocyanide, synthesised by the authors; the paper calls the activation '
                 'chemistry prebiotically plausible (not assessed here)'),
    Intervention(NONENZ, 'the random oligo mix', SUPPLIED,
                 'a designed helper mixture. Without it 11 of 64 trimers are absent from the '
                 'products and the spread is 854x; with it all 64 appear and the spread is 19x'),
    Intervention(NONENZ, 'HEPES buffer and imidazoles', SUPPLIED,
                 'bought from a supplier (Sigma-Aldrich), pH adjusted with NaOH and filtered'),
    Intervention(NONENZ, 'the template construct', SUPPLIED,
                 'the authors state the hairpin "is not in itself a realistic template"'),
)

Parameter = collections.namedtuple('Parameter', 'paper item measured note')

KUN = 'Kun 2005'
HUBAI = 'Hubai and Kun 2016'

PARAMETERS = (
    Parameter(KUN, 'neutral fraction l = 0.22-0.26', True,
              'from 183 mutants over 83 of 144 sites (Neurospora VS) and 142 mutants over 39 of '
              '50 sites (hairpin); both natural ribozymes, so the start is taken as given'),
    Parameter(KUN, 'master advantage s = 318-386', False,
              'back-calculated by inverting their own equation 2 at the thresholds of their own '
              'simulated landscape; the landscape is assumed multiplicative and was built by an '
              'algorithm with assumed values where data were missing'),
    Parameter(KUN, 's held fixed as length grows', False,
              'not tested. The whole 7,000-8,000 nt result depends on it'),
    Parameter(KUN, 'ribozyme activity as fitness', False,
              'a PROXY in the sense of kaxis/provenance.py; the authors note "nobody has yet seen '
              'or constructed a functional riboorganism" and call the extension to the polymerase '
              'ribozyme "an admitted leap"'),
    Parameter(HUBAI, 'genes copied one at a time', True,
              'the model mechanism, and it is the one that most helps the mainstream case here: '
              'per gene the fidelity gap is 8.8x rather than 300x for 34 genes as one string'),
    Parameter(HUBAI, 'mutation', False,
              'excluded from the model, in their words "not investigated here"'),
    Parameter(HUBAI, 'near-equal replicase affinity', False,
              'assumed within 1%; the tolerance reported is about 10% asymmetry'),
    Parameter(HUBAI, 'a uniform gene mix is fittest', False,
              'a DESIGNED payoff: the fitness function was written to peak there'),
)

PAPERS = (TC9Y, QT45, TPR, NONENZ)


def rows(paper=None):
    """Ledger rows, all of them or one paper's."""
    if paper is None:
        return LEDGER
    return tuple(row for row in LEDGER if row.paper == paper)


def tally(paper=None):
    """How many interventions fall in each class."""
    counts = {verdict: 0 for verdict in VERDICTS}
    for row in rows(paper):
        counts[row.verdict] += 1
    return counts


def by_paper():
    """One tally per experiment."""
    return {paper: tally(paper) for paper in PAPERS}


def fraction_supplied(paper=None):
    """Share of this paper's interventions with no natural process offered."""
    counts = tally(paper)
    return counts[SUPPLIED] / sum(counts.values())


def catalyst_rows():
    """The interventions that bear on the catalyst and its substrates."""
    wanted = ('catalyst', 'triplet', 'triphosphates', 'pool', 'selection', 'activation')
    return tuple(row for row in LEDGER if any(word in row.item for word in wanted))


def physical_rows():
    """The interventions that are physical cycling rather than molecules."""
    wanted = ('ice', 'freez', 'heating', 'acidification', 'dilution')
    return tuple(row for row in LEDGER if any(word in row.item for word in wanted))


def measured_parameters(paper=None):
    """Of a theory paper's parameters, how many were measured rather than chosen."""
    chosen = [p for p in PARAMETERS if paper in (None, p.paper)]
    return sum(1 for p in chosen if p.measured), len(chosen)


def main():
    """Print the ledger's counts."""
    total = tally()
    print(f'Interventions scored: {len(LEDGER)} ({total[SHOWN]} shown, '
          f'{total[CITED]} cited, {total[SUPPLIED]} supplied)')
    for paper, counts in by_paper().items():
        print(f'  {paper:<30} {counts[SHOWN]} shown, {counts[CITED]} cited, '
              f'{counts[SUPPLIED]} supplied ({100 * fraction_supplied(paper):.0f}% supplied)')
    cat = catalyst_rows()
    phys = physical_rows()
    print(f'Catalyst and substrate rows: {len(cat)}, of which supplied '
          f'{sum(1 for row in cat if row.verdict == SUPPLIED)}')
    print(f'Physical cycling rows: {len(phys)}, of which supplied '
          f'{sum(1 for row in phys if row.verdict == SUPPLIED)}')
    for paper in (KUN, HUBAI):
        got, out_of = measured_parameters(paper)
        print(f'{paper}: {got} of {out_of} parameters measured, the rest chosen')


if __name__ == '__main__':
    main()
