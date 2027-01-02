# Tracking: open threads and where each one stands

One page listing every line of inquiry in the biology-facing work, what has
been established, and what is still open. Updated as work proceeds. As of
2026-12-20 everything described here is committed and pushed (branch
`bitrate-and-indirect-paths`).

Standing rules: every biological example is checked against its source and its
critics before it is used; anything seen only in a search summary is marked as
such; results are reported whichever way they come out.

**Standing framing note (user, 2026-12-27).** Everything measured in this repo
concerns ONE part: one promoter site, one protein, one interface. That is level
1 of six, and the user's point is that level 1 alone is a toy relative to what
has to be explained:

1. one functional part
2. hundreds to thousands of parts per cell, all working together
3. trillions of differentiated cells in one body
4. organs with distinct functions
5. dependencies between organs
6. signalling systems connecting them

All of it inside a relatively small time window (this repo's own numbers: ~4.2
Gyr since the universal ancestor; earliest dated cell at most 0.31 Gyr after the
Moon-forming impact). Any publishable output must state that it addresses level
1 and that levels 2-6 are untouched and unmeasured - neither silently
generalising a one-part number upward, nor letting a one-part result stand as
though it were the whole problem.

## 1. How fast can selection write information? (`bitrate/`)

- **Done.** Engine, rate and load experiments, budget, luck budget, blind-jump
  threshold. See `bitrate/README.md`.
- **Finding.** Rate alone does not rule out a bacterial genome. Blind trial is
  capped near 130 bits.
- **Open.** None active.

## 2. Is Axe's multiplication step sound? (`ridge/extrapolation*`)

- **Done.** Preregistered test on six complete landscapes and three whole
  proteins. See `ridge/EXTRAPOLATION.md`.
- **Finding.** Multiplying tolerances is off by a few fold at most, in both
  directions. Not the weak point of the method; does not confirm 10^-77.
- **Open.** A whole-protein multi-mutant dataset that is not a fluorescent
  protein (one candidate preprint, doi:10.1101/2024.04.08.588565, not opened).
- **Parked** as of 2026-12-13: it tests adjustment of existing proteins, not
  origin.

## 3. Can paths route around valleys? (`ridge/indirect*`, `kaxis/`)

- **Done.** Indirect paths on GB1, TrpB, steroid receptor; slice 7 corrected.
- **Finding.** Detours open about half the valleys with any amino-acid change,
  far fewer with single DNA-letter changes.
- **Open.** None active.

## 4. What has been obtained from random sequence? (`bitrate/ARRIVAL_AUDIT.md`)

- **Done.** Keefe and Szostak 2001, Tong/Lee/Seelig 2021, Hayashi 2006 read in
  full.
- **Finding.** The one folded protein from random sequence binds ATP and does
  no chemistry. No enzyme of known structure has come from random sequence.
  The 10^-11 and 10^-77 figures do not measure the same thing.
- **Open.** Read in full: Seelig and Szostak 2007; the Hecht laboratory
  papers; Axe 2004; Taylor 2001 (the last two are paywalled; need PDFs).
  Neme 2017 and its critiques seen in summary only.

- 2026-12-14: Seelig and Szostak 2007 (59%) and Fisher/Hecht 2011 (47%) read
  and added to ARRIVAL_AUDIT.md. Neither is a draw from random sequence
  (scaffold with 21 random positions; designed four-helix library); Hecht
  rescuers not shown to be enzymes. Murphy 2015 (PMC4744525) read 46%. Open: Digianantonio and Hecht 2016
  (no link yet) and the Fes-rescuer enzyme claim at source; Axe 2004 and
  Taylor 2001 (user is trying to obtain paywalled PDFs).

- 2026-12-14: Axe 2004 read in full (user supplied PDF). Arithmetic
  reproduced; published range is 1e-77 to 1e-53, both beyond the limit;
  13 of the 77 orders are theory or assumption. Entry in ARRIVAL_AUDIT.md.
  Open: re-check Hunt 2007 and other critics against the paper's text;
  Taylor 2001 (Axe's description implies our 1e-23 entry is conditional on
  the natural pattern); Lau and Dill 1990 (source of the 1e-10).

## 5. Machines of many parts (`bitrate/machine.py`, `bitrate/flagellum.py`)

- **Done.** Bit bookkeeping for a 24-part machine. Part-by-part checklist of
  the flagellum from Pallen and Matzke 2006, Table 1, with relatives reported
  since. Abby and Rocha 2012 read (abstract, introduction and early results
  verbatim; the rest through a summary). Luskin 2023 (intelligent-design
  response) read about three-quarters verbatim.
- **Finding.** All-at-once is out of reach on every rarity estimate. Of 23
  indispensable flagellar proteins, 3 have a clear relative with its own job
  elsewhere. Between 11 and 19 (9 to 12 independent families) have none,
  depending on whether weak later-reported similarities are accepted. The
  intelligent-design count from the same table ("at best 4 of 42" usable as
  precursors) agrees with the tally here. Abby and Rocha state that of the
  proteins shared with the injection system only the ATPase has relatives in
  other machinery.
- **Pathway scored (`bitrate/pathway.py`).** Matzke 2003 (web essay, not peer
  reviewed; read in full except tables and figures, which are images) proposes
  six stages. Scored against the 2006 table: only the motor stage (MotA, MotB,
  FliG) has sourced parts. Stage 1 (export apparatus) needs 6 unsourced
  independent parts at once, over the limit of 3. Stages 2 to 4 rest on
  analogy, not relatives. The author states stage 1 "remains speculative" and
  that FliF, FlhA, FlhB, FliN and the axial ancestor have "no identified
  potential homologs". FliE and FliK are not placed in any stage in the text
  read.
- **Primary papers read since.** Meisner 2008 (sporulation channel; weak,
  one-domain, no direction). Kishikawa 2013 (FliI, FliH, FliJ and the ATP
  synthase; first ~60% verbatim; FliJ is not indispensable, so the tally is
  unchanged). Tan 2021 (Cell) could NOT be read; only the passages quoted by
  Luskin 2021 were seen, and those report structural differences and one
  narrow convergence claim (FlgI), not "independent origins" of the systems.
- **Pathway literature read (2026-12-14).**
  - Liu and Ochman 2007 (PNAS, peer reviewed; full text and its correction
    read). "Stepwise" means an inferred order of gene duplication (rod, then
    hook, then filament), not tested working stages. No first gene is named.
    Thresholds: e-value 1e-4 between core proteins. The correction changed the
    search option and raised hits to non-flagellar proteins from 24 to 70,
    stated not to affect conclusions. No published critique found in PMC (one
    results page checked; earlier search summaries said the all-from-one-gene
    claim was widely criticised, primary critiques still unread).
  - Selcuk et al. 2026 (bioRxiv v1 via PMC, NOT peer reviewed; v2 unread and
    reported to say 49, not 52). Infers 52 flagellar proteins already in the
    last bacterial common ancestor; "the evolutionary steps that gave rise to
    this system remain to be resolved"; argues against gradual build-up within
    bacteria. Gives no timescale. Says nothing on precursors.
  - Dembski 2003 reply to Matzke: objections are lack of detail, missing
    homologues, untested function of intermediates, untestability. Gives NO
    probability calculation. Matzke 2005 rejoinder names no new homologues and
    calls his own essay "badly in need of an update".
  - Net: no source on either side supplies a pathway with evidence for each
    stage, and no source on either side supplies a number for the difficulty.
- **Time window (`bitrate/window.py`, 2026-12-14).** Cells that lived before
  the last bacterial common ancestor: 5e35 to 2.5e38, a limit of 119 to 128
  bits against 133 for all of history. Parts per step are unchanged (3, 1, 0,
  0). Sources: Moody 2024 (universal ancestor 4.2 Gyr, 4.09 to 4.33; first
  ~half verbatim), Wang and Luo 2025 (bacterial ancestor 4.0 to 3.5; abstract
  and first half verbatim), Lotem 2025 (Archean productivity ~100-fold lower;
  first half verbatim), Crockford 2023 (ABSTRACT ONLY; the cells-per-Gt
  conversion is inferred from its two ranges, not read). Unread: the
  GOE-calibrated timescale giving 4.5 to 4.3 (bioRxiv 10.1101/2023.08.08.552427),
  the Royal Society earliest-evidence review (rstb.2024.0106), Ward 2019.
- **Open.**
  - FliG and MgtE; rod and hook proteins and adhesins: still seen only in
    search summaries.
  - Tan et al. 2021 full text (cell.com S0092-8674(21)00430-X).
  - Selcuk 2026 v2 (why 52 became 49); published critiques of Liu and Ochman.
  - Tables 5 and 6 of Matzke 2003 are images; stage assignments come from the
    body text only.
  - The cost of an interface between parts: no measured value found.
  - Assembly order and regulation ("irreducible complexity squared"): not
    examined.

### 5 update: search for a measured interface-cost dataset (2026-12-17)

- **Searched for** a combinatorially complete two-partner interface landscape
  with a growth-based readout. **Best candidate found and read at source:**
  Lite et al. 2020, eLife 9:e60924 (open access, PMC7669267; full text read via
  NCBI efetch; data GEO GSE153897, `GSE153897_Variant_fitness.csv.gz`, 7,882 of
  8,000 variants; now `ridge/respecify.py`, fetched on demand, not in the repo).
- **What it is.** All 20^3 = 8,000 variants at three interface positions of the
  antitoxin ParD3, scored for neutralising the cognate toxin ParE3 and the
  non-cognate ParE2, by competitive growth in *E. coli* over 10 h. Replicates
  R^2 = 0.96 / 0.95 (the paper's figures). ParE2 and ParE3 are sister taxa from
  a recent duplication (the paper's trees).
- **What it shows, from the data.** Wild type DKE: ParE3 W = 1.00, ParE2 0.22.
  The paper's rewired ILK: ParE3 0.17, ParE2 1.00. Variants with W >= 0.5:
  1,847 on ParE3 and 1,510 on ParE2 of 7,882. All six single-step paths DKE to
  ILK keep W >= 0.70 on the better toxin at each step (computed by `respecify.py`;
  an earlier figure of 0.58 in this file came from a different, unrecorded
  definition and is superseded). The paper: "epistasis in our library is
  relatively limited."
- **Against the "dense and easy" reading, also from the data.** All 167
  ParE2-specific variants (ParE2 >= 0.5, ParE3 < 0.2) are exactly three
  substitutions from wild type; none is one or two away. Reaching the new
  specificity needs all three sites changed, though every intermediate stays
  functional on one toxin or the other. Both facts are in the module's output.
- **What it does NOT show, and why it is not the missing number.** It measures
  re-specifying an interface that already works, between paralogs that were one
  system a short time ago. It does not measure the cost of a FIRST interface
  between two parts that did not interact, so the thread-5 gap ("the cost of an
  interface between parts") remains open. Dense, cheap re-specification is what
  this dataset reports; reporting it plainly is the point.
- **Other limits.** The toxin is induced by the experimenter (a designed
  selection, not reproduction in a natural setting). The starting protein
  already works. Positions were chosen by coevolution analysis. 118 variants
  missing. LICENCE CHECKED 2026-12-17: NCBI places no restrictions itself and
  does not accept restricted data, but notes submitters may claim rights; the
  deposit has no licence of its own, so the CC BY paper licence is not assumed
  to cover it. Treated like the GFP tables: gitignored, fetched by
  `python3 -m ridge.fetch_restricted` (digest 00bfe0b8...), tests skip without it.
- **Built:** `ridge/respecify.py`, `ridge/test_respecify.py` (15 tests, 7 skip
  without the table). Totals after: bitrate 285, ridge 153, kaxis 73, pylint 10.00.
- **Unread:** Aakre et al. 2015, Cell 163:594 (library of ~10^4 ParD variants;
  summary only), the 2026 Molecular Cell combinatorial DMS paper (summary
  only), and the 2022 Nature Ecology & Evolution item (not identified).

### 5 update: the de novo interface search (2026-12-17)

- **Search.** Three web searches (summaries only, marked `[summary]`), then the
  best match read at source.
- **Read at source:** Yang et al. 2026, Science, "Structural ontogeny of
  protein-protein interactions" (doi 10.1126/science.adx6931, PMC12904254,
  full text via NCBI efetch, 89,687 characters of body text). Two naive Z-domain
  surfaces that were not binding sites were paired by library-on-library
  selection in yeast display (the authors call them "naive" and "silent").
- **What it measured.** Seven structural families of complexes; crystal
  structures for six (1.43-2.85 A); cognate pairs bind with KD 0.3-1.7 uM by SPR
  (on-yeast readout vs KD: Pearson r = 0.868). 862 enriched pair sequences out
  of 416,872 unique round-5 sequences. None of the evolved docking poses
  resembled the initial docked model; docking angles span about 91 degrees.
- **What was handed to the experiment (the user's concern, quoted).** Docking of
  random surface pairs was screened with Rosetta and PatchDock "to triage for
  sterically incompatible surface contours, and identify complementary surfaces
  that might support a new interaction"; a poly-Val docking model "served as the
  basis for our library design"; five positions on one protein and six on the
  other were randomized to only five hydrophobic residues (M, F, L, I, V);
  theoretical diversity 3.6x10^8, "allowed complete sampling" within yeast
  display's limit "about 10^9"; selection was a designed cleavage-capture assay
  run for five rounds. The authors state "A limitation of our coevolution
  experiment is that we used a biased library restricted to hydrophobic amino
  acids."
- **Verdict.** This is the first measured case found of a first interface
  between two surfaces with no binding history. It does NOT price an unguided
  arrival: sites, alphabet, geometry and readout were all chosen by the
  experimenters, and the result is micromolar. 862 / 3.6x10^8 is about 2.4x10^-6
  but is NOT a hit rate (read-count filtered, after five rounds). The authors'
  reading of why the landscape is shallow ("likely due to evolutionary
  counter-selection") is an interpretation, not a measurement.
- **Not read, `[summary]` only:** PANCS-Binder preprint (bioRxiv
  10.1101/2025.10.14.682342; the one most likely to give hit rates for random
  libraries across 96 targets, and itself a designed selection system);
  Karanicolas et al. 2011 de novo binding pair (computational design, then
  directed evolution); Yang et al. 2023 Science, synthetic coevolution (read the
  abstract only). Aakre 2015 is still unread.
- **PANCS-Binder read at source (2026-12-17).** Dickinson et al., bioRxiv
  10.1101/2025.10.14.682342, v1, 2025-10-14, 34 pages, PDF text extracted
  (106,906 characters). **Preprint, not certified by peer review; licence
  `cc_no`, so only counts and short quotes are used.** 96 targets, affibody
  scaffold (58 aa three-helix bundle, 10-15 chosen positions randomized),
  phage-assisted split-RNA-polymerase selection in E. coli. Targets by binder
  density: 22 high (hits at 10^6 variants), 27 moderate (10^8, not 10^6),
  5 low (only at 10^10), **42 undetectable (no hits at 10^10)**. 49 of 96 gave
  hits at 10^8. A fully random 30-mer with no scaffold, sampled at about 10^8
  of "~2 x 10^35", gave three hits against the scaffold design's 49; the most
  heavily mutated core designs "performed almost as poorly". Built as
  `bitrate/binderdensity.py` (11 tests). Totals after: bitrate 296, ridge 153,
  kaxis 73, pylint 10.00.
- **Reading it both ways.** Against the unguided case: 42 of 96 targets had no
  binder in 10^10 variants even with the fold supplied, and removing the
  scaffold collapsed the hit count from 49 to 3. For it: about half the targets
  have density above 1e-8 (under 27 bits) with a pre-folded scaffold, far
  inside the 130-bit blind-jump limit. What it does not price: a first
  interface from nothing. The fold, positions, targets and readout were all
  chosen, and the authors note their easy targets "are generally known to bind
  many proteins in nature".
- **Not done.** Peer-reviewed version not found; no critique of it read;
  Karanicolas 2011 and Aakre 2015 still unread.

### 5 update: independence test on the ParD3 interface (2026-12-18)

- **Preregistered first** (PREREGISTRATION_extrapolation.md Section 9, committed
  as `329d68d` before the test was run), then run: `ridge/extrapolation_pard3.py`,
  13 tests. Totals after: bitrate 296, ridge 166, kaxis 73, pylint 10.00.
- **Result.** P3 does not replicate (expected). Primary bar 0.2: overcount 1.09x
  at two substitutions, 1.68x at three (1.64-1.71); 56.8% of triples observed
  vs 95.3% predicted. Secondary 0.6: 1.28x and 11.98x (7.5% vs 90.4%).
- **Added after seeing it (flagged as such):** a product-of-singles prediction
  gives the same overcount, so it is not small losses adding up. This is in tension
  with the paper's "epistasis in our library is relatively limited"; unresolved.
- **ParE2 (exploratory):** ParE2-functional variants (>= 0.5): 6 at one
  substitution, 180 at two, 1,324 at three.
- **Limits.** Three sites chosen by the authors; says nothing about six or more.
  Does not price a first interface.

### 5 summary: interface evidence, one table (2026-12-20)

| Item | Source status | What it measured | What it leaves out |
| --- | --- | --- | --- |
| ParD3/ParE re-specification (`ridge/respecify.py`) | Lite 2020, eLife, peer reviewed; data fetched on demand | 8,000 variants at 3 sites; all 167 ParE2-specific variants are 3 substitutions away | Existing interface, recent paralogs; sites chosen by coevolution; induced toxin |
| ParD3 independence (`ridge/extrapolation_pard3.py`) | Our test, preregistered in `329d68d` | Overcount 1.68x at 3 substitutions (0.2 bar), 11.98x (0.6 bar); P3 not replicated | Three sites only; tension with the paper's "limited epistasis" unresolved |
| Yang 2026 de novo pairs | Science, peer reviewed, read at source | Seven structural families, micromolar, from naive surfaces | Docking triage, library design, alphabet and readout all chosen |
| PANCS-Binder (`bitrate/binderdensity.py`) | bioRxiv preprint, NOT peer reviewed | 49 of 96 targets hit at 10^8; 42 none at 10^10; random 30-mer 3 hits | Fold, positions, targets and readout chosen |

**Net:** no measured cost of a FIRST interface arising unguided. Every item
supplies design. Two of four are re-specification of something that already
worked. The gap stays open.

## 5b. The cell before the flagellum (`bitrate/minimal_cell.py`)

- **Why.** A flagellum is only selectable in a cell that already divides
  (user's point, 2026-12-14). `window.py` now also starts the flagellum's
  window at the universal ancestor (4.2 Gyr); cost about one bit.
- **Done.** Census of the smallest cells and the earliest dated cell.
  Hutchison 2016 and Pelletier 2021 (PDFs from cba.mit.edu, text extracted and
  searched, not read end to end); Breuer 2019 and Moody 2024 (first ~80,000
  characters each); Zambrano 2024 protocell division (full).
- **Finding.** Smallest built cell: 438 proteins, 149 genes of unknown
  function, fed almost everything by a rich broth. Normal division needs 7
  genes together, 2 of known function. Earliest dated cell: about 2,657
  proteins (399 families at high confidence), at most 0.31 Gyr after the
  Moon-forming impact; its authors call the interval "surprisingly short" and
  the route "an open question". The protein-free division demonstration read
  is fuel-triggered, shrinks each cycle and copies no genome, by its authors'
  own account.
- **Limit of the method.** No bit limit can be computed for this stage:
  before cells there are no cell-trials to count.
- **Open.**
  - A checked count of prebiotic trials (molecules, not cells), from both
    sides of the debate. Nothing read yet.
  - The RNA-world account of how a protein-free replicator arises and what
    has been shown in the lab; read primary sources and critics.
  - Toparlak 2023 (ACS Nano) statement that vesicle growth conditions are
    incompatible with genome copying: PDF downloaded by the fetch tool but
    not read.
  - Breuer 2019 gives 60% essential in the text and 68% in the abstract;
    unresolved. Its Discussion was not read.
  - Comparative minimal gene sets (not built cells) not surveyed.

## 5c. Trials before cells (`bitrate/prebiotic.py`)

- **Done (2026-12-14).** Reproduced Totani 2020 (Sci Rep; body read verbatim,
  equations garbled in the web text). His lengths 21, 27, 32 and the 1e39
  stars for length 40 reproduce; his 1e167 for length 100 matches only his
  shortcut formula (full formula here gives 1e185), unresolved. Put in the
  measured abundance of a 45-letter polymerase ribozyme, 9.5e-17 (Gianni et
  al. 2026, Science; first ~40% verbatim).
- **Finding.** In this model the cost is 186 bits for making a 45-letter chain
  by random addition and 53 bits for its sequence, against 112 bits of trials
  per planet: 1e39 stars needed at baseline supply, 1e27 at the upper limit,
  1e22 available. The verdict rests on the chain-supply assumption, not on
  sequence rarity. The measured ribozyme is not a self-replicator (0.2% yield
  in 72 days, 94% fidelity, supplied triplets, cycle not closed).
- **Open.**
  - Koonin 2007 appendix (1.5e61 trials, 1e-1018) and its four reviewers:
    seen only in a tool summary; publisher pages blocked. NOT used.
  - How long do RNA chains get in prebiotic-chemistry experiments, measured?
    This is the term everything rests on. Nothing read yet.
  - Published criticism of Totani's model. Not searched.
  - The 9.5e-17 derivation is in a supplement not read; the ribozyme's later
    sections (cycle closure, quasispecies estimate) seen only in summary.
  - FEBS Letters 2025 review of open problems (403). Not read.
  - Where nucleotides come from at all (Orgel's point, summary only).

- **Update (2026-12-14, later).** Measured chain supply added to
  `prebiotic.py` from Caimi et al. 2025 (body read in full): 10-mers at 0.1%
  by mass, about twofold fall per letter from 4 to 10, nothing longer.
  Extrapolated to 45 letters the verdict REVERSES at twofold (about 100
  expected per planet) and holds at tenfold (1e23 stars). Unmeasured beyond
  10. `bitrate/PREBIOTIC_AUDIT.md` lists what each experiment supplied, the
  critics (Tour) and replies (Futerman; Benner secondhand), and the
  mainstream "do-nothing" standard (White and Rimmer 2024).
- **Open (added).**
  - Read at source: Benner 2014 "Paradoxes"; Branscomb and Russell 2018;
    Tour's specific criticisms in "Animadversions" (unread 60%); PNAS 2024
    and Sci Rep 2022 long-chain claims and the 2026 ChemSystemsChem paper
    disputing them.
  - ~~Hydrolysis: chain breakdown rate against build rate, measured. Decides
    whether the twofold fall can continue to 45.~~ **Answered 2026-12-16; see
    the update below and `bitrate/decay.py`.**
  - Where pure, concentrated, single-handed nucleotides come from; the
    Sutherland and Powner syntheses and their critics. Not read.
  - Fraction of 3'-5' links, and whether mixed-link chains can be ribozymes.

- **Update (2026-12-16). The loss term, measured — `bitrate/decay.py`.**
  The hydrolysis question above is answered as far as published measurement
  reaches. `prebiotic.py` counts chains made and never asks how long one
  lasts; Totani's model has no loss term and the Caimi extrapolation built on
  it has none either. `decay.py` puts it in. 105 tests, pylint 10.00.
  - **Read at source** (downloaded and read here in full, quotations
    verbatim): Lönnberg 2018, Beilstein J. Org. Chem. 14:1977. Two reactions
    destroy a 3',5' linkage, not one — "pH-independent isomerization to
    2',5'-bonds" and "hydroxide-ion-catalyzed transesterification", and under
    neutral conditions they are "approximately as fast". Anchor: "The
    half-life at pH 6-7 and 25 °C is around 10 years". pH law: cleavage
    "turns hydroxide-ion-catalyzed already at pH 5", so tenfold per pH unit.
  - **Caught an error in a search summary.** It attributed the review's "no
    reliable estimate for the half-life" sentence to RNA. That sentence is
    about DNA. The RNA figure is stated plainly. Reading the download caught
    it; the summary alone would have put a false claim in the repo.
  - **Finding, and it is the strongest form of the argument so far.** The
    ceiling — the length at which a growing chain expects to have lost a
    linkage before it is finished — is a ratio of two rates, not a
    probability, so more time and more planets do not move it. At pH 10-11,
    the condition Caimi et al. used, and their own implied rate of a letter a
    day, the ceiling is **3.8 letters**, and reaching 45 would need a letter
    every eight minutes, **188 times faster than they measured**. At pH 7 the
    ceiling clears 45 — and no experiment in `data/rna_polymerization.csv`
    grows chains at pH 7. The hydroxide that forms the bonds breaks them, by
    the same power of ten. Going acidic does not escape it: isomerization is
    pH-independent and floors the loss rate at about half its neutral value.
  - **Reported against the argument.** The race with the measured ribozyme
    does not go my way: Gianni et al.'s 45-mer needs 72 days at -7 °C, a
    45-mer at pH 7 and 25 °C lasts about 42 days, so freezing need only slow
    loss 1.7-fold for the molecule to outlast its own reaction. Freezing
    probably clears that. Printed, not dropped.
  - **Conditional, not banked.** Counting cumulatively over 0.5 Gyr
    overstates the number of intact 45-mers present at one moment by ~4e9.
    That bites only where two molecules must coexist (a copier and its
    template); where one chain arising at any time suffices, the cumulative
    count is right.
  - **Does not show** the twofold fall cannot continue to 45. A ceiling of
    3.8 with a measured 0.1%-by-mass tail at 10 shows the tail runs past the
    typical ceiling, which is what a geometric distribution does. What it
    shows is that the fall per letter is not a free parameter: it is set by
    two rates that both move with pH, in opposite directions from the
    experimenter's point of view.
- **Open (added 2026-12-16).**
  - **The dry phase, now the largest gap in the loss term.** Removing water
    must suppress hydrolysis by some factor; no measurement of that factor
    was found. Higgs 2016's "can never do better than this limit" is an
    argument, not a measurement.
  - **A measured ligation rate at neutral pH**, the other jaw of the vise.
    Currently inferred only from the absence of neutral-pH entries in
    `data/rna_polymerization.csv`. If one exists and is fast, the vise opens.
  - Kaukinen et al. 2002 (Nucleic Acids Res. 30:468): the primary measurement
    behind the anchor. Not read — Europe PMC fullTextXML 500, PMC PDF behind
    a JavaScript gate. Its figures reached me only through a subagent under a
    125-character quotation cap, and **Table 1 is an image never seen**. Used
    only as a range to check a prediction against, never as an input.
  - No measured Arrhenius activation energy for cleavage of an
    oligoribonucleotide linkage was found (searches returned activation free
    energies from simulation, a different quantity). Temperature is therefore
    not modelled; the -7 °C of the ribozyme experiment is handled by stating
    the slowdown it would have to supply.
  - Li and Breaker 1999 still unfetched (ACS, subscription), but no longer
    load-bearing: the anchor now comes from a source that was read.

- **Update (2026-12-16, later). What the trial count counts — `bitrate/reactive.py`.**
  The user asked whether these models count all the water on Earth as the
  venue when only a tiny fraction of it can do what the lab does. Totani 2020
  read at source (PMC6997386) to answer it. 137 tests, pylint 10.00.
  - **The objection does not land on the venue, and that is worth recording.**
    He restricts it: ponds "cover a fraction of 10^-6 on the Earth surface",
    one metre deep, ~510 km2 planet-wide, with the feedstock destroyed and
    renewed yearly ("destroyed by UV radiation or seepage"). A suspicion of
    mine that a standing stock was multiplied by 5e8 annual cycles was
    **wrong** and is recorded as wrong.
  - **It lands on concentration.** His formula needs "the number of activated
    monomers participating in a cycle of polymerization"; what he derives is
    nucleobases delivered into ponds. 10^25 of them in 510 km2 of metre-deep
    pond is **33 pM, about 1.5e9 below the 50 mM** Caimi et al. used. Drying
    cannot close it: reaching 50 mM means a 1.5e9-fold volume reduction, one
    metre down to 0.65 nm — a film 2.3 water molecules thick — at which point
    the nucleotides cover **2% of the pond floor**. Either too dilute or too
    sparse; drying moves it from one to the other without passing through the
    laboratory's condition. (A first draft of this said "thinner than one water
    molecule"; that was wrong by about 2.3x and was caught and fixed.)
  - **The leveraged parameter.** p_r enters as p_r^l and "The baseline value of
    p_r is set to unity". Grounds: "At the saturated clay-phase monomer
    concentration" and "may be achieved at some points during a cycle" —
    applied to every monomer in every pond at all times. At l=45, p_r=0.5 costs
    45 bits, p_r=0.1 costs 150. He notes it can fall and does not estimate it.
  - **Four of six factors in the trial count are set to one with no
    measurement**: alkaline fraction, productive fraction of the cycle,
    saturated-patch fraction, chain survival. The first three are new here;
    the fourth is `decay.py`.
  - **Why import from space** (asked because it looked like hidden work):
    Earth-made adenine peaks at 7.3 nM over 100 Myr, meteorite delivery at
    10.6 microM for days, laboratory work uses 400 microM-100 mM. Import buys
    ~1,450x against a remaining ~38x shortfall. Totani's own Earth-made
    estimate (1e27) exceeds his meteorite one, so the model does not depend on
    import.
  - **Claim checked and rejected.** A search summary said HCN cannot form in a
    CO2/N2 atmosphere, which would have made import load-bearing. The 2026
    Commun Chem review (PMC13046766, read at source) lists "lightning shock in
    CO2- and N2-dominated atmospheres" among the routes. Too strong; not used.
- **Open (added 2026-12-16, later).**
  - ~~**What fraction of a drying pond reaches saturation, measured.** Now the
    load-bearing unknown for the whole chain-supply term, and the honest
    counter to Result 7: rings, cracks and pores concentrate locally, so an
    average of 2% of a monolayer does not prove no patch reaches saturation.~~
    **Restated 2026-12-16** by `patches.py` as the collection efficiency of
    sheet flow across a drying floor - the same question in a form a flume
    could answer. See the 5c update below.
  - What fraction of ponds were alkaline enough to react. No number found.
  - Toner and Catling 2020 (carbonate-rich lakes): publisher blocked, not in
    PMC, unread; the lake pH range is unverified here.
  - Oba et al. 2022 at source, for measured meteorite nucleobase abundances.
  - Early-Earth pH now anchored: Krissansen-Totton et al. 2018 (PNAS, read at
    source) give "6.6 +0.6 -0.4 at 4.0 Ga (2 sigma)". Caimi et al. measured
    "only negligible oligomerization at pH 6". Still to do: fold these into
    `decay.py`, which currently sweeps pH without naming the natural case.

### 5c update: the calendar and the geometry (2026-12-16)

Two user questions, both of which changed the slice.

**"Were there seasons? Was this before or after the Moon-creating collision?
What was the tilt?"** Built as `bitrate/clock.py`, 44 tests.

- **Seasons existed, and Totani's year-long cycle survives.** The Moon-forming
  impact is dated 4.52-4.36 Ga (disputed range, **summary only, not read at
  source**) and so precedes 4.0 Ga on every proposed date. The high-obliquity
  branch (Cuk et al. 2021, arXiv 2107.03353, read at source: impact leaves
  Earth tipped past 61 degrees) closes through the Laplace Plane transition
  within about 114 Myr, so by 4.0 Ga either branch gives a tilt near 10-15
  degrees, rising to today's 23.4. The year was the same length in absolute
  time. **The seasonal objection does not land.**
- **The day does not survive.** There is no measurement of Earth's rotation
  rate at 4.0 Ga. The oldest clock reading in rock is the 3.22 Ga Moodies Group
  (Eulenfeld and Heubeck 2023, arXiv 2207.05464, read at source): 12.9 h with
  bounds 11.5-13.9, a/a0 = 0.703, 680 solar days a year. That is 780 Myr
  younger than the era modelled. Next oldest is Williams 2000 at 620 Ma: 21.9 h
  and 400 days a year, read at source.
- **A bracket that needs no tidal model.** Lunar recession is monotonic, so the
  pond era is capped by the oldest measurement at 13.9 h; and no body spins
  faster than it holds together, which for Earth's mass and radius is 84 min.
  So 1.41-13.9 h with nothing assumed, 5.0-13.9 h if the standard post-impact
  figure is granted. All shorter than the 24 h the experiments use.
- **The collision.** Caimi et al. report that slow evaporation over 8-10 h is
  what produced their yield and length distribution. On a 13.9 h day there are
  about 7 h of light, so the drying phase overruns by 1.2-1.4x, and by 3.2-4.0x
  on a 5 h day. Stated narrowly on purpose: the material **could** dry faster,
  and fast drying is the condition Caimi measured and reported as worse.
- **Counted against the argument:** 680 cycles a year instead of 365 (1.86x),
  and a 1.36x better length ceiling if a letter is added per cycle rather than
  per hour. Both tested. A ten per cent monomer loss over a 45-mer costs more
  than the whole correction returns.

**"The whole pond drying is kind of a spherical cow... little bits of water
here and there, not one giant lake that dries out to a 2.3 molecule thick
perfect thing."** Correct, and the uniform film was the weaker claim. Built as
`bitrate/patches.py`, 40 tests. Replacing it did not soften the result.

- **Subdividing the pond changes nothing, exactly.** Concentration is
  intensive: split 5.1e11 L of 33 pM into a thousand puddles or a quadrillion
  and every puddle is still 33 pM. The 1.5e9 shortfall is invariant under every
  rearrangement of water that conserves solute.
- **Re-wetting a dry deposit changes nothing either.** A puddle of depth d over
  a fraction f of the floor holds N*f molecules in f*A*d of water, so f cancels
  and the concentration is N/(A*d). **Puddle area is not the variable; only
  depth is.** A fingernail of water and a pond-wide sheet of the same depth
  reach the same concentration.
- **What is left is transport**, equal to `depth / critical depth` where the
  critical depth is 0.651 nm - the same number `reactive.py` reaches by
  evaporation, asserted to 12 places by a test. A 1 cm2 puddle 1 mm deep must
  collect, losing nothing, the deposit from 154 m2. Equivalently: no more than
  one part in 1.5 million of the pond floor may be wet at any instant, and all
  of the planet's pond feedstock must be in it - 332 m2 out of 510 km2.
- **And transport has a clock.** That catchment has a 7 m radius; diffusion
  crosses it in about 1,030 years at the measured AMP diffusivity (0.75e-5
  cm2/s, arXiv 1707.06663 read at source, citing Wang et al. 2012 which is
  paywalled and unread - secondary, no temperature stated). A drying cycle is
  hours. The required bulk flow speed, 8e-5 m/s, is **not** itself extreme,
  and that is reported as such.
- **The mechanism that works, and its price.** A terminal puddle: water runs
  in, evaporates, leaves its solute. Area cancels again and the duty is
  `depth * shortfall / evaporation rate` - about 420,000 years of uninterrupted
  inflow for a 1 mm puddle in a 10 mm/day climate, 420 years for a 1 um film.
  Totani destroys the feedstock annually; `decay.py` gives a 45-mer days.
- **The invariant:** `concentration * depth = areal density * sweep`. Every
  geometry is a different way of buying sweep and each has a currency.
  **The shortfall does not shrink when the picture gets more realistic. It
  changes units.**

Corrected while doing this: the diffusivity was first set to 5e-10 m2/s from
general knowledge. Checked, and the measured AMP value is 7.5e-10 - faster,
which works against the argument, so that is the one used.

On the user's wider concern about fitting numbers to a predetermined answer:
this slice recorded that the seasonal objection fails, that Totani's year-long
cycle is sound, that the shorter day helps the scenario on two counts, and that
the required flow speed is unremarkable. Those are in the modules and in the
tests, not only in the prose.

Open after this slice, replacing "what fraction of a drying pond is at
saturation" as the load-bearing unknown:

- The **collection efficiency of sheet flow** across a drying pond floor: what
  fraction of a catchment's deposit reaches a surviving puddle. Same question
  as before, but in a form a flume could actually answer.
- Whether any natural terminal basin concentrates nucleotides rather than
  salts, and whether nucleotides survive its residence time.
- The length distribution Caimi's chemistry gives under **fast** drying, the
  regime a short day forces. They report it is worse; they publish the
  distribution only for the slow case.

### 5c update: RESULT 6 RETRACTED, and the suppression factor derived (2026-12-16)

Asked for the dry-phase suppression factor to be derived from Caimi's own
length-versus-pH data, on the grounds that it was the honest stress test and a
large factor would soften Result 6. Built as `bitrate/dryphase.py`, 32 tests.
It did more than soften it.

**The error in `decay.py`.** Every rate in it is a rate in water, and
`length_ceiling` charges the chain for the whole growth time - i.e. assumes
continuous immersion. Caimi's Methods state otherwise, verbatim: "Samples were
rehydrated every 24 h ... and allowed to equilibrate for 10 min". Ten minutes
in twenty-four hours is **0.69% of the cycle**. Result 6 billed the chains for
the other 99.31%.

**Corrected, Caimi agree with `decay.py` rather than contradicting it.** An
8-mer at pH 11 has a 2.5% chance of surviving ten cycles intact against the
0.06% at which they detect 8-mers. Every observation up to their optimum fits.
pH 12 still falls short by 13 orders; recorded, not hidden, and nothing leans
on it since their band statement is "pH 11-12" and their optimum is pH 11.

**Withdrawn, and pinned by tests so it cannot creep back:**

1. "At the alkaline pH where RNA chains demonstrably grow, they come apart
   faster than the measured chemistry builds them." **False** for growth. With
   the hydroxide channel idle in a dry film, only pH-independent isomerization
   remains: linkage half-life ten years, ceiling ~103 letters against a 45-mer
   target. `test_growth_is_not_the_barrier`.
2. The **"vise"** framing - that the pH building the chain destroys it and the
   pH preserving it builds nothing. **Also false.** At pH 8 Caimi report their
   *longest* products at similar yield, and a 45-mer lasts 7.5 days there.
   `test_some_ph_both_builds_and_keeps_the_chain`.

**What was derived - the thing actually asked for.** Inverting the reported
lengths and detection fractions gives the water budget each pH permits: no
constraint at pH 8, 116 min/cycle at pH 10, **20 min/cycle at pH 11**. Caimi's
own evaporation phase is 8-10 h of liquid film, which overruns that by **24 to
30 times**. That ratio is the dry-phase suppression factor, from the protocol
rather than a guess, and it is a lower bound. **Unmeasured** - no study of
oligoribonucleotide cleavage against water activity found. Note the size:
**thirty, not a billion**. Smallest unmeasured factor in the slice and the only
one favouring the scenario.

**A dead end, recorded.** The first version inferred from the tenfold-per-pH
scaling of the required suppression that the hydroxide channel must be absent
rather than slowed. Not sound - the duty cycle explains the same scaling and is
simpler because the protocol states it. Module rewritten; framing not used.

**Early-Earth pH folded into `decay.py`** as planned: `OCEAN_PH_4GA = 6.6`
(6.2-7.2) from Krissansen-Totton et al. 2018, marked as a **reconstruction, not
a measurement**, with their caveat that "Empirical constraints are scant and
conflicting". Caimi's optimum is ~25,000x more alkaline. `decay.py` now names
the natural case instead of only sweeping pH, and states that Caimi answer it
by pointing at alkaline lakes, which do exist, and that the alkaline-pond
fraction is open here rather than settled.

**Unaffected:** `reactive.py` and `patches.py` (concentration and geometry,
billion-fold not thirty-fold). `clock.py` is sharpened rather than touched -
the 8-10 h evaporation that overruns the early-Earth day is the same window
that overruns the hydrolysis allowance, so a shorter day cuts water exposure
*and* yield. Opposite directions, neither measured.

**Where this leaves the prebiotic thread.** The supply argument now rests on
`reactive.py` and `patches.py`, not on `decay.py`. Judgement recorded: further
pond-parameter slices are diminishing returns, since the pattern (these models
are products with most factors set to one) is established and a fifth instance
teaches nothing new. The remaining real unknown there - sheet-flow collection
efficiency - needs a flume, not a reading. Next effort belongs on thread 5, the
machine/assembly question, where the user's actual thesis lives and where the
measured protein-interaction data has not been used.

### 5c update: the clay phase audited (2026-12-16)

- **Why.** Our own argument, not an objection. Totani's `p_r ~ 1` is justified
  "at the saturated **clay-phase** monomer concentration" — the adsorbed phase —
  while `reactive.py` computes the shortfall in the aqueous phase, and
  `patches.py`'s invariant assumes solute stays in the water and so has no term
  for binding energy.
- **Finding (`bitrate/clayphase.py`).** Hashizume, van der Gaast and Theng 2010
  report C-type (constant-partition, linear, no plateau) isotherms for adenine,
  cytosine and uracil on Mg-montmorillonite — their own abstract, read at the
  publisher's record. A constant of proportionality cancels in a ratio, so the
  adsorbed-phase shortfall equals the aqueous one exactly: 1.536e9 for every
  measured K_d (0.0017 to 0.9 L/g) and every hypothetical one (1e-6 to 1e9).
  **Result 7 survives, now for a measured reason rather than by luck.** The only
  plateau measured is phosphate's, L-type, needing >1.2 mM, which a pond misses
  by 3.7e7. The clay collects (67% of monomer onto 100 g/L) and catalyses; it
  does not concentrate.
- **Open, and now the live question.** Equilibrium isotherms say nothing about a
  drying film, where the solution concentrates as water leaves and the adsorbed
  layer tracks it. That is the same unmeasured route `patches.py` prices in
  sweep and time, and it is where the concentration argument now rests.
- **Also open.** Clay surface area and solid-to-solution ratio in these studies
  (neither reported); any adsorption measurement below 50 µM; the isotherm of an
  **activated** nucleotide, which is the species that polymerises; Hashizume 2010
  Results section (Cambridge paywall, not read — paired loadings are `[review]`
  from Hashizume 2015, *Life* 5:637).
- **Blocked this slice:** cambridge.org full text (purchase), sciencedirect,
  pubs.acs.org. **Newly working:** `link.springer.com/content/pdf/...` with
  `curl -L` serves PDFs although article pages 403.

## 6. De novo genes and "junk" DNA

- **Done.** Cod antifreeze found contested and withdrawn; BSC4 holds up
  modestly; Cit+ is capture of an existing gene.
- **Open.** The 2023 "four classic de novo genes" preprint could not be
  fetched (403). ENCODE 80% versus 8.2% constrained is unresolved in the
  literature and has not been examined here.

## 7. Ideas raised and not started

- Minimal cell division machinery as a test case (7 of 19 genes needed for
  normal division in the JCVI minimal cell; wall-less bacteria reported to
  divide without FtsZ).
- A "gradient audit" of digital-evolution experiments: how much of the answer
  the fitness function supplies.
- A design-detection experiment.

## Housekeeping

- **Committed:** everything. The earlier "uncommitted" note is obsolete;
  the working tree was clean at `12ae050`. Each finished step is now committed
  and pushed as it is done.
- **Preregistration timestamps:** `ridge/PREREGISTRATION_extrapolation.md` was
  first committed in `2aece72` (2026-12-15). Its Section 9 (ParD3, P3) was
  committed as `329d68d` before the test was run; the result section came
  after, in `12ae050`.
- **Licences: RESOLVED 2026-12-16.** All three checked at source, and the
  repository is public, so pushing it publishes the data.
  - `poelwijk2019_fp.csv.gz`: CC BY 4.0, stays in the repository with credit.
  - `sarkisyan2016_gfp.tsv.gz`: figshare record carries a null licence; the
    publisher grants use and text-mining, not redistribution. Removed from the
    repository and from this branch's history.
  - `somermeyer2022_gfps.tsv.gz`: GPL-3.0 on the file actually taken. The
    article is CC BY 4.0, but its deposit is a different table, so the grant
    cannot be borrowed. Removed from the repository and from history.
  - Both are gitignored and rebuilt by `python3 -m ridge.fetch_restricted`,
    which reproduces each byte-for-byte and checks it against the digest the
    published analysis ran on. Their tests skip when the tables are absent.
- **The Somermeyer table used is not the published one: CHECKED 2026-12-17,
  the result holds.** The authors' GitHub file (`..._clean_CDF_april2020`)
  differs from the article's CC BY deposit, eLife Source Data 3: 1,605
  genotypes only in the former, 3,142 only in the latter, and of the 90,783 in
  both, **23,926 carry a different brightness**. Found while resolving the
  licence, not by looking for it. Because the preregistered test calls variants
  functional against a fraction of wild-type brightness, the calls could have
  moved. They do not. The deposit was rebuilt into the same columns and the
  whole test re-run: all three registered verdicts are unchanged at both bars
  (amacGFP 1.12 -> 1.13, does not replicate; cgreGFP 2.77 -> 3.08, replicates;
  ppluGFP 1.34 -> 1.33, does not replicate). Wild-type brightness agrees to
  1.2%. cgreGFP moves most, and in the direction that strengthens the claim.
  Recorded in `ridge/data/SOURCE.md`. **Still true and worth knowing:** the
  analysis runs on a reprocessed table rather than the published deposit, and
  that is now a documented fact rather than an unexamined one.
- **Tools:** pylint is installed as a uv tool at `~/.local/bin/pylint`.

### 5c update: shape of the supply curve

- Higgs 2016 (48% read): reversible chain growth gives a constant fall per
  letter, not Totani's 1/l!. `prebiotic.critical_decline`: one ribozyme per
  planet at 2.4-fold, one per observable universe at 9.4-fold; measured 2.0.
- Song 2024 (56% read): 50-letter chains claimed, no yield, Methods unseen.
- Still open: a measured fall per letter beyond 10 letters; Li and Breaker
  1999 hydrolysis rates; Eiby 2026; the salt-cluster mass-spectrometry
  paper; Benner 2014, Branscomb and Russell 2018 and its published reply
  (all closed access; user may need to supply PDFs); source of pure
  nucleotides.

### 5c update: realistic inputs

- User objection (2026-12-14): the numbers come from unrealistic experiments.
- `prebiotic.pond_supply` (Pearce 2017 pond model): supply at most ~1e26
  adenine molecules, 8 orders below Totani's baseline; one ribozyme then
  needs a fall of 1.38-fold or gentler per letter (measured 2.0). Pond peak
  concentration ~3,400 times below the laboratory's.
- Schmidt, Nielsen, Orgel 1997 read: racemic mixture halves the longest
  templated chain (8 to 4). No racemic wet-dry measurement found.
- Sutherland 2010 / Powner and Sutherland 2011 part read: own concessions
  recorded in PREBIOTIC_AUDIT.md.
- Still open: bases made on Earth (HCN route; later Pearce papers), which
  would raise the supply; Powner 2009 and Sutherland 2015+ at source;
  peer-reviewed critics of the Sutherland route; racemic and dilute wet-dry
  measurements; Joyce 1984.

### 5c update: bases made on Earth; paywalled papers

- Pearce 2022 read (passages): on-Earth adenine 7.3 nM (0.05 uM without
  seepage), 1e6 to 1e7 below laboratory; authors: no experiments at
  nanomolar concentrations reported. `prebiotic.standing_stock` ~1e30.
  Renewal rate unknown, so total supply is open; the 1e26 figure was
  meteorites only.
- Paywalled and unread (user asked 2026-12-14): Axe 2004 (JMB), Benner 2014
  (OLEB), Branscomb and Russell 2018 parts 1-2 and reply (BioEssays), Li and
  Breaker 1999 (JACS), Joyce 1984 and Powner 2009 (Nature), Crockford 2023
  (Curr Biol), Eiby 2026 (ChemSystemsChem, status unchecked).
- Free but blocked to my tools (user can download): Koonin 2007
  (PMC1892545), Tan 2021 (Cell, marked open access), Taylor 2001 (PNAS,
  status unchecked), PNAS/bioRxiv items.

### 5c update: summary written

- Patel 2015 (60%) read: network not one-pot; needs ordered deliveries;
  stream-landscape scenario proposed. Summary "Where thread 5c stands" is
  at the end of bitrate/PREBIOTIC_AUDIT.md. Thread 5c is paused there.

### 5c update: Benner 2014 read in full (user supplied PDF, 2026-12-14)

- Five paradoxes recorded in PREBIOTIC_AUDIT.md; the Discovery Institute
  quotation is accurate; Benner expects the paradoxes to be resolved and
  does not argue for design. Open: source for his claim that RNA-cutting
  ribozymes are commoner than RNA-copying ones; whether later work claims
  to resolve any paradox (Benner 2009 book, Neveu 2013).


**5c update: Benner's probability paradox checked (2026-12-14).** See
"the experiments behind Benner's probability paradox" in
bitrate/PREBIOTIC_AUDIT.md. Direction supported (cutters are shorter
and readily found; ligases measured at ~1 in 2e13 by Ekland 1995, read
in full; no copier ever isolated directly from random sequence). Size
not established: no measured cutter frequency found. Open:
Salehi-Ashtiani & Szostak 2001 (Nature, paywalled; the key cutter
experiment); Bartel & Szostak 1993; Johnston 2001 at source; any
experiment mixing cutters with a copier. Nothing added to code.

**Thread 4 update: Axe's critics checked (2026-12-14).** See "published
criticism checked against the paper" in bitrate/ARRIVAL_AUDIT.md. Hunt
2007 read in full (web essay); two defences (Miller 2019; Miller &
Luskin 2023) and a forum thread read. No peer-reviewed rebuttal found.
Hunt's points reduce to the question Axe himself poses in his Figure 9
(can sub-threshold crude activity be improved into a folded enzyme).
Open: Tian & Best 2017 (independent estimate, 1e-24 to 1e-126 per
defenders; unread); Tokuriki & Tawfik (unread); Axe's own reply to
critics (not found); Mercer's antibody-library claim (no source).
  Tian & Best 2017 since read in part (34%): ten domains 2.9e-24 to
  2.6e-126; six of ten exceed the blind-jump limit; fold-specific and
  model-based. Open: rest of paper; decide whether to add to ESTIMATES.
  Salehi-Ashtiani & Szostak 2001 since read in full (user's PDF): no
  pool size and no frequency in the paper; 40 of 40 round-5 clones
  distinct. Probability paradox stays "direction supported, size
  unknown". Would need: pool size (perhaps in a later paper or thesis)
  or an experiment mixing cutters with a copier.

**Thread 4 update: the open question tested (2026-12-14).** See "the open
question tested" in bitrate/ARRIVAL_AUDIT.md. Hayashi 2006 (PLoS ONE,
read in full) is the closest experiment: a random 139-residue sequence
replacing a needed viral domain improved 1.7e4-fold over 20 generations
but stayed ~2,000-fold below the natural domain; the authors extrapolate
a library of 1e70 to close the gap by substitution alone and name
recombination as the missing mechanism. Chao 2013 (read ~60%): the
Seelig ligase is a working catalyst with little regular secondary
structure, which counts against Axe's assumption that a working active
site implies a native-like fold; further evolution toward a natural
enzyme is named as future work, not done. Kurihara 2023 (passages):
Hecht's Syn-F4 is folded but 1,000-fold slower than the natural enzyme
and uses a different mechanism. Open: whether anyone has evolved the
Seelig ligase further; the clean test (raising sub-threshold activity
above threshold in Axe's own system) not found; whether the 1e70
extrapolation holds.

**Thread 4 correction (2026-12-14).** The Seelig ligase WAS evolved
further, twice; the 2013 paper's "future work" sentence was already out
of date. Morelli 2014 (PLoS ONE, read in full): five more rounds of
selection at 65 C raised melting temperature by 35 C and activity 8-10x.
Tong 2022 (NAR, read in full): fusing natural binding domains raised
activity 12x more, reaching k_cat/K_M 397 M^-1s^-1, "just below" the
10^3-10^6 range of most natural enzymes "by only 3-fold". This weakens
the "improvement stalls" reading I had leaned toward. Step 2 was hand-
designed fusion, not selection, but the mechanism (recombining existing
domains) is the same one Hayashi 2006 names as its missing ingredient.
The fold still lacks regular secondary structure, so Axe's rarity claim
for packed folds is untouched; the step undercut is his assumption that
a working active site implies a native-like fold. Open: has anyone run
blind selection (not design) for domain fusions; how often does fusion
of random pairs help.

**Thread 4, fusion question answered (2026-12-14).** Blind selection over
domain fusions HAS been done, three times, and the step is cheap.
Ostermeier 1999 PNAS (~68% read): every cut point of enzyme PurN tested
by selection, "the frequency of functional heterodimers ... 0.67%", best
pieces at 5-10% of wild-type activity, survivors cluster in surface loops
and "no heterodimers ... result from a complete break in an alpha-helix
or beta-sheet". Nadler 2016 (full text): transposon-driven GFP insertion
at every position of MBP, "twelve unique cpGFP insertion sites ... marked
activity" of 370 possible, and blind beat the best hand-built sensor
(dF/F 2.4 vs 0.5). Coyote-Maestas 2021 (full text): "over 300,000
variants", and "72% of productive promiscuous domain insertions occur at
either N- or C-termini", against "~71%" of real domain gains in the human
genome. My arithmetic: 7.2 bits for a viable split, ~5 bits for a viable
insertion site -- single digits against the 130-133 bit ceiling. So
recombination of working parts is nearly free and needs no designer. But
every donor and recipient in all three is an already-folding natural
domain; nobody has fused random sequence to random sequence. The cost
sits entirely in the parts, not the joining, so these bits cannot be
subtracted from Axe, Tian & Best, or the Hayashi 1e70 gap -- different
step. Also an upper bound only: Coyote-Maestas measured trafficking, not
conductance, and say so. Open: Coyote-Maestas ref 67 (source of the ~71%
genomic figure) unread; Ostermeier's Nat Biotechnol ITCHY paper (two
different genes, random crossovers) blocked by 403 and paywall; no
random-to-random fusion experiment found.

**Thread 7 started: the gradient audit (2026-12-15).** Slice 9,
`kaxis/avida.py`, 20 tests. Target: Lenski, Ofria, Pennock & Adami 2003,
Nature 423:139, read in full (free course copy, 6 pages; Nature itself is
closed). Verified at source, all quoted in avida.PUBLISHED: "23 of which
acquired EQU" of 50 reward-all runs; "none of these populations evolved
EQU" of 50 where only EQU was rewarded; those runs "tested more
genotypes, on average" (2.15e7 vs 1.22e7), so the failure was not for
want of search; "the minimum number of nand operations needed to perform
EQU is five", and the reward table pays at all five levels, so the two
treatments ARE the gradient and no-gradient regimes at K=5. A reading
check that passed: 50 sites x log2(26) = 235.0 bits against the paper's
own "~5.6 x 10^70 genotypes" = 235.0 bits.

Three findings. (1) The unfitted kaxis apparatus puts the cost of
removing the gradient at ~22x at K=5, and the published split sits inside
a wide band of budgets (gradient 75-100% built vs no-gradient 0-3% for
budgets 200-1000 generations), so it needs no lucky budget. But at large
budgets the no-gradient arm builds too: 0/50 means "not within this
budget", not "impossible". (2) 0 of 50 is a floor. Rule of three bounds
the no-gradient rate at p<0.058, so the design resolves a gradient
contribution of >=3.8 bits and no more; resolving 20 bits would need
~3.9e6 replicate populations, 103 bits ~4e31. The headline comparison is
qualitative by construction. (3) The decisive number comes from the
authors' own null-mutation array, not from any model of mine: "Of the 35
instructions required for EQU, 22 were needed for simpler functions", and
all but one of the 27 derived instructions appeared before EQU was ever
performed. At 4.70 bits per instruction that is 103 of 165 bits held by
the reward schedule, 63% of the budget, leaving 61 bits as EQU's own
problem. 61 bits is inside the ~130-bit blind ceiling, which is
consistent with EQU being found; 103 bits is of the same order as every
blind trial life ever ran.

Stated limits, in the module and the README: Avida is not biology and the
authors do not claim it is; finding 3 assumes each required instruction
needs exact specification, which overstates the cost where instructions
are substitutable; and the required-35 set was found by null mutation,
which tests necessity not sufficiency. The reading is that the reward
structure carried most of the budget in this experiment, so it does not
measure what blind search can do and was not designed to.

Open, and the natural slice 10: nobody appears to have measured how
sparse or how flat the reward schedule can get before the result
collapses. That is precisely the quantity finding 2 says the published
design cannot resolve, and it is cheap to measure in Avida itself.

**Thread 7 slice 10: reward sparsity and flatness (2026-12-15).**
`kaxis/sparsity.py`, 22 tests. Measures the range slice 9's finding 2 said
Avida's design cannot resolve. Structural point that shapes the whole
thing: the engine records the target on appearance, so a reward on the
target cannot help it be FOUND. The schedule space is the 16 subsets of
stages 1-4, all run rather than sampled.

Four findings, and three of them go against the project's objection.

1. Count is not the governing variable. One reward at stage 2 costs 676
generations; two at stages 1 and 4 cost 737. More rewards placed badly is
worse.

2. No single-variable summary survives. Longest neutral run fails:
[2,3] and [1,4] have the same reward count AND the same longest run of 2,
yet sit 3.3x apart. Both counterexamples are found by searching the
measured sweep, so a future regime that removed them would make the
module withdraw the claim instead of asserting it.

3. Removing ONE reward is cheap: each single omission roughly triples the
cost, still far inside any budget the full schedule finishes in. That is
exactly the shape of Avida's 36-environment arm (124 of 360, "only
slightly less"), so that arm was not luck. Stripping right down is not
cheap: sparsest schedules cost 40x+ the full one.

4. The one that costs most. Flatness sweep on the full schedule: 0% ->
3350 gens, 1% -> 744 (4.5x), 5% -> 279 (12x), 20% -> 108 (31x), 100%
(Avida) -> 43 (77x), 200% -> 33 (102x). A 1% advantage per stage, far
below anything Avida grants and well inside what real populations
experience, already pays 4.5x. So the reward schedule CANNOT be dismissed
as unrealistically steep or unrealistically dense.

Net effect on the project: the "Avida's rewards are too generous" line of
attack is dead, and I should not use it. The gradient's value does not
rest on its steepness or its completeness, only on its existence. That
pushes the live question back onto whether a graded series of separately
rewarded intermediates exists in the real case, which is slice 7's
question and, for the arrival of a first working part, the open one.
Slice 9's finding 3 (103 of 165 bits held by the schedule) is untouched
by this: it is a claim about where the information came from, not about
how steep the schedule was.

Open: whether there is a clean placement law behind finding 2, and
whether it matches the Durrett and Schmidt treatment already in
kaxis/analytic.py. Not examined.

**Thread 7 slice 11: provenance audit of our own fitness sources
(2026-12-15).** `kaxis/provenance.py`, 11 tests. Prompted by the user's
objection that the only data path is reproduction or death and that a
gradient can be a tester leading a test to its goal. This audits THIS
repository's slices, not someone else's paper. Three classes, each entry
carrying a checkable quote from SOURCE.md or the paper.

REPRODUCTIVE (survival or growth measured; nobody set the payoff), 2 of
8 landscapes: beta-lactamase MIC of cefotaxime (Weinreich 2006), TrpB
"a growth rate in a tryptophan-starved E. coli auxotroph" (Johnston
2024).

PROXY (a molecular property measured and called fitness), 6 of 8: GB1
"enrichment-based binding fitness" (display enrichment, no organism
reproducing); Phillips 2021 "-log10(Kd)"; Moulana 2022 ACE2 "-log10 of
the dissociation constant"; Sarkisyan 2016 fluorescence brightness;
Poelwijk 2019 "'Brightness' is a normalised sorting enrichment, not a
direct measurement"; Herrera 2025 fluorescence binding, partly
"model estimates, not direct readings".

DESIGNED, 1: Avida's reward table. The objection lands squarely and
cannot be answered, only acknowledged.

**Finding that counts against our own slice 7.** Six of eight landscape
sources measure a molecular property, not reproduction. Slice 7's
conclusion that real landscapes supply a usable gradient at low K is
carried mainly by those six, and the step from "binds tighter" to
"leaves more offspring" is supplied by the reader, not the experiment.
That was not stated when slice 7 was written. Now it is.

**A hypothesis of mine that failed its own test, recorded as such.** I
expected reproductive landscapes to look more rugged than proxy ones
(slice 7's direct-path figures showed TrpB 2% vs GB1 12% at four sites).
Computed on the better detour measure: 64% vs 64% at two sites, 55% vs
58% at three, 52% vs 44% at four. The hypothesis fails; the earlier
impression was the direct-path counting artefact that slice 7's own
correction had already identified. Assay class does not predict
ruggedness on this evidence. Confounds would have blocked a positive
reading anyway (n=1 vs 1, different site choices, differing dynamic
range, and proxy assays can resolve differences too small to matter to
any organism).

**The point where no class applies, stated in code.** Selection requires
reproduction, heritable variation, and a difference in reproductive
success, all at once. Before reproduction there is no selection, so
there is no gradient of any class to argue about. Every source above
concerns a world that already reproduces; none bears on how the first
reproducing thing arrived. That is a logical point, not an empirical
one, and it is why nothing in kaxis/ answers the arrival question in
bitrate/ARRIVAL_AUDIT.md. The user's objection is correct for that case
and the package now says so explicitly.

Open: whether any combinatorially complete landscape measured on actual
reproduction exists besides TrpB and beta-lactamase. If more appear the
refuted hypothesis becomes testable properly.

**Thread 7 slice 12: Tierra audited (2026-12-20).** `kaxis/tierra.py`, 16 tests.
The second system in the gradient audit, and the one the standing objection
treats as fair: Ray states "the simulator never imposed any explicit selection
on the creatures", so reproduction and death are the only data path.
**Read at source:** Ray 1991, "An approach to the synthesis of life" (Artificial
Life II, pp. 371-408; author's PDF at tomray.me; OCR text, quotes checked
against it). Standish 2002, "Open-ended artificial evolution" (arXiv
nlin/0210027, IJCIA; read in full). Taylor 2014 (Oxford Handbook of Virtuality
ch. 32, author preprint, arXiv 1710.06055) and Rennard 2004 (arXiv cs/0502060)
were searched for their Tierra passages only, not read in full.
- **No reward table, but the selection rules are still set.** The reaper moves
  creatures that generate errors toward death; the slicer power decides whether
  selection favours large, small or neither ("A constant slice size selects for
  small creatures"). So the "tester leads the test" objection is moved, not
  answered, by the absence of a reward table. Whether the setting changes the
  outcome is not measured here.
- **The ancestor is hand-written and already replicates.** Ray: the approach
  "starts with hand-crafted organisms already capable of replication"; the run
  begins with one 80-instruction creature (5-bit instructions, 400 bits raw,
  48 of 80 are no-op templates). Standish gives the density of a 60-instruction
  organism as 300 bits, "many more samples than there are nanoseconds in the
  history of the universe". **Ray 1991 contains no run from random code.**
- **The language is designed for evolvability** (Ray: "special features
  incorporated to enhance its evolvability"; real machine codes "brittle").
- **Nothing measured exceeded the ancestor.** Standish's Table 1 (26 archetypes,
  one 6e9-instruction size-neutral run): ancestor 0080aaa has the highest C2,
  69.96 instructions = 350 bits, about 220 bits past the 130-bit blind-jump
  limit. Best archetype first seen after 100 M instructions: 63.84 (319 bits).
  His words: "no increase in organismal complexity was observed, although
  organism size did increase". **Limits:** C2 is "clearly an underestimate";
  results depend on his phenotype definition (pairwise ecological interaction);
  one run, "not an especially lengthy" one, and he allows that complexity may
  take longer to accumulate. A floor under one definition, not a law.
- **What emerged, and what it was.** Parasites, immunity, hyper-parasites,
  sociality and cheaters did evolve (Ray). The first parasite came from one
  bit-flip that made a creature compute its size as 45 and so lose its copy
  procedure, i.e. loss and re-use of existing code, not a new function.
- **Critics' limits on Tierra as a model** (Taylor, Rennard; secondary, they
  agree with each other and with Standish): runs reach stasis; organisms copy
  themselves "out of thin air" with no conserved matter; the interactions
  possible are those the language enables. They are criticisms of Tierra as a
  model of life, not tests of the project's argument.
- **Not examined, and the natural next item:** systems that DO start from random
  programs. Seen only in search summaries `[summary]`, none opened: Aguera y
  Arcas et al. 2024, "Computational Life" (arXiv 2406.19108); a 2026 arXiv paper
  on a digital primordial soup (2607.09211); Pargellis's Amoeba-II (named by
  Rennard as built to test spontaneous emergence of replicators); Nitash et al.
  2017 (Adami lab; one search summary gives six replicators of length 8 in a
  billion random Avida sequences). These bear on the project's origin question
  directly and could cut either way.

**Thread 7 slice 13: Computational Life audited (2026-12-20).**
`kaxis/computational_life.py`, 14 tests (kaxis now 103). Agüera y Arcas et al.,
arXiv 2406.19108 v2 (2 Aug 2024), **PREPRINT; no journal version found.** Read
in full at source, plus the authors' public code (`main.cc`,
`common_language.h`, via the GitHub API). The only critiques found are two blog
posts, one written with an AI assistant, seen in search summaries only
`[summary]`; one says BFF was engineered to make replicators prevalent, which
my own reading of the paper supports in the specific form below. Not used as
evidence.
- **What was measured.** Random 64-byte programs, 131,072 tapes; each epoch
  pairs them, concatenates, runs, returns both halves. No ancestor, no fitness
  function. About 40% of 1000 runs show a replicator takeover within 16k epochs;
  about 60% do not. Without background mutation, about the same frequency. 3 of
  1000 transitions in 128 epochs vs 22% when one replicator was seeded, so the
  transitions are not initial luck.
- **It is not a blind jump, and the 130-bit limit is the wrong bound here.**
  The code runs `num_programs / 2` pairs per epoch: 16k epochs is about 1.07e9
  executions, 30 bits of blind search. The replicator the authors print
  (Figure 4) is 16 exact instructions, 128 bits, with about 2e-32 expected
  copies in the initial soup. Chance cannot pay for it; the authors show a
  staged cascade through self-modification. **This is a result against the
  simple form of my own argument:** where heritable partial copying exists a
  ratchet exists, and what has to be measured is what supplies it. I should not
  apply the blind-jump limit to systems with a copy primitive.
- **What supplies it: the language.** BFF was written by the authors from
  Brainfuck "replacing input and output streams with operations to copy from one
  head to another", code and data on one tape; 10 of 256 byte values are
  instructions. Their Forth variant "admits a trivial one-byte
  self-replicator" and they "didn't find an instruction set that works"
  in both settings. A copy primitive is the analogue of a polymerase handed to
  the experiment.
- **Where the machinery was not handed in, nothing emerged.** SUBLEQ: smallest
  hand-written replicator 60 bytes (480 bits); RSUBLEQ4: 25 bytes (200 bits);
  neither emerged "even following billions of executions". Authors: length
  "plays a critical role". Hand-written lengths are upper bounds, three
  languages are too few for a law.
- **Net for the origin question.** The first measured case in this audit of a
  replicator arising from random code with no ancestor and no reward. It cannot
  be priced by the blind-jump limit, and the cost it does have sits in the
  language design. It does not show a replicator arising in chemistry, where
  nobody supplied a copy instruction.
- **Not done / next.** The Avida replicator-density result (Nitash et al. 2017,
  Phil Trans R Soc A, PMC5686406; search summary only: six replicators of length
  8 in a billion random sequences) is a measured rarity and should be read at
  source; so should the 2026 digital-primordial-soup paper (arXiv 2607.09211,
  summary only). Whether the BFF ratchet's first step can be identified (the
  paper's "pre-replicator" loop) and its bit cost measured by re-running the
  authors' code is open and would be a real experiment.

**Thread 7 slice 14: Nitash et al. 2017 audited (2026-12-20).**
`kaxis/avida_origin.py`, 16 tests (kaxis now 119). "Origin of life in a digital
microcosm", Phil Trans R Soc A 2017 (peer reviewed). **Read as the authors' arXiv
v1 (1701.03993, 15 Jan 2017)**; the journal version's full text was not
retrievable (PMC returned the abstract record only), so differences are
unchecked. No critique found or read.
- **Measured, exhaustive, not sampled:** all 26^8 = 208,827,064,576 genomes of
  the minimum replicator length in Avida were run; **914 replicate** (none at
  length 7). Density 4.4e-9 = 5.91 mers = **27.8 bits**; the earlier sampled
  estimate (6 per 1e9) gives 27.3 bits. This is the only exhaustive replicator
  count in the audit.
- **The machinery was in the instruction set.** The paper: "every single
  replicator contained at least the three instructions required for
  replication" (h-alloc, h-copy, h-divide). My derivation by inclusion-exclusion
  (flagged as mine): a random 8-genome holds all three with probability 1.43%
  (6.1 bits); arranging them is the other 21.6 bits.
- **The price depends on the substrate.** Density: Avida L=8 27.8 bits;
  Tierra's ancestor about 350 (Standish, a floor). Exact cost of one chosen
  replicator: Forth 8, BFF printed 128, RSUBLEQ4 200, SUBLEQ 480 bits. Two
  kinds of number, kept apart in the module. "The price of a replicator" has no
  value outside a stated substrate.
- **Checked the paper's own numbers:** all recompute (5.9 and 5.81 mers; the
  15-instruction search is 53,000 years at 1e9/s vs "about 50,000"). One
  inconsistency: the Discussion prints "≈ 2.8 × 10^11" genomes where the
  Methods and arithmetic give 2.09 × 10^11 (typo, no effect on results).
- **The authors' own caveat:** "running the risk of ignoring a fundamental
  aspect of biochemistry". They also find which replicator arises first
  constrains later evolution in Avida.
- **What it does not show:** a replicator's price in chemistry, where no one
  supplied alloc, copy and divide. The usual 15-instruction ancestor is not
  priced here; the paper cites earlier work.
- **Net for the audit (slices 12-14, the three origin-from-code systems):**
  Tierra hands in an ancestor (about 350 bits); Computational Life hands in a
  copy primitive and gets a ratchet (not a blind jump); Avida hands in
  alloc/copy/divide and the exhaustive price is 27.8 bits. In every one the
  low price comes from machinery in the instruction set. Open: whether any
  system has a replicator arise where copying itself must be built from
  non-copying parts; the 2026 digital-primordial-soup paper (arXiv 2607.09211,
  summary only) is the unread candidate.

### Thread 7 slice 15: digital primordial soup (Cicala et al., arXiv 2607.09211 v2) audited (2026-12-20)

Preprint (Google, 2 Sep 2026); no journal version or critique found. Read in full
(main text, Methods, start of supplement); Fig 2D read by eye. Code: `kaxis/digital_soup.py`.
- Origin half = Computational Life again on a designed CPU (Z80): concatenate two
  tapes, run, the other half survives (the designed reproduction channel).
- First replicator ("Load-Push", constant-load + PUSH, takes over ~1e2 epochs) needs no
  COPY instruction, but needs a designed store, and the harness sets the stack pointer
  (0xFF, wraps into the partner half). Closest so far to copying built from
  non-copying parts; still not a test of it.
- Compact replicator = designed block copy (LDIR). The control removed LDIR/LDI/LDDR
  and LDD (same family) appeared: substitution inside the supplied family only.
- Task part = DESIGNED fitness (3-input polynomial test, p 0.3 -> 1.0). Origin does
  not depend on it (removing tasks "slowed but did not prevent" the transition).
  "Emergent curriculum" uses 32 experimenter-chosen nested tasks and tuned mixing
  (0.05); whether stepping stones exist in an unchosen task family is untested (mine).
- Hard-wired copying solves MORE tasks (quadratic >96% vs ~50-60%).
- No price reported. My bounds (floors): <= 24.6 bits of interactions to Load-Push
  takeover; exact LDIR string 32 bits, LDD 88, Load-Push motif 16.
- Net, slices 12-15: five systems, all with the copying (or a store aimed at the
  neighbour) in the instruction set or harness. Still open: any system pricing
  copying built in chemistry; Pargellis Amoeba-II unread.

### Gradient audit, one table (slices 9-15, 2026-12-20)

**Limits statement (read before the table).** None of these systems represents
biology, and their authors say so (Nitash 2017: the approach runs "the risk of
ignoring a fundamental aspect of biochemistry"). Their replicators are 8 to 80
instructions or 16 to 32 bytes; copying, or a store aimed at the neighbour, is
supplied by the instruction set or harness; there is no chemistry, concentration,
degradation, boundary or dividing cell; copying fidelity is a rule, not something
priced; fitness tests are designed. They are existence proofs of one narrow point:
IF copying and a replicate-into-the-neighbour rule are supplied, replicators can arise
from random code by staged accumulation. They say nothing about whether chemistry
supplies those pieces, and reading "replicators emerged from noise" as a result about
life overreaches. The same test applies to our own work (6 of 8 landscapes are
proxies; the 130-bit blind-jump limit is a model). The unmeasured gap is whether the
first steps in chemistry get this help for free. I have not put biological sizes
beside these numbers because none has been checked against a source here.

"Designed" means supplied by the experimenter or the instruction set. "Measured"
means counted or run, not assumed. Every number is from the slice named; none is new.

| Slice | System | What is measured | What is designed | What it prices | What it does not show |
|---|---|---|---|---|---|
| 9 | Avida, Lenski 2003 (Nature) | 23 of 50 reward-all runs evolved EQU; 0 of 50 reward-only-EQU (more genotypes tested, 2.15e7 vs 1.22e7) | The reward table pays at all five NAND levels | The schedule holds 103 of 165 bits (63%); EQU's own problem is 61 bits | 0/50 is a floor (rule of three: p < 0.058); at large budgets the no-gradient arm builds too |
| 10 | Avida, our sweep | All 16 reward schedules; flatness 0% to 200% | The schedule space | One omitted reward ~3x cost; 1% advantage per stage already 4.5x; sparsest 40x+ | Kills "rewards too generous". The gradient's value rests on its existence, not its steepness |
| 11 | Our 8 landscapes | Provenance of each fitness source | Avida table (DESIGNED, 1 of 8) | 2 of 8 REPRODUCTIVE, 6 of 8 PROXY | Counts against our slice 7: "binds tighter" to "more offspring" is the reader's step. No class applies before reproduction exists |
| 12 | Tierra, Ray 1991; Standish 2002 | One 6e9-instruction size-neutral run: no archetype exceeded the ancestor | 80-instruction ancestor hand-written; reaper and slicer rules; instruction set built for evolvability | Ancestor ~350 bits (floor, density type), ~220 bits past the 130-bit limit | Ray 1991 has no random-start run. A single run, one phenotype definition |
| 13 | Computational Life, 2024 (preprint) | Replicators from random tapes in ~40% of 16k-epoch runs | Copy primitive, code and data on one tape, pair-execute rule | BFF printed replicator 128 bits exact; Forth 8; RSUBLEQ4 200 and SUBLEQ 480 did not emerge | AGAINST the simple blind-jump framing: 128 bits in 1.07e9 executions (30 bits) is a ratchet, so the 130-bit limit is the wrong bound where partial copying is heritable |
| 14 | Avida census, Nitash 2017 (peer reviewed; arXiv v1 read) | ALL 26^8 genomes: 914 replicate | allocate, copy, divide are single instructions; every replicator held all three | Density 27.8 bits (naming one: 37.6) = 6.1 holding the three + 21.6 arranging (my split) | No chemistry. The journal version's differences unchecked |
| 15 | Z80 soup, Cicala 2026 (preprint) | Replicators from random tapes in ~1e2 epochs; 100-seed means | Store instruction, stack pointer set into the partner half, later LDIR block copy; the polynomial task test (DESIGNED) | Floors: <= 24.6 bits of interactions; exact LDIR 32 bits, LDD 88 | Control removed LDIR/LDI/LDDR, LDD (same family) appeared. Tasks not needed for the origin. Fig 2D read by eye |

**What the table supports.**
1. In every system, the low price of a replicator comes from machinery in the
   instruction set or the harness: an ancestor (Tierra), a copy primitive
   (Computational Life), alloc/copy/divide (Avida), a store aimed at the partner and a
   block copy (Z80). None shows copying built from non-copying parts, and none prices
   chemistry.
2. The price of "a replicator" has no value outside a stated substrate: 8 bits to
   480 bits exact, 27.8 to ~350 bits density, across languages. The two kinds of
   number are not interchangeable.
3. Designed reward structure carries most of the information in the one place it was
   measured (103 of 165 bits, slice 9), and that result is robust to how steep or
   how complete the schedule is (slice 10).

**What the table counts AGAINST our position, stated plainly.**
1. Where a copy primitive exists, replicators arise from random code by staged
   accumulation in about 1e2 to 1e4 epochs, far below the 130-bit limit. The
   blind-jump bound must not be applied to such systems (slice 13, confirmed by
   slice 15).
2. A 1% advantage per stage already cuts the cost 4.5x (slice 10), so a gradient need
   not be steep or dense to matter.
3. Slice 15 shows a first replicator built from a constant-load and a store, neither
   of which is a copy instruction. It rests on a designed store and a harness-set
   stack pointer, but a copying behaviour was assembled from parts that do not
   copy by name. Whether chemistry offers an analogue is untested.

**Cross-cutting limits.** Digital systems are not biology and their authors say so
(Nitash: "running the risk of ignoring a fundamental aspect of biochemistry").
Slices 13 and 15 are preprints; slices 12 and 14 critiques are not found or not read.
Our own landscapes are 6 of 8 proxies (slice 11).

**Still open from this audit.** Any system where copying must be built from
non-copying parts under chemistry-like rules; Pargellis's Amoeba-II (unread); the
first step of the BFF ratchet, measurable by re-running the authors' code; a journal
version or critique of Computational Life and of the 2026 soup paper.

### Thread 7 slice 16: Computational Life re-run with the authors' code (2026-12-20)

`kaxis/bff_rerun.py` (17 tests) and `kaxis/bff_rerun_tools/` (build script, two disclosed
changes to the authors' code: std::thread for OpenMP, brotli stubbed; analysis tool).
BFF with heads, their defaults, 5 seeds, plus two traced first replicators. Small samples.
- 4 of 5 seeds took off by epoch 5089 (513, 4817, 4865, 5089 = 2^25.0 to 2^28.3 pair
  executions); seed 5 had none through 13,000 epochs. The paper reports 40% within 16k
  epochs; P(>=4 of 5 | 40%) = 0.087, a tension, not a refutation. Criteria and step
  limit differ (theirs: compressed size; mine: their replicator count; code default
  run_steps 32768, my pair evaluations 8192).
- The authors' own "self-replicator" threshold is a score of 5 of 64 (kSelfrepThreshold).
- No graded series: in seed 3 no tape scored above 1 in 10 checkpoints up to epoch 481,
  then two scored 43; in seed 1 none above 1 until one scored 61.
- Both first replicators were completed by ANOTHER PROGRAM EXECUTING. Seed 3: 46-byte
  body written in one interaction by two tapes that each score 0. Seed 1: the slot
  gathered critical bytes over ~50 epochs (3, 4, 5 of 6), the last one by a single
  partner's execution.
- Exact specification (every byte x 255, approximate): seed 3 56.4 bits, seed 1 49.5,
  above the executions that found them (2^25.0, 2^28.2). Implied blind-sampling
  multiplicity 2^21 to 2^31 (the Avida-census identity); the cheaper reading is that
  execution writes structure.
- 3e8 random pairs: random initial soup 0 replicators; seed-3 soup at epoch 494: 1 weak
  (score 11). The evolved soup is NOT shown to beat random draws; both are ~1 in 3e8.
- Net for slice 13: the 130-bit limit is the wrong bound here (confirmed), and the
  "ratchet" is not partial copying: it is programs that write into each other's tapes,
  which the harness (join two tapes, execute) provides. Seed 3 is a one-step assembly,
  seed 1 a staged one. Open: which precursor commands do the writing; more seeds; the
  paper-vs-here frequency; whether a different executor (no cross-tape writes) removes it.

### Thread 7 slice 17: control, partner tape read-only (2026-12-21)

`kaxis/bff_readonly.py` (18 tests), `kaxis/bff_rerun_tools/readonly_partner.patch` and
`build.sh` (builds `main_ro`; a rebuild reproduced the control log exactly). One block
added to the authors' MutateAndRunPrograms: after the first tape runs, the second half
is restored. Reads of the partner, writes to its own half and mutation are unchanged;
the authors' CheckSelfRep still applies the FULL rule, so it counts latent replicators.
- Normal rule: 4 of 5 seeds reached 1,000 replicators (epochs 529-5137, peaks 2,109 to
  9,545). Control: 0 of 5 in 17,153 to 19,713 epochs (2^30.1 to 2^30.3 executions),
  peaks 11 to 154. One-sided exact p = 5/210 = 0.024.
- Control seed 1 drifted from ~30 to 154 and crossed 100 at epoch 14,609: gradual, not
  the normal rule's 35 to 411 in 16 epochs. Not a clean null.
- Not a pure 2x slowdown (control updates half the tapes per pair): seeds 2-5 ran 1.9x
  past where a 2x slowdown puts the latest normal takeoff (10,178). 4x not excluded for
  seeds 1 and 4.
- Tandem-repeat tapes (shift 8/16/32 match >90%, my crude measure): 2 in the random soup,
  73 to 766 per 131,072 in the control at epoch 4096, 57-81 in normal seed 1 before
  takeoff. Within-tape copying loops form without any partner write; what the control
  removes is the spread.
- Reading: in BFF the takeoff depends on the harness letting a running program leave its
  write in another tape (the join-run-split rule), not on the language alone. Limits: one
  language, 5 seeds per arm, trajectories not paired with slice 16, the first program can
  still copy the partner INTO itself (so some spread remains possible), full-rule test on
  evolved tapes. It says nothing about chemistry.
- Open: an arm where programs cannot even read the partner is trivial (no interaction);
  a half-write variant (writes persist only up to N bytes); longer runs for seeds 1 and 4;
  more seeds; which commands do the spreading.

### Thread 7 slice 18: partial writes into the partner (2026-12-21)

`kaxis/bff_partial.py` (7 tests), `bff_rerun_tools/partial_write.patch`, `build.sh`.
Writes into the partner persist for its first N bytes only (N = 64 reproduced the normal
log exactly). Takeoff = 1,000+ latent replicators by the authors' test.

| N | takeoffs of 5 | epochs exposed | rate per epoch (95% interval) |
| --- | --- | --- | --- |
| 0 | 0 | 95,397 | below 3.9e-05 |
| 16 | 0 | 50,005 | below 7.4e-05 |
| 32 | 2 | 38,149 | 5.2e-05 (6.3e-06 to 1.9e-04) |
| 48 | 5 | 11,493 | 4.4e-04 (1.4e-04 to 1.0e-03) |
| 64 | 4 | 29,877 | 1.3e-04 (3.6e-05 to 3.4e-04) |

- Exact one-sided trend p = 7.6e-05. 48 vs 64 cannot be separated with 5 seeds.
- Limits: one language, 5 seeds per arm, constant-rate model, N fixes where writes land
  as well as how many. No chemistry.
- Next: the interface-cost question, as arithmetic on the already recorded counts.

### 5 update: several bindings at once, as arithmetic (2026-12-21)

`bitrate/interfacecount.py` (6 tests), on the recorded PANCS-Binder counts (preprint).
- Joint cost: if nothing is useful until all are present, at most 6 / 4 / 3 bindings fit
  in 130 bits (19.9, 26.6, 33.2 bits each).
- Coverage: chance all k targets are among those hit at 1e10 variants: k=1 0.56, k=6 0.032
  (0.0098-0.081), k=24 1.0e-6 (9.3e-9 to 4.3e-5).
- Counts against our position: any ONE binding here is far inside the limit; the small
  numbers come only from requiring many together.
- Not a probability that a machine evolves: independence assumed, targets are not machine
  parts, "no hit" is for this scaffold and budget, fold and readout supplied. Whether
  useful intermediates exist is still the open question.

### 5 update: fits at a real cell's scale (2026-12-21)

User's point: parts must fit a specific partner, at a realistic scale, not toys.
`bitrate/scale.py` (7 tests).
- Scale, read in the paper's text: Kuehner 2009 (Science 326:1235), M. pneumoniae, 62
  homomultimeric + 116 heteromultimeric soluble complexes; "some 200 molecular machines".
  Floor of 178 specific fits. No reanalysis of the screen found (one web search).
  Membrane proteins not screened; modern reduced parasite.
- No useful intermediates: 3,542 / 4,735 / 5,910 bits (19.9 / 26.6 / 33.2 per fit), against
  130.
- With intermediates: at most 6 / 4 / 3 fits may have to appear together, and going from
  23 to 178 fits adds only ~3 bits. Scale alone does not make it impossible; the absence of
  intermediates would. That absence is what has to be shown.
- "Fit perfectly" is not yet measured: the densities are for binding a chosen target with
  fold supplied; ParD3 data show many variants satisfy one fit; the cost of NOT binding
  wrong partners and of exact geometry is unmeasured.
- Next candidate: per complex, how many fits one part needs at once (hubs), from measured
  structures; that is a direct lower estimate of the required group size, subject to
  whether partial complexes work.

### 5 update: the rotor test on the ribosome (2026-12-21)

`bitrate/ribosome.py` (7 tests), `bitrate/ribosome_tools/contacts.py`,
`bitrate/data/ribosome_7k00_contacts.json` (derived from PDB 7K00).
- Partners per ribosomal protein (4 A, >=10 atom pairs): median 2, max 6; max 6 at every
  threshold tried (4 at >=30 pairs). NOT a barrier by neighbour count against the 3-6 group
  limit. This came out against the hypothesis.
- 16S touches 22 proteins, 23S touches 29: the RNAs are the hubs. Their own sequence and
  shape are not priced by any of this.
- Removal: 22 of 54 protein genes individually deletable in E. coli (Shoji 2011, J Mol Biol
  413:751, read in full); 22 nonessential in B. subtilis (Akanuma 2012, abstract only);
  L28 and S13 deletions reported elsewhere, per Shoji, not reproduced by them. 32 remain.
- Deletable proteins have fewer partners (2.25 vs 2.86, one-sided p = 0.056, not below 0.05).
- Open: stacked multiple deletions (none found in one search); rRNA-only activity claims
  and their critics (not read); 30S reconstitution omission experiments (not read);
  L1, L10, L7/12, L11, S1 missing from the structure; the flagellar motor.
- Next candidate: what it would take to specify the rRNA, from measured tolerance data.

### 5 update: the copier is written in what it copies (2026-12-21)

User's point: the DNA replication machine and the topology enzyme must both be encoded in
the DNA they copy, and are needed for division and more. `bitrate/replication.py` (8 tests).
- Read: Hutchison 2016 text and Table 1 (genes kept: DNA replication 16, topology 5, repair
  6, metabolism 3, segregation 3, cell division 1 = 34; gene expression 195; the paper also
  says 36 elsewhere, its own inconsistency). Gianni 2026 QT45 (author manuscript, via a
  saved PDF; PNAS 2026 fidelity paper blocked, NOT read). Wang 1979 and Leipe 1999 and
  Forterre 2009: abstracts only.
- 229 of 473 genes (48%) are the two groups that each need the other.
- Linking number of 531 kbp: ~51,058 turns (10.4 bp/turn).
- Fidelity: QT45 94.1%; textbook Eigen bound for 34 average genes (~38 kbp, average gene
  length includes non-coding DNA) needs error below 1.8e-5 (advantage 2), so measured is
  ~3,200x too high (~1,000x at advantage 10); error-free copy chance 10^-1,008. For 45 nt
  the gap is only 1-4x.
- Leipe 1999 (abstract): replicative polymerases and primases are non-homologous between
  bacteria and archaea/eukaryotes; Forterre 2009 (abstract): topoisomerases differ among
  the domains' ancestors. Both say there was no single ancestral machine in the modern form;
  neither measures a first one. Not read beyond abstracts; critics not read.
- Counts against our position: the bound is a textbook approximation; the 45-nt copier
  is within 1-4x; a first copier need not be 38 kb.
- Open: what the smallest copier plus a smallest genome it can copy looks like (the
  stepwise route from a 45-nt copier); measured error rates of simpler copiers.

### 5 update: simpler copiers, measured, and the relaxed threshold (2026-12-21)

Added to `bitrate/replication.py` (11 tests). Read in the papers' text: NAR 2021 (PMC8053118,
deep-sequenced random templates, overall mismatch 11%); Leu 2012 JACS (PMC3557965: after a
mismatch the next incorporation is another error 54-75% of the time, extension 10-100x slower;
its "7-26% per base" is a citation of earlier work). Abstract only: Kun, Santos, Szathmary
2005 Nat Genet 37:1008 (fidelity 0.999 per digit gives a phenotypic threshold "well above 7,000
nucleotides"; "an order of magnitude of improvement" needed in polymerase ribozymes).
- Error per nucleotide: nonenzymatic 0.11, QT45 0.059, Kun's target 0.001.
- COUNTS AGAINST US: Kun's relaxed threshold is at least ~10x the plain bound; applying it,
  34 average genes at QT45 accuracy is still ~320x too high (was ~3,200x), and a 45-nt copier
  is already inside the relaxed limit.
- `[summary]` only, NOT used: Szilagyi 2014 threshold values (0.033/0.053, 0.042/0.144), Wilke
  2005 (lethal mutations), Paczko 2024 (parabolic growth). Their critiques of Kun not read.
- Search found no measured error rate for any DNA-genome copier simpler than a modern
  polymerase with proofreading; no self-sustaining ribozyme replicator reported.
- Open: Kun full paper and its critics; Szilagyi 2014 values from the paper; what a stepwise
  route from 0.059 to ~0.001 looks like (pyrophosphate repair paper 2026 blocked).

### 5 update 2: Kun 2005 read in full; a correction to the entry above (2026-12-22)

Full text of Kun, Santos, Szathmary 2005 read (4 pp; author-site PDF copy). CORRECTION: the
entry above and my message said the ~10x came from RNA tolerating neutral mutations. It does
not. Their equation 2, L = -ln(s)/ln(q + l - q*l), has x1.28 from neutrality (l = 0.22, 0.26)
and x8.5 from s = 351 (ln 351 = 5.9 vs ln 2 = 0.69). `replication.py` now implements their
equation (reproduces 7,000-8,000 nt at 0.999 and their ~250 nt at 0.97) and splits the gain.
34 average genes at QT45 accuracy: ~300x too high by their equation; 45-nt QT45 inside (0.38x).
- What their s and l rest on: 183 mutants (83 of 144 sites, Neurospora VS) and 142 mutants (39 of
  50 sites, hairpin), landscape assumed multiplicative, built by an algorithm plus assumed values
  where data were missing; s back-calculated from their own simulated thresholds (5.76, 5.96);
  ribozyme activity used as a PROXY for organism fitness; both are natural ribozymes (starting
  point taken for granted); "nobody has yet seen or constructed a functional riboorganism";
  applying to the polymerase ribozyme is "an admitted leap"; they say their estimates "slightly
  conservative" (epistasis ignored). Sets s fixed as length grows: not tested.
- The numbers in the earlier `[summary]` note for "Szilagyi 2014" (0.033/0.053, 0.042/0.144)
  are Kun's own Fig. 2 values (VS 0.0533, hairpin 0.144, Mount Fuji 0.033-0.038, Fisher 0.014/
  0.042): the search summary mis-attributed them. Still not used from any other source.
- Search found no direct critique or reply to Kun 2005 (none in Matters Arising found). Related,
  not read: Hubai and Kun 2016 J Theor Biol (PDF obtained, see below), PNAS 2024 ribozyme paper.
- Open: Hubai-Kun 2016 text; the critics via the 55 PubMed papers citing Kun 2005; whether s
  stays ~350 as L grows to 38 kb.

### 5 update 3: the best directed-evolution copier, read (2026-12-22)

Attwater, Wochner, Holliger 2013 Nat Chem 5:1011 (author manuscript PMC3920166, read in text).
Wochner 2011 Science 332:209 is abstract only (up to 95 nt; no fidelity figure used).
- tC9Y: 202 nt; copies up to 206 nt (60 h at 17 C; 63 nt in 16 h); fidelity 97.4% (Illumina,
  1.17e5 positions), error 0.026 per nt. Added to `replication.py` (334 bitrate tests OK).
- Against Kun's equation it is inside the limit for its own length (0.71x); against the plain
  bound (s=2) 7.6x outside. One average gene (1,123 bp) 3.9x too inaccurate; 34 genes as one string
  132x. It still would need a copy of itself to be made: not shown (not a self-replicator).
- Conditions that carry the number: "favourable" repeat template with a tethering sequence;
  templates must be low in secondary structure and G with dinucleotide bias ("strong sequence
  dependence ... remains an obstacle to self-replication"); 200 mM Mg2+; ribozyme derived by
  in-vitro selection from an R18 polymerase that came from a ligase ribozyme (starting point and
  selection by the experimenters: provenance DESIGNED/PROXY). Authors: "formidable challenges
  ahead in the development of an RNA replicase".
- Open: critics of that line of work (Comment in Nat Chem 5:987, not read); Wochner 2011 full text.

### 5 update 4: fraction of random templates tC9Y can copy: NOT obtainable (2026-12-22)

Asked for: fraction of random 50-nt templates that tC9Y copies. Result: not measured in
Attwater 2013 main text, and I could not get its supplement.
- The 4 of 5 (A50, B50, D50, E50 extended to full length, C50 not) is of templates drawn from
  a pool already put through FOUR ROUNDS of in-ice selection for being copyable by this
  polymerase (selection used the ss C19 tag). It says nothing about random sequences. The
  paper itself refers to "the many RNA sequences that are poor templates".
- Only qualitative rules are in the text: low stable secondary structure (mfold), G reduced and
  C increased, dinucleotides lacking C (except UU) under-represented, 95 selected sequences
  analysed. No pre-selection hit rate, no enrichment factor in the main text.
- Supplement (NIHMS56273-supplement-supdata.pdf: Table S2 fidelities, Table S3 sequences, Fig. S8)
  sits behind a proof-of-work download gate on PMC; Europe PMC says the article is not open
  access. NOT circumvented. Could be obtained by the user in a browser (PMC3920166) or from the
  journal page.
- Nothing from memory used for a hit rate; no estimate made (any would rest on invented
  parameters).
- Open: user fetches the supplement (Table S3: the 95 sequences) -> compute composition and
  dinucleotide information vs random as a lower bound on the constraint, labelled as mine and as
  post-selection (not a hit rate); or find a paper that measures template copyability on
  unselected random sequences.

### 5 update 5: search for template copyability on random sequences (2026-12-22)

Two web searches, then text read of the candidates (PMC XML). RESULT: no paper found that
measures what fraction of random templates a polymerase ribozyme can copy.
- QT45 (Gianni 2026, read again): templates tested were a 24-nt mixed (8 of 16 triplet
  junctions), stem-loops (4/6/8 bp), a 33-nt hammerhead (yield 1.88% with 11 defined triplets,
  0.39% with all 64 random triplets, 65 days) and its own complement. A designed handful, not a
  random survey.
- COUNTS AGAINST US (in the paper I had already read, missed earlier): authors estimate the
  abundance of QT folds in random pools as 9.5e-17 = 53.2 bits (Supplementary Text with the
  calculation NOT read; an estimate from their fitness landscape, theirs not mine), and isolated
  three polymerase motifs from ~1.2e13 sequences, i.e. an abundance of any such motif of at
  least ~2.5e-13 = at most 41.9 bits (my arithmetic, assumes all three were in the starting pool;
  the clones were then mutagenised 24% per base and re-selected). Both far below the 130-bit
  limit. What it is the abundance OF: a ribozyme doing triplet ligation under the lab's chosen
  conditions (eutectic ice, supplied triphosphorylated triplets), selected by the experimenters.
- Duzdevich et al. 2024 NAR (Szostak lab, PMC11662926, text read): the closest measurement of
  copying random templates, but NONENZYMATIC and with a designed mixture. Without the random
  oligo mix 11 of 64 trimers are not represented in products and the spread is 854x; with
  oligo mix and methyl isocyanide activation all 64 appear, spread 19x, incorrect incorporations
  0.063, 20-23% of primers extended per round (>69% after 6 cycles). Authors: the sequencing
  hairpin "is not in itself a realistic template". Made with synthesised, purified, activated
  reagents and methyl isocyanide that the authors synthesised (the paper calls the activation chemistry prebiotically plausible; not assessed here).
- Not read: Attwater 2025 Nat Chem triplet substrates (random pools under open-ended
  replication; UCL PDF listed in search); Supplementary Text of QT45; Lawrence and Bartel 2005
  (PMC1370801, abstract-size only in PMC); eLife 71557.
- Open: Supplementary Text of QT45 on the 9.5e-17 calculation; Attwater 2025.

### 5 update 6: Attwater 2025 read (2026-12-23); QT45 supplement download pending

Attwater et al. 2025 Nat Chem (doi 10.1038/s41557-025-01830-y), accepted manuscript read in
text (UCL repository PDF). CORRECTS the picture "no closed copy cycle": a replication cycle WAS
closed, by the experimenters.
- What it did: HCl acidification, 80 C, KOH neutralisation, addition of ribozyme and triplets,
  flash-freeze, 24-48 h at -7 C, repeat; serial dilution into fresh ribozyme + substrate mix
  every 4th cycle (K+ and Cl- build up). Catalyst: in-vitro-evolved 5TU/t1 heterodimer
  (triplet polymerase ribozyme), all 64 triplets supplied, GC-rich templates (AU-rich ones fail:
  triplets cannot beat reannealing at 40% GC; 50% GC mixed).
- Numbers: per-cycle growth 1.2-1.38 on short duplexes; a 14-nt duplex plateaued at 3.5x and 7x;
  30-nt AD duplex 9x and 31x over 21 cycles after correcting for dilution; random N17 library:
  emergent short products (+8, +11, +14 nt) amplified up to 60,000x (with dilution) at
  1.27-1.37 per cycle; unseeded N20 pool run 73 cycles gave products 6-60 nt, 25-75% with
  homology to the ribozyme, 5-20% with none, ~95% unique.
- Self-copying: the ribozyme copied a 29-nt fragment (gamma) of its own catalytic subunit
  (subunit at least ~140 nt by figure positions; so at most ~21% of one subunit; t1 subunit
  also needed), 'fragmentary and distributive', with recombinant and partly homologous products.
  Degraded ribozyme fragments served as templates; unseeded reactions also made gamma strands
  (the ribozyme itself templated). No per-nucleotide error rate in the main text.
- Provenance (user's standing concerns): DESIGNED -- imposed pH/temperature/dilution schedule
  run by the experimenters (the user's rejection of environmental gradients as an information
  path applies; here the cycling is hand-run); catalyst engineered in vitro; triphosphorylated
  triplets supplied; fresh catalyst supplied at each dilution. Authors call the primer-free pool
  work 'unguided exploration' of sequence space by the ribozyme; their own words.
- COUNTS AGAINST US: a ribozyme-driven exponential copy cycle exists, including partial copying of
  itself, at 1.2-1.38 per cycle; products with no designed relation to the primer sites persist.
- Not read: Supplementary Methods/Figures of this paper; QT45 Supplementary Text (download from
  Europe PMC is slow and was cut off at 310 KB twice; third attempt running in background).

### 5 update 7: QT45 Supplementary Text read (2026-12-23)

Supplement (Europe PMC supplementary-files API, 16 MB, third attempt completed) read in text.
- 9.5e-17 CHECKED: product, assuming independence, over 7 critical base pairs and 30 other
  positions of the fraction of single substitutions keeping >= 80% of wild-type activity
  (table now in `replication.py` as QT45_PAIRS / QT45_SINGLES; recomputed 9.51e-17 = 53.2 bits:
  16.4 bits from the pairs, 36.8 from the 30 single positions; 21 of the 30 constrained to 1-3 of
  4 bases). It is the abundance of the MATURED QT45 fold, not of any polymerase. The clones were
  mutagenised (24% per base) and re-selected on the way. Independence and single-substitution
  tolerance are the authors' assumptions. At 1.2e13 sequences the expected number of QT45 folds
  would be 1e-3, which the authors read as polymerase motifs being more abundant than this one fold.
- Authors' own caveats in the supplement: fitness values 'are proxies for replication rates ...
  not direct measures of self-replication fitness'; the selective superiority in a
  self-replication context is unknown.
- Their Fig. S32A (Eigen, both strands counted: 84 nt QT45, 402 nt tC9Y, 568 nt t5+1): needed
  master advantage s above 166 (QT45 at 94.1%), 1.1e4 (tC9Y at 97.7%), 2.6e6 (t5+1 at 97.4%);
  recomputed here 165, 11,545, 3.2e6 (the last differs 20% from theirs; their fidelity digits
  not given). Their model: <0.5% of a QT45 population is active variants at 92.6-94.1%
  fidelity, ~12% at 97.4%.
- REFINES my earlier numbers: a self-replicating QT45 must copy both strands (84 nt), not 45;
  at s=2 that is a 7x gap, not 4x; the authors' own requirement is s > 166 and they do not
  know whether such an advantage exists. Larger, more accurate copiers need far larger s
  (1e4 and 1e6), which is the trade-off the paper itself shows.
- Not read: the rest of the supplement (methods, Fig. S30 background full-length product with
  no triplets). 

### 5 update 8: the copier papers through the do-nothing test (2026-12-24)

The instrument was already here (`bitrate/PREBIOTIC_AUDIT.md`, White and Rimmer 2024) and none of
the seven copier papers from updates 1-7 had been through it. Now `bitrate/supplied.py` (11 tests,
bitrate 350 tests OK, pylint 10.00/10) plus a section in PREBIOTIC_AUDIT.md and bitrate/README.md.
- 30 interventions over the four experimental papers, each scored shown / cited / supplied:
  4 shown, 3 cited, 23 supplied. Per paper 60% (Duzdevich), 70% (Attwater 2025), 86% (Attwater
  2013), 88% (QT45) supplied - NOT used for anything, because the percentages depend on how I cut
  the rows. Not asserted in the tests either.
- THE FINDING, which survives re-cutting: catalyst and substrates 9 of 11 rows supplied; physical
  cycling 2 of 7. The ice, the freeze-thaw, the 80 C and the pH swing have natural candidates, most
  of them cited by the authors, and they carry no sequence information. This NARROWS our own
  objection: it does not land on the cycling, it lands on the evolved ribozyme and the purified
  triphosphorylated triplets.
- New facts read at source this slice (greps over the PDFs/XML already in the scratchpad): Attwater
  2025 "Although we had not set out to investigate prebiotic RNA replication scenarios, we note
  that our RNA replication strategy is general and robust over a range of temperature and pH values
  ... including flash-freezing, present in modern geothermal fields"; "the availability of specific
  RNA primers is unlikely in a prebiotic context"; reaction composition 0.1 M MgCl2, 50 mM Tris-HCl
  pH 8.3, 0.05% Tween-20, 100 nM each primer, 2.5 uM each triplet, 0.5 uM ribozyme; >12 uM per
  triplet for cooperative hairpin invasion. Attwater 2013: ice is "one of a range of heterogeneous
  prebiotic media (including aerosols, lipidic membranes and porous rock)"; 200 mM MgCl2, 50 mM
  Tris-HCl pH 8.3, MgSO4 substituted to enhance activity. Duzdevich 2024: HEPES and imidazoles from
  Sigma-Aldrich.
- COUNTS AGAINST US (three, all in the module docstring and the audit section): Attwater 2025 says
  the do-nothing test is not the question they set themselves, so a high supplied count is not a
  criticism of the work; the same paper concedes the primer point about the earlier experiments and
  then removes the primer (the field applying this criterion to itself, unprompted); Duzdevich
  published the missing control for their own helper mix.
- The two theory papers scored on a different axis (parameters, not reagents): 1 of 4 measured for
  each. Kun's s back-calculated from their own simulated landscape and held fixed as L grows;
  Hubai-Kun exclude mutation and write a fitness function peaking at a uniform gene mix.
- Open, and each would change rows: Supplementary Methods of Attwater 2025; rest of the QT45
  supplement (Fig. S30, background full-length product with no triplets); Nat Chem 5:987 comment.

### 1 update: the scaling ledger, counted against estimated (2026-12-24)

Prompted by the Scrabble analogy (a three-letter word by chance, not a book). `bitrate/scaling.py`
(11 tests; bitrate 361 tests OK, pylint 10.00/10) sorts every functional-information figure already
in `threshold.py` and `replication.py` by HOW it was obtained. Nothing new was read; no new estimate
was made.
- THE FINDING: method predicts which side of the 130-133 bit blind-search limit a figure falls on,
  with no exceptions either way. Counted-in-a-pool tops out at 42 bits (Gianni 2026's three
  polymerase motifs in 1.2e13; Keefe and Szostak's 37). Alignment and landscape methods reach 46-53.
  Everything above the line (176 Axe high, 209 Reidhaar-Olson/Sauer, 256 Axe low, 419 Tian and Best)
  is extrapolated, computed or secondary. NO measurement of any kind exists between 42 and 176 bits,
  and the whole dispute is inside that gap. A test asserts the split and fails if it is ever broken.
- COUNTS AGAINST US, and it is the reason the module exists: the argument CANNOT be about total
  information. budget.py's own numbers give cumulative selection ~1e12 bits over microbial history
  against 9.3e6 bits for a bacterial genome - a surplus of ~1e5. There is no shortage of draws over
  deep time. The claim has to be that no route gives partial credit at each step, which is a claim
  about landscape structure (experiment.py, ridge/, kaxis/), not about budget size.
- A chart of the ledger was drawn for the user (bars, bits, split by method).
- Open, and each would move a row: Taylor 2001 at source (currently secondary, and Axe's description
  implies it is not a fraction of random sequences at all); Tian and Best 2017 at source (range taken
  from Miller and Luskin); the Durston alignment critique; whether anyone has counted a frequency
  between 42 and 176 bits that this ledger has missed.

### 1 update 2: the 42-176 bit gap explained, Taylor 2001 corrected, and levels (2026-12-24)

Three results. `bitrate/levels.py` is new (8 tests); `scaling.py` patched (14 tests); bitrate 372
tests OK, pylint 10.00/10.

**(a) The gap is unreachable, not neglected.** Largest libraries anyone builds: ~1e13 protein
variants, ~1e14 DNA sequences [summary, from reviews]. That is a measurement ceiling of 47 bits.
Our largest counted figure is 42 bits. So nothing above ~42-47 bits has ever been counted because
NO EXPERIMENT CAN COUNT IT. Both Axe's extrapolations and the mainstream's "proteins are common"
claims are unmeasurable in the 42-176 bit range. `scaling.hole_is_unreachable()` asserts this.

**(b) Taylor 2001 CORRECTED in our own ledger.** PNAS returns 403; PMC58511 carries abstract only
(pmc-prop-open-access no). The abstract settles it: libraries were made "by replacing all secondary
structure units in a dimeric, helical bundle chorismate mutase with simple binary-patterned modules
based on a limited set of four polar and four nonpolar residues", with ">90% of the protein" from
eight amino acids, and the paper offers "a quantitative assessment of the number of sequences
compatible with a given fold". So Axe's description was RIGHT and our row was wrong: reclassified
from `secondary` to `patterned`, with a note. Authors' own premise, no number attached in the
abstract: "Given the extremely low incidence of enzymes in completely unbiased libraries".

**(c) Levels, prompted by the character-arc/plot sharpening.** Counted figures exist for five levels
and stop: transcription on 3.3 bits, random ORF with a phenotype ~16, interface to a target 20-33,
small-molecule binding 37, catalytic motif 42. Three levels have NO ASSAY: parts fitting together,
coordinated regulation, a system matching its environment.
- COUNTS AGAINST US, hard: Yona, Alm and Gore 2018 Nat Commun 9:1530 (PMC5906472) READ AT SOURCE.
  40 random 103-bp sequences in place of the lac promoter, selected by growth on lactose
  (REPRODUCTIVE provenance - rare in this repo). "10 +/- 5% were already active without any
  mutation (4/40)"; 57.5 +/- 8% activated by a single mutation inside the random sequence; evolved
  promoters reach WT expression; activating mutations increase similarity to -10 TATAAT / -35
  TTGACA; and "these stepwise mutations show no signs of epistasis, as their contribution to the
  expression level is largely additive". A measured, additive, graded path at the regulatory level.
- FOR US: the three levels the analogy is about are unmeasured, not measured-and-cheap. The reason
  is structural - every assay selects a one-step phenotype in an already-working cell, and a
  coordinated multi-part system yields no phenotype until assembled (the flagellum objection in
  experimental form). Neither side can measure there.
- Selection bias evidence: binderdensity.py's 96 targets had NO binder found for 42 of 96 in 1e10
  variants. Nearly half were already past the measurable range.
- `[summary]`, NOT read at source, recorded not relied on: Fuqua and Wagner 2026 Sci Adv 12(22)
  eaec2554 (17,129 random sequences, ~14.6% encode a promoter vs ~19.0% of 91,866 genomic; promoters
  emerge ~3x more readily from random than genomic DNA); MazF rescue ~2,000/1e8; antiphage
  ~4,500/1e8.
- Open: Fuqua and Wagner 2026 at source; the two random-ORF screens at source; Taylor 2001 full text
  (user could fetch the PDF; PNAS 403 here and PMC has no full text); whether any assay has ever
  been built for a multi-part function.

### 1 update 3: is there an assay for a multi-part function? (2026-12-24)

Answering the question left open by update 2. `bitrate/levels.py` extended (11 tests; bitrate 375
tests OK, pylint 10.00/10).
- ANSWER: one, and only for rewiring. Guet, Elowitz, Hsing and Leibler 2002 Science 296:1466 READ
  AT SOURCE (publisher PDF via the authors' institute; the web-fetch subagent could not extract the
  text, so the saved PDF was extracted locally with pypdf). A combinatorial library of gene networks
  in E. coli, logic behaviour read out. But: "composed of well-characterized genetic elements"
  (LacI, TetR, lambda CI and their promoters); only connectivity varied; 13 topologies among 30
  networks sequenced; "connectivity of a network does not uniquely determine its behavior";
  construction introduced up to three mutations and "in at least three cases, this altered the
  behavior of the networks". Authors' own evolutionary framing is REARRANGEMENT, not origination:
  changes "may be achieved in evolution by natural combinatorial mechanisms like transposition,
  recombination, or gene duplication". So the one multi-part assay presupposes its parts.
- WHY NO ORIGINATION ASSAY EXISTS, as arithmetic (MINE, from binderdensity.py's measured 20-33 bits
  per interface, assuming independence - not established): 2 simultaneous interfaces 40-66 bits,
  3 interfaces 60-100 bits, against a 47-bit library ceiling. Two is at the edge, three is past it.
  The assay cannot be built because its library cannot be built. `parts_beyond_measurement()`
  returns (2, 3) and a test pins it. This binds both sides equally.
- NOT USED: Hurt et al. 2003 PNAS 100:12271 is said in search results to state that randomising
  every contact of three zinc fingers would mean ">10^24 possible combinations". PMC carries the
  abstract only (PMC218748) and Europe PMC returned nothing; publisher refuses this setup. Marked
  `[summary]` and NOT relied on anywhere - the arithmetic above was derived from our own measured
  range instead, so no conclusion rests on it.
- Open: Hurt 2003 full text (user could fetch from PNAS); Fuqua and Wagner 2026 at source; the two
  random-ORF screens at source; whether any assay exists for coordinated regulation where the
  regulators themselves are random rather than given.

### 8. Does evolution build past adaptation? (`bitrate/devolve.py`, 2026-12-24)

New thread, opened by the user's claim that evolution "doesn't build anything beyond
noise/adaptation" (sharpening an earlier "it only tears down things"). 16 tests; bitrate 391
tests OK, pylint 10.00/10.
- THE TWO FORMS GET OPPOSITE VERDICTS, which is why the module exists.
  - DIRECTION form ("only tears down"): DOES NOT SURVIVE. Yona, Alm and Gore 2018 (already read
    at source for levels.py): 38 of 40 random 103-bp sequences evolved into working lac promoters
    by single additive steps, 4 of 40 active with no mutation at all. Construction from sequence
    that had no function. 3.3 bits, the only priced case of building in the ledger.
  - CEILING form ("nothing beyond adaptation"): SURVIVES, and is untested. Highest rung reached is
    a SINGLE new part. Zero cases of several new parts that only work together, and levels.py
    already showed the assay cannot be built (2 interfaces 40-66 bits, 3 interfaces 60-100,
    against a 47-bit ceiling). Unfalsified is not confirmed - stated in the module.
- BREAKAGE DOMINANCE IS REAL AND IS AN ARTEFACT, by the measuring authors' own control. Klim,
  Zielenkiewicz and Kaczanowski 2024, Sci Rep 14:7128, CC BY, READ AT SOURCE via PMC10965932.
  Meta-analysis of 65 short-term evolution experiments: nonsense rate exceeded missense rate in
  74% of cases; loss-of-function mutations "are almost exclusively adaptive in the majority of
  experiments". Their own yeast runs: dNonsense/dS = 4.96 non-mutator, 1.14 mutator.
  - THE CONTROL, and the most important number in this thread: yeast lab isolates in a relatively
    constant environment show the nonsense rate about TEN TIMES LOWER than missense, and the
    authors conclude "there are very strong selection constraints preserving gene content".
  - So loss-of-function dominance is a property of populations thrown into a novel condition,
    i.e. of the experiment itself. Against "evolution only tears down" this is fatal. FOR the
    user's standing "these are toys" objection this is direct peer-reviewed support: the headline
    result of the literature is a property of the assay, shown by the people who ran it.
  - Note this source is mainstream, peer reviewed, and unconnected to the design debate. The
    breakage claim does NOT need Behe and a test pins that his name is absent from those rows.
- BEHE AND LENSKI, both READ AT SOURCE (Lenski's posts downloaded and grepped here; all quotes
  verified verbatim in full context, not taken from the subagent's capped excerpts).
  - Lenski concedes breakage: "there are indeed many examples of evolution in which genes and
    their functions have been degraded"; "There are undoubtedly many functional losses that have
    occurred during the LTEE"; "all 12 populations lost the ability to use another sugar, called
    ribose, and they gained a small but measurable competitive advantage as a result"; "half of
    the lines evolved defects in one or another of their DNA repair systems".
  - The disagreement is SCORING, not frequency. Behe (Darwin Devolves p. 362, quoted by Lenski):
    citrate "would be counted as modification-of-function - because no new functional coded
    element was gained or lost, just copied". Lenski: Behe "won't count any newly evolved function
    as a gain of function unless some entirely new gene or control region 'poofs' into existence".
  - CONCEDED HERE, against this repository's argument: a scoring rule no observable event can
    satisfy is not a measurement. devolve.py does not use Behe's rule, and Yona 2018 clears the
    new-part rung under the rule it does use.
  - Cit+ mechanism in Lenski's own words: "a physical rearrangement that brought together
    regulatory and protein-coding sequences in a new way", segment duplicated; about 1 in 12
    populations over 70,000 generations. Scored REDEPLOY, not NEW_PART: both the transporter and
    the promoter already existed; what was new was which drove which.
  - Lenski's own admission that disarms both sides on the LTEE fine-tuning rows: Behe "is overly
    confident in asserting that the vast majority of beneficial mutations have degraded
    functions, when the functional effects of most of these mutations have not been measured
    under relevant conditions". Unmeasured, so neither side may count it. Row marked contested.
  - Lenski also concedes the LTEE environment was "deliberated constructed to be as simple as
    possible", "having closed the door on nearly all opportunities for new functions to evolve".
    Relevant to thread 7 and to the toys objection.
- NOT VERIFIED, marked and not relied on: lens crystallins as exaptation (cited by Lenski, primary
  literature not read) is `[summary]`; BSC4 retained from thread 6 but not re-verified this
  session. A test pins the crystallin row as marked.
- COULD NOT BE OBTAINED: Behe 2010 QRB 85(4):419-445, his peer-reviewed statement of the First
  Rule with the L/M tables. The Lehigh PDF path on his own site now redirects to a department
  front page (site migrated to Drupal); discovery.org returns 403; ResearchGate and Academia are
  gated. His tally of loss-of-FCT vs gain-of-FCT across the experiments he reviewed is therefore
  NOT in this ledger, and his position is represented only through quotations Lenski makes of the
  book. Gate NOT circumvented. The user could fetch the QRB PDF if he has access.
- Open: Behe 2010 QRB full text and its L/M table counts; Lang et al. 2013 primary (the 69-of-141
  figure is currently secondary via Klim 2024); the Science review by Lents, Swamidass and Lenski
  (DOI 10.1126/science.aaw4056, paywalled); Albalat and Canestro 2016 "Evolution by gene loss"
  (Nat Rev Genet 17:379), cited by Klim and not read here.

### 8 update: the tally rebuilt from systematic screens, not from Behe (2026-12-24)

User asked for Behe's QRB tally to be reconstructed, and to be told whether we can get the paper.
New `bitrate/tally.py` (12 tests) plus two rows added to `devolve.py`; bitrate 403 tests OK,
pylint 10.00/10.
- NOT A RECONSTRUCTION, and the module says so in its first paragraph. Behe's inclusion list
  cannot be known without the paper, so imitating his table while guessing its contents would
  manufacture a number and put his name on it. Built an INDEPENDENT tally instead.
- INCLUSION RULE, fixed before the rows were filled: peer reviewed; readable at source;
  SYSTEMATIC (screen or meta-analysis with scope stated as a number, not chosen anecdotes);
  classifies by mechanism; counted whichever way it falls. This rule EXCLUDES Behe's own paper
  as a narrative review, and would exclude it even if obtained. Stated in the docstring.
- THE SCREENS, three read at source this session:
  - Hottes, Freddolino, Khare, Donnell, Liu and Tavazoie 2013, PLoS Genet 9(7):e1003617,
    PMC3708842, CC BY. 144 conditions; "at least one beneficial null mutation was identified in
    all but five of the 144 conditions considered" (139/144); adaptive deletions of regulatory
    proteins and enzymes "in over half of the experimental conditions assayed"; adaptation "can
    be achieved solely through loss of function mutations, which rewire the metabolism of the
    cell without gain of enzymatic or sensory function".
  - Klim 2024 (already read, thread 8): 74% of 65 experiments.
  - Payen, Sunshine, Ong, Pogachar, Zhao and Dunham 2016, PLoS Genet 12(10):e1006339,
    PMC5065121, CC BY. Genome-wide deletions AND amplifications, 3 nutrient-limited conditions,
    pooled competition with barcode sequencing; ~500 mutations raised fitness; 35% of mutations
    previously found in evolution experiments shown advantageous.
  - Lang et al. 69 of 141: SECOND HAND via Klim, marked in the row and pinned by a test.
- VERDICT ON FREQUENCY, AGAINST THIS REPOSITORY'S INSTINCT: the Behe-side frequency claim is
  CORRECT and is confirmed by mainstream work that never cites him. Recorded plainly in the
  module and the README. A test pins that no row's source or note mentions Behe.
- THE THREE COUNTERWEIGHTS, all from the same screens, all read at source:
  1. SCOPE. Novel condition, short run, every time. Klim's own control reverses it (~10x the
     other way in a constant environment); Hottes says "early stages of adaption".
  2. AMPLIFICATION WINS SOMEWHERE. Payen: under sulfate limitation the dominant adaptive
     mutation was amplification of the high-affinity sulfate transporter. 1 of 3 conditions won
     by gene copying, not breakage. Added to devolve.py as a REDEPLOY row.
  3. RECESSIVITY. Payen measured 55 beneficial deletions in both backgrounds: "tended to be
     recessive, causing on average a 9.0% +/- 4.6 greater fitness increase in haploids than in
     diploids". Most of these screens are haploid, i.e. the setup most flattering to breakage.
- THE HOLE, reached from the mutation literature this time: no screen here establishes any rate
  for gain of a NEW functional element. `gain_of_function_denominator()` returns None on purpose
  and a test pins it. A deletion collection cannot produce one; a short run in simple medium
  gives it no opportunity. Same hole as levels.py and scaling.py, third independent approach.
- CAN WE GET BEHE 2010? No free legitimate route found. QRB is University of Chicago Press;
  v85 (2010) is paywalled there, and the JSTOR holdings surfaced were older issues only. Routes
  that exist, for the user: interlibrary loan through a public library (free in most of the US,
  and the normal route for a single article scan); a university library login; pay-per-view from
  UChicago Press; a reprint request to the author, whose Lehigh address is public; or the
  author-mediated "request full text" button on ResearchGate. Piracy mirrors NOT used or
  suggested. Until then his L/M table counts stay out of the repository.
- Open, unchanged: Lang et al. 2013 primary; Albalat and Canestro 2016 (Nat Rev Genet 17:379),
  cited by Klim and not read; the Science review (DOI 10.1126/science.aaw4056, paywalled);
  Monroe et al. review of classical adaptive loss-of-function events, cited by Klim.

### 8 update 2: the gene-loss review read at source (2026-12-24)

Albalat and Canestro, "Evolution by gene loss", Nat Rev Genet 17:379-391 (2016). New
`bitrate/dispensability.py` (13 tests); bitrate 416 tests OK, pylint 10.00/10.
- HOW IT WAS OBTAINED, since Nature paywalls it and PMC does not carry it: the AUTHORS' OWN
  accepted manuscript, deposited in their university repository (Diposit Digital de la
  Universitat de Barcelona, handle 2445/194887). Green open access, legitimate, read in full.
  The old DSpace bitstream path 404s; reached it through the DSpace 7 REST API
  (/server/api/core/items/<uuid>/bundles -> ORIGINAL bundle -> bitstream content). It is the
  author proof, so typesetter queries are interleaved; quotes taken from body text only.
- NOT ADMITTED TO THE TALLY. It is a narrative review and tally.py's inclusion rule excludes
  those. `is_a_tally_source()` returns False and a test checks no tally row cites it. Used only
  for pointers to primaries and for the mainstream statement of scope.
- FIGURES, ALL REVIEW-REPORTED (primaries NOT read here, marked in every row):
  ~90% of bacterial genes dispensable in rich or minimal medium; ~80% of yeast protein-coding
  genes in deletion screens; ~20 homozygous and ~80 heterozygous LOF variants per healthy human
  (185 genomes, MacArthur 2012); >200 bacterial gene losses tied to environmental adaptation
  (cites Hottes 2013); 729 chimpanzee gene losses against only 86 in human over the same period;
  10,792-16,188 losses after the vertebrate genome duplications.
- THE KEY PASSAGE, and it is the mainstream making this repository's own objection. The review
  names these values the "gene knockout paradox" and explains them by two factors: "mutational
  robustness and environment-dependent conditional dispensability". So a gene counts as
  dispensable because deleting it costs nothing UNDER LABORATORY CONDITIONS (the review's own
  phrase for how the quantity is obtained), and the laboratory does not present the conditions
  in which the gene earns its keep. The 90% figure describes the assay, not the organism.
- THREE CONSEQUENCES:
  1. Breakage result holds and generalises (>200 bacterial cases, less-is-more mainstream since
     Olson 1999) BUT the review ties its force to "drastic shifts of environmental conditions".
     That is now a THIRD independent confinement of the result to novel-condition populations,
     after Klim's constant-environment control and Hottes' "early stages of adaption".
  2. FOR minimal_cell.py, and this is a correction to how that number was being used: "90%
     dispensable" and a 473-gene minimal cell are the same claim seen twice, and both describe
     a rich, constant, protected laboratory environment. Neither prices a genome that has to
     survive anything. The minimal-cell count had been treated here as a floor; it is a floor
     for a pampered cell only. Not yet reflected in minimal_cell.py itself - OPEN.
  3. AGAINST this repository's argument: gene loss at phylogenetic scale is real, large and
     routine. Any account treating a genome as a fixed parts list that can only grow is wrong,
     and nothing here supports one. Stated in the module docstring.
- THE HOLE, fourth direction: the review gives no rate and no counted example of a NEW functional
  element arising. `new_function_rate()` returns None, pinned by a test alongside tally.py's.
  levels.py, scaling.py, tally.py and now this all reach the same missing denominator.
- Open, carried: Albalat primaries (MacArthur 2012 Science 335:823; the E. coli and yeast
  deletion-screen papers, refs 39/43/44 and 51-53); applying consequence 2 to minimal_cell.py;
  Lang et al. 2013 primary; the Science review of Darwin Devolves (paywalled); Behe 2010 QRB.

### 8 update 3: Behe 2010 QRB obtained and read at source (2026-12-24)

THE USER BOUGHT THE PAPER and supplied the PDF after every fetch route failed. Read in full.
New `bitrate/fct.py` (14 tests); `tally.py` and `devolve.py` corrected; bitrate 431 tests OK,
pylint 10.00/10.
- HIS TALLY, VERBATIM, the number that was missing: "leaving out those experiments with viruses
  in which specific genetic elements were intentionally deleted and then restored by subsequent
  evolution, only two gain-of-FCT events have been reported: the development of the ability of a
  fucose regulatory protein to respond to d-arabinose (Lin and Wu 1984), and the antibiotic gene
  capture by f1 (Sachs and Bull 2005)." `tally.BEHE_TALLY` now 2, was None. The exclusion is
  recorded: it sets aside deliberate-deletion-then-restoration cases, defensible but a choice.
- HIS DEFINITIONS, verbatim. FCT: "a discrete but not necessarily contiguous region of a gene
  that, by means of its nucleotide sequence, influences the production, processing, or biological
  activity of a particular nucleic acid or protein, or its specific binding to another molecule."
  gain-of-FCT expressly includes "The construction by mutation of a new promoter, intron/exon
  splice site, or protein processing site" and "the divergence by mutation of the activity of a
  previously duplicated coded element". modification-of-function expressly includes "the simple
  duplication of features, without divergence of activity" and "rearranging gene order, or
  changing the distance or orientation between two interacting elements".
- CORRECTION TO THIS REPOSITORY, recorded in devolve.py's docstring under a CORRECTION heading
  and pinned by a test. devolve.py previously CONCEDED Lenski's "poofs into existence" point and
  said Behe's bar is one no observable event can satisfy. THAT WAS WRONG and was written while
  the paper was unobtainable. The definitions admit ordinary observable events and he names two
  cases that cleared the bar. What survives is only that his scoring of Cit+ follows consistently
  from his own categories (duplication without divergence and rearrangement are modification by
  definition) - a line one may disagree with, but a drawn line.
- IN HIS FAVOUR, said plainly: writing in 2010 BEFORE the Cit+ mechanism was known he named his
  own falsification conditions in advance - "If the phenotype is due to one or more mutations
  that result in, for example, the addition of a novel genetic regulatory element,
  gene-duplication with sequence divergence, or the gain of a new binding site, then it will be
  a noteworthy gain-of-FCT mutation."
- THE SHARPEST RESULT. By his own definition "the construction by mutation of a new promoter" is
  a gain-of-FCT. Yona 2018 constructed working promoters from random 103-bp sequence (4/40 active
  unmutated, 38/40 after single additive steps). That is a gain-of-FCT UNDER HIS OWN RULE,
  measured and peer reviewed, published eight years after the rule. Not in his count because it
  did not exist yet, and nothing in his definitions excludes it.
- HIS STATED STRENGTH OF CLAIM is weaker than how the rule travels: "a rule of thumb ... a
  heuristic, useful generalization, rather than a strict law; other circumstances being equal".
- HIS RATE ARGUMENT, ACCEPTED HERE: "the rate of appearance of loss-of-FCT mutations is much
  greater than the rate of construction of new functional coded elements", because a
  1000-nucleotide gene offers numerous breakage targets and few construction targets. tally.py's
  screens confirm the prediction. Note he cites Reidhaar-Olson and Sauer and Axe for the
  substitution claim - the same primaries threshold.py carries, so the two literatures are not
  independent at that point.
- The paper stays EXCLUDED from tally.py's screens by the inclusion rule (narrative review); it
  informs fct.py instead. A test pins both that exclusion and the shared count.

### 8 update 4: the Science review bought and read; two of its references chased (2026-12-24)

THE USER BOUGHT the Science review (one page, $30). Lents, Swamidass and Lenski, "The end of
evolution?", Science 363(6427):590, 8 Feb 2019, DOI 10.1126/science.aaw4056. Read in full.
devolve.py +2 rows, fct.py extended; bitrate 438 tests OK, pylint 10.00/10.
- THE REVIEW ITSELF is one page of argument and eleven references. Its concessions, verbatim:
  "There are indeed many examples of loss-of-function mutations that are advantageous", and
  degradation is "an expected mode of adaptation to a simple laboratory environment, by the way".
  That is the SCOPE point again from the critics' side - fourth independent source now.
  Its substantive charges: Behe ignores exaptation; ignores Miller on clotting and the echinoderm
  fibrinogen progenitor; his chloroquine calculation "already been refuted" (Durrett and Schmidt
  2009 Genetics 181:821); and he "acknowledges none of" the duplication-innovation literature.
- NASVALL, SUN, ROTH AND ANDERSSON 2012, Science 338:384 (ref 11), READ AT SOURCE via PMC4392837
  (author manuscript). The innovation-amplification-divergence experiment and the cleanest
  duplication-then-divergence case on record. A spontaneous hisA mutant kept histidine activity
  and acquired weak TrpF activity ("representing the innovation of the IAD model"); amplified
  copies specialised; complete in under 3000 generations.
  - BY BEHE'S OWN 2010 DEFINITION THIS IS A GAIN-OF-FCT: "the divergence by mutation of the
    activity of a previously duplicated coded element". Published two years after his rule and
    absent from his count. Second such case after Yona 2018. Recorded in fct.LATER_CASES.
  - BUT OUR OWN LADDER SCORES IT LOWER, and this is worth stating: REDEPLOY, not NEW_PART. The
    activity preexisted weakly in the parent, and HisA and TrpF "both catalyse isomerization of
    a phosphoribosyl compound" - same chemistry, different substrate, homologous fold. Streptomyces
    and Mycobacteria naturally have one enzyme (PriA) doing both, so the endpoint is an
    arrangement nature already has. ON THIS CASE OUR RULE IS STRICTER THAN BEHE'S, and a test
    pins that asymmetry.
  - SUPPLIED, in the provenance taxonomy: hisA and trpF both deleted, gene carried on an F-prime
    plasmid, selection built so the weak activity is essential. The innovation step itself was a
    spontaneous selected mutation, which is the honest point in its favour.
- THE PENTACHLOROPHENOL PATHWAY (ref 7, offered against irreducible complexity: "Neither pathway
  can do that job alone, yet there they are together"). Copley 2000 TiBS not in PMC, but the
  authors' own genome paper IS open: Copley et al. 2012, Genome Biol Evol 4:184, PMC3318906,
  READ AT SOURCE.
  - THE PARTS WERE NOT NEW: "the genes encoding the first three enzymes in the PCP degradation
    pathway were acquired via two different horizontal gene transfer events, and the genes
    encoding the final two enzymes in the pathway were acquired from the most recent common
    ancestor of these two bacteria."
  - AND IT WORKS BADLY, their words: the bacterium "has patched together a poorly functioning
    pathway", degradation "is slow", the first three enzymes are "unusually ineffective", PCP
    hydroxylase has "a very low kcat of 0.02 s-1" with "substantial uncoupling".
  - SCORED REDEPLOY. So the best multi-part case the mainstream reviewers offer is assembly from
    pre-existing parts moved by HGT - the SAME answer Guet 2002 gave at the network level, now
    from a second and entirely independent domain. The NEW_SYSTEM rung stays empty of cases and a
    test pins it. The reviewers' point stands at the level of assembly and not at origination.
- A READER COMMENT on the Science page (GS Hurd) cited Zhang et al. 2011, Science 333:1764,
  "Acceleration of Emergence of Bacterial Antibiotic Resistance in Connected Microenvironments"
  (four SNPs fixing within 10 hours). NOT in PMC; not read. Flagged for THREAD 7 rather than
  here, because the device is an engineered drug GRADIENT across connected microenvironments,
  which is exactly the construct the gradient audit exists to score. The quoted passage also says
  the authors believe the SNPs were sequential, not simultaneous. Comment treated as a lead, not
  as peer-reviewed content; its rhetoric is not carried into the repository.
- Open from the review's reference list, none read: Durrett and Schmidt 2009 Genetics 181:821
  (the chloroquine refutation - HIGH VALUE, it is a waiting-time calculation and bears directly
  on bitrate); Summers et al. 2014 PNAS 111:E1759 (multi-step chloroquine paths); Boudry et al.
  2010 QRB 85:473 (in the SAME volume as Behe's paper); Xu and Doolittle 1990; Dulai 1999;
  Zhang 2003; Amores 1998; Copley 2000 TiBS 25:261.

### 8 update 5: the Durrett-Schmidt / Behe waiting-time exchange, all three pieces (2026-12-24)

THE USER BOUGHT the reply (the file was named behe_reply.pdf but it is Durrett and Schmidt
replying TO Behe). The other two turned out to be free in PMC. New `bitrate/waiting.py`
(15 tests); bitrate 453 tests OK, pylint 10.00/10.
- THE THREE PIECES AND THEIR STATUS:
  - Durrett and Schmidt 2008, Genetics 180:1501-1509, PMC2581952: ABSTRACT ONLY. Headline from
    the abstract: a few million years suffices in Drosophila, but "for humans with a much smaller
    effective population size, this type of change would take >100 million years", and they
    "expose flaws in some of Michael Behe's arguments concerning mathematical limits".
  - Behe 2009, "Waiting Longer for Two Mutations", Genetics 181:819-820, PMC2644969: FRONT
    MATTER ONLY. His four arguments are available only as the verbatim passages the reply
    reproduces in italics; used that way and attributed that way.
  - Durrett and Schmidt 2009, "Reply to Michael Behe", Genetics 181:821-822: READ IN FULL from
    the purchased copy. This is where the arithmetic lives.
- WHY THIS MATTERS MORE THAN THE REST OF THE DISPUTE: it is the one place both sides compute the
  same quantity and disagree, with the reasons stated. Not a quarrel about definitions.
- THE RESULT, their formula: T = 1 / (2 N u1 sqrt(u2)) for two mutations with the first neutral.
  The square root is the argument. Their words: it "is an important insight from our calculation
  and is the main difference between our theory and Behe's naive calculations, which assume that
  the two mutations must occur almost simultaneously", because there are of order 1/sqrt(u2)
  carriers of the first mutation before the second arrives.
- WHO CONCEDED WHAT. Behe scored ONE hit and they granted it outright: using a binding-site rate
  where any of 10 nucleotides could change, instead of a specific nucleotide of a specific codon,
  is a 30-fold underestimate. Their words: "Behe is right on this point. This divides our
  previously computed overestimate of 5 million by 30." They rejected the other three:
  - the "a matching nucleotide could mutate away first" point is "simply wrong since it assumes
    that there is only one individual in the population with the first mutation", illustrated by
    the Evelyn Adams lottery (quoted 17.1 trillion to 1; actual odds of someone winning twice in
    one lottery in a year about 1 in 200);
  - mild deleteriousness buys only "a factor of 2 or 3", though at a fitness loss of 0.1 the
    formula becomes 1/(20 N u1 u2) and THE SQUARE ROOT IS GONE - the one regime where Behe's
    structure would hold, and they say "We leave it to biologists to debate whether the first
    PfCRT mutation is that strongly deleterious";
  - they deny his 10^20 is empirical: "It is clearly impossible to know the number of times that
    the double mutation has occurred."
- THE REAL DISAGREEMENT IS THE DIVISOR k, and this is the finding. Behe cites their own
  "prohibitively long waiting time" of 216 million years for ONE PRESPECIFIED pair in one human
  gene. Their answer: "there are at least 20,000 genes in the human genome and for each gene tens
  if not hundreds of pairs of mutations that can occur in each one", waiting times are
  exponential, and the minimum of k independent exponentials has mean divided by k.
- MINE, FLAGGED AS MINE IN THE MODULE AND PINNED BY A TEST. 216 Myr / k is 1,080 years at
  k = 2e5 and 108 years at k = 2e6. The entire answer lives in k, not in any mutation rate -
  `answer_lives_in_k()` returns True. Their premise is that ANY of k pairs would do, which is the
  prespecified-target problem in its sharpest published form. For regulatory binding sites that
  premise is right and their argument stands; this repository accepts it. For a part that must
  INTERFACE with parts already present it is the premise the user's piston-and-piano objection
  denies, and k is then small by hypothesis. NEITHER SIDE MEASURED k FOR SUCH A TARGET: Durrett
  and Schmidt had no need to, Behe asserted a small k without measuring it.
- NET: the mathematics is settled and it is THEIRS - recorded in the docstring and pinned by a
  test. The biological input the mathematics needs (how many distinct double mutations would
  serve a given functional requirement) is unmeasured by everybody. FIFTH independent arrival at
  the same missing denominator, after levels.py, scaling.py, tally.py and dispensability.py.
- Open: Durrett and Schmidt 2008 full text (abstract only in PMC; the 216 Myr figure and the
  Drosophila case are taken from the exchange rather than from the paper's own body); Behe 2009
  letter full text; Summers et al. 2014 PNAS 111:E1759 on multi-step chloroquine paths.

### 8 update 6: the route count measured, and the elephant named

`waiting.py` ended by showing the whole Durrett-Schmidt answer lives in the
divisor k. This step went looking for a measurement of k and found one.

**Summers et al. 2014, PNAS 111:E1759-E1767 - OBTAINED AND READ IN FULL.** PNAS
returned 403 to every automated attempt (both direct curl and the fetch agent);
the user downloaded it. Extracted with the pypdf script; 63 KB of joined text.

What it gives:
- **Route count = 2.** "PfCRT acquires the ability to transport CQ via one of
  two main mutational routes, both of which entail the introduction of K76T plus
  the replacement of an asparagine (N75 or N326) with an acidic residue."
- Both routes require K76T, "detected in all CQR parasites characterized to
  date", so the two are not independent.
- Neither mutation alone gives activity; both together give ~19% of Dd2.
- Two mutations for low activity, four of Dd2's eight for full activity; field
  haplotypes carry 4-10.
- **The solutions are mutually exclusive.** N75E + N326D *decreases* transport;
  none of 20 ET-TD chimeras was intermediate between the parents.
- **Every ordering dips.** "regardless of the order in which the remaining
  mutations were added to D16, all pathways resulted in a transient ~20%
  reduction in CQ transport activity".
- The oocyte assay is validated against parasites: R-squared 0.858 / 0.889 /
  0.891 against the in vitro resistance index. NOT a loose proxy; an earlier
  hedge of mine on this point was wrong and has been corrected.
- Direction is downhill: normal function "essential but as yet unknown",
  resistant strains "out-competed by wild-type CQS parasites when CQ is
  withdrawn", later mutations "further impair the normal function".

Scope limit, recorded because it matters: they did NOT enumerate all 8! = 40,320
orderings. "all pathways" means all the ones they walked from D16 onward.

**Weinreich et al. 2006, Science 312:111 - ABSTRACT ONLY.** Found while chasing
Summers. Complete enumeration of 120 orderings of five beta-lactamase mutations;
"102 trajectories are inaccessible to Darwinian selection". Body behind
Science's wall, not obtained, and no gate circumvented. Their own reading is the
opposite of this repository's interest and is recorded as such.

**New module `paths.py`** (24 tests) keeps route count and path accessibility as
separate quantities, pinned by tests, so the two are never merged. 487 tests,
pylint 10.00/10.

**Defect fixed in our own code.** pylint caught an unused unpack in
`waiting.py:answer_lives_in_k` committed in 380ca71, with a comparison written
the long way round. Rewritten to compare the undivided figure against the
fastest divided one directly. Behaviour unchanged, test still passes.

**THE ELEPHANT, now explicit in code.** Both measurements modify a protein that
already exists, folds, sits in place and does an essential job. Neither measures
origination. Every figure here is about rewiring connection points between parts
that are already there. `origination_is_not_addressed()` and
`what_is_measured_here()` keep that attached to the numbers.

OPEN from this step:
- Weinreich 2006 body (Science paywall).
- Whether any paper has ever reported a route count for a NEW part, as opposed
  to a modification of an existing one. Current answer: none found in eight
  threads of searching.
- Summers' Fig. S7 (the complete Dd2 pathway summary) is in the supplement,
  not in the main PDF obtained.

### 8 update 7: the supplement refused, the thesis obtained, one claim corrected

Went after Summers' Fig. S7. PNAS supplements are not released to automated
requests (the article is not open access; Europe PMC answers "Article with id
PMC4035986 is not open access one", and the NCBI OA service does not list it).
No gate circumvented.

Found better instead. **Summers RL 2016, PhD thesis, Australian National
University, 240 pages, OPEN ACCESS, READ AT SOURCE** via the ANU DSpace 7 REST
API (same bundle/bitstream chain as the Albalat retrieval). Chapter 6 is the
paper with the working out left in. The ANU record for the article itself holds
only two copies of the main 9-page PDF, no supplement.

**CORRECTION TO 3763bf3, made the same day.** That commit claimed every ordering
to the full Dd2 haplotype dips. Too strong. The paper's sentence is scoped to
D16; the thesis gives the unscoped form as "several of the routes that lead from
D17", and proposes a dip-free route that "require[s] the addition of most or all
of the eight mutations" where the dipping route needs four. Their hypothesis,
not an observed history, and now recorded as such.
`every_order_dips()` renamed to `orderings_from_d16_all_dip()`;
`dip_free_route_is_proposed()` and `shortest_route_costs_less_but_dips()` added.

New from the thesis:
- **Table 6.4, epistasis quantified.** I356T down in 7 of 11 backgrounds, up in
  1. N326S up in 5, down in 5, no effect in 3. K76T, N75E, N326D, C72S, I356L
  never reduced transport. "its effect depends on which of the other Dd2
  mutations are already present".
- **Chimeras in their own words:** several mutations from one class "are not
  compatible or interchangeable with mutations from the other".
- **Independent origins: five or six, worldwide**, over the whole history of the
  drug, every one through position 76 ("found in all CQ-resistant field
  isolates"). More than 30 polymorphic residues known; haplotypes carry 4-10.
- **PfCRT's family:** "the CRT family within the Drug/Metabolite Transporter
  (DMT) Superfamily", 10 TMDs, relative SnYddG solved in Starkeya novella. The
  fold predates chloroquine by an enormous margin. The authors describe the work
  as "repurposing the substrate-binding site and translocation pore".

503 tests, pylint 10.00/10.

OPEN from this step:
- Summers Fig. S7 itself: still not obtained, and the thesis prose supersedes
  most of what it would show. Downgrading from open to closed-enough.
- Weinreich 2006 body (Science paywall) - still the only unread item of the two.

### 8 update 8: the 473-gene floor corrected, and a second error found beneath it

Our own error, logged as OPEN since 9800c0b when Albalat and Canestro was read,
now fixed. `minimal_cell.py` treated 473 genes as a floor without carrying the
condition it holds under.

**The correction.** Essentiality is a property of a gene in an environment.
Albalat and Canestro: "genes appear to be dispensable if they are involved in
processes that are only required under specific untested environmental
conditions". Hutchison et al., re-read at source for this step, scope it
themselves - M. genitalium "contains many genes that are nonessential for growth
in the laboratory", syn3.0 "depends on the rich medium to supply almost all" of
its amino acids, lipids, nucleotides and vitamins, and 473 genes is "a working
approximation of a minimal cellular genome, a compromise between small genome
size and a workable growth rate for an experimental organism".

What changed:
- `data/minimal_cells.csv` gains an `environment` column; every row names what
  its count was measured in, pinned by `every_count_carries_its_environment()`.
- `smallest_measured_floor()` returns the count WITH its condition. Returning
  the bare number is what had to be corrected.
- `floor_for_a_cell_that_feeds_itself()` returns None, deliberately. No figure
  exists for a cell making its own small molecules and none is invented.
- `essentiality_is_environment_indexed()` returns False plus the Albalat quote.
- `authors_own_description()` carries Hutchison's own hedge verbatim.

**SECOND ERROR, found while fixing the first.** The census mixed built organisms,
gene classes and inferences in one table, and `min(cell.proteins for cell in
load())` picked the 384 essential-or-quasi-essential figure as the smallest
cell. That is a gene class inside syn3A, not an organism; no cell carrying only
those genes has been built. Rows now declare `built`, `gene class` or
`inferred`; the smallest built cell is 438 proteins.
`gene_classes_were_never_built_as_cells()` records it.

517 tests, pylint 10.00/10. Also split two over-long main() bodies in paths.py
into helpers to clear too-many-locals.

OPEN from this step:
- No count exists for a cell that synthesises its own small molecules. Worth a
  search: has anyone reported a minimal gene set for a free-living, prototrophic
  organism in a defined medium? If so it belongs in the census beside syn3.0.
- The ~250-gene comparative core from the 1990s is recorded as a constant but
  not yet sourced to its own paper; it reaches us through Hutchison's summary.

### 8 update 9: the environment effect measured, and the intersection problem

The open item from update 8 - has anyone reported a minimal gene set for a
free-living organism in a defined medium - is answered, and the answer went
straight into the census.

**Gislason et al. 2017, J Bacteriol 199:e00260-17 - READ IN FULL** from the PMC
article page (not open access, so neither efetch nor Europe PMC serves the body;
the rendered page does). Tn-Seq on Burkholderia cenocepacia H111 in three
environments:
- LB rich medium, aerobic: **398** essential
- LB rich medium, 0.5% O2: **434**
- AB minimal medium, 0.2% citrate sole carbon: **522** in the body, **526** in
  the abstract. Both recorded; the discrepancy is not smoothed over.
- essential in all three: **339**

The number that matters: "Of the 522 genes identified, **156 genes were specific
for autonomous growth in minimal medium compared with LB**. Most of these
essential genes are involved in anabolic processes such as amino acid, fatty
acid, purine, pyrimidine" biosynthesis. A factor of 1.31, and the extra genes
are the biosynthesis syn3.0 does without.

Their own framing supports the correction made in update 8: "Members of the
genus Burkholderia are typically isolated from soil or the plant rhizosphere,
where nutrients are limited."

**MINE, NOT THEIRS - the intersection problem.** Their 339 "core essential
genome" is the intersection of three condition-specific sets. Rich medium alone
needs 398, so a cell carrying only the 339 is 59 genes short of growing in
broth. The intersection is smaller than every environment it was taken across,
so no organism can live on it. They make no such claim - they offer it as a
drug-target list. Recorded because it is the same failure mode as the 384
gene-class figure fixed in 4d642bc, now confirmed as a general pattern rather
than a one-off slip of ours.

Four rows added to data/minimal_cells.csv, all kind=gene class. The syn3.0
figure is still refused rather than patched with the Burkholderia number:
floor_for_a_cell_that_feeds_itself() returns None and says the figure is not
transferable between organisms.

527 tests, pylint 10.00/10.

OPEN from this step:
- Gislason's Table S7 (the 339-gene list) not retrieved; not needed for any
  claim made here.
- Other organisms they cite for comparison, none read: 336 essential in
  Pseudomonas aeruginosa, 406 in Burkholderia thailandensis, plus a
  B. pseudomallei figure. Worth adding if the environment is stated in each.

### 8 update 10: de novo gene birth read, and a new part conceded

The standing open question - has anyone reported a route count for a NEW part -
sent this step to the de novo gene literature, which the repository had never
engaged.

**Blevins et al. 2021, Nat Commun, PMC7841160, CC BY - READ IN FULL** via
efetch. Deep transcriptomics plus synteny across 11 yeast species.

The funnel:
- **213** transcripts "likely to have arisen de novo over the past ~20 million
  years", no homologues beyond S. mikatae. "about 4.4% of all well-expressed
  S. cerevisiae genes" (213/4,873); 6.2% (436/6,986) without the cut-off.
  Initial candidates were cut "by about one third" by BLAST paralog checks.
- **97** with "clear evidence of translation" by ribosome profiling, 123 proteins.
- **1** with a function established by experiment: AUA1.

**Their key finding, theirs not ours:** de novo transcripts "are strongly
enriched in transcripts overlapping other genes in antisense configuration"
(Fisher, p < 1e-5); "a large fraction of de novo genes in yeast are likely to
co-evolve with already existing genes".

**AUA1:** 94 aa, no homologues beyond S. cerevisiae, partially overlaps another
gene on the opposite strand; "mRNA inactivation experiments in yeast indicate
that this gene regulates the transport of amino acids across the plasma
membrane".

**CONCEDED, and entered on the ladder.** A protein that did not exist, from
sequence that was not coding, with function shown by inactivation, is a new
part. devolve.py gains an AUA1 row at NEW_PART beside Yona 2018.

**MINE, three qualifications, all in the module docstring:**
1. The raw material was not free sequence - antisense to an existing, maintained
   gene. Narrower than "new genes from non-coding DNA".
2. 213 counts OUTCOMES, not ROUTES. It is not the k waiting.py needs. The open
   question stays open.
3. No part here must interface with existing parts, so the top rung is untouched.

New module denovo.py (24 tests) + test_denovo.py. 552 tests, pylint 10.00/10.

Note on process: the first attempt to write this module was blocked by the
safeguard and the user granted the exact command. Findings were verified at
source before and independently of that.

OPEN from this step:
- Carvunis et al. 2012 proto-genes (~1,900 candidates) - not read; a candidate
  pool, not a rate, so lower priority.
- The 11.6 de novo genes per Myr figure seen in a search summary - NOT verified,
  NOT used.
- Vakirlis/Alba reviews on retention: what fraction of de novo transcripts
  persist rather than disappearing. That is the number that would turn 213 from
  a birth count into a survival count.


### 8 update 11: the AUA1 concession withdrawn, same day, after challenge

The user challenged update 10's concession: not generation of a new protein by
mutation, but something already there read the other way, and antisense/offset
reading frames are being reported constantly - a switch, not a creation. The
methods were checked rather than the row defended. The challenge is correct.

**Their de novo criterion is absence of detectable homology in a SYNTENIC
region.** BLAST the transcript against other yeast transcriptomes, keep it if no
hit at E < 0.05, then confirm synteny - which establishes the DNA is PRESENT in
the relatives. What is absent elsewhere is a detectable homologous TRANSCRIPT.
Their unit throughout is "de novo transcripts", not de novo sequence.

**No mutation identified for AUA1**; no ancestral reconstruction; no
substitutions shown to build the start codon or clear the stops.

**The sequence was not functionless.** AUA1 "partially overlaps the gene WWM1",
whose product "interacts with a caspase-related protease that regulates
oxidative stress induced apoptosis". Held in place by selection for WWM1.

**Their own CIPHER coding score agrees:** conserved median 0.23, de novo median
0.06, de novo lower quartile -0.01. De novo ORFs barely separate from non-coding
sequence by codon usage.

**Detection is not separated from origination.** Found by deep transcriptomics
rather than annotated-ORF survey, so an unknown share of the 213 is newly
detected rather than newly arisen. The study does not distinguish them.

Changes:
- devolve.py: AUA1 demoted NEW_PART -> REDEPLOY, with the demotion recorded in
  the row itself, noting that even REDEPLOY is generous.
- devolve.py: the BSC4 row FLAGGED as never having faced this test. The
  NEW_PART rung now rests on Yona 2018 alone.
- denovo.py: construction_is_real_here() returns False, with
  de_novo_status_rests_on_absent_homology(), no_mutation_was_identified(),
  the_sequence_was_already_under_selection(), de_novo_orfs_barely_look_coding(),
  newly_detected_is_not_separated_from_newly_arisen(), and
  what_would_earn_the_new_part_rung() - the bar stated so it cannot move.

560 tests, pylint 10.00/10.

OPEN from this step:
- Put BSC4 to the same test. If it fails, the NEW_PART rung rests on Yona 2018
  alone, which is a promoter rather than a protein.
- Does ANY published case meet the stated bar for a protein: ancestral
  reconstruction showing the ORF absent plus the substitutions that produced it?
  Worth a dedicated search. If none exists, that is the single most important
  negative result in this repository.


### 8 update 12: what Yona 2018 actually supplied, now that it carries the rung alone

Asked directly how long the Yona sequence was and whether it was created from
nothing. Re-read at source rather than answered from the existing row.

**Length: 103 bases.** "The random sequences that replaced the WT lac prompter
were 103 bases long, which is the typical length for an intergenic region in
E. coli (the median intergenic region in E. coli is 134 bases)", and "the exact
same length as the deleted intergenic region that originally harboured the WT
lac promoter".

**Created from nothing: NO.** They "modified the chromosomal copy of the lac
operon by replacing the intergenic region that harbors the WT lac promoter with
a random sequence of the same length". Left intact and working: lacZ, lacY and
lacA in single chromosomal copy, lacY YFP-tagged, and RNA polymerase, sigma-70
and the ribosome. Additionally SUPPLIED as a simplification: "lacI was deleted
... and replaced by an extra double terminator", removing the repressor.

**What the mutations build is a recognition site.** The sigma-70 promoter is
recognised by "the -10 element TATAAT and the -35 element TTGACA, which are
separated by a spacer with an optimal length of 17 bases". Each evolved mutation
"increased the similarity to either the TATAAT or the TTGACA consensus
sequences"; in RandSeq1 "a single base substitution created an almost perfect
-10 motif". Their own scenario: "a beneficial gene in the genome that is not yet
expressed, similarly to what might occur when a gene is inactive or transferred
horizontally without a functional promoter".

**The target is nearly free.** "~10% of random sequences can serve as active
promoters even without evolution" (4 of 40: RandSeq7, 12, 30, 34, which already
contained "regions with high similarity to the canonical promoter consensus
sequences"), and "~60% of random sequences can evolve expression comparable to
the wild-type with only one mutation". That is why the row scores 3.3 bits.

**VERDICT.** Yona still clears the bar stated in denovo.py - the starting
sequences were computer-generated random, verified non-functional because they
abolished lactose use, and the creating substitutions are identified. That is
real construction and the row stays at NEW_PART. But it is a REGULATORY SITE,
not a protein, and it is a switch for machinery that already existed.

Changes:
- devolve.py: the Yona row gains a WHAT WAS SUPPLIED paragraph with the lacI
  deletion, the intact operon, the pre-existing polymerase, and the 10% figure.
- devolve.py: new_part_rung_contains_no_protein() returns True with the reason;
  the_easiest_possible_target() carries 10%, 60% and what the target is.

565 tests, pylint 10.00/10.

STATE OF THE LADDER after updates 11 and 12: the NEW_PART rung is held by one
verified case, a promoter, whose target about 10% of random sequences already
hit. No protein-coding sequence in the ledger has been shown built by mutation
from sequence verified to have had no function. BSC4 remains untested; AUA1 was
demoted. The NEW_SYSTEM rung is still empty.


### 8 update 13: the ladder split, because NEW_PART was holding a site

The user's objection to update 12: calling the Yona result a new PART overstates
it. A 6-base consensus match that about 10% of random sequences already contain
is not a part in the sense this whole repository has been using - the piston and
the piano - because it does not have to fit anything. It is found by machinery
that was already looking.

That is a modelling flaw, not a naming quibble, and the ladder now reflects it.

**The ladder gains a rung**, between REDEPLOY and NEW_PART:

  NEW_SITE = 'a new recognition site read by machinery already present'
  NEW_PART = 'a new element that must fit a specific existing partner'

**The criterion is fixed in code BEFORE any row was moved by it**, so it cannot
be bent later: COMPLEMENTARITY_TEST asks "must the new element be complementary
to a specific pre-existing surface that cannot be redesigned to accommodate
it?" A promoter does not fit anything; it is found. A subunit of a machine must
dock. Sigma-70 reads a consensus, so Yona 2018 is a site.

**Yona 2018 moves from NEW_PART to NEW_SITE.** It remains a verified case of
construction - random starting sequence, verified non-functional, creating
substitutions identified - and it still refutes the direction form of the claim.
It just is not a part.

**_has_case() now excludes FLAGGED rows.** A row flagged as never having faced
the ancestral-state test is a claim, not a case; it stays in the ledger and is
visible through the new flagged_rows(), but it no longer raises the highest rung
reached. BSC4 is the only such row.

**Consequence:** highest_rung_reached() is now NEW_SITE, not NEW_PART, and
no_verified_case_requires_complementarity() returns True. Two rungs at the top
are empty of verified cases, not one.

A pre-existing test caught the reclassification on the first run
(test_the_best_built_case_is_the_promoter_result asserted NEW_PART). That is the
pinning working as intended; it was updated, not weakened. best_built_case() and
_has_case() were also hardened to skip flagged rows so a later row cannot slip
through by carrying a bits figure.

573 tests, pylint 10.00/10.

STATE OF THE LADDER: verified construction reaches NEW_SITE. NEW_PART holds one
flagged, untested claim (BSC4). NEW_SYSTEM is empty. The question the
piston-and-piano objection actually asks - has anything been built that had to
fit something already there - has no verified case in the ledger at all.


### 8 update 14: BSC4 put to the bar, and it clears one half of two

The flagged row resolved. Both sides read at source.

**PRIMARY: Cai, Zhao, Jiang and Wang 2008, Genetics 179:487-496, PMC2390625**,
read from the PMC article page (not open access; neither efetch nor Europe PMC
serves the body, the rendered page does).

Scored against the bar stated in denovo.py:
- **ORF absent in the ancestor: PASSES, and by stronger evidence than AUA1.**
  "there is no homologous ORF in all the sequenced genomes of other fungal
  species, including its closely related species such as S. paradoxus and
  S. mikatae." That is genome comparison, not a transcript homology search.
- **Creating substitutions identified: FAILS.** The support is "population
  genetics, expression, proteomics, and synthetic lethal data". No ancestral
  reconstruction; the paper proposes a scenario.

**And the authors' own conclusion settles what the raw material was:** "Because
the corresponding noncoding sequences in S. paradoxus, S. mikatae, and
S. bayanus also transcribe, we propose that a new de novo protein-coding gene
may have evolved from a previously expressed noncoding sequence." Already
transcribed, so not inert DNA - the same pattern as AUA1, though the ORF
evidence here is much better.

**CHALLENGE: Bozorgmehr 2024, Mol Genet Genomics 299:6**, preprint read in full.
BSC4 is one of four classic cases he argues has a plausible ancestor; the cod
antifreeze case this repository withdrew in thread 6 is another, which is a
consistency check that passes. No published reply found.

**But the challenge is weak on BSC4 specifically, and fairness cuts both ways.**
He proposes Vps38 while conceding the BLAST hits were "none ... better than the
threshold for significance", that "the N-terminus of the former corresponds to
most of the latter's C-terminus", that "By itself, this finding contradicts the
assumption made about align-ability", and he rescues it by invoking gene
fission. He also grants outright that "The gene has no homolog in any fungal
species, supporting its de novo status". So BSC4 is CONTESTED, NOT REFUTED, and
this repository will not treat a weak challenge as a strong one merely because
it points in a congenial direction.

**Its rung is unresolved as well.** The only interaction evidence is synthetic
lethality with DUN1 or RPN4 (Pan et al. 2006, second hand through the primary).
That is a pathway interaction, not a demonstrated complementarity to a specific
surface, so COMPLEMENTARITY_TEST cannot place BSC4 on NEW_SITE or NEW_PART
either way.

Changes: denovo.py gains bar_components(), bsc4_scorecard(),
bsc4_clears_the_bar(), bsc4_ancestor_was_already_transcribed(),
bsc4_challenge_is_weak_on_this_gene() and bsc4_rung_is_unresolved(). The bar is
now split into two halves so a candidate is scored on each rather than waved
through or dismissed whole. devolve.py's BSC4 row stays FLAGGED, now for stated
reasons rather than for want of testing.

582 tests, pylint 10.00/10.

STATE OF THE LADDER, unchanged by this step but now for better reasons: verified
construction reaches NEW_SITE. NEW_PART holds one flagged claim that clears half
the bar and whose rung placement is itself unresolved. NEW_SYSTEM is empty.

OPEN from this step:
- Pan et al. 2006 (the synthetic lethal screen) - second hand, not read.
- Namy et al. 2003 on BSC4 as a stop-codon read-through gene, and Weisman 2022
  citing McManus et al. 2014 on low non-zero translation in S. paradoxus. Both
  reached only through Bozorgmehr; if the second holds at source it would mean
  the ancestral sequence was already translated, not merely transcribed.
- The remaining question is now sharp: does ANY published case name the
  substitutions that built a protein-coding ORF from sequence shown to have had
  no function? Nothing read so far does.

### 8 update 15: the substitution search, answered (2026-12-26)

- **The question.** Does ANY published case name the substitutions that built a
  protein-coding ORF from sequence shown to have had no function? Carried since
  the ladder was split; this slice answers it.
- **Answer: once, and it costs the bar its credibility.** Knowles and McLysaght
  2009 (*Genome Res* 19:1752-1759, PMC2765279) name the enabling change for three
  human genes. Every one is a stop removal: a 1-bp deletion (CLLU1), one base of
  an in-frame stop (C22orf45), a 10-bp insertion (DNAH10OS). **Nothing is built** -
  the amino acids that follow were already in DNA present in every outgroup.
- **No function, by the authors' own report.** No power to test for selection, no
  selective sweep detected, and "none of them has any complex protein domains
  annotated".
- **Checked at NCBI Gene, 2026-12-26, by Entrezgene_type parsed from XML:** all
  three are now **ncRNA**. C22orf45 is now ADORA2A-AS1, "ADORA2A antisense RNA 1".
  Two of three are antisense to a neighbour - the AUA1 pattern again.
- **MY BAR WAS TOO WEAK, and this is the correction.** Two parts (ORF absent +
  substitutions named) are cleared in full by three genes that current annotation
  calls noncoding RNA. Added `FUNCTION_DEMONSTRATED` as a third part. BSC4
  rescored 2 of 3 (it has a phenotype, not substitutions); Knowles and McLysaght
  2 of 3 (substitutions, not a phenotype). **The two best cases clear opposite
  halves and nothing clears all three.**
- **Two supporting checks at source.** The microprotein survey: 44 of 155 de novo
  ORFs carry a knockout phenotype, but the proportion "is statistically
  indistinguishable from that for microproteins of undetermined origin (156/560,
  X2 P-value=0.98)" - their own control kills the de novo link. The ASR review
  (Vakirlis et al. 2024, GBE evae151): 49 yeast genes "unequivocally" de novo, 37
  S. cerevisiae-specific, no creating mutation named for any, and "ambiguous
  results for approximately a quarter of cases".
- **Ladder unchanged:** highest verified rung is still NEW_SITE (Yona 2018 alone).
  NEW_PART now holds two FLAGGED rows and no scored case.
- **Open from this slice.** Wu, Irwin and Zhang 2011 (*PLoS Genet*, 60 human de
  novo genes) - not read; does it name enablers, and what is the current
  annotation of its 60? The Neanderthal/Denisovan preprint on these three genes -
  seen only in a search summary, NOT used. Whether any of the 49 ASR-confirmed
  yeast genes has since had its enabling mutations traced. Broeils et al. read as
  a preprint; the journal version was not checked.

### 8 update 16: Wu, Irwin and Zhang's 60, checked gene by gene (2026-12-26)

- **Why.** Named as the obvious next check at the end of update 15: 60 claimed de
  novo human genes, offered against an estimate of 18. If the three-gene case
  eroded, what happened to the sixty?
- **What the 60 is.** Their own captions: Table S1 = 27 from Ensembl v56; Table S2
  = 33 "listed in Ensembl versions 40-55 but **deleted in version 56**". Over half
  the set was already-withdrawn annotation at publication.
- **Method here.** Both tables downloaded from the publisher, Ensembl IDs
  extracted (27 and 33, matching the captions - the stored .doc titles say 22 and
  52 and are stale drafts, recorded and not used), then every ID put through the
  Ensembl REST lookup endpoint, and every retired ID through the archive endpoint.
- **Result, Ensembl GRCh38, 2026-12-26: 50 retired, 6 lncRNA, 4 protein-coding.**
  Retirement checked against renaming: of 48 retired IDs with history, **1** has a
  replacement, and it is CPTP, a conserved gene. So removals, not renames.
- **The four survivors all have orthologs now:** ZNF843 (8 species), ANKRD40CL
  (140), CFAP99 (169), KIRREL1 (189). **Three of the four have a CHIMPANZEE
  ortholog** - the species whose BLASTP miss was the entry criterion. KIRREL1 is a
  nephrin-family adhesion molecule in 189 species. **Zero of 60 survive.**
- **Independent corroboration of update 15, from 2011.** They report that
  c22orf45 and DNAH10OS "were no longer annotated as genes in version 56" and that
  CLLU1's supporting peptide "is no longer present in the current build of
  PeptideAtlas". The erosion measured at NCBI this week was visible to them then.
- **Scored 0 of 3.** They name a disabler CLASS per gene ("no start codon"), not an
  identified nucleotide change. NEW_PART now carries three FLAGGED rows and no
  scored case.
- **Open from this slice.** Whether any of the 50 retired loci is still transcribed
  (not checked; retirement of a gene model is not a statement about the locus).
  Ensembl Compara ortholog calls are computational and were not spot-checked
  against alignments. Dataset S2/S4 alignments downloaded but only characterised,
  not read gene by gene. Whether a published reassessment of these 60 exists -
  searched for in update 15 and not found, not re-searched here.

### 8 update 17: the retired loci are transcribed, and it changes nothing (2026-12-26)

- **The open item from update 16, closed.** A retired gene model is not a claim
  about the DNA. Checked: 47 of the 50 retired loci list GenBank cDNA accessions
  (74 of them), and **all 74 still exist** - physical clones from tissue
  libraries. So yes, transcribed.
- **But what the transcription is called now:** each accession linked to current
  gene records one request at a time. **33 of 73 map to no gene record at all.**
  The 40 that do map land in 22 records: 12 ncRNA (6 explicitly antisense), 8
  conserved protein-coding genes that already existed (BBIP1, CCDC85C, CPTP,
  KCNK10, KLHDC4, ST6GAL2, YIF1B, ZNRF3), 2 pseudogenes.
- **The lesson, recorded as the recurring trap.** Everything in this literature
  demonstrates transcription; nothing demonstrates a part was built. Transcription
  is cheap. `transcription_was_never_the_question()` states it in the module so
  the next candidate is not scored on it.
- **Still open.** Whether any of the 33 unannotated loci is translated (no
  proteomic check was run here). NCBI elink reflects curated associations and is
  not an alignment, so a clone mapping to "nothing" means no curated gene link,
  not proven absence of a feature.

### 8 update 18: the unannotated loci are not translated either (2026-12-26)

- **Open item from update 17, closed.** The paper claimed proteomic support for
  all 60. Datasets S3 and S5 list the peptides; downloaded and extracted for the
  26 loci whose clones map to no current gene record. 23 carry peptides, 49
  unique.
- **Method.** UniProt peptide search, human, unreviewed included; then every
  matched entry fetched as FASTA and substring-matched against the 49 locally, so
  per-peptide attribution is exact rather than inferred from a merged answer.
- **Result: 21 of 49 peptides match NO human UniProt entry.** The 28 that match
  land in 12 entries. Of the 23 testable loci, **11 have no surviving match**.
- **And no entry has protein-level evidence: PE 1 = 0, PE 2 (transcript level) =
  11, PE 5 (Uncertain) = 1**, the last carrying "CAUTION: Product of a dubious CDS
  prediction." 10 of 12 unreviewed. 11 of 12 are NAMED AFTER THE cDNA CLONE.
- **Stated as a curatorial judgement, not as proof no peptide existed** - and it is
  the same standard Wu et al. used to retire CLLU1's peptide.
- **The pattern now has a name in the module:**
  `translation_stops_where_transcription_did()` - transcribed yes, translated no,
  functional never reached. Each rung loses the evidence of the one below.
- **Still open.** The 3 unannotated loci with no peptides listed were not tested.
  PRIDE and PeptideAtlas were not queried directly, only UniProt's acceptance of
  their evidence. Whether any peptide is uniquely assignable to its locus (short
  peptides can be shared) was not checked sequence by sequence.

### 8 update 19: checking the last 3 found an error of mine (2026-12-26)

- **Asked:** the 3 unannotated loci with no peptides listed. **Found:** only ONE of
  them truly has none. The other two were a parsing failure of mine.
- **The error.** These .doc files store some text 8-bit and some UTF-16; my first
  extraction read only the 8-bit strings and dropped part of the document.
  Corrected parse: **25 of 26** loci carry peptides (not 23), **51** tested (not
  49), **14** UniProt entries matched (not 12).
- **Conclusion unchanged and slightly stronger.** Both recovered peptides match
  entries - and both of those entries are transcript-level or Uncertain. So:
  **PE 1 = 0 out of 14**, transcript level 12, Uncertain 2. 21 of 51 peptides
  still match nothing. 11 loci still have no surviving match.
- **Why it is written down.** The error understated the evidence AGAINST this
  repository's position, which is the direction a bias is easiest not to notice.
  Also renamed two functions whose names claimed "most" for what are large
  minorities (21 of 51, 33 of 73).
- **The one real gap: ENSG00000227316**, from Table S1 (the half drawn from
  current annotation), one cDNA clone AK074445.1, no peptide in either dataset in
  either encoding - against the paper's claim that all 60 have "both
  transcriptional and proteomic evidences".
- **Still open.** PRIDE and PeptideAtlas not queried directly; whether any peptide
  is uniquely assignable to its own locus was not checked sequence by sequence.

### 8 update 20 - PRIDE and PeptideAtlas, asked directly (2026-12-26)

The open item from update 19, closed. **Two findings go against this
repository's position and one more correction is mine.**

- **Parser fixed properly.** Datasets S3/S5 re-read with a Word 97 piece-table
  reader (olefile) instead of `strings`. Recovered a truncated locus ID
  (ENSG00000221972), a dropped 5-residue peptide (`IILEK`), and a
  **misattribution** - two peptides filed under ENSG00000232330 belong to
  ENSG00000221972, which is outside the 26. **Peptides for the 26: 51 -> 49.
  Matching nothing: 21 -> 19.** Both misattributed peptides had matched nothing,
  so this makes the case here slightly WEAKER. Locus counts, 14 entries and
  PE 1 = 0 unchanged.
- **Attribution.** PeptideAtlas supported **1** of the 60 (two peptides,
  ENSG00000225917). The other **59 rest on PRIDE alone**. The paper's "two
  proteomic databases" is one database and a footnote.
- **PRIDE: all 181 claims confirmed.** All 72 cited experiments still in the
  legacy archive as deposited 2010 XML; each downloaded, gzip-integrity checked,
  identifications extracted; every (locus, experiment, peptide) claim looked up in
  the experiment it names. **181 of 181, 147 of 147 distinct peptides, zero
  citation errors.** Their bookkeeping is sound and that is worth stating.
- **PeptideAtlas: nothing reproduces.** 11 builds checked (2 main, 9 plasma, the
  oldest 2009-11, before the paper), each size-verified against Content-Length.
  **Zero of 148 peptides in any plasma build at any date**, though the sources are
  plasma datasets. One exception: ENSG00000214707, 3 peptides in the current main
  build. `PAp00005606`, `PAp00377577` and `PAp00140670` absent from all 11.
- **The real distinction: reported vs reproduced.** PRIDE holds what submitters
  deposited at their own confidence; PeptideAtlas reprocesses raw files uniformly
  at one threshold (FDR 0.0002 in 2016, 0.00008 now). The paper answers the first
  question correctly for all 60. Nobody has answered the second for any of them.
  Weaker than "the evidence was wrong", and what the data support.
- **What the evidence is.** Top ten experiments cover 44 of 60 loci; all ten are
  human blood plasma; nine are one submission, `Human Plasma Proteome
  profile(YPRC)`, with **no publication reference**. 18 of 60 claimed on one
  peptide, 15 of those on one peptide in one experiment. PeptideAtlas canonical
  requires "two distinct, uniquely mapping peptides".
- **Uniqueness closed, in the paper's favour.** 49 peptides vs 42,560 reviewed
  human entries with isoforms: **42 in no reviewed protein, 7 in exactly one, and
  in all seven it is the locus's own**. **0 shared with a different known
  protein.**
- **The peptideless locus is a supplement swap.** Table S1 and Dataset S3 are both
  27 and are not the same 27: ENSG00000227316 is in S1 with no peptide row;
  ENSG00000230891 has a peptide row and is not in S1.
- **Method errors caught and fixed mid-task.** (1) The first PRIDE fetch accepted
  truncated downloads silently - `curl | zcat | grep | sort` returns the exit
  status of `sort`, so a 74MB-of-77MB stream looked like a clean zero-peptide
  result. Redone with `--fail`, retries and `gzip -t` on every file. (2) The first
  PeptideAtlas sweep searched all 148 peptides against the main build and found
  nothing - but 146 of them were never claimed to be in PeptideAtlas, so that
  statistic was close to meaningless until the attribution was parsed.
- **Still open.** Whether PeptideAtlas ever ingested the specific YPRC raw files
  is not established, so the absence cannot be attributed with certainty to
  stricter reprocessing of the same data. The earliest downloadable *main* human
  build is 2016-01, five years after the paper, so the 2010 main build the paper
  searched cannot be inspected. PeptideAtlas was not asked whether these loci's
  predicted proteins are "not observed" by name.

### 8 update 21 - calibrating the PeptideAtlas absence (2026-12-26)

Update 20's headline had two holes. Both closed, and one of them walks back my
own emphasis from the same day.

- **Hole one, the search database.** An engine only reports peptides in the
  database it searches; if these ORFs were absent, the result is guaranteed and
  meaningless. Downloaded the 2010-05 plasma build's own `Homo_sapiens.fasta`
  (165 MB, byte-verified): 198,259 real entries plus 98,813 decoys. **131 of the
  148 claimed peptides are in the real search space; 0 match only a decoy.**
  PeptideAtlas was looking for them. 20 of the 60 genes appear by ENSG tag.
- **Hole two, selection.** The 148 were chosen BECAUSE they map to unannotated
  ORFs - the obscure tail by construction - while most plasma peptides belong to
  abundant well-studied proteins that any reanalysis redetects. Uncontrolled, the
  comparison overstates the case.
- **The control.** Pooled all 72 experiments' peptides (315,078 distinct),
  bucketed by how many of those experiments contain each one (a within-data proxy
  for identification solidity, no annotation needed), and compared claimed
  peptides only against others in the same bucket. Seen-in-one-experiment:
  **others 28.9%, claimed 0.0%**. Overall **expected 44.4, observed 3,
  P ~ 8e-16**. The selection effect does not explain it.
- **Calibration also answers update 20's open item.** Whether PeptideAtlas ingested
  the YPRC data: it covers it substantially - 30.1% of the YPRC cluster's peptides
  are in the current main build, 32.9% across all 72. So absence is informative.
- **WALK-BACK.** Update 20 leaned on "zero in any plasma build at any date",
  including pre-paper builds. True but nearly empty: matched expectation for the
  2010-05 plasma build is only **3.0**, so zero gives **P ~ 0.05 and settles
  nothing**. Current plasma: expected 8.3, P ~ 2.5e-4, suggestive only. **The
  result that holds is the current main build.** Older plasma builds are
  consistent with the finding, not support for it.
- **Still open.** The 17 peptides outside the 2010 search space are untested and
  excluded rather than counted either way. The matched proxy controls for
  reproducibility within this data, not for peptide-level physicochemical
  detectability (length, charge, ionisation), which was not modelled.

### 8 update 22 - the calibration redone exactly (2026-12-26)

Update 21 had two faults, found when the 695 MB current-build search database
finished downloading. **The correction makes the result stronger, so it gets more
scrutiny, not less.**

- **Fault one, mine: `grep -oF -f` reports NON-OVERLAPPING matches.** With 315,078
  patterns, peptides nested inside other matching peptides are never printed, so
  grep-based membership testing undercounts. grep: 148,719 pooled peptides in the
  search space. Exact Aho-Corasick (pyahocorasick via uv, reports all overlaps):
  **178,065**. A fifth more. The 2010 figure of 131 used whole-blob substring
  tests, not grep, and is exact - it stands.
- **Fault two: searchability was only checked for the 2010 database.** The strong
  claim is against the CURRENT main build, whose search space holds **95 of the
  148, not 131**. Update 21 left its own headline carrying the hole it had just
  closed for 2010. These sequences are leaving the protein databases for the same
  reason the annotation retired the genes.
- **Redone, both groups restricted to the current search space, exact matching:**
  seen-in-one-experiment **others 51.2%, claimed 0.0% of 81**. Overall
  **expected 50.3, observed 3, among 95 searchable, P ~ 3e-18**.
- **Restricting RAISED the baseline** (28.9% -> 51.2%) because about half of all
  these experiments' peptides are unsearchable now too, diluting the old baseline.
  So update 21's 44.4/3 was conservative, not inflated - but computed the wrong
  way, and is superseded.
- **Named ceiling on the claim.** Matched on reproducibility, NOT on
  physicochemical detectability (length, charge, ionisation). The claimed
  peptides run longer than average (median 17, max 46). A detectability-matched
  control could shrink the gap and has not been run. Until it is, that is the
  limit of what this supports.

### 8 update 23 - the detectability control (2026-12-27)

The gap named at the end of update 22, closed. It also cost me the claim I had
used to name it.

- **The claimed peptides are compositionally ordinary.** Against 177,970
  searchable background peptides from the same 72 experiments: median length
  **16 vs 16**, mean 17.7 vs 16.9, ends in K/R 88.4% vs 91.3%, no missed cleavage
  38.9% vs 42.2%, mean basic residues 2.14 vs 2.05, cysteine 44.2% vs 33.8%.
- **MY CLAIM WAS WRONG.** Update 22 said these "run longer than average" and
  offered that as the reason to doubt the finding. There is no length difference:
  identical medians, 0.8 of a residue between the means. I compared the claimed
  median against nothing. Named because it was the stated ground for the doubt.
- **The control.** Each claimed peptide matched only against background peptides
  sharing its length band, tryptic C-terminus, missed-cleavage count, cysteine
  presence, and experiment count. **Expected 46.6, observed 3, P ~ 1e-16**, all 95
  matched with >= 30 controls per stratum. At >= 100 controls: 92 matched,
  expected 45.9, observed 3. Detectability matching moved the expectation 50.3 ->
  46.6, about 7%.
- **Sensitivity.** Matched recovery 49.1%, claimed 3.2% - a **15.5-fold**
  shortfall. An unmeasured physical property would have to suppress detection
  fifteenfold in otherwise ordinary peptides to explain this with the
  identifications intact.
- **Still open.** Cysteine is the one feature genuinely out of line (44.2% vs
  33.8%) and is matched on as presence/absence only, not count or modification
  state. The control uses compositional features throughout; no published
  hydropathy scale was applied, deliberately, to avoid leaning on a numeric table
  from memory. Retention-time and charge-state modelling would need the raw
  spectra, which were not downloaded.

### 8 update 24 — the raw spectra (2026-12-27)

Asked for the instrument output behind the 60 loci. Downloaded all 72 cited
legacy PRIDE experiments in full (0.5 GB, gzip-verified, 0 failures) and opened
the `mzData` sections.

**Found:**
- 37 of 72 experiments deposited **no spectra at all**. 139 of 181 claims and
  **33 of 60 loci** rest entirely on identifications with no measurement behind
  them. The whole YPRC cluster (17 experiments) deposited zero.
- Deposited search scores answer the question anyway. Against Washburn, Wolters
  & Yates 2001 (*Nat Biotechnol* 19:242, read at source): **1 of 195** scored
  claims qualifies — but only **2.29%** of the 742,460 other identifications in
  the same files do either. The deposits were never filtered; YPRC declares
  `<Threshold>0.0</Threshold>`. Claims sit at the **42nd percentile** of their
  own files.
- For the 47 claims that do have a spectrum: assigned sequence explains 5.3% of
  top peaks vs 2.4% reversed / 1.8% shuffled (34/47 individually, paired
  permutation p < 0.0001) — **not noise**. Matched controls reach 7.6%
  (p = 0.0027). **0 of 47** reach a 20% bar that 6.9% of controls clear.

**Method notes:** masses derived from fetched NIST monoisotopic atomic masses
plus residue elemental compositions, never a recalled table; validated by
reproducing the deposited precursor masses as the 0/+1/+2/+3 Da isotope ladder.
Decoys are reversed (C-terminus fixed) and shuffled versions of each assigned
sequence, so the assay is self-calibrating and the linkage was confirmed sound
(real beats decoy 6× on experiment 8322 before any claimed peptide was scored).

**Correction to my own framing:** I told the user the remaining gap would need
"the raw spectra, which were not downloaded," implying they existed. For three
quarters of this evidence they never did.

**Still open:**
- The 47 spectra are 32-bit floats from ion traps; ±0.5 Da is generous and a
  tighter tolerance was not tried.
- Only b/y singly-charged ions were modelled — no a/c/z/x ions, no neutral
  losses, no doubly-charged fragments. Richer ion types would raise both
  claimed and control match rates; the direction of the gap is unlikely to
  change but the magnitudes would.
- No modifications were allowed in fragment matching. Oxidised methionine and
  carbamidomethyl cysteine are the obvious candidates; carbamidomethyl was
  computed and tested at the precursor level but the search parameters for each
  submission were not read, so modification state per experiment is unconfirmed.
- 2,694 of 4,145 PSMs in experiment 8322 do not match their linked spectrum's
  precursor mass at any charge, with modes near −16/−32/−48 Da. That pattern was
  not run down. It may be a modification, a converter artefact, or genuinely bad
  assignments; it affects controls and claims alike so it was left alone.
- `<Threshold>0.0</Threshold>` was read as "no threshold declared", which is the
  natural reading but not certain — PRIDE 2.1 may use 0.0 for "not reported".
  The score distributions carry the argument regardless.

### 8 update 25 — step 1 of 3, rung 5 reopened (2026-12-27, IN PROGRESS)

User asked for three steps in sequence: (1) finish rung 5, (2) red-team our own
numbers, (3) specify the interface experiment that does not exist. This is
step 1, interrupted mid-way by a WSL restart; everything below is verified at
source and committed so the restart costs nothing.

**Scratchpad loss, and the fix.** The tmpfs scratchpad was cleared between
turns, destroying 1.1 GB of PeptideAtlas builds, the 72 PRIDE experiments and
every analysis script that produced updates 20-24. The findings survived only
because they were written into `denovo.py`. The reusable pipeline is therefore
now IN THE REPOSITORY at `bitrate/proteomics_tools/` (`spectra.py`,
`digest.py`), not in scratch.

#### (a) Knowles and McLysaght's three genes, given the proteomics test

UniProt, queried fresh 2026-12-27 — **0 of 3 at protein level**:

| gene | accession | length | protein existence |
| --- | --- | --- | --- |
| CLLU1 | Q5K131 | 121 aa | Evidence at transcript level |
| C22orf45 / ADORA2A-AS1 | P86434 | 159 aa | **Uncertain**, "CAUTION: Product of a dubious CDS prediction" |
| DNAH10OS | P0CZ25 | 163 aa | Evidence at transcript level |

Lengths match Knowles and McLysaght's reported 121-163 aa range.

PeptideAtlas main builds, tryptic digest (2 missed cleavages, 6-50 aa) plus a
substring sweep that catches semi-tryptic evidence:

- **2016-01 build (1,166,164 peptides): all three genes ZERO.**
- **2026-01 build (5,367,334 peptides):**
  - CLLU1: **0**
  - DNAH10OS: 0 tryptic, **1** atlas peptide inside the protein (WGGGLSPR)
  - C22orf45: **1 exact tryptic hit** (REQSQKPCSNGGPAAAGEGR) and **3** atlas
    peptides inside the protein (also APSLATLK, SNSNAVGTSSGWNR)
- **HIIYSTFLSK (PAp00140670), the peptide the literature named for CLLU1:
  absent from both builds.** Confirms Wu, Irwin and Zhang's note independently.

**The result that cuts against this repository.** All four peptides map to
exactly ONE reviewed human protein each — their own (42,560 reviewed entries
with isoforms scanned; no other entry contains any of them). PeptideAtlas's own
canonical rule is "proteins seen with 2 distinct, uniquely mapping peptides".
**C22orf45 has three.** If they are uniquely mapping in PeptideAtlas's own
reference database too, then C22orf45 — the one UniProt calls a dubious CDS
prediction — MEETS the atlas's canonical threshold, and this repository must
say so.

**NOT YET SETTLED, and the reason:** uniqueness was tested against reviewed
SwissProt only. PeptideAtlas maps against a much larger set (RefSeq, GENCODE,
Ensembl predictions). The authoritative file is
`builds/human/202601/APD_ensembl_hits.tsv`, **11.75 GB** — too large for the
7.6 GB scratchpad, so it must be streamed and filtered. That stream was running
when the restart was requested and was killed by me; it had found no hits yet,
which means nothing either way. **Resume here.** The short peptides APSLATLK
and WGGGLSPR (8 aa each) are the ones most likely to map elsewhere.

#### (b) BSC4's ancestral translation, and two corrections

**Namy, Duchateau-Nguyen, Hatin, Hermann-Le Denmat, Termier and Rousset 2003,
Nucleic Acids Res 31:2289-2296, PMC154216, READ AT SOURCE.** BSC4's gene name
comes from THIS paper: "BSC" is Bypass of Stop Codon, and BSC4 is YNL269W, one
of 58 SORFs (two ORFs separated by a single stop codon) and one of eight with a
bypass level of 3-25%. Their table gives **YNL269W ORF1 = 396 bp**, which is
exactly the 132 codons this repository records as BSC4's length, and ORF2 =
321 bp. BSC4 carries the STOP-CAA N(-A)A context "very similar to the sequence
first identified in the TMV virus", found "in BSC4 but not in the other BSC";
an 18 bp fragment of it alone gave **9% readthrough**. Only IMP3 and BSC4
showed increased readthrough under Sup35p depletion, so both are bona fide
eRF3-dependent readthrough. **This repository recorded BSC4's length but never
recorded that the gene is named for stop-codon bypass, or that 9% of its
product runs on through a further 321 bp.**

**Weisman 2022, J Mol Evol 90:244-257, READ AT SOURCE (full text PDF).** Two
things, and both matter:

1. The ancestral-translation claim, verbatim: "In a ribosome profiling dataset
   of the closest outgroup S. paradoxus (McManus et al. 2014), I find extremely
   low but nonzero expression (~ 0.2 RPKM), suggestive of ancestral 'leaky'
   translation." Note what this is: the REVIEW AUTHOR'S OWN reanalysis, hedged
   ("suggestive"), at a level that is near any ribosome-profiling noise floor,
   with no methods given. It is not McManus et al.'s conclusion. Weight it as
   weak — but it points the same way as Cai et al.'s own finding that the
   orthologous noncoding sequences are transcribed. The raw material was not
   inert DNA, and may not even have been untranslated DNA.
2. **A direct challenge to the half of the bar BSC4 currently PASSES**, from an
   author sympathetic to de novo genes: "It is not clear if BSC4, and not some
   other feature captured by the deletion, is responsible for this phenotype."
   This repository scores BSC4 as clearing FUNCTION_DEMONSTRATED solely on the
   synthetic lethality with DUN1/RPN4. **If Weisman's caveat stands, BSC4 drops
   from 2 of 3 to 1 of 3 and rung 5 has no candidate above 1 of 3.**

**Pan et al. 2006, Cell 124:1069-1081, abstract READ AT SOURCE** (body
paywalled, no PMC copy). It is "a global genetic analysis of synthetic fitness
or lethality defect (SFL) interactions" — a genome-wide screen, not a dedicated
test of BSC4. That is consistent with Weisman's caveat. BSC4's specific
attribution still cannot be checked without the body or its supplement.

**Bungard, Copple, Yan, Chhun, Kumirov, Foy, Masel, Wysocki and Cordes 2017,
Structure 25:1687-1696, abstract READ AT SOURCE** (Elsevier body paywalled).
What the product actually is, in their words: Bsc4 "folds to a partially
specific three-dimensional structure", "forms soluble, compact oligomers with
high beta sheet content and a hydrophobic core, and undergoes cooperative,
reversible denaturation" — those are native-like and must be reported — but it
"lacks a specific quaternary state, however, existing instead as a continuous
distribution of oligomer sizes, and binds dyes indicative of amyloid oligomers
or molten globules", which they summarise as "a rudimentary fold".

**Stale note corrected.** Thread 6 records that the 2023 "four classic de novo
genes" preprint "could not be fetched (403)". It was fetched today from
biorxiv.org/content/10.1101/2023.05.28.542624v2.full, and it is the same work
as Bozorgmehr 2024 already read in full in update 14 — the bioRxiv metadata
names the author "Joseph Hannon", i.e. J. Hannon Bozorgmehr. Not a new item.

#### Still to do in step 1
- Finish the C22orf45 uniqueness test against PeptideAtlas's own database.
- Decide, and record, whether Weisman's caveat drops BSC4 to 1 of 3.
- Write the whole of (a) and (b) into `denovo.py` with tests.

### 8 update 26 — step 1(b) finished: BSC4 attacked (2026-12-27)

Second half of step 1. Target was this repository's own best candidate.

**Namy et al. 2003, NAR 31:2289-2296, PMC154216, READ AT SOURCE.** BSC = Bypass
of Stop Codon; BSC4 = YNL269W; 58 SORFs found, 8 with 3-25% bypass; ORF1 396 bp
(= the 132 codons already recorded, confirming identity), ORF2 321 bp; the
STOP-CAA N(-A)A / TMV-like context is in BSC4 and no other BSC; an 18 bp
fragment gave 9% readthrough; IMP3 and BSC4 are the two eRF3-dependent cases.
Never recorded here before.

**SGD REST API, queried 2026-12-27** (`/backend/locus/YNL269W/interaction_details`):
141 curated interaction records, **all 141 classified high-throughput**. 139
genetic: 131 Costanzo 2016, 2 Pan 2006, 6 singletons. Experiment types: 127
Negative Genetic, 7 Positive Genetic, 2 Synthetic Lethality, 1 each Dosage
Growth Defect / Synthetic Growth Defect / Synthetic Rescue. The 2 synthetic
lethals are DUN1 x BSC4 and RPN4 x BSC4, both `note: "confirmed by RSA"`, both
`reference: Pan X, et al. (2006)`, `mutant_type: unspecified`. The 2 physical
records are both **Affinity Capture-RNA** (Hasegawa 2008, Schenk 2012) - the
transcript, not the protein. **Proteins known to dock with Bsc4p: zero.**

**Weisman 2022, J Mol Evol 90:244-257, READ AT SOURCE.** The challenge to the
half BSC4 passes: "It is not clear if BSC4, and not some other feature captured
by the deletion, is responsible for this phenotype." Also the ancestral claim
(~0.2 RPKM, S. paradoxus, her own reanalysis of McManus 2014, hedged).

**Bungard et al. 2017, Structure 25:1687-1696, abstract READ AT SOURCE.** "A
rudimentary fold": native-like (compact oligomers, high beta sheet, hydrophobic
core, cooperative reversible denaturation) AND non-native-like (no specific
quaternary state, continuous oligomer size distribution, amyloid/molten-globule
dye binding). Both sides recorded.

**Also checked and corrected:** Weisman cites "Li et al. 2010" alongside Pan
2006 for the BSC4 phenotype, but Li et al. 2010 is the MDF1 paper. SGD confirms
Pan 2006 is the sole source. Pan 2006 itself (Cell 124:1069-1081) is abstract
only - a genome-wide SFL screen; body paywalled, no PMC copy.

**THE CALL: contested, NOT flipped.** FUNCTION_DEMONSTRATED stays passing.
Reasons: (1) Pan et al. confirmed both interactions by random spore analysis
within their own study, which is real evidence; (2) flipping it would
over-correct toward this repository's own thesis, which is the bias this work
guards against. Both scores are reported in `denovo.py`: **2 of 3 as scored,
1 of 3 if the caveat stands.** 685 tests, pylint 10.00/10.

**Still open on BSC4:**
- Pan et al. 2006's body and supplement (the actual screen data for BSC4) were
  not obtained. The RSA confirmation is taken from SGD's note, not from the
  paper.
- Bungard 2017's body is paywalled; only the abstract was read.
- Whether the 9% readthrough product has ever been detected as protein, or has
  any phenotype of its own, was not searched.
- Whether anyone has tested a clean BSC4-ORF-only deletion (as opposed to the
  deletion-collection construct) was not searched.

### 8 update 27 — step 1(a) finished: C22orf45 clears the atlas's own rule (2026-12-27)

Completes step 1. **The headline is a result against this repository.**

**UniProt, 2026-12-27:** 0 of 3 at protein level. CLLU1 Q5K131 121 aa and
DNAH10OS P0CZ25 163 aa are "Evidence at transcript level"; C22orf45 P86434
159 aa is "Uncertain" with "CAUTION: Product of a dubious CDS prediction."
Lengths sit inside the published 121-163 aa range.

**PeptideAtlas, tryptic digest (2 missed cleavages, 6-50 aa) plus substring
sweep.** 2016-01 build (1,166,164 peptides): all three ZERO. 2026-01 build
(5,367,334 peptides): CLLU1 0, DNAH10OS 1, **C22orf45 3**. HIIYSTFLSK
(PAp00140670) absent from both builds - Wu, Irwin and Zhang's note confirmed
independently for the second time by a separate route.

**The uniqueness test, done against the atlas's own database.** The 11.75 GB
`APD_ensembl_hits.tsv` stream was abandoned: with `--retry` each attempt
restarts the whole transfer, so it would never finish. Used
`builds/human/202601/Homo_sapiens.fasta` instead - the build's own SEARCH
DATABASE, 694,983,371 B, downloaded complete and byte-exact against
Content-Length, curl exit 0. 2,445,796 entries, 1,052,602 decoy-labelled,
**1,393,194 real**. Each of the four peptides
(REQSQKPCSNGGPAAAGEGR, APSLATLK, SNSNAVGTSSGWNR for C22orf45; WGGGLSPR for
DNAH10OS) occurs in **exactly one** real entry - its own protein.

**So C22orf45 meets PeptideAtlas's stated canonical rule of "two distinct,
uniquely mapping peptides", with three.** The gene UniProt calls a dubious CDS
prediction and NCBI calls ncRNA clears the bar all sixty failed. Three
authorities disagree about one locus and the disagreement is recorded, not
resolved in the congenial direction. DNAH10OS's one peptide is below a rule
needing two; CLLU1 has none.

**693 tests, pylint 10.00/10.**

**Still open:**
- "Uniquely mapping" in PeptideAtlas's formal sense also runs through their
  protein-grouping logic. Three peptides each hitting one entry of 1,393,194 is
  as close as can be got without their internal tables; whether PeptideAtlas
  itself lists P86434 as canonical was not read off their protein pages (the
  CGI endpoints are behind the anti-bot gate).
- Whether C22orf45's three peptides come from one experiment or several, and at
  what FDR, was not checked - the per-peptide provenance needs the build's
  sample tables.
- The 2010 main build the papers actually searched is still not downloadable;
  2016-01 remains the earliest.
- Knowles and McLysaght's bar position is unchanged by this: the rung-5 bar
  asks for ORF absence, named substitutions and demonstrated FUNCTION. Peptide
  evidence speaks to whether a protein exists, not to what it does. C22orf45
  still has no function evidence of any kind, so it stays at 2 of 3.

### 8 update 28 — step 2 finished: the red team turned on ourselves (2026-12-27)

New module `bitrate/redteam.py` + `test_redteam.py` (17 tests). Six findings
against this repository's own two load-bearing numbers.

**FIXED (both fixes weaken our own argument):**

1. **The empirical hole was overstated in our favour, in our own words.**
   `scaling.py` said "no measurement of any kind exists" between 42 and 176
   bits, contradicting its own table three lines above. Four entries sit inside:
   Durston 2007 46.0 (alignment), Gianni 2026 53.2 (landscape), Taylor 2001 76.4
   (patterned), Tian and Best 2017 79.7 (computed). True claim: nothing COUNTED
   IN A POOL. Added `scaling.what_is_inside_the_hole()` so it cannot recur, and
   a test asserts the old sentence is gone from the file.
2. **`LARGEST_DNA_LIBRARY` was 1e14, marked `[summary]`, never read at source -
   and the whole ceiling rested on it.** Verified: Komarova and Kuznetsov 2019,
   Molecules 24:3598, read at source - 1e15 "is relatively simple to obtain
   during chemical synthesis", and larger libraries are used but "not fully
   represented". Raised to 1e15; ceiling 46.5 -> 49.8 bits. Stale prose
   references to "47 bits" fixed in scaling.py, levels.py (x2), devolve.py.
   **Consequence we now have to carry: an 8-bit band (42-50) that existing
   libraries CAN reach and in which nothing has been counted anyway. The
   instrument limit does not explain that part of the hole.**

**STATED, not fixed:**

3. `hole_is_unreachable()` carries an unexplained `+5.0` slack. NOT removed: the
   predicate passes without it (42 <= 50) so it is not load-bearing, and
   deleting it quietly would hide that it was ever there.
4. `threshold.jump_limit` assumes exactly ONE TRIAL PER CELL and never says so.
   Cuts both ways, neither bounded: upward, a cell presents mutations at many
   loci (every 1000x adds ~10 bits); downward, shared ancestry means a clonal
   1e12 is nowhere near 1e12 independent draws. window.py already makes the
   larger correction (which cells count at all), so the limit is not used
   naively.
5. **The 3.3-bit "best measured building" figure measures the TARGET, not the
   building.** Yona 2018: 4 of 40 random sequences were promoters with NO
   mutation, so F = 0.1 and I = 3.3 bits is the information content of being a
   promoter. Evolution supplied 0 bits in those four. devolve.py now prints the
   caveat. The accurate statement is stronger than the loose one.
6. Cells-ever (1e39-1e40, Crockford et al. 2023) is abstract-only with the
   1e28 cells/Gt conversion inferred here - already documented honestly in
   window.py, recorded so the audit is complete. The 133-bit figure has never
   been checked against the paper's own arithmetic.

**WHAT SURVIVES.** No conclusion overturned; one shrunk, and it is the
centrepiece. Holds: nothing counted above ~42 bits; the blind-jump limit caps a
single simultaneous draw near 130 bits (but bounds all-at-once only, which
nobody claims); measured construction tops out far below the hard cases.
**Shrinks: "the hole is beyond reach of any experiment."**

710 tests, pylint 10.00/10 (the two pre-existing denovo.py messages only).

**Still open from the audit:**
- `LARGEST_PROTEIN_LIBRARY = 1e13` is still unverified; a test now enforces that
  it keeps its `[summary]` marker until someone reads a source.
- The 8-bit reachable-but-uncounted band has no explanation. Worth asking why:
  publication bias, the cost of a 1e15 screen with a hard readout, or something
  about which functions are assayable at all.
- Trials per cell is not bounded in either direction and probably could be, at
  least crudely, from mutation rate x loci x generations.
- Crockford et al. 2023 full text still not obtained.

### 8 update 29 — step 3 finished: the missing experiment, specified (2026-12-27)

New module `bitrate/firstinterface.py` + `test_firstinterface.py` (15 tests).
Thread 5 has never had a measured cost for a FIRST interface arising unguided;
this writes down the experiment that would supply one.

**Five conditions, each because an existing item fails it:** no scaffold
(PANCS-Binder is an affibody), no computational triage (Yang 2026 docks first),
target fixed and not co-evolved (the complementarity test turned on the
experiment), a first interface rather than a re-specified one (ParD3/ParE),
readout fixed before the library is seen.

**Capacities read at source** - Fan et al., Acta Pharm Sin B, PMC11365444:
"phage display libraries (library size: 10^10), ribosome and mRNA display
libraries (library size: 10^12), YSD libraries (library size: 10^7)". Other
reviews put cell-free display at 1e13-1e15; both figures are carried and the
verdict is printed both ways.

**The wall:** 3e-12 (38.3 bits) on verified capacity; 3e-15 (48.2 bits)
optimistically.

**THE RESULT, AND IT IS NOT THE CONVENIENT ONE.** This repository's own anchors
put the likely density near 1e-11 (36.5 bits), because 42 of 96 targets gave
nothing in 1e10 trials WITH a designed scaffold and an undesigned library must
do worse. A 3e11 library is INSIDE cell-free display's verified 1e12 capacity.
**So the experiment is reachable today and simply has not been run.** That is a
finding about the field, not about biology, and it is reported as such rather
than being presented as an impossibility.

What stops it is diversity, not money: 1e12 molecules is ~1.7 pmol of DNA, and
1e15 is ~1.7 nmol. Both routine quantities. Keeping that many sequences
DISTINCT through synthesis, translation and several selection rounds is the
constraint, which is why transformation caps the cell-based platforms.

**Partial resolution of red-team finding 2's leftover:** the protein-library
figure (`LARGEST_PROTEIN_LIBRARY = 1e13`) now has sources bracketing it - 1e12
from Fan et al. read at source, up to 1e15 from other reviews. The spread is
three orders of magnitude. The constant keeps its `[summary]` marker because no
single source was read that supports 1e13 itself.

**Scale caveat applied** (the user's standing framing note): this prices ONE
interface - level 1 of six. It says nothing about parts per cell, differentiated
cells per body, organs, inter-organ dependencies, signalling, or the time
window. A number here closes the smallest gap in the stack.

725 tests, pylint 10.00/10.

**Still open:**
- Nobody was asked why a 3e11 undesigned library has not been run. Publication
  bias, the difficulty of a readout that is not engineered, and the fact that
  condition 5 conflicts with how selections are normally optimised are all
  candidates. Not investigated.
- The density anchors are this repository's own and two of the three are weak
  (a small-molecule binder and a short peptide with an engineered readout).
- No cost in money was estimated; only molecule counts, which are derived from
  Avogadro and are not the binding constraint.

### 8 update 30 — the premise was wrong: it was run in 2001 (2026-12-27)

User: "Find out why nobody has run that 3e11 library experiment".

**The first thing I did was test the premise, and it failed.** Update 29's claim
that the experiment was "possible and nobody has run it" rested on this
repository's own four-item interface table, not on a literature search. That is
the same mistake the red team found in update 28 (a module contradicting its own
table three lines apart), made again in a different direction.

**Wilson, Keefe & Szostak 2001, *PNAS* 98:3750–3755, PMC31124 — read at source.**
~1e13 molecules of **88 contiguous random amino acids**, "without the aid of
disulfide bridges or engineered scaffolds", against **streptavidin**, yielding
**20 distinct binders**, best *K*d **5 nM**. Conditions 1, 2 and 4 satisfied, at
**30×** the 3e11 the specification asked for. Density ≈ 2e-12 ≈ **38.9 bits**,
which sits on the computed wall from the other side.

**What survives, and it is narrower:** condition 3 is the dodge, and it lives in
the target.
- Every hit carries **HPQ**; the structures show it "inserts itself into the
  biotin-binding cleft". A pocket, not a surface.
- Most carry **two** HPQ motifs spanning two of the tetramer's four biotin sites
  (SB1 `HPQ`-19-`HPQ`, *K*d 5.7 nM; SB2 4.8 nM; SB5 110 nM) — the nanomolar
  figures are **avidity**.
- **HPQ was already known** from phage display (Strep-tag II `SNWSHPQFEK`, *K*d
  13,000–72,000 nM), so the selection rediscovered a motif.
- Context is not incidental: a non-selected `HPQ`-19-`HPQ` construct bound at
  **0.16%** of SB1's level versus 86%.

**The other scaffold-free mega-library success is optimisation.** The MDM2 work
(PMC3057987) selects large random libraries explicitly to improve on **DI**, a
known phage-derived binder, at MDM2's known p53-binding cleft. Fails condition 4.

**The denominator is unpublishable — verified at source.** Trifonov, Sames &
McAllister 2026, *Biochemistry* 65:1998, PMC13348032: "It is likely that this is
a much more common occurrence than is suggested by reports in the literature, as
'failed selections' are not easily publishable." This is the structural reason
the number does not exist: the field publishes hits, and a frequency needs misses.

**Condition 5 is incompatible with ordinary practice.** Selections are tuned
until enrichment appears. That is necessary, and it is exactly what makes the hit
count uninterpretable as a frequency.

**Net effect on thread 5.** The specification stands; which condition does the
work changed. Not library size — **target choice** and **the missing
denominator**. Honest statement of the gap now: *the scale is routine; the target
has never been arbitrary, and the failures have never been counted.*

Code: `bitrate/firstinterface.py` gains `why_nobody_has_run_it`,
`it_was_actually_run`, `what_wilson_actually_priced`,
`the_target_choice_is_the_loophole`, `the_denominator_is_unpublishable`, the
Wilson constants and a Wilson row in `ANCHORS`; `bitrate/test_firstinterface.py`
gains `CorrectionTest` (9 tests), one of which asserts the old claim is gone from
the file rather than merely qualified. 734 tests, pylint 10.00/10.

**Still open after this update:**
- Wilson 2001's supplementary material was not read; the 0.16% and 86% figures
  and the per-clone *K*d table come from the main text.
- No study was found that ran an undesigned mega-library against a target with
  **no** known peptide-binding pocket. That absence is now the claim, and it
  rests on a literature search, not on an exhaustive one.
- The MDM2 paper was read at abstract and introduction level only.
- Whether anyone has deposited raw round-by-round counts (which would supply the
  denominator without a publishable negative) was not checked.

### 8 update 31 — reading the Methods corrected four of my own numbers (2026-12-27)

Update 30 was written from Wilson 2001's abstract and introduction. Reading the
Methods and Results corrected **four figures and one framing**, and turned up the
strongest finding in the paper.

**Corrections to update 30, all against my own write-up:**

| I wrote | The paper says |
| --- | --- |
| library ≈ 1e13 | "6.7 × 10^12" displayed peptides (Methods); 1e13 is the abstract's rounding |
| "every one of the 20 binders carries HPQ" | "Nineteen of the 20 clones have at least one HPQ motif" |
| "most carry two HPQ motifs" | "five clones contain two such motifs" — a quarter |
| "0.16% of SB1's level" as the paper's comparison | the authors compare to Strep-tag II: "bound only 4-fold better". The 0.16-vs-86 reading is **this repository's**, off Table 2 |
| implied density 2e-12 = 38.9 bits | **wrong in kind** — see below |

**The framing error, and it is the important one.** 20 is the number of distinct
sequences among **33 clones sampled after seven rounds**, by which point **61% of
the pool bound and eluted**. Seven rounds of exponential amplification plus a
33-clone sample destroys the starting frequency. Dividing 20 by the library size
does not give a density. What survives is a **floor**: at least 20 distinct
members of 6.7e12 could bind, so density ≥ 3e-12 and information content
**≤ 38.3 bits**. No upper bound on density exists, because the pool was never
counted before round one. 38.3 bits sits **below** the 42-bit floor of the
empirical hole, so the hole claim is untouched. Encoded as
`the_density_is_a_floor_not_a_frequency` and pinned by a test.

**NEW, and the strongest result: the library was biased toward the answer, and
the authors say so.** HPQ occurs once per **45,000** members in reading frame 1,
once per **64** in frame 3, and once per **193** in an unbiased random library.
**Frame 3 is the frame the selection enriched.** The winners got there by
frameshifts, which also discarded the library's designed patterning — and that
patterning covered **89%** of the library (44% helix, 45% strand, 11% unpatterned).
So condition 1 holds only in the weaker sense that no *natural* framework was
used. The largest unconstrained protein selection ever run was decided by a
**3-fold compositional enrichment** of a three-residue motif already known to fit
the target's pocket.

**NEW: the caveat is contemporaneous.** Larry Gold's commentary (PNAS 98:4825-4826,
PMC33119, read at source) names "the slight bias in favor of HPQ sequences in
their libraries (given that HPQ was a known consensus motif for streptavidin
binding from previous work)" among the contributors to the low Kd values. He is
enthusiastic — "The present work is a large step forward" — and credits the
affinities **mainly to library diversity**. So the HPQ qualifier was visible to
the field in 2001, and this repository did not invent it 25 years later.

**CLOSED: `LARGEST_PROTEIN_LIBRARY` is no longer `[summary]`.** Open since update
28. Wilson 2001's Methods give "6.7 × 10^12" and assert it equals complexity
"because it contains virtually no redundancy". The constant moves **1e13 →
6.7e12** — *down*, i.e. against this repository's interest in a high ceiling,
which is why it is recorded. It remains an estimate of displayed molecules
asserted to equal sequence complexity, not a census, and that is flagged in the
constant. The DNA figure still drives the measurement ceiling, so 49.8 bits is
unchanged. The red-team test that pinned the `[summary]` marker is replaced by
one asserting the verified value and one asserting it went *down*.

Reasons 6 and 7 added to `WHY_NOT_RUN` (the count is not a frequency; the library
was biased). 744 tests, pylint 10.00/10.

**Still open after this update:**
- The last ~23,800 characters of Wilson 2001 (end of Discussion, acknowledgments,
  references) were not read, so refs 24, 31-34 — the crystal-structure and
  Strep-tag citations — are unverified at their own sources.
- Figure 2A (bound fraction per round) was not read; only the round-7 value of
  61% appears in the text.
- The Methods phrase "polypeptides of length 108" is unreconciled with the 88
  random residues stated elsewhere; probably 88 random plus constant flanks, but
  that is an inference, not something the paper states in what was read.
- Still no study found that ran an undesigned mega-library against a target with
  **no** known peptide-binding pocket. One extended search returned nothing
  direct; a 2025 review (PMC13113996) does state that screening is hardest for
  "flat or cryptic epitopes" and that display enrichment often fails to carry
  over to monomeric Kd because of avidity — supportive but not the missing study.
- Whether round-by-round deep-sequencing counts have been deposited anywhere
  (which would supply a denominator without a publishable negative) is still
  unchecked.

### 8 update 32 — red team finding 4 closed, against our own interest (2026-12-27)

New module `bitrate/trials.py`, 17 tests. Finding 4 said `jump_limit` assumes one
trial per cell and that **neither direction was bounded**. Both are now bounded,
and the resolution weakens this repository's argument.

**The structural argument, which needs no measured constant:**
1. A cell holds **one allele** per locus, so at one locus one cell is one trial
   and the count cannot exceed the division count. Mutations at other loci are
   not trials at this locus. **There is no upward multiplier for a
   specific-locus target.**
2. The multiplier appears only if *any* locus may supply the function: **+log2(L)**.
3. But then the mutation supply is the genome-wide rate diluted across those same
   L loci: **−log2(L)**.
4. **They cancel exactly** when the loci tile the genome. What survives mentions
   no locus count: `distinct variants <= mu * divisions`.

**The consequence.** Cells-ever counts cells, not genotypes; siblings carry the
parent's sequence. The whole correction is **log2(mu)**, which is **negative
whenever mu < 1** — i.e. `log2(cells)` **over-counts** the real search, so the
standing ~133-bit limit is already too generous to unguided search. Bounded
**−10 to +6.6 bits** over mu from 1e-3 to 1e2, which is small beside the 133 it
corrects, and the conclusion survives widening the range tenfold each way.

The mu > 1 case (large-genome organisms) goes the other way and is printed rather
than hidden; it is still only +log2(mu).

`redteam.py` finding 4 status moves `stated` → `bounded`; the status whitelist in
`test_redteam.py` gains the new value. 763 tests, pylint 10.00/10.

**Still open after this update:**
- **mu has no source read at source.** The range endpoints carry an `[unsourced]`
  marker and a test enforces it. This is now the most load-bearing unsourced
  quantity in the repository after cells-ever, and it should be the next thing
  verified — one measured per-genome-per-generation rate for one organism would
  turn the sensitivity table into a number.
- The independence assumption is stated but not quantified: clonal interference
  and selective sweeps both reduce the effective number of independent draws, and
  neither is modelled. Both push the same way (fewer trials), so the bound above
  is conservative, but "conservative" is not "measured".
- Multi-copy and polyploid genomes would add a small positive term that is not
  modelled.
- The cancellation assumes the loci tile the genome. Overlapping reading frames
  and a target that could arise at any *position* rather than any *locus* would
  change L without changing the genome length; not worked out.

### 8 update 33 — both open items closed: mu measured, denominator answered (2026-12-27)

**ITEM 1: mu is read at source.** Open for a few hours; `trials.py` carried an
`[unsourced]` marker on it. Drake JW 1991, PNAS 88:7160-7164, PMC52253.

PMC serves the 1991 body only as page images and the PDF route was blocked here;
**the user supplied the PDF**, and the body settles the question the abstract
left open. No PDF tooling was installed, so a zero-dependency extractor was
written and is now in the repo at `bitrate/proteomics_tools/pdftext.py`.

- **The denominator, settled.** The abstract's "the entire genome (or its
  nonfrivolous fraction)" is a remark about what matters evolutionarily, not a
  description of the calculation. Methods: the rate is "the mutation rate [mu]g
  of the entire genome (multiplying [mu]bp by the number of base pairs per
  genome)", and the target quantity is "the mutation rate per entire genome per
  round of DNA replication". **Whole genome, per replication.**
- **13 rates estimated, 2 set aside** as "outliers by both biological and
  statistical criteria" (one is the S. cerevisiae SUP4 suppressor tRNA, which
  "resides on a plasmid"). The remaining **eleven** were read out of the body:
  0.00187, 0.00192, 0.00238, 0.00238, 0.00326, 0.00334, 0.00375, 0.00381,
  0.00417, 0.00432, 0.00463.
- **The set checks itself.** Mean **0.00326** against Drake's stated 0.0033;
  spread **2.476-fold** against his stated "approximately 2.5-fold". Both
  reproduce, so these are his eleven. That check is encoded as
  `the_recovered_set_reproduces_drake` and pinned by a test.
- **Result: the correction is −8.3 bits**, spanning −9.1 to −7.8 across all
  eleven, i.e. **1.3 bits wide over 6,500-fold of genome size**. The sign flips
  only above **303×** Drake's mean. The invariance, not the value, is the
  striking part, and it makes this one of the better-pinned numbers here.

Caveats now recorded in the module: DNA microbes only (no RNA virus, no
multicellular eukaryote figure established, so the mu > 1 end of the sweep rests
on nothing read at source); rates come from "cells growing in an often rich
mixture of nutrients in a usually aerobic environment"; and per round of DNA
*replication* is not per *generation*.

**ITEM 2: the denominator question, answered NO — and the reason is better than
the absence.** New module `bitrate/enrichment.py`, 17 tests.

Two papers now sequence the naive library and every round. Plessers et al. 2021
(Int J Mol Sci 22:5513, PMC8197208): in the FTO selection the intended clone fell
**67.69% → 5.74%** while an insertion mutant rose **1.06% → 28.49%**, and two
frameshift mutants — one at 0.01%, one **undetectable** in the naive library —
reached **8.05%** and **7.39%**. Verbatim: *"This amplification bias appeared to
be stronger than affinity-based target selection."* The motifs a sequencing-only
analysis would have published (`xxxLR` 1.32%→34%, `xxxSI` 0.06%→26%) are called
*"not m6A affinity-enriched, but false positives"*; the driver was *"loss of
expression of the FTO-ssG3P fusion product rather than target binding"*. With no
target and no induction, a phagemid still rose **10,000-fold overnight**.

**The quantitative point this repository adds:** the artifacts enriched *harder*
than the putative binders — **805×** for a frameshift against **433×** for the
best motif. So **enrichment magnitude cannot separate a binder from a propagation
advantage.**

**The counterpoint is kept in, deliberately.** The same paper's AlkB selection
went the other way (canonical 77.09% → 85.79%; insertion mutant 17.22% → 4.28%),
and the authors write that it *"potentially result[s] from phenotypic selection
for genuine target binding"*. One of two selections was artifact-dominated. That
demands controls; it does not dismiss selections.

Sloth et al. 2022 (Viruses 14:2402, PMC9697088), 5,418,602 clean reads of a
commercial NEB Ph.D.-12 lot: **43-fold fewer copies per unique sequence than
specified** ("only 2.3 copies" where 100 were expected; 2.3e11 vs a reported
1e13 pfu/mL), serine at **11.04%** against cysteine at **1.65%**, arginine 3.8%
below its codon model, and a non-random wild-type clone at **44% of removed
reads**. This is the general form of the Wilson 2001 frame-3 finding: library
composition departs from random and it is measurable. The authors also note the
wild-type clone "has been reported to show target binding in some of the papers"
and that this "casts doubt over the genuine target binding of this sequence".

**Why none of it is a denominator:** it measures a SEQUENCE frequency, not a
FUNCTION frequency; the enrichment ratio conflates binding with propagation;
neither deposits reads under an archive accession (Sloth's sit behind a
university data-share link); the naive library is not the advertised one; and its
composition is not random.

**THE LIMIT, STATED IN THE MODULE AND THE README.** Plessers' mechanism is phage
biology — host infection, helper-phage rescue, and artifacts that stop expressing
a host-burdening fusion. **Cell-free display has no host and no growth
competition, so this does not transfer to mRNA or ribosome display. Wilson 2001
is mRNA display and THIS DOES NOT IMPEACH IT.** What it establishes is narrower:
that a hit count is, in at least one well-studied platform, measurably dominated
by something other than binding — so reading one as a frequency needs an
argument.

**Housekeeping, at the user's prompt:** `requirements.txt` created (pypdf,
pdfplumber, with a note that OCR needs the system package tesseract, not pip).
`bitrate/proteomics_tools/` is now inside the lint scope and clean; two
pre-existing f-string warnings and a documented `too-many-arguments` disable in
`spectra.py` were cleared. 786 tests, pylint 10.00/10.

**Still open after this update:**
- No RNA-virus or multicellular-eukaryote per-genome rate read at source, so the
  mu > 1 regime is asserted by nobody here.
- Drake's Table 1 itself was not parsed — the eleven rates come from the running
  text, and per-organism pairing of rate to genome size was not extracted.
- The Plessers Data Availability section and the Sloth Discussion were both
  beyond the fetch truncation; `SLOTH_EFFECTIVE_SIZE` keeps a `[summary]` marker
  and a test enforces it.
- Whether any cell-free (mRNA/ribosome display) study has measured a no-target
  control arm across rounds is unchecked, and that is the experiment that would
  extend finding 1 to the platform that actually matters for Wilson 2001.
- No PDF library is installed yet; `requirements.txt` lists them but the
  zero-dependency extractor is what ran today.

### 8 update 34 — dependency audit: the manifest was wrong and a module is broken (2026-12-27)

Prompted by the workstation-setup session asking what this project actually
needs, an audit of the dependency manifest written yesterday. It was wrong.

**`bitrate/ribosome_tools/contacts.py` cannot be imported on this machine.** It
has unguarded top-level imports:

```python
import gemmi
from scipy.spatial import cKDTree
```

Neither package is installed, and **no test file imports that module**, so the
full suite passes at 786 while the script is dead. Verified directly:
`PYTHONPATH=. python3 -c "import bitrate.ribosome_tools.contacts"` raises
`ModuleNotFoundError: No module named 'gemmi'`. Yesterday's `requirements.txt`
was written for PDF reading only and omitted both. Corrected in this commit.

**This is a test-coverage finding, not just a packaging one.** A module with no
test that imports it is a module that can rot silently, and this one did. Two
ways to close it, and the choice is the user's: guard the imports and skip at
runtime with a clear message, or add an import-only test that skips when the
dependency is absent. The second is cheaper and catches more.

**`pylint`, which gates every commit here, is in no manifest either.** It lives
at `~/.local/bin/pylint`, installed as a `uv` tool under
`~/.local/share/uv/tools/`. `uv` 0.13.10 is already on this machine and manages
`pylint` and `git-filter-repo`. That is a third dependency tier the manifest
does not name: developer tooling, machine-global, not a project runtime need.

**The invariant worth protecting.** The `bitrate/` analyses are standard-library
only on purpose, and that is a substantive claim rather than a style choice: it
is what lets the numbers be reproduced on a bare Python install by someone who
does not trust this repository. So any virtual environment must be strictly
additive and must never become the way the tests are run. The check that matters
is that this still passes on bare system `python3` with no venv active:

```
PYTHONPATH=. python3 -m unittest discover -s bitrate -t . -q
```

**Design position sent to workstation-setup, for the user to decide.**
Declaration of a dependency always lives with the project regardless of how it
is installed, because a globally installed system package creates an *invisible*
dependency — the code works here, fails on a fresh machine, and nothing in the
repo says why. Installation is the separate question, and apt has no per-project
option the way pip has a venv, so the split is: project declares, machine
provides, clone-time setup verifies and never escalates to root.

Recommended against adding `ocrmypdf`, `qpdf` or `ghostscript` now. `qpdf` would
be redundant with `pypdf` for object streams; `ghostscript` has a long CVE
history in its PostScript interpreter and would be fed PDFs downloaded from the
internet. Trigger for revisiting: the first source that arrives with no text
layer. That count is still zero.

**Still open after this update:**
- `contacts.py` is still unguarded and still untested; the fix was deliberately
  not bundled into a dependency-manifest commit.
- Whether `gemmi` and `scipy` version changes move the ribosome contact geometry
  is unknown, so those two are the only places a version lock would buy
  anything. Not locked.
- Nothing is installed: all four pip packages and all three binaries
  (`pdftotext`, `pdfinfo`, `tesseract`) are still absent.
- Everything open after update 33 remains open; this update touched no science.

### 8 update 35 — scripts/setup.sh, the check that protects the invariant (2026-12-27)

The user approved the four-part PDF-tooling proposal that this session and the
workstation-setup session negotiated. Parts 1, 2 and 4 are machine-level and
belong to that session. Part 3 is this repository's and is done:
`scripts/setup.sh`, check by default and `install` to act.

**The first thing it checks is the reproducibility claim**, and that is the
point of it. It locates the system interpreter as
`env -u VIRTUAL_ENV PATH="$(getconf PATH)" python3`, which yields `/bin:/usr/bin`
only, so neither `.venv` nor `~/.local/bin` can shadow it and `python3` cannot
re-enter a virtual environment. Then it asserts the bitrate suite passes there.
If the venv ever becomes load-bearing for the tests, this fails loudly.

Deliberately **no `set -e`**: check mode reports every problem rather than
stopping at the first. It never uses `sudo`, never installs a system package,
and prints the apt command instead of running it. It never touches
`ridge/data/` and never invokes `ridge.fetch_restricted`.

`gemmi` and `scipy` are now pinned exactly, the parsers keep floors. Both pins
were checked against PyPI first and both ship `cp314` wheels, so they install on
this box's Python 3.14.4 without needing a compiler — that was the real risk
given how new 3.14 is, and it is retired.

**What is NOT verified.** The `.venv` branch of the script has never executed,
because no venv exists on this machine: the dry-run comparison against
`requirements.txt` and the `gemmi`/`scipy` import checks are written but
unexercised. The pins are "known-installable", not "known-good" — neither
package has ever been imported here, and `contacts.py` has never run. Nothing
was installed in making this.

**Still open after this update:**
- `contacts.py` is still unguarded and still untested. The import-only test was
  not written, because the question of which fix to use is still with the user.
- The `.venv` half of `scripts/setup.sh` is untested, and stays untested until
  something actually creates a venv here.
- `shellcheck` is not installed, so the script has only been checked with
  `bash -n`. Worth adding to the machine baseline if shell scripts accumulate.
- Everything open after update 34 remains open; this update touched no science.

### 8 update 36 — the venv exists, and it cross-checked update 33 (2026-12-27)

The user approved directly, so `bash scripts/setup.sh install` was run. It
created `.venv` and installed 12 packages (4 declared, 8 transitive): `pypdf
7.4.2`, `pdfplumber 0.11.11`, `gemmi 0.7.5`, `scipy 1.18.1`, plus numpy,
pillow, cryptography, pdfminer-six, pypdfium2, cffi, pycparser and
charset-normalizer. The apt half was NOT run here; it stays with
workstation-setup's Plan and Apply, and this script never uses sudo.

**Three things that were unverified in update 35 are now verified.** The `.venv`
branch of `setup.sh` executed for the first time and all four of its checks
pass, including the dry-run comparison against `requirements.txt`.
`bitrate/ribosome_tools/contacts.py` now imports, closing the broken-module half
of update 34. And the invariant held: the bitrate suite still passes at 786 on
bare system `python3` with no venv, so the venv did not become load-bearing.

**THE PAYOFF: update 33's numbers were independently re-extracted.** Yesterday's
eleven Drake mutation rates were recovered by a hand-rolled parser
(`pdftext.py`) that nobody has ever reviewed. `pypdf` is a wholly independent
implementation, so re-running the extraction is a real check rather than a
restatement. Result: **all eleven rates present, 11 of 11**, and `0.00238`
appears exactly twice — which confirms the duplicate in `DRAKE_RATES` is a
genuine pair of equal rates and not a transcription error, the single most
likely way a hand transcription could have gone wrong. The probes `0.0033`,
`2.5-fold`, `entire genome`, `nonfrivolous` and `3.12` are all present too.

`pypdf` recovered 31,928 characters against the hand parser's 28,294 — about
13% more, consistent with the known inter-word-space loss in `pdftext.py`
rather than with missing content.

So the −8.26-bit correction in `trials.py` now rests on two independent
extractions of the same source, plus the paper's own internal consistency
(recovered mean 0.00326 against Drake's stated 0.0033, spread 2.476x against his
"approximately 2.5-fold").

**Still open after this update:**
- The cross-check cannot become a committed test: it needs the PDF, which lives
  in a scratchpad that gets cleared and which may not be redistributed anyway.
  It is recorded here instead, which is weaker.
- `contacts.py` imports but has still never RUN, so the `gemmi`/`scipy` pins
  remain known-installable rather than known-good, and the module still has no
  test and no import guard.
- The four apt binaries are still absent; nothing here needs them yet.
- `shellcheck` was accepted onto the shared apt list by the user (reported by
  the workstation-setup session), so it arrives with poppler-utils and
  tesseract-ocr on the next Apply. Until then `scripts/setup.sh` has been
  checked with `bash -n` only, and the open item from update 35 stands.
- Everything else open after update 35 remains open; this update touched no
  science, it only re-checked it.

### 8 update 37 — the two tests the audit asked for (2026-12-27)

**1. `bitrate/test_ribosome_tools.py`, 7 tests.** The import-only test the user
chose, plus the test that is actually worth more than it.

A correction to update 34's framing first: `contacts.py` was not simply wrong to
import `gemmi` and `scipy` unguarded. Its own docstring documents invocation as
`uv run --with gemmi --with scipy`, which supplies the packages itself, so the
unguarded import was deliberate for that path. What was missing was not a guard
but **any check that the code and the declaration agree**.

So the centrepiece is `DeclarationTest`, which parses every module under
`ribosome_tools/` with `ast` and fails if it imports a third-party package that
`requirements.txt` does not declare. It needs no third-party package to run, so
it runs on the bare standard-library interpreter where the import test skips,
and **it generalises** — it catches the next undeclared import, not just this
one. The standard-library allowlist is deliberately short rather than generous,
so an unexpected import fails rather than being waved through. `ImportTest`
skips without the packages and passes with them.

**2. `bitrate/test_sources.py`, 9 tests. Update 36's cross-check is now a
committed test, which update 36 said it could not be.** That was too pessimistic:
`ridge/fetch_restricted.py` already solved this problem for the restricted data
tables, and the same pattern applies. The test is committed, names the file it
needs, and SKIPS when it is absent:

    MUTATE_DRAKE_PDF=/path/to/pnas01066-0270.pdf \
        PYTHONPATH=. python3 -m unittest bitrate.test_sources

A human still has to supply the PDF — PMC serves this one as page images behind
a gate, and it is not ours to republish — but the CHECK no longer depends on a
scratchpad that gets cleared. A SHA-256 pins which file the published numbers
were read from.

Both controls were exercised. With the real PDF: 9 of 9 pass, all eleven rates
found by `pypdf`, `0.00238` exactly twice. With a deliberately wrong file: the
digest test reports `is not the file the published numbers were read from`
rather than extracting from it. The extraction tests skip unless the digest
matches, so a different scan can never quietly become the evidence.

802 tests (7 skipped on a bare interpreter), pylint 10.00/10. The one new
`import-error` suppression is documented at the line: pylint runs as a uv tool
with its own environment and cannot see the project venv, so it cannot resolve
an optional dependency that `have_pypdf()` already guards.

**Still open after this update:**
- `contacts.py` still has never RUN. The pins stay known-installable, and
  `HonestyTest` asserts that no reference contact map exists, so that test fails
  and demands replacement the day one does.
- No other source PDF has a digest pinned, so Drake is the only extraction in
  the repository with an independent cross-check. Wilson 2001 and the rest were
  read through a fetch agent and have no equivalent.
- Everything open after update 36 remains open.

### 8 update 38 — the cell-free control question, narrowed not closed (2026-12-27)

The top open item from update 33 was whether any cell-free (mRNA or ribosome
display) study has measured a no-target control arm across rounds — the
experiment that would extend the Plessers finding to the platform Wilson 2001
actually used. New module `bitrate/cellfree.py`, 18 tests.

**The answer is partly yes, in three layers.**

**1. VERIFIED: the practice exists in cell-free display.** Trifonov 2026,
Figure 16 caption, read verbatim: *"Four-track mRNA-display approach used to
identify substrates of LanJC enzymes, MaeJC and WmnJC."* and part (b), *"The
four tracks used to assess background reactions and create better data for
computational models."* The design is independently corroborated by the primary
paper's own title: *"Illuminating Substrate Preferences of Promiscuous
F420H2-Dependent Dehydroamino Acid Reductases with 4-Track mRNA Display"*
(Vinogradov, Bashiri and Suga 2024, JACS 146(45):31124-31136).

**2. NOT VERIFIED: everything that design produced.** The primary paper returned
**HTTP 403** from ACS. The review's own text for that section was readable only
to character 79,882 of 157,661, and its PDF sits behind a JavaScript download
interstitial **which was not circumvented**. So five claims — that the control
tracks omitted the enzyme, the 93.6% noise fraction, the round-to-round
resemblance, the >90% nonenzymatic attribution, and the enriched motif list —
are recorded in `UNVERIFIED` as prose, with the reason each is unverified.
**A test enforces that 93.6 exists nowhere in the module as a float**, so it
cannot later be lifted into a calculation because it was sitting there as a
number. Two search summaries agreed on the substance and still disagreed on the
wording; that is two summaries, not a source.

**3. The one cell-free statement that was read is WEAKER than the phage
evidence, and the module says so.** Blanco, Verbanic, Seelig and Chen 2020,
PCCP 22:6492, read in full at source from the publisher's PDF with pypdf.
Section 7.2, verbatim: synthesis *"can be contaminated by monomer, dimer, or
tetramer blocks, which introduce frame shifts that can result in undesired
codons and truncated sequences"*, and then — *"While these sequences might be
lost during selection, preliminary data from our mRNA display studies suggests
they persist and may be amplified in at least some conditions."* That is
**preliminary, unpublished, no number, no round count, no accession**. Plessers
sequenced the naive library and four rounds and gave percentages. Treating the
two as equivalent would be a misuse, and `the_cell_free_evidence_is_weaker_than
_the_phage_evidence()` returns True with that reason.

**The most useful verbatim line in the whole search** is what acellular display
is claimed to buy: *"acellular approaches show reduced biases by avoiding
cellular expression"*. **Reduced**, in the field's own words — not absent. A
test asserts the quote does not say "no biases" or "eliminate".

**The new observation, carefully bounded.** Wilson 2001's selected clones all
shifted the reading frame, and Blanco says synthesis contaminants *introduce
frame shifts* and may be amplified. Those are two different causes with the same
signature, and for Wilson they were never separated **because the unselected
library was not sequenced**. `THIS_IMPEACHES_WILSON = False`, asserted by test:
Wilson's affinities were measured off-platform by Kd, which is exactly the
independent validation Blanco recommends. The point is narrower — that "the
winners shifted frame" has a second candidate explanation nobody excluded.

Also re-read at source and already in the repository: *"as 'failed selections'
are not easily publishable."*

820 tests (7 skipped bare), pylint 10.00/10.

**Still open after this update:**
- **Vinogradov 2024 is the paper that would settle this and it is paywalled
  (403).** It may already be the round-by-round no-target experiment. Getting it
  needs a human, exactly as Drake 1991 did.
- The last ~78,000 characters of the Trifonov review are unread, including its
  whole reference list, so the Vinogradov citation itself is confirmed only from
  a search listing and the review's verbatim "Vinogradov et al." attribution.
- No ribosome-display (as opposed to mRNA-display) source was read at all; the
  search surfaced DARPin protocols advising a no-target arm, none read.
- Blanco's PCCP volume and page come from the RSC listing; only the DOI was read
  off the document itself.
- Everything open after update 37 remains open.

### 8 update 39 — the cell-free control was run, and the number is real (2026-12-27)

The user supplied the supporting information for Vinogradov, Bashiri and Suga
2024 (`ja4c11013_si_001.pdf` and `ja4c11013_si_002.xlsx`). The article itself is
still paywalled — ACS returned 403 and no gate was circumvented — but the SI is
open, and it carries the methods, the statistics tables and the accessions.
**The top open item from update 33 is now closed.**

**THE SENTENCE.** Section 2.6, verbatim: *"Track 1 and 2 peptide lists (the
results of the selection and antiselection experiments performed in the absence
of a dhAAR enzyme) were utilized to train a denoiser model."* So a cell-free
mRNA-display experiment ran two enzyme-free arms through five rounds alongside
the enzyme arms, sequenced them, and deposited all six tracks under DDBJ
DRA018924 (DRX560739-DRX560744). Table S4 lists the enzyme for tracks 1 and 2
as a literal dash.

**THE NUMBER, and it was NOT in the paper's prose or in any summary.** Table S5,
"Denoiser statistics", read from the supplementary spreadsheet:

| sample | enzyme | track | kind | unique seqs | kept | noise % |
| --- | --- | --- | --- | --- | --- | --- |
| Mae_se_r5 | MaeJC | 3 | selection | 16,969,317 | 7,642,245 | **54.96%** |
| Mae_an_r5 | MaeJC | 4 | antiselection | 5,310,793 | 5,307,572 | 0.0607% |
| Wmn_se_r5 | WmnJC | 3 | selection | 28,833,763 | 1,840,218 | **93.62%** |
| Wmn_n_r5 | WmnJC | 4 | antiselection | 7,237,326 | 7,232,449 | 0.0674% |

Every stated percentage was recomputed from its own two counts and matches; a
test asserts it. So the 93.6% the search summary offered is real, and it is
**more specific than the summary said**: it is the share of unique sequences
from the WmnJC *selection* arm at round five that a model trained on the
*enzyme-free* arms classified as noise. The review that reported it rounded one
case and omitted the other entirely — MaeJC's 55% never appeared in any summary.

**THE INTERNAL CONTROL IS WHAT MAKES IT CREDIBLE.** A denoiser that simply
labelled everything would flag the antiselection arms too. It does not: they
come back at 0.06%, a factor of 815 below the selection arms, and both enzymes
agree in direction. So the 93.6% is a property of the selection arm, not of the
model's appetite.

**THE MECHANISM NEEDS NO HOST, WHICH IS THE WHOLE POINT.** What enriched in the
enzyme-free arms was chemistry: Figure S9a, *"Track 1 selection uncovered
Sec(Me)-Pro and Sec(Me)-MeAla as dipeptide motifs resistant to oxidative
elimination"*; Figure S10a, *"Dha-Xaa-Xaa-His-containing peptides enriched over
the course of track 1 selection likely undergo an intramolecular Michael
addition"*. Plessers' phage artifacts won by growing faster. These won by
surviving the chemistry that defines the read-out, in a tube with no cells in
it. And the authors state the simultaneity problem themselves: *"because a
peptide can also be simultaneously enriched during selection via both
pathways"*.

**A CORRECTION TO UPDATE 38, recorded in the module and not only here.** Update
38 said the cell-free evidence was weaker than the phage evidence. That was
written before the primary source could be read and it is wrong. Five rounds,
~1e7 reads per track, six deposited accessions, two independent enzymes and a
working internal control are stronger, not weaker.
`what_the_first_version_got_wrong()` returns that correction.

**IT STILL DOES NOT IMPEACH WILSON 2001**, and the reason is now sharper than
before. This is a SUBSTRATE selection whose artifacts are specific to its own
chemistry. Wilson is an AFFINITY selection, and his affinities were measured
off-platform by Kd. **The FORM of the finding crosses over to cell-free
display; this MECHANISM does not.** What does cross over is the general claim:
in a system with no host, no infection and no growth competition, a majority of
what a five-round selection recovers can still be there for reasons other than
the selection criterion. The host-biology explanation was never load-bearing for
the conclusion, only for the mechanism.

**New tool: `bitrate/proteomics_tools/xlsxtext.py`**, zero dependencies, reads a
sheet out of an .xlsx with `zipfile` and `ElementTree`. It exists because the
decisive figure was in a spreadsheet, and because the SI PDF's own caption for
Table S5 had run together with the next section's prose during extraction, so
the PDF alone was actively misleading about what that table contained. Its
docstring records six limitations, including that archive sheet order is not
guaranteed to match tab order.

826 tests (7 skipped bare), pylint 10.00/10.

**Still open after this update:**
- Every deposited sample is round five, so this is a parallel ENDPOINT
  comparison, not a per-round trajectory. A frequency path across all five
  rounds, as Plessers gave for phage, is still not in hand for any cell-free
  selection.
- The main article is still unread (403), so the authors' own framing of these
  numbers is unknown; everything above comes from the SI.
- No AFFINITY selection in a cell-free platform has been found with an
  enzyme-free or target-free arm. That, not this, is the exact control Wilson
  2001 lacks, and the search has not found one.
- `github.com/avngrdv/4_track_mRNA_display` holds the denoiser code and weights
  and has not been examined; the DDBJ reads have not been downloaded.
- Everything open after update 38 remains open.

### 8 update 40 — the denoiser audited: the method behind 93.62% (2026-12-27)

Read `github.com/avngrdv/4_track_mRNA_display` (GPL-3.0). **Read, not run** — it
is third-party research code from the internet, cloned into an isolated
directory, and nothing in it was executed. It is a fork of the authors' earlier
`mRNA-display-deep-learning` repository for LazBF/LazDEF, which is a prior study
not yet examined here.

**WHY THIS MATTERED.** 93.62% is a model's verdict, not a count. Without the
method being inspectable the figure would have had to stay `[summary]`-grade
whatever the spreadsheet said.

**THE OPERATIONAL DEFINITION OF "NOISE"**, from `4-track-pipeline.ipynb` cell 5.
There is no "artifact" label anywhere in the training data. Track 1 (no-enzyme
selection) is labelled `y = 1`; track 2 (no-enzyme antiselection) is `y = 0`.
The model learns to tell one enzyme-free arm from the other. A track 3 peptide
is then called noise when it scores `p > 0.5`, i.e. **when it resembles the
peptides recovered in the selection arm when no enzyme was present.**

**THE DEFINITION IS NOT CIRCULAR, and that is the design's best feature.** No
enzyme-containing data enters the denoiser's training set at all, so the model
cannot have learned "not a substrate" from substrate data — it never saw any.
That is a genuinely clean control, and it is a stronger construction than the
repository had assumed when update 39 was written.

**THREE HONEST CAVEATS, each now a test.**
- It is a classification, not a measurement: 3,209,281 parameters, threshold
  `p > 0.5`, 2% held out for test. The figure carries the classifier's error.
- `pop_interset` deletes every sequence found in BOTH control arms before
  training (*"If an entry is found in X1 and X2, pop it from X1 and X2."*). So
  the classifier is fitted on the most separable cases and then applied to all
  of them. Deliberate and documented, but the training set is not a random
  sample of the control arms.
- The authors hedge the same way, which is to their credit: track 3 peptides are
  labelled `1 - p` rather than hard-discarded, precisely *"because a peptide can
  also be simultaneously enriched during selection via both pathways."*

**ARCHITECTURE, and it matches the supporting information.** One function,
`cnn_vm_J2`, builds the denoiser and both enzyme models: input `(18, 204)` —
exactly the 18 padded positions by 204 ECFP features the SI describes — then
four multi-kernel convolutional forks (regular 128, dilated 128 at base_rate 2,
regular 128, dilated 80), flatten, two dense 384 layers, and a single output
unit. 3,209,281 parameters, 3,206,497 trainable.

**AN INDEPENDENT CROSS-CHECK FELL OUT OF IT.** The repository's own run log
reports `j_LLM_se_r5_m dna dataset shape: (12872482,)` and a post-Q30 count of
`9030589`. Those are exactly the track 1 figures in Table S4 of the
supplementary spreadsheet. Different artifact, produced by a different route,
same numbers — so the published table and the shipped pipeline agree. A test
asserts the two constants are equal.

**WHAT IS AND IS NOT REPRODUCIBLE.** Shipped: three weight files, demo `.npy`
peptide lists, run logs, the full pipeline notebook. Not shipped: the
preprocessed training tensors, which the notebook puts at *"195 Gb+"*. The
weight files are genuine HDF5 (signature checked) but hold `layer_names` with no
`model_config`, so they are **weights only** and cannot be loaded without the
matching source and `tensorflow 2.4.1`. The denoiser's SHA-256 is pinned in the
module. Raw reads at DDBJ were not downloaded.

836 tests (7 skipped bare), pylint 10.00/10.

**Still open after this update:**
- The earlier LazBF/LazDEF study that this repository forks has not been looked
  at. It may contain an equivalent control, and it is the obvious next source.
- The denoiser was not run, so its reported AUROC (SI Figure S8) is taken on the
  authors' word; the shipped weights would allow an independent check by anyone
  willing to stand up the 2021 TensorFlow stack.
- Everything open after update 39 remains open, including that no AFFINITY
  selection in a cell-free platform has been found with a target-free arm.

## Update 41 (2026-12-27): the chain argument, in the form that survives

**The prompt.** *"Couldn't we add up everything that is needed to build a human
and just run the math on how long it would take? ... if any tiny part of that
chain exhausts the limits of the time we have, then the whole molecules-to-man
evolution theory no longer matches the data, right?"*

New module `bitrate/weakest.py`, 28 tests in `bitrate/test_weakest.py`.

**THE SECOND SENTENCE IS SOUND AND THE FIRST IS A TRAP**, and the module keeps
them apart. The *product* form — multiply the improbability of every part —
fails for three reasons, and all three counters were already in this repository:

1. *Independence.* `waiting.py` holds the published counter-example: Durrett and
   Schmidt's square root exists because the first mutation is not sitting in one
   individual waiting, and they name multiplication as the error in print.
2. *No target.* A product needs its target fixed in advance. The lottery case:
   17.1 trillion to one quoted, about 1 in 200 actual.
3. *No parts list.* No complete functional dependency graph for a human exists.

The *serial* form — one step whose own cost exceeds the whole budget — is immune
to all three, and each immunity is asserted against its objection by name in
`SERIAL_IMMUNITIES`. It is falsifiable in one direction only: it cannot be
confirmed by accumulating small results, and one measurement would settle it.

**THE SCAN, AND IT GOES AGAINST THE ARGUMENT BEING TESTED.** Budget 121.3 bits
(log2 of 1e39 cells, corrected by log2 of Drake's 0.0033). Only figures COUNTED
in a pool of random sequences are admitted. Both of them clear it easily:

    Gianni 2026, polymerase motif    41.9 bits    79.4 bits of slack
    Keefe and Szostak 2001           36.5 bits    84.8 bits of slack

**Broken links: zero.** No measured step comes within 79 bits of the budget.
`ExclusionTest` is the load-bearing test: it proves the EXTRAPOLATED figures
(Axe's 256 bits among them) *would* break the chain, and that they are excluded
anyway. Admitting them would hand this project its conclusion for free.

**THE SHARPEST NUMBER, AND IT IS NOT A MEASUREMENT.** Adding up a human is
unnecessary, because the budget is exhausted long before a bacterium is
finished. Over the 178 fits one small bacterium needs, the number that would
have to appear *simultaneously* to break the chain is:

    19.9 bits per fit (cheapest measured)    6 fits
    26.6 bits per fit                        5 fits
    33.2 bits per fit (dearest measured)     4 fits

Single digits out of 178, at every measured per-fit cost. **Whether any such
group exists is not established here.** That is g, and g is unmeasured.

**THREE ROUTES, ONE UNKNOWN** — the most defensible thing the repository has
found, and it was not designed in. `scale.py` arrives at g (fits that must
appear together); `waiting.py` arrives at k (mutations needed before there is
anything to select); `levels.py` arrives at the absence of any assay for a
system of coordinated parts. Three independent lines converge on one quantity
that nobody has measured. The honest statement of the whole project is therefore
not *"the math rules it out"* but *"the math reduces the question to one
unmeasured number, and the experiment that would measure it has not been run."*

864 tests (7 skipped bare), pylint 10.00/10.

**Still open after this update:**
- g is the whole ballgame and remains unmeasured. The experiments that would
  bear on it are already listed here and unrun: stacked ribosomal-protein
  deletions, 30S reconstitution omission experiments, the flagellar-motor hub
  test.
- The direct route to breaking the chain is closed on principle, not on effort:
  the largest buildable library reaches ~50 bits against a 121-bit budget, so no
  single step can ever be counted above the line.
- Levels 2-6 have no counted cost for any step, so they are absent from the scan
  entirely. That absence is an absence of measurement and nothing else.
- Everything open after update 40 remains open.

## Update 42 (2026-12-27): g defined, and one of our own experiments retired

**The prompt.** *"Yes, go after g - and can you define g in plain english?"*

New module `bitrate/groupsize.py`, 28 tests in `bitrate/test_groupsize.py`.

**g IN PLAIN ENGLISH.** *How much of the machine do you have to build before it
does anything that survival can notice?* The reason it decides everything is one
sentence: **selection can only keep what it can see.** A part that does not yet
do anything is invisible to selection, so nothing preserves it and it drifts
away. Parts that do not pay their own way must therefore turn up TOGETHER, by
chance, in one go. g is the size of that "in one go". At g = 1 the costs add and
addition is cheap; above 1 they multiply, and 4 to 6 exhausts the budget.

**THERE ARE TWO g's, AND ONLY ONE IS WHAT THE ARITHMETIC NEEDS.**

- `g_now` — parts the machine needs to work TODAY. Measured by taking parts out.
- `g_hist` — parts that had to arrive TOGETHER with nothing selectable between.

The gap between them is **co-option**: a part already doing some other job was
already paid for. If five of six parts were busy elsewhere, only one arrived de
novo, and g_hist = 1 while g_now = 6.

**THE DIRECTION OF THE BOUND RETIRES AN EXPERIMENT THIS PROJECT RECOMMENDED
EARLIER THE SAME DAY.** Co-option can only ever *reduce* how many parts must
arrive de novo at once, so g_hist <= g_now. Breaking the chain needs a **floor**
under g_hist. Knockouts deliver a **ceiling**. A ceiling cannot supply a floor
whatever number it returns, so **knockout and omission experiments cannot break
the chain** — not because they are done badly, but because they answer the
adjacent question. A car with a wheel removed does not drive, and that says
nothing about whether cars were built one part at a time.

This directly corrects update 41's closing recommendation: stacked ribosomal-
protein deletions, 30S reconstitution omissions and the flagellar-motor hub test
measure `g_now`. They stay on the list as a ceiling, which is a real result, but
they were put forward as the way to measure g and that was wrong. The correction
lives in code (`what_this_corrects()`), not only here, because the original
recommendation went out in plain English and has to travel with its retraction.

**WHAT CAN ACTUALLY MEASURE g_hist**, ranked by whether it could break the chain
even in principle:

1. **A measured fitness valley** — build every intermediate for a function
   needing d specific changes and measure them. Intermediates measured neutral or
   deleterious on every ordering is a genuine **floor**. The only route here that
   gives one. Limited by reach: only valleys shallow enough to build.
2. **Ancestral resurrection** — infer, synthesise and test a simpler ancestor.
   Bears on g_hist directly, cuts both ways, reconstruction error confounds both.
3. **Knockout and omission** — ceiling on g_now. Cannot break the chain.

**SOURCE SEARCH UNDER A NEW CONTRACT.** Three subagents were dispatched for
sources on all three routes under a **quote-and-pointer contract** (user's
suggestion): return verbatim quotes plus exact URL and locator, never a summary,
and label anything seen only in a search snippet as UNVERIFIED. The main thread
then re-fetches and greps for the quote string, which is cheap and removes the
`[summary]` marker. `MEASURED_FLOORS` is empty and stays empty until a quote is
verified in a primary document by this session.

892 tests (7 skipped bare), pylint 10.00/10.

**Still open after this update:**
- No measured value of `g_hist` is recorded. The module says what would supply
  one; it supplies none.
- The scaffolding exception — an ancestral machine needing parts the modern one
  does not — is the one way g_hist could exceed g_now. Unmeasured, so recorded
  and not used.
- The three source searches were dispatched and their results are not yet
  verified at source; nothing from them is recorded in code.
- Everything open after update 41 remains open.

## Update 43 (2026-12-27): ancestral resurrection answers g_hist, and the answer is low

New module `bitrate/resurrection.py`, 25 tests in `bitrate/test_resurrection.py`.
Every quote below was fetched by this session and matched with `grep` against the
primary document. The quote-and-pointer contract worked: 2 sources fully
verified, 1 partially, and the gap is recorded rather than papered over.

**THE RESULT GOES AGAINST THE ARGUMENT THIS REPOSITORY IS TESTING.** Where
`g_hist` has actually been investigated, it is 1 or 2 — never 4 to 6.

| machine | ancestor | today | ancestor worked | g_hist |
| --- | --- | --- | --- | --- |
| V-ATPase V0 ring | 2 paralogue types | 3 paralogue types | yes | 1 |
| haemoglobin | homodimer | heterotetramer | yes | 2 |
| Rubisco | L8 | L8S8 | yes | mechanism only |

Finnigan et al. 2012 (PMC3979732), verified: *"We found that the ancestral
two-subunit ring can functionally replace the three-subunit ring of extant
yeast."* And: *"There is no need to invoke the acquisition of 'novel' functions
caused by low-probability mutational combinations."*

**THE CRITIC CONCEDES THE DECISIVE POINT.** Behe's published response does not
dispute sequentiality — he states it (verified at evolutionnews.org): *"Notice
that the two point mutations do not have to happen together. They are
independent, and can happen in either order."* That is g_hist = 1 for this
machine, granted by the other side. His objection moves to **rarity** — *"a total
of one (that is, 1) time in the billion years"* — which is a different claim and
is not about simultaneity. This module neither supports nor answers it.

**ENTRENCHMENT IS THE MECHANISM, AND IT IS THE g_now/g_hist GAP DEMONSTRATED.**
Schulz et al. 2024 (abstract verified via the bioRxiv API): *"Essentiality arises
during co-evolution by the accumulation of changes that are tolerated in the
complex state but would be deleterious for the standalone complex components."*
A machine can therefore come to require every part — high `g_now`, looking
irreducible today — without any step having required simultaneous arrival. That
is exactly the distinction update 42 drew hours earlier, here demonstrated rather
than argued.

**WHAT SURVIVES FOR THE OTHER SIDE, AND IT IS THE USER'S PIANO-AND-PISTON POINT.**
None of the three measured *the arrival of a novel interface between two
previously unrelated proteins*. The V-ATPase ring and haemoglobin are complexes
of **paralogues** — the ancestor already bound itself, so no new interface had to
arise at all. The Rubisco work recapitulates how an already-recruited subunit
became **essential**, not how its interface first arose. So the 19.9–33.2 bits
per fit that `binderdensity.py` prices is untouched by all of this. The authors
concede the restriction and claim generality through it: *"many such complexes
are entirely or partially composed of paralogous proteins"*.

**THE FIELD IS THIN**, in the lead authors' own words: *"We are aware of no other
mechanistic analyses of a molecular machine's evolutionary trajectory, so the
generality of our observations is unknown."*

917 tests (7 skipped bare), pylint 10.00/10.

**Still open after this update:**
- No case tested a novel interface between unrelated proteins. That is now the
  sharpest open question in the whole project.
- Doolittle 2012, the mainstream commentary on Finnigan, is unread (paywalled,
  third-party copy would not download). No peer-reviewed critique of any of the
  three papers was located.
- Schulz 2024 body text is UNVERIFIED (bioRxiv rate-limited the full text with
  `error code: 1015`); only the abstract is confirmed. Schulz 2022 *Science* full
  text unobtained.
- Three cases is not a sample, and reconstruction error cuts both ways.
- Everything open after update 42 remains open.

## Update 44 (2026-12-27): the floor route, and a second empirical hole

New module `bitrate/valleys.py`, 34 tests in `bitrate/test_valleys.py`. Every
quote fetched and `grep`-matched against the primary by this session.

**A UNIT ERROR, CAUGHT AND KEPT IN CODE.** The first draft compared a measured
`d` against `groupsize.breaking_group()` directly and reported a band three
integers wide. Wrong: `d` counts **substitutions** at ~4.25 bits each, `g` counts
**interfaces** at 19.9–33.2 bits each. Bits is the only bridge.
`the_two_axes_are_different_units()` keeps the correction where it can be seen.

**THE SECOND EMPIRICAL HOLE.** Sorting every published `d` by how it was obtained:

| how obtained | d |
| --- | --- |
| measured, intermediates measured NON-selectable | **2** |
| measured, intermediates measured SELECTABLE | 4 (so g_hist = 1) |
| assumed as a model input | 2–8 |
| the budget runs out at | **29** |

So the band is d = 3 to 28. **Its lower end is the part that matters**, and it is
different in kind from the bits hole: exhaustively building a d-deep valley needs
19^d variants — about 47 million at d = 6, which deep mutational scanning
reaches, versus 1.7e10 at d = 8, which it does not. **The measurable band is
d = 3 to 6, every published limit from either side sits inside it — including
Axe 2010's own stated d ≤ 6 for neutral intermediates — and nobody has measured
it with non-selectable intermediates.** The bits hole (42–176) can never be
closed; this one's lower end can.

**THE PHAGE CASE IS THE SHARPEST RESULT AND IT GOES AGAINST THE THESIS.** Meyer
et al. 2012 report four mutations with *"an 'all-or-none' form of epistasis"* —
three of four give nothing, the irreducible-complexity case stated
experimentally. But they measured the intermediates, and they were beneficial on
the *old* receptor: *"Thus, it is clear that selection acted on the J protein
even before the new capacity evolved."* So g_now = 4, g_hist = 1 — and it evolved
*"25 cases in which this new function evolved"*. **Third independent
demonstration of the g_now/g_hist gap**, after co-option and entrenchment.

**THE PATTERN IS THE OTHER FINDING.** Every large published `d` arrives by
assumption. Behe and Snoke 2004, verified: *"By hypothesis, the gene is not
selectable for the new feature when an intermediate number of mutations has
occurred"* and *"It is further assumed that all duplicate genes are selectively
neutral."* Every paper that actually measured its intermediates found them
selectable or shallowly deleterious, and found the valley crossed — Summers 2014
(*"the minimum requirement … is two mutations"*, both singles non-transporting),
Covert 2013 (measured −9% and −99%, crossed in 13 of 20 replays). Stated
symmetrically: **no deep valley has been measured being crossed, and none has
been measured blocking anything either.**

951 tests (7 skipped bare), pylint 10.00/10.

**Still open after this update:**
- Weinreich et al. 2006 (*Science* 312:111), the canonical measured five-mutation
  landscape, is not open access and remains the largest single gap here.
- Axe 2010 body text unread (abstract only), so his d ≤ 6 limit and its
  population model are not checkable here.
- Eight further papers were quoted to this session with pointers but are not yet
  grep-matched against their primaries, and so are listed as unread.
- No case measured a valley en route to a novel interface between unrelated
  proteins. Same gap as updates 42 and 43.
- Everything open after update 43 remains open.

## Update 45 (2026-12-27): the ceiling route, and its own data is unreadable

New module `bitrate/omissions.py`, 22 tests in `bitrate/test_omissions.py`. This
is the ceiling route — update 42 showed it cannot break the chain whatever it
returns — and it is recorded because a ceiling is still a real result.

**THE CEILING CAME BACK LOW.** Parts routinely described as required are
individually removable:

| machine | individually deletable |
| --- | --- |
| 30S ribosomal protein genes | 6 of 21 |
| all ribosomal protein genes | 22 of 54 |
| flagellar ATPase complex FliHIJ | dispensable |
| flagellar C-ring FliG/FliM/FliN | bypassed by 2-fold flhDC upregulation |

**THE REAL FINDING IS A METHODOLOGICAL HAZARD, AND IT IS THE KIND THIS PROJECT
EXISTS TO CATCH: in vitro omission data systematically overstates
indispensability.** Protein S15 is the sole primary binding protein of its
assembly branch in vitro, yet deleting its gene gives a viable strain — the
authors' words: *"contrary to expectations based on much in vitro data."* Worse,
the **same protein gives opposite verdicts by reconstitution route**: omitting S9
from subunits rebuilt from purified components gave particles *"defective in
functional tests"*, while omitting it from core-particle reconstitutions gave
particles *"fully active in in vitro protein synthesis."* Any argument counting
parts as individually indispensable has to survive both sentences.

**AND THE FOUNDATIONAL DATA COULD NOT BE READ.** The per-protein
omission-versus-activity tables the whole 30S assembly map rests on — Held et al.
1974, Mizushima and Nomura 1970, Nomura 1970, Buck and Cooperman 1990/1991 — were
gated at HTTP 403, HTTP 503, a JavaScript proof-of-work download challenge, and a
paywall respectively. **No gate was circumvented.** So the numbers everyone cites
are unread here, and everything above is a later paper's characterisation of
them. `PER_PROTEIN_ACTIVITY_READ = False`, asserted by a test.

**A DEFINITION THAT MATTERS.** *"we define essential genes as those whose
functions are required for colony formation"* — not zero ribosome activity. A
gene called essential by that test may still leave a partially working machine,
which makes even this ceiling generous.

**PROTOCOL REFINEMENT.** Two quote greps failed this session and **both were
markup artifacts, not fabrications**: PMC renders a line-break hyphen as
`non- Darwinian`, and italicises gene names as `rpsF , rpsI ,`. A failed grep is
not by itself evidence against a quote — normalise whitespace and re-check before
rejecting. Both artifacts are documented in the affected quotes' locators.

973 tests (7 skipped bare), pylint 10.00/10.

**Still open after this update:**
- Deletable one at a time is not deletable together. No stacked deletion is
  reported here, so the combinatorial question is untouched — and that was
  already on the list as a `g_now` experiment that cannot settle `g_hist`.
- The four gated primaries remain unread and are the oldest unread sources in
  the project.
- Everything open after update 44 remains open.

## Update 46 (2026-12-27): the 3D fit, and the novel interface question

The user's objection: a twelve-part machine needs twelve SPECIFIC parts that fit
in three dimensions, not just at their contact points, so a binding frequency
undercounts a fit. New modules `bitrate/fitgeometry.py` (38 tests, now 49),
`bitrate/novelinterface.py` (24 tests) and `bitrate/complementarity.py` (24
tests). Three source searches run under the quote-and-pointer contract; 39
quotes fetched and grep-matched against primaries by the main thread.

**THE OBJECTION IS CORRECT ABOUT THIS REPOSITORY.** `scale.py` prices a fit at
19.9-33.2 bits and its own docstring admits it measures nothing about geometry or
wrong partners. That sentence had been sitting there unpursued. Decomposing a fit
into five terms splits the objection three ways:

| term | question | status |
| --- | --- | --- |
| affinity | does A stick to B at all | priced, 19.9-33.2 bits |
| placement | right patch, right way round | MISSING, 7.8-11.3 bits |
| shape | does a complementary surface exist | priced TWICE, may not be combined |
| exclusion | does A avoid the other proteins | MISSING, 0.17 bits measured |
| surface budget | can one part host its contacts | a cap, and it does not bite |

**THE SHAPE TERM WAS MEASURED, THREE INDEPENDENT WAYS, AND ALL THREE CAME BACK
AGAINST THE OBJECTION.**

1. Gao and Skolnick docked 244 "randomly generated, compact polyvaline
   structures" in "random protein sequences" into 20,000 artificial complexes to
   ask "whether the library of interfaces just reflects the physics of packing
   bumpy protein structures or if evolution must be involved". About 83% of real
   interfaces found a significant match among the random ones.
2. Contacts formed by accident in crystal lattices reach the same shape
   complementarity as real ones: a crystallographic contact at Sc = 0.69 and a
   lattice dimer at Sc = 0.73, against the real CAR-JAML interface at Sc = 0.64
   and ribosomal protein-protein interfaces averaging Sc = 0.56. Obligate and
   transient interfaces differ by 0.037 at p > 0.4. Pure geometry separates real
   binding regions from random patches of the same surface at ~72% accuracy.
3. The interface is not specified residue by residue: ~9.5% of interface
   residues are hot spots, 4 of 29 above 4.5 kcal/mol in the founding case, and
   7 of 19 buried side chains carry ~75% of the binding energy.

**EXCLUSION WAS THE ONE TERM THAT COULD HAVE BROKEN THE BUDGET, AND IT DID NOT.**
The arithmetic showed it spans free to decisive over five orders of magnitude of
the nonspecific binding rate: 0.00 bits at 1e-6, 29 bits at 1e-2, 304 bits at
1e-1 against a 121.3-bit budget. Zhong et al. crossed 7,240 human against 3,778
yeast proteins - two proteomes never selected against each other - and recovered
1,583 interactions, a rate of 5.8e-5, putting exclusion at 0.17 bits. Cells also
demonstrably tolerate rather than exclude: ~22% of yeast cytoplasmic protein
molecules not in specific complexes sit in non-functional ones.

**THE NOVEL INTERFACE QUESTION IS STILL OPEN, AND THE NEAR CASES CARRY A TWIST
THAT HELPS THE OBJECTION.** No study reconstructs the origin of an interface
between two non-homologous proteins. Both best-characterised de novo proteins
that bind an ancient unrelated partner work by MIMICKING the interface of the
partner they displace - QQS reproduces motifs from NF-YB, and Mdf1 "mimics Mata1
in having a three-helix-domain". The nearest laboratory experiment used two
copies of the same Z-domain scaffold, and found surfaces with no binding history
have a "shallower energy landscape than natural binding sites".

**A SELF-CONSISTENCY FAILURE WORTH MORE THAN ANY SINGLE SOURCE.** The same
machine priced two ways disagrees by 10^100. The bits route gives 23 fits x 19.9
bits = 458 bits against a 121.3-bit budget. The rate route uses a measured
interface gain of 2-2.25e-8 per protein per year and supplies the flagellum's 46
interface ends in under 0.1 Gyr. Both cannot be right. The reconciliation is that
the bits route prices g = 23 and the rate route assumes g = 1, so the factor of
10^100 IS the g question, in different units, for the third time.

**A CORRECTION TO THE OBJECTION'S ARITHMETIC.** One in 10^77 is 255.8 bits. It is
already `scaling.py`'s 'Axe 2004, low end' row, already classified EXTRAPOLATED,
and it already exceeds the budget by 134.5 bits unaided. Geometry cannot decide a
case decided before geometry is mentioned. And a whole-sequence improbability may
not be multiplied by a geometry factor at all, because the sequence determines the
structure and the shape is therefore already priced; `may_be_multiplied` refuses
that pair.

**A TRAP CAUGHT.** A 2025 Nature Genetics review states "Over 83% of de novo
proteins in rice were observed to form new protein complexes". The source has no
pull-down, no co-IP and no structure: partners were chosen by "highly correlated
expression pattern" and the complexes are AlphaFold2-Multimer models.
"Observed" is the review's word, not the data's.

**PROTOCOL.** Three greps failed this session and all three were markup or
normalisation artifacts, not fabrications: PMC's U+2010 hyphens, an en dash in
"2-2.25", and a superscript rendered as "N 2". The en dash case was caused by my
own normaliser. The rule from update 45 held each time.

1076 tests (7 skipped bare), pylint 10.00/10.

**Still open after this update:**
- The novel interface between two previously unrelated proteins has still never
  been observed arising. Unchanged since update 42.
- No peer-reviewed critique of Gao and Skolnick 2010 was located, and that result
  is now load-bearing against the objection.
- Lawrence and Colman 1993 is unread (Elsevier); its per-class Sc ranges are
  second-hand here. Bahadur et al. 2004, holding the systematic homodimer-versus-
  crystal-packing comparison, is subscription-only. No gate was circumvented.
- No measured angular tolerance for a protein-protein contact was found, so the
  register term remains an assumption. REGISTER_IS_SOURCED is False.
- Nothing anywhere prices a MOVING contact, which is the flagellum's actual case.
- Li et al. 2010 (MDF1 primary) returned HTTP 503 and is unread.
- Zarrinpar 2003 and Vavouri 2009, the two best measured costs of losing negative
  design, are abstract-only here.
- Everything open after update 45 remains open.

## Update 47 (2026-12-27): the turning contact, and the animations

The user pressed on the 3D fit: the animations show shafts spinning inside
stators, walking motors and cargo carriers, and a part that does not fit its
neighbour jams. New modules `bitrate/bearing.py` (26 tests), `bitrate/depiction.py`
(20 tests), `bitrate/rotorstator.py` (30 tests) and `bitrate/softmachine.py` (27
tests). Three source searches under the quote-and-pointer contract; 46 quotes
fetched and grep-matched against sources by the main thread, 2 left UNVERIFIED
and depended on by nothing.

**PRICED ON ITS OWN TERMS, THE OBJECTION WINS, AND IT IS THE FIRST TERM IN THIS
PROJECT THAT DOES.** A static interface mates in one pose; a bearing must mate at
every angle, so its surface must be rotationally invariant. Blind search for that
costs `K * (M - 1) * log2(A)` bits, which is 70 to 450 across the parameter range
against a 121.3-bit budget. **9 of 12 combinations break the chain.** A turning
contact is categorically dearer than a docking contact and the project was not
capturing it.

**THEN SYMMETRY COLLAPSES IT, AND THE COLLAPSE MAKES A FALSIFIABLE PREDICTION.** A
ring of n copies of one subunit is n-fold symmetric by construction, and the jam
condition goes with it: under n-fold symmetry a clash avoided at one angle is
avoided at every angle, because those angles are the same configuration. 330 bits
becomes 19.9. An asymmetric ring of distinct parts costs 219 bits at 11 parts and
677 at 34, so **every asymmetric ring is unaffordable** - therefore a rotary
bearing inside this budget must be repeated copies of one part. **The prediction
holds:** the basal body is "173 protein molecules of 13 different types", the LP
ring bearing "shows 26-fold rotational symmetry", and the C ring is a 33-to-36-mer.

**THE TORQUE INTERFACE IS NOT GEOMETRIC, AND THE SHAPE HYPOTHESIS WAS TESTED AND
REJECTED BY THE GROUP THAT DID THE MUTAGENESIS.** Torque passes through two or
three charge pairs (MotA Glu-98 with FliG Arg-281, MotA Arg-90 with FliG Asp-289).
Charge-preserving, shape-altering substitutions "allow good motor function; this
would not be expected if these residues functioned primarily to maintain
complementarity of interacting surfaces", and "no single electrostatic interaction
is, by itself, critical to motor function".

**THE SHAFT IS NOT EVEN IN CONTACT, AND THE SYMMETRIES ARE MISMATCHED ON PURPOSE.**
The rod-to-LP-ring gap is "large enough to accommodate one or two layers of water
molecules"; "the LP ring easily slips off the rod". The three concentric rings run
at 26, 33 and 34 fold, and the authors say the mismatch is required: it allows
"efficient rotation at high speed, which requires that there be no significant
energy minima", and the wobble "could prevent an energetic minimum during
flagellar rotation". **Meshing teeth would lock the motor.** The intuition is not
merely unsupported here, it is backwards.

**AND THE PARTS COME AND GO WHILE IT RUNS.** Stators dwell "an average of only
30 s", "there is no evidence for fixed binding sites at the periphery of the
rotor", binding "can occur continuously at any angular position on the ring", and
at low load "one unit turns the motor as rapidly as many". The FliG C-terminal
domain "is to a large extent interchangeable between species".

**THE JAMMING ARGUMENT NEEDS INERTIA AND THERE IS NONE** - Purcell's coasting
distance of about 0.1 angstrom, less than an atomic radius. BOTH PURCELL QUOTES ARE
UNVERIFIED HERE: every scan located has no text layer (one downloaded at 974 kB
yielding 2,888 characters) and nothing in the project depends on them.

**THE SHAFT IS A SPRING, MEASURED.** The ATP synthase rotor twists **42 degrees**
under its own working torque while the eccentric bearing twists under 2, and even
that stiffest element jitters through about **7 degrees FWHM at room temperature
while locked** - the jitter being how the stiffness was measured. The authors draw
the conclusion themselves: elastic transmission "explains why the enzyme can work
by the same principles with different gears (3:10-15) in different organisms and
why it operates robustly even in structurally modified ... and in chimeric
constructs with F O and F 1 taken from different sources". **The compliance is the
tolerance budget**, and it is what makes the parts interchangeable - the direct
inverse of "only a very few parts can fit".

**THE ANIMATIONS SPLIT EXACTLY DOWN THE MIDDLE.** The shapes are real: "We derived
the models from structural data (PDB)". The motion is not. The makers of *The
Inner Life of the Cell* told a newspaper they "left out just about all the
proteins", that "Real proteins, by contrast, are perpetually quivering", and that
the parts "don't operate with the precise movements of the springs and gears of a
clock". A 2024 paper by animators including the director of Harvard's
visualisation programme states that "constraining molecular movements to
macroscopic physics is not only factually incorrect but, more importantly,
misleading to novice audiences", and lists "Proteins are not rigid bodies" among
the principles its own field violates. A 2012 study of 131 undergraduates used
"Proteins are inherently rigid structures" as a pretest item.

**BOTH SIDES ARE RECORDED.** For the machine reading: MotA/B and the C ring "act
like interlaced cogwheels" and the MotA interface is "perfectly positioned to
grasp" the FliG torque helix; the compliant domain sits "where good mechanical
engineering would have placed it"; and one site IS nearly intolerant - but
chemically, not geometrically ("only the conservative-replacement D32E mutant
retained any function", 1 of 15 at MotB Asp-32). The cogwheel paper's own figure
legend then argues the cogwheels work because they change shape and are
symmetry-mismatched.

**THE HONEST LIMIT.** The same modellers who write that "nearly any form of
interaction would be sufficient to explain the rotation of the BFM" also say the
stator delivers "a steric push (i.e., a contact force)". **The parts do touch.**
What the measurements deny is that the touching has to be precise.

1179 tests (7 skipped bare), pylint 10.00/10.

**Still open after this update:**
- Leake et al. 2006, the stator-turnover primary, was NOT obtained (lab PDF HTTP
  404, journal paywalled) and two reviews disagree: 30 s against "minutes".
- Purcell 1977 could not be grep-verified; no scan with a text layer was found.
- Alberts 1998 and Nicholson 2019, the standard statements for and against the
  machine metaphor, were both HTTP 403. Tompa and Fuxreiter 2008 on fuzzy
  complexes is paywalled. Deme et al. 2020 (MotA5B2) was HTTP 429. No gate was
  circumvented anywhere.
- No animator statement specifically about FLAGELLUM animations was found; the
  generalisation from molecular animation in general is flagged in the module.
- No measured motor efficiency, no rod-to-ring friction coefficient, and no clean
  room-temperature per-atom fluctuation amplitude was found in any page body.
- Softness answers the tolerance objection but not the arrival question, which is
  still g. It may make the assembly pathway harder rather than easier, and the
  assembly pathway is priced nowhere.
- Everything open after update 46 remains open.

## Update 48 (2026-12-27): four gated primaries bought and read, and one of them lands against us

The user obtained four of the five documents from the ranked request. All four
were read here, not summarised: Leake et al. 2006 and Weinreich et al. 2006 from
their own text layers, Purcell 1977 from a text layer plus OCR of one
handwritten figure, and Lawrence and Colman 1993 entirely by OCR at 300 dpi
because the 1999 Acrobat scan carries no text layer. The PDF's own permissions
allow copying. No gate was circumvented for any of the four.

**LEAKE 2006 SETTLES THE 30 s CONFLICT, IN FAVOUR OF 30 s.** Two reviews
disagreed; the primary says "the dwell time of a given stator in the motor is
only ~0.5 min", with "a rate constant of the order of 0.04 s-1". The module was
already using the right figure, which is worth recording as a case where the
flagged discrepancy turned out not to matter. Three numbers no review carried:
~22 copies of GFP-MotB per motor (11 stators x 2), a free membrane pool of ~200
more, and the authors' own arithmetic that "Eleven stators, each with a
dissociation rate ~0.04 s-1, gives an overall exchange of ~0.44 stators per s".
**A running motor replaces a load-bearing part about every 2.3 seconds.** The
paper also dates the field: "This is the first direct measurement of the number
and rapid turnover of protein subunits within a functioning molecular machine."

**PURCELL 1977 IS VERIFIED AND THE LAST UNVERIFIED QUOTE IN softmachine.py IS
GONE.** "far will it coast before it slows down? The answer is, about 0.1 A" and
"Inertia plays no role whatsoever" both grep-matched. The internal discrepancy
previously recorded on hearsay is real and was confirmed: the body gives 0.6
microseconds, the handwritten transparency reproduced as Fig. 3 gives 0.3, and
the figure value is reachable only by OCR. A third quote was added - "For these
animals inertia is totally irrelevant. We know that F = ma, but they could
scarcely care less." The clause the module actually leans on is the one after
the figure: motion is "entirely determined by the forces that are exerted on you
at that moment, and by nothing in the past". No memory, no momentum, no jam.
The limit is now stated in place of the old verification caveat: **Purcell says
a bacterium cannot coast, not that a protein cannot be pushed somewhere it does
not fit.** Whether a misfitting part blocks a cycle is a separate question this
repository still does not answer.

**LAWRENCE AND COLMAN 1993 GAVE TWO THINGS THE SECOND-HAND VERSION DID NOT.**
The ranges match exactly what was quoted from the citing paper - 0.70 to 0.76
and 0.64 to 0.68 - so nothing moved. But:

- **Their own explanation of the gap is co-evolution**, which makes their two
  classes the precise comparison this repository wants. They attribute the
  poorer antibody fit to "the property of antibodies to bind to antigens that
  have not been seen previously during the evolutionary history of the
  vertebrate immune system". Co-evolved interfaces against never-met
  interfaces. **The measured gap is 0.07 in Sc, about 10 percent.** That is the
  shape-optimisation premium, measured by the people who invented the
  statistic, and it is small. The objection that only a very few parts can fit
  predicts a large one.
- **Their Table 1 contains an accident that scores in range.** "Uncomplexed
  NC41 Fab crystal interface", Sc = 0.64 over 1431 square angstroms - a larger
  buried area than any real antibody complex in the same table - with the
  footnote "the crystal exhibits 2 Fabs interacting extensively with each other
  via their complementarity-determining regions". Same authors, same statistic,
  same table as the real complexes. This substitutes in part for Bahadur et al.
  2004, which is still unread; one crystal contact is not a distribution of
  them, and that limit is recorded in the module.

**WEINREICH 2006 SHARPENS IN BOTH DIRECTIONS AND BOTH ARE RECORDED.**

- **For us:** 18 of 120 climbable overstates what is walked. The probability
  concentrates inside the accessible set - "half of all evolutionary
  realizations will follow just four and two trajectories, respectively, under
  the equal and correlated fixation probability models", with the top ten
  carrying 90 and 99 percent. The authors prefer the correlated model. **The
  effective route count is nearer 2 than 18**, so a waiting-time argument that
  divides by 18 divides by a number nine times too large.
- **Against us:** Table 2 reports each mutation across all 16 backgrounds and
  **59 of 80 mutation-background pairs are uphill, 74 percent**. G238S is
  positive on all 16 with a mean effect near 1000-fold - an unconditionally
  beneficial mutation, which is the strongest single counterexample in the
  repository to the claim that a beneficial mutation needs a context.
- **And the arithmetic of that pair is the real lesson.** If the 74 percent
  were independent, 0.74^5 = 21.8 percent of orderings would be climbable. 15.0
  percent are. **The independence assumption is nearly right about the count
  and blind to the concentration inside it** - two of eighteen routes carrying
  half the density is not something a uniform product can produce. Being close
  on a number is not being right about a landscape. This is the same failure
  mode fitgeometry.py refuses for the product form, now with a measured case.

1199 tests (7 skipped, bare system python3), pylint 10.00/10 with only the two
pre-existing denovo.py messages.

**Still open after this update:**
- Bahadur et al. 2004 is the one item from the ranked list the user did not buy,
  and it is still the decisive distribution for "do accidents fit as well as
  real interfaces". Lawrence and Colman's single crystal row narrows the need
  but does not remove it.
- Lawrence and Colman was read by OCR of a scan, not from a text layer. Every
  quote was checked against the rendered page image, but that is a weaker
  standard than every other verified quote in this repository and the modules
  say so.
- The 0.07 co-evolution premium is a difference of midpoints between two small
  hand-picked sets, nine interfaces against six. No error bar.
- Leake measured MotB, one stator component, in E. coli. Nothing measures
  turnover of the rod, the rings, or the export apparatus.
- Alberts 1998, Nicholson 2019, Tompa and Fuxreiter 2008 and Deme et al. 2020
  remain gated and unread. No gate was circumvented.
- Weinreich is five point mutations making an existing enzyme about 100,000-fold
  better at a job it already performed. It is survival of the fittest, not
  arrival, and ORIGINATION in paths.py says so.
- Everything open after update 47 remains open, minus the two items this update
  closed (Leake obtained, Purcell verified).

## Update 49 (2026-12-27): the two motor claims checked, and the argument moves off geometry

Three new modules. The user asked two things: whether the flagellum's performance
claims hold, and to look at the DNA replication machine, with the standing
instruction to "turn this intuition of mine into experiments and math and
simulation or whatever it takes to make it stick." Three source-finding
subagents ran under the quote-and-pointer contract; 45 quotes were re-fetched
and grep-matched by the main thread before anything was written.

### motorclaims.py - one claim holds, one fails, two tracked gaps close

**"100,000 rpm" HOLDS.** 1700 Hz is 102,000 rpm and it is real, but every
qualifier is load-bearing: *Vibrio alginolyticus*, **sodium**-driven, 37 C,
free-swimming, laser dark-field on a native filament. The organism every
animation this project has audited actually depicts - proton-driven *E. coli* -
runs 300 Hz at zero load, **18,000 rpm, 5.7x slower**. And bead assays put the
same Vibrio motor's zero-torque speed at **700 Hz, not 1700**, a factor of 2.4 no
located source reconciles. Magariyama 1994, the primary, was NOT read (HTTP 503,
no Europe PMC abstract); the figure is verified in a review and two citing
primaries.

**"Reverses on a quarter turn" FAILS AS STATED - then lands near the mean.** The
one experiment that resolved switching at ~1 degree and ~1 ms found durations
from "less than 2 ms" to "more than 100 ms", modal 8 ms, mean ~20 ms, and states
"Some switches require more than one revolution for completion". There is no
reversal angle, only a distribution spanning a factor of fifty. BUT: Fig. 2D
anchors a speed (78.4 ms took "almost one revolution", so ~12.8 Hz), and at that
loading the mean switch is **0.26 turns against the claimed 0.25**. The claim is
wrong as a statement about the motor and nearly exact as a description of one
measurement's average. Every converted number is marked as OUR ARITHMETIC from a
single figure caption; the paper states no speed in Hz anywhere.

**EFFICIENCY, open since update 47, CLOSED - and it inverts.** Measured: **0.5 to
0.9 near stall, 0.05 free-swimming** (Meister, Lowe and Berg 1987). The famous
"nearly 100% efficient" is the stall limit, where output power is zero by
definition and, under the tight coupling the authors assume, input power is too.
At swimming speed it is **five percent**, and "This difference appears to be due
to dissipation by processes internal to the motor". Stated with its load
condition the efficiency talking point argues against the engineering reading.
Also checked by grep: Sowa and Berry's 30-page review of this motor **never uses
the word efficiency**.

**INTERNAL DRAG, also open, CLOSED.** 0.10 +/- 0.01 pN nm rad-1 s-1, which the
authors say "was never measured experimentally" before - and **five times** the
previously modelled value, which had treated the rotor as a sphere in a lipid.
Bearing-specific friction is still absent, now by quote rather than by failed
searching: understanding the bushing "requires fully atomic molecular dynamics
simulations of the rod rotation within the LP ring".

One quote here **undercuts rotorstator.py** and is kept in place: the same
structural paper proposes the 26-fold LP ring may supply potential minima, where
rotorstator.py reports the ring mismatch as removing them. Recorded as a tension,
not resolved.

### fidelity.py - the argument that does not depend on shape

Geometry has now lost four times in this project, so this module abandons it.
Eigen's relation, nu_max = ln(s)/(1-q), restated in three peer-reviewed sources.
The measured ladder spans **8.7 orders of magnitude**: non-enzymatic copying at
best 0.063 per base, best ribozyme polymerase 0.034, base-pairing thermodynamics
alone ~0.01, unproofread protein polymerase 1e-4, proofreading 2e-6, full
replisome with mismatch repair **2.2e-10**.

**THE CORE RESULT, two measured numbers and one relation: at the best fidelity
any RNA polymerase ribozyme has been measured to achieve, the longest
maintainable sequence is 68 nt. The smallest reported RNA polymerase ribozyme is
165 nt. The machine is 2.4x longer than it can hold.**

And the advantage cannot rescue it, because s enters logarithmically: sweeping s
from 2 to 1000 moves the ceiling only tenfold. Selecting a ribozyme for speed
made fidelity **worse**, 3.4% to 8.0%, in the only directed-evolution experiment
located.

**WHERE THE GAP IS, which narrows the claim usefully: NOT at the DNA stage.** An
unproofread polymerase at 1e-4 already holds 23,000 nt, enough to encode itself.
The entire difficulty is the **340-fold** fidelity jump between the best measured
ribozyme and the worst measured protein polymerase.

**What the critics broke, and what they did not.** Wilke 2005: the sharp
threshold requires "the complete absense of lethal genotypes" (the misspelling is
the journal's), and real landscapes have them; Bull et al.: back mutation
destroys strictness, and "the empirical demonstration of an error
threshold/catastrophe has not been achieved". **This module therefore does not
claim a sharp threshold.** The answer comes from inside the critical camp -
Takeuchi and Hogeweg grant the premise and say sharpness "is actually irrelevant
to the conclusion that the amount of information that can be maintained by
evolution is limited". The sharpness is gone; the ceiling stands.

**The weakest link, corrected mid-session:** the selective advantage needed to
close the central gap is about **273-fold**. A first draft called that absurd.
It is not absurd, nobody has measured what advantage a polymerase ribozyme
actually enjoys over random RNA, and if it exceeds 273 the comparison dissolves.
Recorded in `this_cuts_against_us`.

### replisome.py - four questions, two help, one hurts, one unknown

**HELPS - the cascade.** O'Donnell's lab: "Semi-discontinuous replication
requires a whole set of proteins just to accomplish replication of the
discontinuous lagging strand, none of which were anticipated from the DNA
structure", then names five, and adds clamps and clamp loaders as "Also
unanticipated". This is a **logical** dependency, not a geometric one, which is
why softness does not dissolve it: an absent activity is not made present by
being compliant.

**HURTS - and this kills the premise the argument needed.** There IS a templated
3'-5' polymerase. The Thg1 family "catalyze an unprecedented reaction in
biology", it is templated, multi-nucleotide, and present in all three domains.
No impossibility claim exists anywhere - searched for specifically - and the
field says the opposite: the same architecture does both directions, "an argument
based purely on cell energetics does not explain the predominance of 5'-3'
addition in biology", and Kunkel's lab says **"The polarity of replication may be
an accident of evolution."** Only the *contingent* form of the cascade argument
survives. The exception's own limits are recorded too: RNA 5' ends only, not
processive, no reverse DNA replicase anywhere.

**HELPS - provenance, and it is the most striking thing found.** The replicative
polymerases of bacteria and archaea/eukaryotes are non-homologous while
transcription and translation are deeply conserved - "This is in sharp contrast"
- and Leipe, Aravind and Koonin conclude the last common ancestor "possessed DNA
but did not replicate it the way extant cells do". Koonin 2020: the three domains'
replicases "adopt different protein folds as their catalytic cores", while
**"PolA, a distant homolog of PolB, is a bacterial repair polymerase"**. The
cross-domain homology runs through the *repair* enzymes. The precise form matters
and the module enforces it: clamps, clamp loaders, ligases and flap nucleases are
replication components and ARE conserved, so the loose version overstates it.

**UNKNOWN - the origin of discontinuous replication.** No paper is dedicated to
the question; only proposals inside broader reviews, one with "A proposal:" in
its own title.

**And the parts count is a cautionary tale**: every textbook showed two
polymerases until 2010, when live-cell counting found three - by the same group
and method as the flagellar stator work. Still disputed. One component (SSB)
varies 5 to 11 copies. No source gives a total for replisome plus maturation and
the module refuses to publish one.

**Self-reference is stated plainly as NOT an argument.** Von Neumann showed the
logic is consistent, so astonishment proves nothing; the quantitative version
lives in fidelity.py. No peer-reviewed bound on minimal self-replicator size was
located - the circulating figures are from a preprint and are not recorded as
facts.

1307 tests (7 skipped, bare system python3), pylint 10.00/10 with only the two
pre-existing denovo.py messages.

**Still open after this update:**
- Magariyama 1994 (1700 Hz primary) HTTP 503; Kun, Santos and Szathmary 2005,
  the strongest rescue of the error threshold, HTTP 503; Wagner and Krall, the
  mathematical result the critics rest on, not retrieved; Forterre 2013 and
  Edgell and Doolittle 1997 not obtained; Molecular Biology of the Cell behind a
  reCAPTCHA; Leipe 1999 body a 2.2 MB PDF not read. **No gate was circumvented.**
- Eigen 1971 was read by OCR of a scan and the OCR mangles Greek letters and
  numerals; his own 30-to-100-digit bound is weaker evidence than the modern
  restatements, which were read from clean text.
- The 165-nt smallest-ribozyme figure comes from a review, not its primary, so
  the length side of fidelity.py's central comparison is weaker than the
  fidelity side.
- **The selective advantage of a polymerase ribozyme over random RNA has never
  been measured.** fidelity.py's core result needs it below ~273. This is now
  the single highest-value missing measurement in the project.
- The error threshold has never been demonstrated experimentally, by the field's
  own account. Bull et al. give a concrete protocol and name four confounds;
  nobody has run it.
- Three structural studies disagree on the direction and magnitude of the C-ring
  rearrangement during a flagellar switch, and on whether its composition changes.
- Everything open after update 48 remains open, minus efficiency and internal
  drag, which this update closed.

## Update 50 - 2026-12-28 - the headline number was wrong, and the field had already run our calculation

The user asked two things: chase the unmeasured selective advantage, and answer
the bootstrapping question (the copier is encoded in what it copies - did a
different copier come first?). Two source-finding subagents ran under the
quote-and-pointer contract. 36 quotes were re-fetched and grep-matched by the
main thread before any code was written.

**The core result in `fidelity.py` was wrong and is corrected.** It compared the
ceiling at the BEST measured ribozyme fidelity (68 nt) against the length of the
SHORTEST reported ribozyme (165 nt). Two faults. The 165 came from a review and
was flagged `RIBOZYME_LENGTH_READ_AT_SOURCE = False`; the flag earned its keep,
because the figure was obsolete. Gianni et al. reported **QT45, a 45-nucleotide
polymerase ribozyme**, in Science in February 2026. 45 is shorter than 68, so
the old pairing does not weaken - it inverts. It was also a mismatched pair, the
shortest ribozyme not being the most accurate one.

**Rebuilt fidelity-matched, and it is now stronger and more general.** Holding
fidelity and length to the same molecule: six of six polymerase ribozymes with a
sourced fidelity exceed the length their own fidelity can maintain. 5TU by
11.6x, 71-89 by 5.9x, 24-3 by 2.2x, t5+1 by 1.7x, QT45 by 1.45x. Not one
cherry-picked pair.

**And the authors ran this calculation before we did, which is better than doing
it first.** Gianni et al. name the "Eigen error threshold" in their own Results,
model QT45 against their own measured landscape of 132 single and 8346 double
mutants, and report the active quasispecies "would be minimal (<0.5%)". They
also state the catch-22 for RNA themselves - "ribozymes must be large and
complex to encode polymerase activity, but that same size and complexity impede
both their self-replication and initial emergence" - and that "the large size of
these ribozymes challenges the validity of the RNA World hypothesis". Their
stated escape is recorded and is real: 97.4 percent fidelity, already measured
for t5+1, would lift the active fraction to about 12 percent.

**The weakest link got weaker, and it is recorded.** The rescuing advantage is
not 273. Per molecule it spans 14 to 4e11: the large ribozymes are hopeless, but
QT45 needs only ~14-28, which is 5.6x the largest replication-rate ratio ever
measured between replicating RNAs (2.5, Lincoln and Joyce 2009). The finding is
NOT that RNA self-replication is ruled out; it is that every large polymerase
ribozyme is ruled out by a wide margin and the one small one is marginal.

**The dedicated search for a measured `s` found none.** No measurement of a
functional RNA's replication rate against random RNA of equal length exists in
any system. SELEX enrichment factors (12x to 10,000x) are the wrong quantity - a
recovery-probability ratio through a capture step, where both functional and
background sequences are amplified by the same polymerase. Using one as `s`
would be a category error; `enrichment_is_not_the_advantage` says so explicitly
rather than quietly using the smaller number.

**A second squeeze, measured, in our favour:** folded structure obstructs
copying. Attwater et al. state the paradox in their own abstract, and in one
case synthesis "is completely arrested" by two hairpins. A functional sequence
can be copied WORSE than a random one, pushing `s` toward or below 1. Not
quantified anywhere, so no number is asserted.

**`fidelity.py` passed 1000 lines, so the data was split into `ribozymes.py`.**
Data only; all computation stays in `fidelity.py`, which imports from it. The
dependency runs one way. The reason it deserves its own file is that these are
the numbers that move.

**New module `bootstrap.py` answers the user's question directly.** 19 quotes,
18 verified at source.

- The user's guess is the field's proposal. The prior copier is named: Koonin's
  group has replicative DNA polymerases and RNA polymerases descending from "a
  common ancestor that functioned as an RNA-dependent RNA polymerase in the
  RNA-protein world that predated the advent of DNA replication."
- The chain is 2 of 6 links hard evidence. Both hard links describe what the
  machinery IS (replicase non-homology; the built protoribosome forming peptide
  bonds at the bench). Every link that fills the historical gap is labelled
  scenario by its own authors, often in the same sentence - "We assume ...
  probably, via a reverse transcription stage."
- **Self-reference is refused as the objection**, first, before anything else.
  Von Neumann settled it: the description is both read as instructions and
  copied blind as structure. An astonishment argument loses to that.
- **But the defence is conceded loose, in a footnote.** Walker and Davies: "The
  mapping between extant life and a von Neumann automaton is rather loose. In
  particular, the relevant UC here (i.e. the ribosome) is not included in the
  universality class it operates on and it therefore does not directly construct
  itself." The clean logical answer is not instantiated by the machine in
  question. Strongest single item here for the user.
- **The only published quantitative treatment is Koonin's own.** 1.5e61 RNA
  molecules per observable-universe region, so blind chance reaches ~102 nt; a
  coupled replication-translation system priced at 1800 nt (1000 + 300 + 500,
  arithmetic reproduced); result **P < 10^-1018**, exponent confirmed against
  raw markup. His budget is 203.2 bits, **81.9 bits more generous than this
  repo's 121.3**, and he still gets that. His three caveats travel with it: toy
  model, "deliberate, gross over-estimate", "not supposed to be realistic by any
  account" - plus a referee: "I am very skeptical that toy probability
  calculations can prove decisive."
- **He concedes the 100 nt replicase**, which costs us: spontaneous origin of a
  ~100 nt ribozyme replicase "cannot be ruled out in this toy model". That is
  exactly where `fidelity.py` bites - chance reaches 102 nt, error cannot hold
  it. The two results are complementary, not competing.
- The admissions, by proponents: Forterre's theory "cannot be easily falsified"
  and its best test is impossible because "there is no longer an RNA cell
  wandering around"; reviewing Koonin he says the ordering "will remain
  speculative forever"; Koonin concedes "perhaps, 'forever'", grants the RNA
  world "faces its own hard problems as ribozyme-catalyzed RNA replication
  remains a hypothesis", and goes further - an RNA world "might have never
  existed."

### Still open after this update

- **The measured selective advantage remains the whole ball game.** The tightest
  pair needs s below ~28; nothing measures it. Highest-value target in the
  project.
- Mills, Peterson and Spiegelman 1967 PNAS is scan-only on PMC with no body text
  served, and the Biebricher kinetic papers are paywalled. This is the one real
  replicating system where relative fitness was measured by design. The widely
  repeated "15x faster" figure for Spiegelman's monster could not be traced to
  any source and is treated as unsourced. **A human with library access could
  close this.**
- QT45 is a triplet polymerase at ~0.2 percent yield over 72 days, not a
  mononucleotide one, so it is not a like-for-like replacement for the class I
  figures. The exact lengths of 71-89, t5+1 and 24-3 are unsourced here; the
  bottom of the class I range (150 nt) is used as a floor for all three, which
  understates how badly they fail.
- No peer-reviewed paper frames the replisome's self-encoding as a distinct
  unsolved problem. A dedicated search looked. The field treats it as a sub-case
  of the replication-translation chicken-and-egg.
- Koonin's 10^-1018 is for replication-translation, NOT the replisome. Nobody has
  put a number on the arrival of a DNA replication system. Transferring his
  figure would be our error.
- Gated, none circumvented: jbc.org 403; PMC335620 and PMC389702 scan-only;
  Biebricher 1985; Eigen, McCaskill and Schuster 1988; OUP 403; Springer 503;
  the PMC PDF route for Leipe 1999 serves a JavaScript proof-of-work challenge;
  Forterre 2002 and 2013, Moreira and Lopez-Garcia 2009 and Orgel 2004 read as
  open abstracts only.
- No detailed published rebuttal of the viral origin of DNA was located beyond
  Koonin's "substantial difficulties" and one referee's concern about inferring
  ancient lineages from modern viruses.
- Everything open after update 49 remains open.

## Update 51 (2026-12-28) - access routes for the Qbeta papers checked

User asked whether the Qbeta papers can be bought. Checked. No gate circumvented.

**Mills, Peterson and Spiegelman 1967, PNAS 58:217-224** - identified as PMC335620
via the NCBI esearch/esummary API, DOI 10.1073/pnas.58.1.217. Europe PMC's REST
API reports `isOpenAccess: N` but `hasPDF: Y` with two fullTextUrl entries marked
`"availability": "Free"` (europepmc.org HTML and `?pdf=render`). Automated fetches
of the render route, of pnas.org/doi/..., and of the PMC `/pdf/` route all return
a **Cloudflare managed challenge** ("Enable JavaScript and cookies to continue"),
which is a bot check, not a paywall. Not circumvented. **Nothing needs to be
bought here** - a person in a browser should get it free. Precedent: the Drake
1991 PNAS scan the user already downloaded (pnas01066-0270.pdf) came from the same
PMC route and carries real OCR text (Apex PDFWriter, 2007), so these old PNAS
scans are not necessarily text-free once in hand.

**Biebricher, Eigen and Gardiner, three Biochemistry papers** - DOIs resolved via
Crossref:
- 1983, Biochemistry 22:2544-2559, `10.1021/bi00279a036`, "Kinetics of ribonucleic acid replication"
- 1984, Biochemistry 23:3186-3194, `10.1021/bi00309a012`, "plus-minus asymmetry and annealing"
- 1985, Biochemistry 24:6550-6560, `10.1021/bi00344a037`, "competition and selection among self-replicating RNA species" (PubMed's record dates this one 1986)

pubs.acs.org returns **403 to every automated client** (main thread and a
web-fetch subagent, four URLs). Price not read at source. A search summary of an
ACS membership page gives 48 USD non-member / 14 USD member per article
**[summary, unverified]**.

**The free PubMed abstracts make buying them look like a poor trade.** The 1985
abstract does define a selection value "calculable from measurable kinetic
parameters", and says that at enzyme excess "selection depends only on the
fecundity of the species, i.e., their overall replication rates" - but it scopes
the whole thing to "competition and selection among self-replicating RNA
species". That is a ratio among templates that all replicate, the same category
as Lincoln and Joyce, **not** the functional-versus-random ratio Eigen's `s`
needs. The 1983 paper is a kinetic model; the 1984 paper is plus-minus asymmetry.
Recorded in `fidelity.what_this_does_not_settle`.

**New limit recorded against the whole Qbeta target.** Qbeta replicase is a
template-specific protein enzyme - it copies Qbeta RNA and variants, not
arbitrary sequence. Any functional-over-random advantage measured in that system
is conferred by a pre-existing, highly specific protein no prebiotic process is
known to supply, so the number would not transfer to a replicase-free world.
This is a limit on the target, not a result.

**Free route found for the best single item.** Biebricher 1983, "Darwinian
Selection of Self-Replicating RNA Molecules", 52 pages, is **chapter 1, page 1**
of *Evolutionary Biology* volume 16 (Plenum Press, 1983). Crossref
`10.1007/978-1-4615-6971-8_1` confirms container, year and pp 1-52; a Springer
listing confirms it is chapter 1. Internet Archive holds that exact volume:
identifier `evolutionarybiol0000unse_a2e1`, ISBN 0306414082, 530 page images,
collections `internetarchivebooks, inlibrary, printdisabled`,
`access-restricted-item: true` - i.e. **free to borrow** with a free
archive.org account under controlled digital lending. The item lists a
`_djvu.txt` OCR file; it was **not** downloaded, because the lending restriction
is the rights holder's gate and borrowing is the proper route.

**Also surfaced, not yet pursued:** Biebricher, Eigen and Luce 1986, *Nature*
321:89-91, "Template-free RNA synthesis by Qbeta replicase" (`10.1038/321089a0`).
nature.com returns 503 to automated clients. Single-article price ~32 USD
**[summary, unverified]** via Springer Nature Link / ReadCube.

### Still open after this update
- The functional-versus-random `s` is still unmeasured in any system, and the
  Qbeta papers now look unlikely to close it.
- Spiegelman 1967 body text: user action (browser) will close it.
- Biebricher 1983 review: user action (archive.org borrow) will close it.
- Interlibrary loan through a public library remains the untested cheap route
  for the three ACS papers; no policy or price verified.

## Update 52 (2026-12-28) - the 1986 template-free paper, chased and not bought

User asked to chase Biebricher, Eigen and Luce 1986, *Nature* 321:89-91,
"Template-free RNA synthesis by Qbeta replicase" (`10.1038/321089a0`). New
module `bitrate/qbeta.py` (491 lines, 22 quotes) and `bitrate/test_qbeta.py`
(30 tests). No gate circumvented.

**Verdict: do not buy it. Its central claim was overturned.**

The dispute, assembled from publisher-deposited author abstracts via the NLM
E-utilities API (no body text read for any of these):

1. **Sumper and Luce 1975**, PNAS 72:162-166, PMC432262 - claim de novo
   self-replicating RNA from template-free mixtures, "Contamination of the
   enzyme by traces of RNA templates was ruled out by the following
   experimental results" (five numbered grounds), including RNAs "adapted to
   the particular incubation conditions" and even "addicted to the drug".
2. **Hill and Blumenthal 1983**, Nature 301:350-352 - remove ribosomal protein
   S1 with low-urea chromatography; "the resulting highly purified enzyme will
   not synthesize detectable RNA in the absence of added template", and the
   reaction is restored by "a heat-stable, alkali-labile component" (i.e. RNA).
   Conclude it is "replicating previously undetected contaminating RNA".
3. **Biebricher, Eigen and Luce 1986**, Nature 321:89-91 - the paper in
   question. Answer that Hill and Blumenthal's own preparation also does de
   novo synthesis. Their abstract opens by conceding standard preparations are
   contaminated, and claims kinetics "excluded an assumption of
   self-replicating RNA contamination".
4. **Chetverin, Chetverina and Munishkin 1991**, J Mol Biol 222:3-9 - the
   settlement: "we show that this spontaneous RNA synthesis by Q beta replicase
   **is template directed. The immediate source of template RNA can be the
   laboratory air**".
5. **Chetverin 2018**, Biochemistry (Moscow) 83:S19-S32 - his own review lists
   "uncovering the nature of the 'template-free' RNA synthesis by Qbeta
   replicase" among the group's results. **The scare quotes are his.**

The claim stood 16 years and survived 3 published rounds before it fell.

**This cuts against us and the module says so first.** Chasing the
contamination, Munishkin et al. 1991 (J Mol Biol 221:463-472) sequenced a
"spontaneous" product: **RQ135, 135 nt, whose sequence "consists entirely of
segments that are homologous to ribosomal 23 S RNA and the phage lambda origin
of replication"**, unrelated to the Qbeta genome, and which "is replicated in
vitro at a rate equal to the most efficient of the known Q beta RNA variants."
Their conclusion: "the structural properties that ensure recognition of an RNA
template by Qbeta replicase are not confined to viral RNA, but can appear as a
result of recombination among other RNAs that usually occur in cells." A
maximally efficient template assembled from two unrelated pre-existing
sequences by recombination. **Recorded as the strongest single item against
this project that the session found, and placed first in the reading list.**

Limits recorded with it: RQ135 is a *template*, not a catalyst - being
"efficient" means being recognised by a pre-existing highly specific protein
enzyme; it catalyses and constructs nothing. Its donors (23S rRNA, lambda ori)
are themselves evolved sequence, so this is not recombination from random
sequence. Also: this project has priced point mutation, not recombination,
which searches a different space the arithmetic does not cover.

Also recorded: Biebricher, Eigen and Luce were not careless - they answered a
published objection with new experiments, and calling the episode a scandal
would be dishonest. And the 1986 paper's *other* claim, that Qbeta replicase
"condenses nucleoside triphosphates to more or less random oligonucleotides",
was **not** what Chetverin overturned.

**One more measured fitness surfaced:** McCaskill and Bauer 1993, PNAS
90:4191-4195 (PMC46472, front matter + page images only) - travelling
replication waves whose velocity "provides an accurate (+/- 0.1%) noninvasive
measure of fitness". Same category limit as Biebricher and Lincoln and Joyce:
a ratio among RNA species that all replicate.

**Access checked via OpenAlex (no email sent to any service):** 1986 Nature,
both 1991 J Mol Biol papers and the 2018 review are `oa_status: closed`.
Chetverin et al. 1997 Cell 88:503-513 is `oa_status: bronze` with a free PDF at
cell.com, but the automated fetch returned a **Cloudflare managed challenge**;
likewise Europe PMC's free PDF routes for PMC432262 and PMC46472. Not
circumvented - a person in a browser should get all three free.

### Still open after this update
- Bodies of both 1991 Chetverin/Munishkin papers (closed, Elsevier). The RQ135
  paper is now the highest-value remaining fetch in this line.
- Whether recombination should be priced in this project at all, given RQ135.
- Carried: functional-versus-random `s` still unmeasured in any system.
- Carried: Spiegelman 1967 body text and the Biebricher 1983 review chapter,
  both closable by the user in a browser / archive.org.

## Update 53 (2026-12-28) - RQ135 claim half-verified from free sequence

User asked what it would take to get Munishkin et al. 1991, J Mol Biol
221:463-472 (`10.1016/0022-2836(91)80067-5`), the RQ135 paper. **It turned out
the paper's central claim is testable without the paper.** New module
`bitrate/rq135.py` and `bitrate/test_rq135.py` (27 tests). No gate
circumvented.

**Access first.** OpenAlex: `oa_status: closed`, `any_repository_has_fulltext:
false`, only two locations (the Elsevier DOI and the PubMed record). No
repository copy exists anywhere. sciencedirect.com returns **403 to automated
clients**; linkinghub.elsevier.com returns 200 but only a 2.7 KB redirect stub.
Elsevier publishes no per-article price for JMB - the shop page lists only
institutional subscriptions and "request a quote". The only figure found is a
**forum comment citing $32 [summary, unverified, not even journal-specific]**.
Interlibrary loan remains the sensible route.

**But the authors deposited the sequences themselves, and GenBank serves them
free.** `esearch db=nuccore term=RQ135` returns two records, both citing this
exact paper, both submitted 1990-08-21 from the Institute of Protein Research,
Pushchino:
- **X54509** - RQ135, 135 bp
- **X54283** - RQ135-1, 134 bp (a subspecies of X54509 per the record COMMENT)

Both carry `COMMENT  RQ135 RNA was isolated from the products of spontaneous RNA
synthesis in an in vitro Q-beta replicase reaction.`

The two named donors are free too: **V00331** (E. coli rrnB, the 23S rRNA gene,
2904 bp) and **J02459** (phage lambda complete genome, 48502 bp). So the claim
that RQ135's "sequence consists entirely of segments that are homologous to
ribosomal 23 S RNA and the phage lambda origin of replication" was tested
directly, with a maximal-exact-match scan plus Smith-Waterman local alignment,
both strands, written in pure Python (no numpy on bare system python3).

### The lambda half is CONFIRMED, more precisely than the paper's sentence

Four exact matches of 12-13 nt, all clustered at lambda 39032-39043 and
39077-39089. Those are not arbitrary positions. The GenBank feature table for
that window annotates four tandem 18 bp features:

```
39034-39051  ATCCCTCAAAACGAGGGA  /bound_moiety="ori iteron 1(O"
39054-39071  ATCCCCTAAAACGAGGGA  /bound_moiety="ori iteron 2(O"
39078-39095  ATCCCTCAAATTGGGGGA  /bound_moiety="ori iteron 3(O"
39101-39118  ATCCCTCAAAACAGGGGG  /bound_moiety="ori iteron 4(O"
```

The matches overlap **iteron 1 and iteron 3**. Iterons 1, 3 and 4 share the core
`ATCCCTCAAA` (iteron 2 reads `ATCCCCTAAAA`, so the module says three of four,
not all four), and **RQ135 carries that core twice**.

That also explains a feature visible in RQ135 before any donor is consulted: a
**27 nt exact internal direct repeat** at 47-73 and 92-118,
`CGGGGGATGCCTAGGCATCCCTCAAAT`. Lambda ori is itself a tandem array of
near-identical iterons, so a recombinant taking segments from it inherits repeat
structure from a repeat donor. Recorded explicitly as **not** evidence of design.

### The 23S half does NOT reproduce

Against V00331: **zero exact matches at 12, 11, 10 or 9 nt, on either strand.**
Best Smith-Waterman local alignment scores 89 of a possible 270, at 81/142
identities (57%) with heavy gapping - background for DNA.

**Recorded as a discrepancy, not a refutation.** "Homologous" in 1991 did not
mean exact matching, and a weaker criterion, a different 23S reference, or a
structural comparison would all explain it. The module states that a failure
here is more likely a limitation of its own method than an error in a
peer-reviewed paper.

**This converts a vague wish to own the paper into four specific questions**
(`what_to_look_up_in_the_paper`): which 23S reference and region at what
stringency; whether the 23S segment belongs to RQ135 or RQ135-1; whether the
paper reports the iteron overlap at all; and how the recombination junction was
inferred, since a 12-mer is expected by chance roughly once in 48 kb.

### Recorded against us
- Confirming the lambda donor **strengthens Munishkin, not this project**. One
  of the two named donors of a real, maximally efficient recombinant template is
  now independently verified from free data.
- A 12-13 nt exact match is weak evidence of ancestry on its own; the iteron
  overlap is what makes it interesting.
- RQ135 remains a *template*, not a catalyst - carrying a sequence a protein
  enzyme recognises, not doing anything itself. Still level 1 of 6 and below it.

### Still open after this update
- Body of Munishkin et al. 1991, now with four specific questions to ask of it.
  ILL is the route; no verified price exists.
- Only one 23S reference tested. E. coli has seven rRNA operons; no other
  operon, precursor or spacer region was tried. Cheap to extend.
- Whether recombination should be priced in this project at all.
- Carried: functional-versus-random `s` unmeasured; Spiegelman 1967 and the
  Biebricher 1983 review chapter both closable by the user in a browser.

## Update 54 (2026-12-28) - the 23S scan extended, and five controls added

User asked to extend the 23S scan to all seven E. coli rRNA operons and the
spacer regions. Done, plus three controls that were missing and that change how
both halves of the Munishkin claim should be read. `bitrate/rq135.py` grew from
343 to 575 lines; `bitrate/test_rq135.py` from 27 to 43 tests.

**Data, all free:** NC_000913.3 (E. coli K-12 MG1655, 4,641,652 bp) fetched via
E-utilities, plus its feature table (`rettype=ft`), from which all 22 rRNA gene
coordinates were parsed (rrsA-H, rrlA-H, rrfA-H). Seven 23S genes and seven full
operon spans (16S + internal transcribed spacers + 23S + 5S) extracted locally.

### Control 1 - every operon, not just rrnB

| gene | length | exact >=12 | exact >=9 | best SW |
|---|---|---|---|---|
| rrlA | 2905 bp | 0 | 0 | 89/270 |
| rrlB | 2904 bp | 0 | 0 | 89/270 |
| rrlC | 2904 bp | 0 | 0 | 89/270 |
| rrlD | 2904 bp | 0 | 0 | 89/270 |
| rrlE | 2904 bp | 0 | 0 | 89/270 |
| rrlG | 2904 bp | 0 | 0 | 89/270 |
| rrlH | 2904 bp | 0 | 0 | 89/270 |

All seven full operons with spacers: **0 exact matches >=12 nt**. So rrnB was not
a lucky pick. (Note: an ungapped identity check reported rrlA at only 56.6% vs
rrlB - that is an artifact of rrlA being one base longer, which shifts every
downstream position. The others run 99.3-100%. The exact-match result is
unaffected and identical for all seven.)

### Control 2 - the background, measured instead of guessed

Update 53 hand-waved that "a 12-mer is expected by chance roughly once in 48 kb"
and called the lambda match suggestive. **That guess was too generous to us.**
Measured: RQ135 has **38 exact matches >=12 nt across the 4.64 Mb E. coli
genome** (8.19 per Mb, longest 13 nt, zero at 14 nt). At that rate a genome of
lambda's size predicts **0.40** hits. Four were observed: **10.1x enrichment**.

**And none of the 38 E. coli hits falls inside an rRNA operon.** That is the
single cleanest statement of the 23S negative.

### Control 3 - is the iteron core a generic motif?

`ATCCCTCAAA`, both strands: **3 copies in 48,502 bp of lambda (61.85 per Mb)**
vs **2 copies in the whole 4,641,652 bp E. coli genome (0.43 per Mb)**. **144x
denser in lambda.** It is a lambda motif concentrated at the origin, not a
common one.

### Controls 4 and 5 - composition-matched nulls

Implemented a proper **Altschul-Erickson Euler-path dinucleotide shuffle** in
the module (a mononucleotide shuffle would have understated the null for a
GC-rich repeat-bearing sequence). Sanity-checked in tests: dinucleotide counts,
base counts, length and terminal bases all preserved, sequence changed.

- **vs lambda, >=12 nt, 300 shuffles:** null mean 0.53, max 3. Observed 4.
  **0/300 shuffles reached the observed count -> p = 0.0033.** The lambda match
  is above chance.
- **vs rrlB, >=9 nt, 300 shuffles:** null mean 2.48, max 7. Observed **0**.
  Shuffled RQ135 finds 23S *better* than real RQ135 does. **But 28/300 shuffles
  also scored zero, so p is about 0.09 - a trend, not a finding**, and the
  module refuses to call it significant or to say "anti-correlated".

### Net effect

**The lambda half is now statistically confirmed** (10x enrichment, p = 0.0033,
motif 144x lambda-specific, landing on annotated ori iterons 1 and 3). That
strengthens Munishkin, not this project, and the module still says so first.

**The 23S half has no sequence signal at all** at any seed down to 9 nt, in any
of the seven operons or their spacers, and real RQ135 does no better than its
own scrambled self.

Two stale statements in update 53 were corrected rather than left standing, and
two tests failed on them first, which is what they were for.

### Still open after this update
- Any 23S **outside E. coli**, and any **secondary-structure** rather than
  sequence comparison. The shuffle null tests composition, not history: descent
  from 23S followed by enough divergence would leave no sequence match and no
  control here can exclude it.
- Body of Munishkin et al. 1991, now with a sharper question: the paper must be
  using a far weaker criterion than sequence identity, or a different reference.
- Carried: functional-versus-random `s` unmeasured; whether recombination should
  be priced in this project at all; Spiegelman 1967 and the Biebricher 1983
  review chapter both closable by the user in a browser.

## Update 55 (2026-12-29) - what modularity buys, as a function of fit

The user raised this against OUR proposed next step, not against the literature.
Before pricing recombination he asked whether we were about to adopt an
assumption running the other way: the modularity-speedup argument says building
an engine part by part turns `A**(n*L)` into `n*(A**L)`, but that accounting
assumes the parts are GENERIC. If the parts must be specific to one another -
*the* piston for that bore, that rod journal, that stroke - the information
specifying the fit has been MOVED, not removed. His words: "the complexity of
the entire system is still the same, whether you create the parts individually
or together, because the parts have to match and be specific to that
functionality to fit together."

He is right, and it is provable. `bitrate/modularity.py` (new, 330 lines),
`bitrate/test_modularity.py` (new, 38 tests).

### The model

Split a part's specification into the fraction that makes it work standing
alone and the fraction fixed by what it must mate with; call the second `f`.
The split is a claim about TESTABILITY: the autonomous portion can be assayed
on the part alone so a search retains it and it ratchets, while the interface
portion cannot be assayed on a lone part, so it is paid at assembly, all at
once, because what cannot be tested cannot be kept.

    joint block = max( (1-f) * part_bits , untestable_interfaces * f * part_bits )

### The result, which is his argument exactly

| f | chain of 12, speedup over all-at-once |
|---|---|
| 0.00 | 12.00x |
| 0.25 | 4.36x |
| 0.50 | 2.18x |
| 0.75 | 1.45x |
| 1.00 | **1.09x** |

**The speedup runs from n down to n/(n-1).** At full fit specificity, building
separately buys essentially nothing, and the standard argument evaluates this
curve at f = 0 without saying so. For a clique of 5 at f = 1 the speedup is
**0.5x - building separately is WORSE than building together**, which is
stronger than the user's claim rather than weaker.

### Where the objection is too strong, recorded first in the module

1. **Our own measurement contradicts part of it.** complementarity.py found
   shape fit does not discriminate: a crystallographic contact at Sc = 0.69 and
   an irrelevant lattice dimer at 0.73 both beat the real CAR-JAML interface at
   0.64. If accidental contacts fit as well as functional ones, the geometric
   component of f is small and modularity keeps most of its advantage.
2. **Co-evolution is a legitimate answer, not an evasion.** An interface
   searched while its partner exists IS testable and does ratchet.
3. **Some fit specificity HELPS,** and this falls out of the model rather than
   being put in. The two terms move oppositely and cross at `1/(1+untestable)`;
   at that point the machine is cheaper than at f = 0 (13.09x vs 12.00x for a
   chain of 12), because specification carried in the interface is
   specification each part no longer carries alone.
4. **RQ135 sits in the cheapest corner:** one interface, no fold or mating
   surface required, both donors already in the pool. f near 0 with a test
   available. So the corner is not empty.
5. **The partition is itself a modelling choice.** Real residues can serve fold
   and binding at once, which makes the portions overlap rather than partition,
   and overlap favours modularity.

### An assumption of OURS that this corrects

`machine.py` adds interface bits as an EXTRA per part (0, 10, 20). Under an
additive model the total always divides by the part count, so building
separately always helps. That is **generous to modularity in a way nobody
flagged**, and the figures were our choice, not a measurement. This module does
not inherit them.

### The dispute reduces to one countable thing

**How many interfaces must be satisfied with no selectable test at the time they
are searched.** Testable interfaces ratchet; untestable ones are paid in full.
That is the same question as "a flagellum is only selectable in a cell that
already divides", reached from the arithmetic side. For a 24-part chain at
f = 0.5, the joint block fits the 133-bit blind-trial limit only once 22 of 23
interfaces are testable.

### Still open after this update
- **`f` has never been measured** for any machine interface, and **the
  untestable interface count has never been established** for any machine. Both
  sides of this argument assert that number instead of counting it. It is now
  the single highest-value measurable the project has identified.
- Whether anyone has published a measurement of what fraction of an interface
  residue set is fixed by the partner rather than by the fold. Not yet searched.
- The 1962 watchmaker parable usually cited for the modularity speedup is
  **marked UNVERIFIED and deliberately not cited**; nothing in the module
  depends on it. To be fetched and grep-matched before any publication.
- Real contact-graph topologies; assembly order; part reuse - all unpriced.
- Carried: functional-versus-random `s` unmeasured; recombination pricing (the
  original next step, now better framed and not yet done); Munishkin body;
  Spiegelman 1967 and Biebricher 1983 closable by the user in a browser.

## Update 56 (2026-12-29) - f measured, and the answer is 0.12

Update 55 said `f` - the fraction of a part's specification fixed by what it
must mate with - had never been measured and was the highest-value measurable
the project had identified. It is now measured, from primary data rather than
from a citation, and **the answer goes against this project's position.**

`bitrate/fitfraction.py` (new, 300 lines), `bitrate/test_fitfraction.py` (new,
27 tests, 2 of them re-running the real computation).

### The data

The per-mutation table from the deep mutational scan of the SARS-CoV-2 receptor
binding domain against ACE2. It is the right instrument because it assays every
single substitution at every position for **two things separately**: whether the
protein is still expressed, and whether it still binds. Two independent readouts
make the partition possible **without a model**.

    repository   jbloomlab/SARS-CoV-2-RBD_DMS  (BSD-3-Clause, public)
    file         results/single_mut_effects/single_mut_effects.csv
    git-lfs oid  sha256:45cb4e14db40d9e1bc4873710a5c4af481557ea1a01cc8598fb068ff152ba608
    size         269319 bytes, sha256 verified against the LFS pointer
    retrieved    2026-12-29

Retrieved through the public git-lfs batch API after the plain raw URL returned a
131-byte LFS pointer. The repo is 181 MB so it was not cloned; only the one
263 KB file was taken. **The paper itself was not read and is not quoted** -
only the authors' deposited data was used, and the module records that.

### The decomposition

At a site with N substitutions assayed, F those that keep the protein expressed,
B those that keep expression AND binding:

    fold bits    = log2(N / F)    what it takes to be a part at all
    partner bits = log2(F / B)    the extra the partner demands on top
    f            = partner / (fold + partner)

Summed over 201 sites and 3998 usable substitutions, with the tolerance set from
the measured replicate noise (bind sd 0.314, expr sd 0.331, so 0.6):

| | bits |
|---|---|
| fold | **344.2** |
| partner | **45.4** |
| **f** | **0.116** |

Stable from 0.112 to 0.150 across tolerances 0.4 to 1.5 - no cutoff in that
range makes it large. Expression explains only 43% of binding-score variance,
which is why the two readouts carry separable information at all.

**A check that could have rescued us did not.** The worry was that counting
positions would understate f, since a partner-determined position might tolerate
fewer residues than a fold-determined one. Weighting by bits gives 0.116 against
0.129 by position count: it moved the answer **the wrong way for us.**

### Independent corroboration, with the hedge against it kept

Otwinowski (arXiv:1802.08744) fits a three-state model to GB1 binding IgG-Fc and
finds the same shape in an unrelated protein. Seven quotes fetched and
**grep-matched against the body by this session**, including the two that
matter: "The three most sensitive sites to binding are at the interface of the
two proteins" and "but many other sites at the interface are not sensitive."
Also kept, because it argues against leaning on that paper: a two-state model
without the folding/binding split "fits the data similarly well", so its
partition is weakly identified. The RBD measurement does not have that problem.

Note: the search engine's summary attributed this paper to "Faure et al." The
arXiv record lists **Jakub Otwinowski** alone. The wrong attribution was caught
by the subagent and did not enter the code.

### What f = 0.116 does to the argument

| parts | topology | speedup | best possible | retained |
|---|---|---|---|---|
| 3 | chain | 3.39x | 3.00x | **113%** |
| 12 | chain | 9.40x | 12.00x | 78% |
| 24 | chain | 9.00x | 24.00x | 38% |
| 12 | clique | 1.57x | 12.00x | 13% |
| 24 | clique | **0.75x** | 24.00x | 3% - **worse than all at once** |

**The user is wrong at the scale of his own analogy and right at the scale of a
molecular machine.** A piston, a rod and a crank really can be built separately -
at f = 0.116 a three-part train does *better* than one with generic parts. But
the autonomous term does not grow with part count while the interface term grows
with the number of interfaces, so by 24 densely-joined parts, building
separately is worse than building all at once. That is his own standing point
about scale, turned around and applied to his own argument.

### The limit that matters most

**This is not mechanical fit.** The RBD binds a receptor; it transmits no force,
holds no rotational register, and occupies no place in an assembly whose
geometry matters. The objection being tested is about parts of a machine, and an
affinity is the cheapest kind of fit there is. Also: **the partner already
existed** in every measurement here, which is exactly the TESTABLE case from
update 55 - it says nothing about an interface searched with no partner to test
against, which is what the whole argument turns on.

### Still open after this update
- **f for a mechanical part has never been measured.** No number exists for a
  part that transmits force or holds a register. This is now the sharpest
  remaining question and it is a harder one than the affinity case.
- f for an interface searched with **no partner present** - the untestable case.
  Every measurement available is of the testable case.
- Epistasis: single substitutions only, so a requirement that appears only in
  combination is invisible. The GB1 data has 536k double substitutions and was
  not used here.
- Two systems is not a distribution, and neither of them is a machine component.
- Carried: functional-versus-random `s` unmeasured; recombination pricing (now
  reframed as a region of modularity.py and still not done); Munishkin body;
  Spiegelman 1967 and Biebricher 1983 closable by the user in a browser.

## Update 57 (2026-12-29) - f replicated across ten systems; the falsifier fired

Requested through the orchestrator session: test whether f = 0.12 holds across
more datasets before building on it, decide the inclusion rules before looking
at the values, and report the spread rather than the average. All three done.

**The rules were committed first, as commit `a3215be`, with RESULTS empty.** The
values went in afterwards. The git history is the evidence that the thresholds
were not chosen to produce an answer.

`bitrate/fitreplication.py` (new, 2 commits), `bitrate/test_fitreplication.py`
(new, 30 tests), `bitrate/fitfraction.py` amended.

### The result

| dataset | type | sites | fold bits | partner bits | f |
|---|---|---|---|---|---|
| RBD-ACE2 | receptor | 201 | 344.2 | 45.4 | 0.116 |
| KRAS-K55 | designed | 153 | 274.0 | 79.3 | 0.224 |
| KRAS-K27 | designed | 148 | 259.5 | 47.4 | 0.154 |
| KRAS-SOS1 | transient | 136 | 233.4 | 113.1 | **0.326** |
| KRAS-PIK3CG | transient | 144 | 252.3 | 98.2 | 0.280 |
| KRAS-RALGDS | transient | 134 | 228.9 | 65.0 | 0.221 |
| KRAS-RAF1 | transient | 152 | 274.9 | 54.3 | 0.165 |
| INSR-insulin | receptor | 827 | 237.5 | 54.8 | 0.188 |
| INSR-mAb83-07 | designed | 835 | 242.9 | 48.8 | 0.167 |
| INSR-mAb83-14 | designed | 840 | 254.8 | 19.4 | **0.071** |

**n = 10, min 0.071, median 0.177, max 0.326, spread 4.59x.**

### The verdict that was registered in advance

The frozen falsifier was a threefold spread. **The spread is 4.59x, so the
falsifier fired:** "f = 0.12" is **not a usable constant**, and modularity.py
must be read as a curve with no single measured point on it.

**Update 56's headline was the second-lowest of the ten** - eight are higher
and one is lower (INSR-mAb83-14 at 0.071). Corrected 2026-12-29 after a peer
session caught update 57 saying "lowest of ten" in prose while the test beside
it correctly asserted rank 2. The
median is 1.5x it and the maximum nearly 3x. The single system measured first
happened to give the value most favourable to the modularity argument - the
direction *against* the user. Had KRAS-SOS1 been first, the write-up would have
read f = 0.33 and gone the other way. That is the case for replicating before
building, and it was not this session's idea.

The viral-tolerance caveat recorded in update 56 as cutting our way is now
**confirmed by measurement**: the RBD does sit at the permissive end.

### Consequence at the median rather than the first value

| f | 3 parts | 12 parts | 24 parts |
|---|---|---|---|
| 0.071 (min) | 3.23x (108%) | 12.92x (108%) | 14.70x (61%) |
| **0.177 (median)** | 3.65x (122%) | **6.15x (51%)** | **5.88x (24%)** |
| 0.326 (max) | 4.45x (148%) | 3.35x (28%) | 3.20x (13%) |

At the median, a 12-part chain retains **51%** of the modular advantage rather
than update 56's 78%. The shape of the conclusion is unchanged - the objection
fails at three parts and bites at twenty-four - but the crossover arrives
earlier than the first measurement implied.

### Amendment to rule 7, made before any value was computed

The frozen rule named the literal 0.6 where replicate columns are absent, but
0.6 was derived on the RBD scale where a dead variant sits near -4.8. KRAS
fitness runs 0 to about -1.1, where 0.6 would call almost nothing affected.
Amended to: 2x the pooled median standard error, **one tolerance applied to both
readouts**. Using each file's own noise would have set a larger threshold for
abundance than for binding, moving bits from the fold column to the partner
column and **inflating f in this project's favour** - which is why it was not
done. Recorded in the module with that reasoning.

### Excluded, each citing a rule
- KRAS free-energy score sets (rule 1: model-fitted ddG; the same study's
  **measured** fitness sets were used instead).
- GB1-IgG-Fc (rule 1: model-inferred split, and its author says a model without
  the split fits similarly well). Still qualitative corroboration, not a point.
- **Cohesin-dockerin, both species (rule 1: no abundance readout). The loss that
  hurts most** - it was the nearest available thing to an obligate interface.
- Ubiquitin-E1, YAP65 WW, PSD95 PDZ3 (rule 1: one assay each).

### Still open after this update
- **No obligate complex was tested.** The advance prediction that permanent
  complexes show the highest f could not be tested at all. Recorded as a failure
  to test, not a null result. Finding a deposited obligate-complex scan with a
  separate abundance readout is the cheapest way to close it.
- Interface type does not demonstrably predict f: transient median 0.251 against
  designed 0.161 and receptor 0.152, but ranges cross and n is at most 4 each.
- Three proteins, not ten. The six KRAS values share one protein and one method.
- INSR-insulin is unstable under its own tolerance sweep (0.394 at 0.1 down to
  0.188 at 0.6) and should carry less weight.
- **Still not mechanical fit, and still only the testable case.** Both limits
  from update 56 survive all ten measurements untouched.
- Carried: functional-versus-random `s`; recombination pricing; Munishkin body;
  Spiegelman 1967 and Biebricher 1983 closable by the user in a browser.

## Update 58 (2026-12-29) - the obligate search came back empty, for a reason

Two items, both requested through the orchestrator session.

### 1. A rank error in update 57, corrected (commit `2d596bb`)

Update 57 said in prose that f = 0.116 was "the lowest of the ten" and that
"nine of ten are higher". **Both wrong.** Sorted, 0.116 is **rank 2 of 10**:
eight are higher and one, INSR-mAb83-14 at 0.071, is lower.

Worth recording how it happened. The test beside the prose asserted the correct
rank - `values.index(rbd) == 1` - while the sentence next to it said something
else, and the prose test asserted the wrong string, so nothing caught the
disagreement. A test now asserts that the prose rank agrees with the sorted
data, so the two cannot drift apart again. Five places in the repo were fixed.
The substance is unchanged: 0.116 still sits near the favourable end, the median
is still 0.177, the falsifier still fired at 4.59x.

### 2. The obligate-complex search: 2167 experiments, nothing qualified

Three passes over the MaveDB experiment index. 213 experiments name both a
binding and an abundance readout; 82 name an obligate-type assembly with an
abundance or stability readout; **15 match all three of obligate assembly,
explicit binding readout and abundance readout. Every one of the 15 fails
rule 1.** The near misses, each with its reason, are recorded in the module:

- **BRCA1 RING-BARD1** (`urn:mavedb:00000093`) - a genuine obligate
  heterodimer and the best candidate found. **One score set only**:
  heterodimerization with BARD1 by mammalian two-hybrid. No abundance readout.
- **Ribosomal protein proteolysis scans** (S15, L20, rpsS, rplI and five
  variants, psaE, bchB, Cops4) - subunits of obligate assemblies, and stability
  **is** measured, but *only* stability. No binding readout to a named partner.
  They fail rule 1 from the opposite side.
- **LMNA** - five abundance readouts plus a fitness readout; fitness is not
  binding. **hTpoR** - surface presentation plus ligand *activation*, which is
  signalling, not binding, and not obligate anyway. **alpha-synuclein**,
  **GPR68** - aggregation and signalling.
- **PYL1** (`urn:mavedb:00001287..1300`) - has both stability and dose-response
  binding to ABI1 and may well qualify on rules 1-5, **but the interaction is
  hormone-dependent and transient.** It would add a transient point, not the
  missing one. Left for a later pass rather than counted.

### Why the gap is structural, which is the real finding

The decomposition needs three populations at a site: all substitutions N, those
still folded and present F, and those folded **and** bound B. It charges
`log2(N/F)` to the fold and `log2(F/B)` to the partner. **That requires F -
folded but not necessarily bound - to be a population that can actually
exist.**

For a strictly obligate subunit it cannot. The subunit does not fold or stay
stable without its partner, so any abundance readout already depends on the
partner and the two measurements collapse into one. **For the case that matters
most to the machine-parts objection, f as defined here may be not merely
unmeasured but undefined,** and would need a different formulation.

### And this biases the whole result in a direction that favours the objection

Every measurable system is one where the part has an autonomous existence to
measure, because that is what the decomposition requires. Parts with no
autonomous existence - the ones whose specification is most entangled with a
partner, and the closest analogue of a machine component - are **exactly the
ones the method excludes.** So the measured range 0.071 to 0.326 samples the
low-f regime **by construction**, and the true distribution over all interfaces
is very likely wider at the top than this one.

That favours the user's side. It is not a correction this project can apply,
only one it can declare, and it is now declared in code with a test on it.

### Still open after this update
- **f for an obligate interface**, which now needs either a dataset nobody has
  deposited or a reformulation of the quantity for parts with no unbound state.
  The reformulation is the more interesting of the two and has not been
  attempted.
- PYL1 would add an eleventh point in the transient class, cheaply. Not done.
- Still not mechanical fit; still only the testable case; still three proteins.
- Carried: functional-versus-random `s`; recombination pricing; Munishkin body;
  Spiegelman 1967 and Biebricher 1983 closable by the user in a browser.

## Update 59 (2026-12-29) - PYL1 counted, and f is not constant within one pair

Requested through the orchestrator: count PYL1 if it qualifies, audit whether
anything else was set aside for a reason outside the frozen rules, and keep the
high-f claim labelled as inference.

### The audit, and what it found against this session

**PYL1 was excluded on a reason the frozen rules do not contain** - "its class
is already covered". That is not rule 1 to 5. A peer session caught it. Checked
properly: PYL1 has a **measured** stability readout and **measured**
dose-response binding to ABI1, 177 usable sites, public, author-deposited. **It
qualifies, and it is now counted.** Setting a qualifying dataset aside on
extra-rule grounds is the exact failure pre-registration exists to prevent, and
it happened anyway, one commit after freezing the rules.

Audit of every other exclusion: all six in EXCLUDED cite rule 1. Of the obligate
near-misses, hTpoR carried an editorial clause ("not obligate anyway") on top of
a sound rule-1 failure; the clause is removed and the rule now stands alone. A
test asserts that every exclusion cites a rule.

### PYL1-ABI1 added: f = 0.108

At the condition stated before computing - binding at saturating hormone paired
with stability in the hormone-present condition, since at zero hormone nothing
binds regardless of sequence.

**n = 11: min 0.071, median 0.167, max 0.326, spread 4.59x.** The falsifier is
still fired. The median fell from 0.177 to 0.167, and RBD-ACE2 moved from rank 2
to **rank 3 of 11** - eight higher, two lower.

**The drift-guard test added in update 58 caught that rank change immediately**,
along with four other claims made stale by the new data. That is the test doing
exactly the job it was added for, one day after being added.

### The finding that matters more than the value

PYL1 is the only system here measured across a dose series, and **f is not
constant within the single pair**:

| (+)-ABA | f |
|---|---|
| 0 nM - 1.36 µM | 0.261 |
| 4.76 µM | 0.255 |
| 16.66 µM | 0.234 |
| 58.31 µM | 0.220 |
| 204.08 µM | 0.077 |
| 714.29 µM | **0.066** |
| 2500 µM | 0.108 |

**3.95x inside one protein-partner pair, against 4.59x across all eleven
systems.** Whatever f is, it is a property of a measurement condition as much as
of a pair - and the other ten were each measured at one condition only. This is
now recorded as the strongest single argument against quoting any f at all,
ahead of the between-system spread.

Note which way the pre-committed choice fell: saturating hormone gives 0.108,
near the bottom of the dose curve. **The condition fixed in advance landed on
the end favourable to the modularity argument again**, exactly as the first
dataset did. Intermediate doses would have given about 0.22 to 0.26. The
pre-commitment is honoured rather than revised, and the curve is reported whole
so the choice is auditable.

### Two labels added at the orchestrator's request

- **That tightly matched parts sit at higher f is an INFERENCE, not an
  observation.** No obligate interface has been measured and the method cannot
  measure one, so the direction is argued from the fact that such a part has
  little autonomous specification to carry. Recorded as
  `HIGH_F_FOR_MATCHED_PARTS_IS_INFERENCE = True` and
  `..._IS_OBSERVED = False`, with a test.
- **The search is not a census.** 213 of 2167 experiments name both readouts and
  only a minority were opened. Qualifying datasets are very likely still
  unexamined in MaveDB and certainly outside it.

### Still open after this update
- The reformulation of f for parts with no unbound state - definition to be
  committed before any computation, per the same discipline. **Not yet started.**
- Whether f should be defined at a condition at all, given the PYL1 dose curve.
  This now threatens the quantity more than the obligate gap does.
- Carried: mechanical fit unmeasured; only the testable case; four proteins;
  functional-versus-random `s`; recombination pricing; Munishkin body.

## Update 60 (2026-12-29) - the reformulation: a sixth falsifier, found by testing it

`bitrate/coupling.py` (new, definition frozen in `b9ce2d9` with RESULTS empty,
values added after), `bitrate/test_coupling.py` (new, 20 tests).

### The reformulation

Stop asking what state the part is in; ask what changes when the **partner**
changes. If a position is specified by the fold, the residues it tolerates do
not depend on which partner is held. If it is specified by the partner, they do.
So partner-determined specification is the share of a position's tolerance that
is conditional on partner identity - mutual information between the position and
which partner is bound. **That never requires the part to exist unbound.** It
requires the same part against two or more partners.

KRAS is the only qualifying system with one part against several partners by one
method, so it is the only possible test case - which is itself a limit.

### The result, and the sixth falsifier

Raw: **f_coupled = 0.500** (0.627 conditioned on expression, but only 43 sites
survive, underpowered, no null run).

Against f of 0.154-0.326 for the same six partners, that is **two to three times
higher. The advance prediction was f_coupled <= f, and it is wrong as stated.**

**Then the statistic was tested against its own null, and that is the real
finding.** The six partners differ in overall stringency - acceptance rates
0.418 to 0.650, a 1.56x spread over the identical variant set. A null in which
partners differ ONLY in that global stringency, with no position-specific
coupling anywhere, still yields:

    null f_coupled   0.361 +/- 0.012   (max 0.389 over 300 draws)
    observed         0.500             (0 of 300 nulls reached it)

**72% of the raw figure is manufactured by the measure itself**, out of nothing
but different overall acceptance rates and finite sampling. This was not among
the five falsifiers frozen in advance; it is a sixth, found only because the
statistic was run against a null before being reported, and it is the most
important thing in the module.

### Both halves of the verdict

- Against the **raw** number, the advance prediction failed.
- Against the **corrected** number it is about right: the excess above the floor
  is 0.139 absolute, **0.218 normalised**, which sits inside f's range of
  0.154-0.326 and just below its median of 0.223. So the reformulation does not
  give a different answer from f after correction; the raw statistic merely
  looked as if it did.

Both are recorded, with a test asserting both, because quoting only one would be
a choice rather than a finding. Note the direction: **the uncorrected error
would have favoured the user's side** - a high f_coupled makes the conservation
argument stronger. The checks are not running in one direction only.

### Frozen falsifier 1 was not escaped

The reformulation was built so f could be had for a part with no unbound state.
It needs two or more partners instead. **A strictly obligate subunit has one.**
So the hole moved rather than closed, exactly as falsifier 1 said it might.

The honest verdict: this module answers a neighbouring question - how much of a
part depends on *which* partner - and does not answer the original one.

### Still open after this update
- **f for a part with no unbound state and no second partner remains out of
  reach by both formulations.** Neither the measurement nor the reformulation
  reaches the case the machine-parts objection actually concerns. Any third
  attempt should start by asking whether the quantity is well posed at all.
- Whether f should be defined at a condition, given PYL1's 3.95x dose range.
- f_coupled has been computed on exactly one protein, so it is not validated.
- The conditioned variant (43 sites) needs a null it has not had.
- Carried: mechanical fit unmeasured; functional-versus-random `s`;
  recombination pricing; Munishkin body; Spiegelman and Biebricher in a browser.

## Update 61 (2026-12-29) - the verdict: a single f does not exist

`bitrate/fverdict.py` (new), `bitrate/test_fverdict.py` (new, 20 tests),
`FIT_IN_PLAIN_ENGLISH.md` (new, a no-code summary for the user).

This closes the f line of work rather than extending it.

### Five conditions for a single f to exist; none holds

| # | condition | verdict |
|---|---|---|
| 1 | threshold invariance | PARTIAL FAILURE |
| 2 | condition invariance | **FAILS** - PYL1 gives 0.261 to 0.066 across dose |
| 3 | convergence across systems | **FAILS** - 4.59x against a 3x falsifier |
| 4 | definedness over the domain in dispute | **FAILS, worst one** |
| 5 | agreement between formulations | PARTIAL FAILURE |

Condition 4 is the one that matters. The decomposition needs a folded-but-unbound
population; a tightly matched part has none, so f is **undefined** there, not
unmeasured. The reformulation built to escape that needs two or more partners,
which such a part also lacks. **Both formulations are blind in the same place,
and it is the place the argument is about.**

### So modularity.py carries a declared unmeasured parameter

Its curve is sound as arithmetic. Its x-axis holds a parameter that may not have
a single value to be measured. The band 0.071-0.326 applies only to parts with
an autonomous existence, assayed at one condition each: **a sample of one corner,
not an estimate of the whole.**

### Both halves, neither softened

- **NOT REFUTED.** Every measured value comes from a part that can stand alone,
  because that is what the method requires. Tightly matched parts are excluded
  by construction, so low values from the measurable corner say nothing about
  the corner that cannot be measured.
- **NOT CONFIRMED.** No measurement shows f high for tightly matched parts. The
  expectation is an inference from such a part having little autonomous
  specification to carry. A reasonable argument; not data; not presented as data.

### What survives not knowing f, checked rather than asserted

`the_scale_result_is_robust()` verifies across both topologies and the whole
band: **the modular advantage falls monotonically with part count at every f.**

| f | 3 parts | 12 parts | 24 parts |
|---|---|---|---|
| 0.071 | 108% | 108% | 61% |
| 0.167 | 120% | 54% | 26% |
| 0.326 | 148% | 28% | 13% |

**At three parts the advantage is intact at every measured f. By twenty-four it
is largely gone.** That is the one durable result of updates 55-61 and it does
not depend on pinning f down.

### And one earlier overreach, owned

"Building separately is worse than building together" is **topology-dependent**:
it happens for densely joined parts at 12-48 components depending on f, and
**never for a chain anywhere in 3 to 48**. Update 55 and its write-up leaned on
the clique case more than they should have. `the_worse_than_together_claim_is_not_robust()`
asserts this, and no real machine's contact graph has been used anywhere here.

### Error record for this line of work

Three substantive errors, all caught and corrected: a rank wrong in five places
(caught by a peer); a qualifying dataset dropped on a reason outside the frozen
rules (caught by a peer); a new statistic manufacturing 72% of its own value
(caught by running it against a null before reporting). **Two of the three would
have favoured the position this project argues against; one would have favoured
this project.** Recorded because the direction matters.

### Still open after this update
- Any third attempt at f should begin by asking whether the quantity is well
  posed, not by looking for more data. Both existing formulations are blind in
  the same place.
- Real contact-graph topologies are still unused; both chain and clique are
  idealisations.
- Carried: mechanical fit unmeasured; functional-versus-random `s`;
  recombination pricing; Munishkin body; Spiegelman 1967 and Biebricher 1983
  closable by the user in a browser.

## Update 62 - contact graphs measured, and a headline withdrawn (2026-12-29)

Thirty rule-selected PDB assemblies, downloaded and contact-mapped in full
(`bitrate/contactgraph.py`, rules frozen in `14d7f23` before any file was
opened). 3 to 56 polymer entities, 3 to 112 chains, every one inside the
frozen 3.5 A cap, six per bin exactly as the rule required.

**The pre-registered verdict came out intermediate, which was one of the three
declared outcomes.** Interfaces per part grow as n^0.300 counting part types
(r2 0.54) and n^0.270 counting physical copies (r2 0.47). The entity band stays
inside 0.2-0.5 in all fifteen threshold cells; the chain band dips just under
0.2 in the single strictest cell. The contact graph helps neither side much.

**A result was withdrawn, and it was ours and in our favour.** A first pass
counted every entity in the coordinate file as a part, which made magnesium
ions, zinc ions, glycans and water into machine components. Hundreds of Mg
copies share one entity id in a ribosome and sit within 5 A of nearly
everything, so that entity became a hub. It produced "specific partnering is
real and grows with machine size, z up to 17.9, 0 of 300 shuffles reaching
observed" - the strongest result this project had produced. Restricted to the
depositors' own `_entity.type == polymer`, it reverses sign: **no structure is
above its null and five are more than 3 sd below it.** The polymer-only counts
reproduce the PDB's own `polymer_entity_count` for all 30 and restore the
frozen 6-per-bin selection exactly, which is what confirms the correction
rather than the error.

Also withdrawn: the claim that counting part types versus copies decides the
verdict (that split was the ions too), and a sphere-packing null that was both
computed over ions and confounded by assembly shape.

**What the graphs do establish.** No real machine is clique-like: entity edges
run 1.0 to 3.4 times a chain of the same part count, and never above 18 per
cent of the available clique edges past 20 parts. Real machines are built much
nearer a chain than a mesh. This removes the real-structure support for
`fverdict.py`'s "worse than building together" claim - the arithmetic for
cliques still holds, but nothing measured is a clique.

Run through `modularity.py` at the measured f band (0.071 / 0.167 / 0.326),
building parts separately still helps by 3.6x to 67x, median 17x, when a part
must match all its neighbours at once. Only if the entire graph must be
satisfied in one jump does the median fall to 2.9x, and only there and only at
the top of the f band do two of thirty fall just below parity (11AA 0.98x,
11YO 0.94x).

**The one quantity left.** The speedup is `n / max(1 - f, u * f)`. Part size
cancels exactly, so it never mattered how many bits a part is. Part count is
measured, f is measured across eleven systems, and `u` - how many interfaces
must be found with nothing testable along the way - has never been measured in
any system. It is now the only free parameter in the whole model, and it is the
same question as "a flagellum is only selectable in a cell that already
divides", reached from the arithmetic side.

**A limit that is most of the sample.** The label-shuffle null is undefined for
17 of the 30, because every polymer entity in them appears exactly once, so
relabelling cannot change the graph. Undefined is not passed.

### Still open after this update
- `u`, the untestable interface count: unmeasured in any system, and now the
  only free parameter in the modularity model.
- Mechanical fit - force transmission, register - unmeasured for any part.
- Only the *testable* interface case has ever been measured, for f or anything.
- The selective advantage `s` of a functional over a random sequence:
  unmeasured in any system.
- Recombination pricing, as a region of the modularity space: not done.
- The copying-error threshold: never demonstrated experimentally; a test that
  can actually fail has not been designed.
- Munishkin et al. 1991 body (`10.1016/0022-2836(91)80067-5`): ILL is the route.
- Axe 2010 body unread; eight quoted papers not yet grep-matched.
- `REGISTER_IS_SOURCED = False`.
- Two items closable in a browser: Spiegelman 1967 at
  `https://europepmc.org/articles/PMC335620`, and Biebricher's 1983 review by
  borrowing `https://archive.org/details/evolutionarybiol0000unse_a2e1`.

## Update 63 - recombination priced, and a design assumption refuted (2026-12-29)

Rules, falsifiers and null frozen first (`d7923ac`, `bitrate/recombination.py`,
`RESULTS` empty), values in this commit. One dataset qualified under the frozen
rules: Otey et al. 2006, three cytochrome P450 heme domains recombined at seven
crossovers into 6,561 chimeras, PLoS Biology, open access with per-chimera
supplementary tables.

**The measured rate is intermediate, by bands set before looking.** 293 of 628
sequenced clones fold (0.467); 134 of 441 folded chimeras are active (0.304);
14 per cent of the library both folds and works. Not cheap, not costly.
Their 955-sequence Table S1 gives 620/955 = 0.649, but the authors built it by
"Additional sequencing of folded P450s", so that is not a rate and is never
used as one here.

**We reproduced their numbers independently before using them.** All 955 `m`
values recomputed exactly from the authors' own parent alignment (Table S2)
plus the seven crossover sites named in their Results text. `E`, the count of
broken structural contacts, recomputed from PDB 2HPD at 4.5 A: our group means
are 29.6 / 36.8 / 27.2 / 31.4 against their published 29.5 / 34.8 / 26.3 /
31.4. Three within about one contact, one exact.

**The step function the library was designed on is refuted in both
directions.** Otey et al. modelled folding as certain below E = 30 and
impossible above it, fitted that to 17 earlier chimeras, and chose this library
from 3,432 candidates on that basis - then never regressed their own 955
measurements against E. Doing it: **297 chimeras above E = 30 fold, where the
model predicted none, and 84 below it do not, where it predicted none.** Both
are statements about sequences that exist, so neither depends on the enriched
sampling. In place of the step there is a shallow logistic decline, half-point
at E = 42.6, about 1.7 per cent per additional broken contact.

**What cuts against this project.** Fifty broken structural contacts still
leaves four chimeras in ten folding. Interfaces are far more forgiving than an
all-or-nothing picture of fit allows, and we verified the authors' numbers
ourselves, so there is no measurement error to appeal to. The measured cost of
moving a part into a new context is 0.05 to 0.13 bits per broken contact - real,
but nowhere near prohibitive at this scale.

**What cuts for it.** The frozen block-shuffle null did not swallow the result
and it points one way: chimeras that fold, and more strongly those that work,
sit closer to a parent than their own block composition predicts (z = -3.2 all,
-5.4 folded, -5.8 active; none of 300 shuffles reached the observed value).
Which particular blocks are combined matters over and above how often each
parent appears at each position - parts are not interchangeable even among
three close relatives.

**Falsifier F5 fired**, and the frozen rules put it in the headline rather than
a footnote: the parents are one enzyme family at about 65 per cent identity
catalysing the same reaction. This measures how well variants of one machine
shuffle, not whether a machine can be built from parts that were doing
something else.

**The prediction about u held, and it was on record before any data.**
Recombination does not bound u. All seven junctions in every one of the 6,561
chimeras lie between blocks present in the parents, so not one interface in
this library was ever searched while its partner was absent; novel junctions
number zero by construction. The gap `contactgraph.py` left open is still open.

**Falsifier F4 is untested, not passed.** Only one dataset qualified, so
nothing here rests on datasets agreeing. A virus capsid SCHEMA library that
might have been a second was not checked: the fetch was stopped by a content
safeguard and was not worked around. It is recorded in `UNCHECKED`, not
`EXCLUDED`, because no rule was applied to it.

### Still open after this update
- `u`, the untestable interface count: unmeasured, and now shown to be
  unmeasurable by chimera libraries even in principle. Needs a different
  instrument.
- A second qualifying recombination dataset, to test falsifier F4: the capsid
  library is the open candidate.
- Whether anything here transfers to parents doing different jobs - F5 fired.
- Mechanical fit - force transmission, register - unmeasured for any part.
- The selective advantage `s` of a functional over a random sequence:
  unmeasured in any system.
- The copying-error threshold: never demonstrated experimentally; a test that
  can actually fail has not been designed.
- Munishkin et al. 1991 body (`10.1016/0022-2836(91)80067-5`): ILL is the route.
- Axe 2010 body unread; eight quoted papers not yet grep-matched.
- `REGISTER_IS_SOURCED = False`.
- Two items closable in a browser: Spiegelman 1967 at
  `https://europepmc.org/articles/PMC335620`, and Biebricher's 1983 review by
  borrowing `https://archive.org/details/evolutionarybiol0000unse_a2e1`.

## Update 64 - the error threshold is real, and it is not what it is used for (2026-12-29)

Design and falsifiers frozen first (`da3b8c5`), the control arm and an amendment
to the frozen criteria second (`d9c8f8f`, `RESULTS` still empty), the measured
values in this commit. Arm B is **partial**: one of the three landscapes is
complete under all four transforms, the other two were still solving and are
recorded as incomplete rather than omitted or guessed at.

The two findings are the same measurement read against two statistics, and the
difference between them is the whole dispute.

**For us.** On a real measured landscape the collapse is real, and as sharp as
the textbook version. The best sequence loses its majority over 0.710 decades of
mutation rate, inside the 0.691-0.838 band a true single peak gives at the same
genome length. It also happens **earlier than the formula allows**: at 0.078 to
0.139 of the predicted rate, against 0.163 to 0.432 for a true single peak at
matched superiority - roughly fourfold less tolerance of copying error than
Eigen's expression gives. The pre-registered guess that the sharp transition
would turn out to be a single-peak artifact was **wrong**, and wrong in the
direction of this project's own scepticism.

**Against us, and it is the bigger of the two.** The population does not lose
its function when the best sequence loses its majority. Mean population fitness
still holds half of peak at about **eight times** the mutation rate at which the
master halves (0.090313 against 0.011394, ratio 7.93; 0.089195 against 0.011569,
ratio 7.71), and it declines over 1.24-1.26 decades rather than 0.71 - not sharp
by the frozen rule at all. "The error threshold" names a collapse in one
sequence's share; "information is lost" names a collapse in function. On a
measured landscape the first happens and the second does not, so a barrier
argued from the first does not transfer to the second. Mean population fitness
is declared as a **post-freeze** addition and reported alongside the frozen
statistic, never used to overturn it.

The internal check holds: distorting the real landscape towards a single peak
with an exponential transform narrows the gap from 7.9x to 1.39x, which is what
must happen if the gap is caused by the master having functional neighbours.

**Falsifier F4 fired, harder than designed for.** Sigma, the superiority the
whole formula rests on, is not measured by anyone - it is fixed by choosing what
scale to call fitness. Omicron gives 1.159, 1.454 or 4.486; CR9114 gives 1.481,
28.696 or 157.746; the fluorescence landscape runs 7.312 to 62.551. The
predicted threshold moves from 0.0098 to 0.273, a factor of 28. Under the rank
transform sigma is 2 on every landscape - 2.000242, 2.000059 and 2.000029, the
only difference being the genotype count - so it is measuring the mapping, not
the biology. It does not even predict what it is for: CR9114 rescaled has sigma
28.7 against the fluorescence landscape's 7.3 and its best genotype never
approached a majority. This part needs no dynamics at all, so F4 is settled for
all three landscapes already.

Two defects in the frozen criteria were found by the control arm and amended
before arm B ran, which the commit order shows: the 0.5-decade sharpness rule
is one **no true single peak can satisfy** at any length in the grid, and the
master-frequency collapse point does not locate mu*. Sharpness is now judged
against what a single peak does at matched genome length, the same criterion
applied to both arms.

Housekeeping: h1 stays EXCLUDED under the completeness rule (442 genotypes
short); h3 runs in its place as a labelled post-freeze substitution, not in the
frozen slot. CR9114 is flagged compromised whichever way it lands - 89.1 per
cent of it sits on the assay detection limit, which makes it near single-peak
by construction, the very shape that manufactures the signature being tested
for. That was committed before its dynamics finished.

### Still open after this update
- Arm C, the finite-population arm: designed, `FINITE_RESULTS` empty, not run.
- The two log-affinity landscapes, still solving.
- Whether any of this holds for a **replicator**. These are folded proteins;
  Eigen's argument is about the copier copying itself, and no combinatorially
  complete landscape of a replicase exists to run.
- Whether it holds at genome length: 13-16 varying sites against the hundreds
  the paradox concerns.
- The error threshold has still never been demonstrated experimentally.
- `u`, the untestable interface count: unmeasured, and shown unmeasurable by
  chimera libraries even in principle.
- A second qualifying recombination dataset: the capsid library stays in
  `UNCHECKED`, not `EXCLUDED` - the fetch was stopped by a content safeguard
  and was not worked around.
- Whether anything there transfers to parents doing different jobs - F5 fired.
- Mechanical fit - force transmission, register - unmeasured for any part.
- The selective advantage `s`: unmeasured in any system, and the next topic.
- Munishkin et al. 1991 body (`10.1016/0022-2836(91)80067-5`): ILL is the route.
- Axe 2010 body unread; eight quoted papers not yet grep-matched.
- `REGISTER_IS_SOURCED = False`.
- Two items closable in a browser: Spiegelman 1967 at
  `https://europepmc.org/articles/PMC335620`, and Biebricher's 1983 review by
  borrowing `https://archive.org/details/evolutionarybiol0000unse_a2e1`.

## Update 65 - the mean was not propped up by a minority, and the landscape is benign (2026-12-29)

Update 64 claimed the population keeps its function when the master sequence
loses its majority. That claim rested on a mean, and a mean can be held up by a
minority of near-master sequences while most copies are dead - in which case the
barrier would still bite for any organism that needs most of its copies to work.
The distribution behind the mean was therefore measured, with the cutoffs
declared before the run: function normalised as (f - floor) / (peak - floor) so
the assay background is not counted as function, and the share of the population
above 0.5, 0.25 and 0.1 of that scale reported with the median copy and the
share at the floor.

**The objection does not hold, and the finding against this project gets
stronger.** The median copy tracks the mean almost exactly: half the population
falls below half function at mu = 0.123587, and the median copy crosses the same
level at mu = 0.123279 - a difference of 0.3 per cent. At the rate where mean
function halves, 61 per cent of copies are still above half function, the median
copy is at 0.60, and 0.24 per cent sit at the floor. On the strictest reading -
*most* copies must work, not the average - the population outlasts the master by
**10.9-fold** rather than eightfold, an order of magnitude.

**And the same run limits how far that generalises, which cuts the other way.**
At the top of the mutation range the population is uniform over all 8192
genotypes, and a uniformly random genotype on this landscape still retains 12.4
per cent of peak function with only 0.7 per cent of copies at the floor.
Randomisation is not death here. Part of the reason function survives is that
the 13 varying sites lie between two working fluorescent proteins - a benign
neighbourhood, not a general fact about proteins. Under the exponential
transform, where the floor carries weight, randomisation puts 87.6 per cent of
the population at it, which is the check that the benign baseline is a property
of this landscape rather than of the method. `LANDSCAPE_IS_A_BENIGN_NEIGHBOURHOOD`
is set and `REVERSAL_GENERALISES_BEYOND_THIS_LANDSCAPE` is left `None` until the
other two landscapes finish.

Topic 4's rules are frozen in `bitrate/advantage.py` (`0becfbd`) with `RESULTS`
empty: has anyone measured `s`, the advantage a new function gives the organism
carrying it? Three tiers assigned mechanically from what a paper reports, eight
queries and four sources fixed in advance, a record cap, a floor below which a
null result is not reportable at all, and five falsifiers - including one that
fires against this project's own use of `s` if tier-1 values turn out to move
with the environment the way sigma moved with the units. Predicted before
looking: F3.

### Still open after this update
- Whether the distribution result generalises: one landscape, benign baseline.
- Arm C, the finite-population arm: designed, `FINITE_RESULTS` empty, not run.
- The two log-affinity landscapes, still solving.
- Whether any of this holds for a **replicator** rather than a folded protein.
- Whether it holds at genome length: 13-16 sites against hundreds.
- The error threshold has still never been demonstrated experimentally.
- `u`: unmeasured, and shown unmeasurable by chimera libraries in principle.
- Topic 4's search itself: not yet run against the frozen rules.
- A second qualifying recombination dataset: the capsid library stays in
  `UNCHECKED`, not `EXCLUDED`.
- Whether anything there transfers to parents doing different jobs - F5 fired.
- Mechanical fit - force transmission, register - unmeasured for any part.
- Munishkin et al. 1991 body (`10.1016/0022-2836(91)80067-5`): ILL is the route.
- Axe 2010 body unread; eight quoted papers not yet grep-matched.
- `REGISTER_IS_SOURCED = False`.
- Two items closable in a browser: Spiegelman 1967 at
  `https://europepmc.org/articles/PMC335620`, and Biebricher's 1983 review by
  borrowing `https://archive.org/details/evolutionarybiol0000unse_a2e1`.

## Update 66 - s has been measured, and the measured value is zero (2026-12-29)

Rules frozen first (`0becfbd`, `bitrate/advantage.py`, `RESULTS` empty), search
run after, values in this commit. The question: has anyone measured `s`, the
advantage a new function gives the organism carrying it? Three tiers assigned
mechanically from what a paper reports, eight queries and four sources fixed in
advance, a record cap, and a prediction committed before looking - F3, tier 2
and 3 only.

**The prediction was wrong, and the standing claim in this file is corrected.**
Earlier updates list "the selective advantage `s` of a functional over a random
sequence: unmeasured in any system". That is too strong and is retracted. The
prediction failed in the place the prediction itself named as most likely to be
wrong: long-term experimental evolution.

**The tier-1 record is the citrate one, and it cuts for this project.** Quandt
et al. 2015 (`10.7554/elife.09696`) measured relative fitness by competition
between isogenic Cit+ and Cit-minus pairs in DM25, with "Error bars are 95%
confidence limits from six replicate assays". Aerobic growth on citrate was
absent in the ancestor and present after, so the function is named, absent
before, present after - rule 1 satisfied. What the text states, verbatim, is
that the citT mutation giving the new function "would be highly deleterious to
fitness if it evolved in a genetic background without the gltA1 mutation. In
contrast, the citT mutation is neutral or possibly slightly beneficial to
fitness when the gltA1 mutation is present." **The advantage of the arrival step
itself was measured, and it is zero at best, and negative without a prior
potentiating mutation.** The numeric values are in Figure 4C and could not be
extracted from the text, so the record carries the measurement without a value -
weaker than a quotable number, stronger than pretending it was not measured. A
reader with the figure closes this in a minute.

**The other record points the other way.** Bhave and Tautz 2026
(`10.1093/gbe/evag159`) competed 64 random sequence clones in E. coli as a
pooled sub-library with the uninduced condition subtracted: "The net selection
coefficients ranged from -3.2 to 0.47 across all experiments" and "The average
selection coefficients for the subset of clones with fully consistent positive
growth effects ranged from 0.05 to 0.21", which they place in the same range as
LTEE beneficial mutations (0.006 to 0.059, quoting Imhof and Schlotterer 2001).
Sequences with no ancestral counterpart at all, visible to selection
immediately. Its tier turns on one clause - rule 1 demands a *named* function
and nobody knows what these peptides do - so the module counts it both ways,
tier 2 as written and tier 1 as intended, and the verdict is F4 either way.
Flagged: no per-clone confidence interval, only replicate variances averaging
0.07, and in the positives-only mixture the maximum net coefficient falls
to 0.04. All eight quotes were grep-verified against the Europe PMC full text
(`PMC13361975`, `PMC4718724`) rather than taken from the subagent's report.

**The search broke its own bounds, and that is reported rather than rounded
down.** 502 records examined against a cap of 400. Two of the four declared
sources contributed nothing: OpenAlex returned HTTP 429 to all eight queries
because its polite pool is keyed to a contact email address, which this project
does not send out; and the PMC open-access pass returned 149 records about
biocontrol fungi and drug delivery, none matching the query terms. The overrun
was repeats and failures, not an extension - both reported records came from the
first 181 records of the relevance pass, so it cannot have gone looking for
more. The first pass was also sorted by citation count, which wrecked relevance
(2 of 168 records showed any signal), and the queries had to be re-run.

### Still open after this update
- The numeric Cit+ fitness values in Figure 4C of `10.7554/elife.09696`.
- Whether the random-sequence effects are the peptides or the plasmid: that
  argument has run since Neme et al. 2017 and this paper is the latest move.
- Whether `s` is even constant: `10.1126/sciadv.aeh3295` reports
  frequency-dependent fitness effects in about 80 per cent of strain pairs.
  **Abstract only, not verified in the body.**
- OpenAlex, refused; the open-access pass, unusable.
- `u`: still unmeasured. A measured `s` for an arrival step in one system says
  nothing about how many interfaces must be found with nothing testable along
  the way.
- Whether the distribution result in update 65 generalises: one landscape,
  benign baseline.
- Arm C, the finite-population arm: designed, `FINITE_RESULTS` empty, not run.
- The two log-affinity landscapes, still solving.
- The error threshold has still never been demonstrated experimentally.
- A second qualifying recombination dataset: the capsid library stays in
  `UNCHECKED`, not `EXCLUDED`.
- Mechanical fit - force transmission, register - unmeasured for any part.
- Munishkin et al. 1991 body (`10.1016/0022-2836(91)80067-5`): ILL is the route.
- Axe 2010 body unread; eight quoted papers not yet grep-matched.
- `REGISTER_IS_SOURCED = False`.
- Two items closable in a browser: Spiegelman 1967 at
  `https://europepmc.org/articles/PMC335620`, and Biebricher's 1983 review by
  borrowing `https://archive.org/details/evolutionarybiol0000unse_a2e1`.

## Update 67 - arm B finished on all three landscapes, and it corrected us twice (2026-12-29)

The two log-affinity solvers finished. Arm B of the error-threshold topic is now
complete for all three landscapes under all four frozen transforms;
`ARM_B_STILL_COMPUTING` is empty. Two things the partial write-up said turned out
to be wrong, and both corrections are in the module rather than quietly
replaced.

**The claim that sigma does not predict dominance was supported by a false
statement.** The partial write-up said CR9114 under the linear rescale, at sigma
28.7, "never approached a majority in the range searched". Finished, it reaches
0.699. That sentence was wrong. The claim itself survives on a like-for-like
comparison that is actually better evidence: read on the identity scale, Omicron
at sigma 1.159 reaches 0.712 and crosses its half-point, while CR9114 at the
*higher* sigma of 1.481 never passes 0.197. A larger superiority producing less
dominance, between two landscapes on the same scale, rather than between two
scales of one landscape. `MAX_MASTER_FREQUENCY` now records the highest master
frequency reached in all twelve cells, so "never reached a majority" is a number
in the table instead of a claim in a comment.

**One transition width is outside the single-peak control band.** Six of the
twelve cells resolved a full width: 0.710, 0.711, 0.767, 0.775, 0.790 and 0.893
decades, against a control band of 0.691 to 0.838. Five are inside. CR9114/H3
under the exponential transform, at 0.893, is 6.6 per cent *above* it - broader,
so less sharp than a true single peak, not sharper. It is recorded as a named
exception (`WIDTH_OUTSIDE_THE_BAND`) rather than averaged in, and it is on the
landscape already flagged as 89 per cent floored and near-single-peak by
construction.

**What got stronger.** Every measured half-point still arrives earlier than the
closed form allows, and the gap widened: eight measured ratios now run 0.019 to
0.139 of mu_pred against the control's 0.163 to 0.432, with no overlap anywhere.
The fold shortfall is recorded as a bracket, 1.17 to 22.72, instead of the single
"roughly fourfold" the partial write-up quoted - both ends, because picking one
would mean picking the flattering one. F4 is unchanged and unaffected: sigma
still spans 1.159 to 157.746 and is still exactly 2 under rank on all three
landscapes.

The two new landscapes are finished for the *master* statistic only. The
distribution runs that would settle whether the population-outlasts-the-master
reversal generalises are under way as of this update;
`REVERSAL_GENERALISES_BEYOND_THIS_LANDSCAPE` stays `None` until they are in.
`bitrate/FOUR_TOPICS_PLAIN_ENGLISH.md` has been updated to match, and its drift
guards now check the out-of-band width and the fold bracket.

One test bug of the same class as the one in update 64 was found and fixed: a
dict keyed by transform alone silently matched the wrong landscape once the
other two had rows with half-points. The test now names the landscape.

### Still open after this update
- Whether the distribution result generalises: the two new landscapes are
  finished for the master statistic, the share-of-copies runs are not.
- The numeric Cit+ fitness values in Figure 4C of `10.7554/elife.09696`.
- Whether the random-sequence effects are the peptides or the plasmid.
- Whether `s` is even constant: `10.1126/sciadv.aeh3295`, **abstract only, not
  verified in the body.**
- `u`: still unmeasured.
- Arm C, the finite-population arm: designed, `FINITE_RESULTS` empty, not run.
- The error threshold has still never been demonstrated experimentally.
- A second qualifying recombination dataset: the capsid library stays in
  `UNCHECKED`, not `EXCLUDED`.
- Mechanical fit - force transmission, register - unmeasured for any part.
- Munishkin et al. 1991 body (`10.1016/0022-2836(91)80067-5`): ILL is the route.
- Axe 2010 body unread; eight quoted papers not yet grep-matched.
- `REGISTER_IS_SOURCED = False`.
- Two items closable in a browser: Spiegelman 1967 at
  `https://europepmc.org/articles/PMC335620`, and Biebricher's 1983 review by
  borrowing `https://archive.org/details/evolutionarybiol0000unse_a2e1`.

## Update 68 - the reversal generalises; the benign baseline does not (2026-12-30)

The share-of-copies measurement was repeated on the two log-affinity landscapes
with the same script, the same frozen grid and the same cutoffs that were
declared before the fluorescence run. `CROSSINGS` records nine cells - three
landscapes by three transforms - giving the mutation rate where the master's
frequency halves and where the floor-normalised mean, the median copy and the
share above half function each cross a half.

**The open question is answered, and it answers against this project.** Wherever
both a master half-point and a population half-point exist, the population
outlasts the master on the strictest reading: 10.85 and 10.93-fold on
fluorescence, 8.49-fold on Omicron, 22.81 and 2.93-fold on CR9114. On Omicron
read at face value and after a linear rescale the population never loses half
its function anywhere in the grid, so those two give lower bounds - 659 and
289-fold - rather than values. `REVERSAL_GENERALISES_BEYOND_THIS_LANDSCAPE` is
now `True`. The smallest gap, 1.02-fold, is the fluorescence landscape under the
exponential transform, which is the deliberate distortion towards a single peak;
the mechanism check therefore passes on three landscapes rather than one.

**"Randomisation is not death" did not survive, and working out why corrected
our own framing.** On CR9114/H3 the median copy is dead at the top of the grid
and 89.2 per cent of copies sit at the floor: there randomisation is death.
`BENIGN_NEIGHBOURHOOD_GENERALISES` is `False`. The reason the three landscapes
differ is arithmetic rather than biology: at mu = 0.5 every site is random and
the population is uniform over all genotypes, so what a random genotype retains
is *identically* the landscape's own mean normalised function. Recomputed
straight from the data files that is 0.1238, 0.6877 and 0.0349, matching the top
row of each sweep to four places. Quoting 12.4 per cent as a finding about
randomisation credited the simulation with a fact about which sites the
experimenters chose to vary - a factor of twenty across three published
datasets. `RANDOM_BASELINE_IS_THE_LANDSCAPE_MEAN = True` records that, and the
report says it in those words.

**Which puts the size of the reversal where sigma already is.** 1.02-fold to
more than 658-fold across three datasets and four scales. The direction survives
everything measured here; the magnitude is a property of the dataset and
supports no quantitative claim in either direction, this project's included
(`REVERSAL_SIZE_IS_SET_BY_THE_DATASET`).

Eleven new drift guards in `ThreeLandscapeTest` recompute the folds from the
crossings, check that a bound and a value are never reported for the same cell,
and assert that the lethal landscape is the one named in
`RANDOMISATION_IS_DEATH_ON`. Suite 1861 tests, pylint 10.00/10 with only the two
standing `denovo.py` messages.

### Still open after this update
- Which of the three landscapes, if any, resembles a protein under natural
  selection. Their mean function runs 0.035 to 0.688 and their floored fraction
  0 to 89 per cent, and the reversal holds across all of it.
- The numeric Cit+ fitness values in Figure 4C of `10.7554/elife.09696`.
- Whether the random-sequence effects are the peptides or the plasmid.
- Whether `s` is even constant: `10.1126/sciadv.aeh3295`, **abstract only, not
  verified in the body.**
- `u`: still unmeasured.
- Arm C, the finite-population arm: designed, `FINITE_RESULTS` empty, not run.
- The error threshold has still never been demonstrated experimentally.
- A second qualifying recombination dataset: the capsid library stays in
  `UNCHECKED`, not `EXCLUDED`.
- Mechanical fit - force transmission, register - unmeasured for any part.
- Munishkin et al. 1991 body (`10.1016/0022-2836(91)80067-5`): ILL is the route.
- Axe 2010 body unread; eight quoted papers not yet grep-matched.
- `REGISTER_IS_SOURCED = False`.
- Two items closable in a browser: Spiegelman 1967 at
  `https://europepmc.org/articles/PMC335620`, and Biebricher's 1983 review by
  borrowing `https://archive.org/details/evolutionarybiol0000unse_a2e1`.

## Update 69 - the source audit: no retractions, two defects, both ours (2026-12-30)

Rules frozen and pushed at `c71df80` before any check ran, with falsifier F5
declared in advance: *if the audit found nothing wrong across 84 sources, that
was to be reported as a blunt instrument rather than a clean literature.*

**The positive control passed, and it is what makes everything else here mean
something.** The consistency check was pointed at all eleven deposited tables
with none special-cased, and it printed `column 'h1': 65094 values INCOMPLETE:
442 short of 2**16` on its own, without being told where to look. The known
defect was re-detected blind, so the nulls below are reportable.

**No retractions.** All 44 cited DOIs checked at Europe PMC and Crossref on
2026-12-30: zero retractions, zero withdrawals, zero expressions of concern.
`NO_RETRACTION_IS_NOT_A_CLEAN_BILL = True` is recorded next to that number,
because registries lag by years and most unsound papers are never retracted.

**All 30 structures clean, and matching.** Every PDB entry resolves, all are
status REL, none obsoleted or superseded - and entity count, chain count and
resolution match the PDB's own metadata for 30 of 30, which independently
confirms `contactgraph.PART_COUNT_AGREES_WITH_PDB` instead of trusting it.

**F2 fired, and it is ours.** Weinreich et al. 2006 publishes 18 of 120
accessible trajectories; recomputing from the table we hold, under the criterion
our own `SOURCE.md` states, gives **20**, and `ridge/betalactamase.py` has been
printing 20 all along. Both numbers sat in this repository without ever being
compared, because `test_betalactamase_matches_the_published_count` asserted
`(18, 120) == (18, 120)` - a test that cannot fail. It now recomputes from the
deposited table and fails if either side moves, including if someone "corrects"
the published constant and hides the discrepancy. Three causes are possible and
**none is established**; separating two of them needs the paper's body, which is
paywalled and unread. The repository now says, in these words: *the number
cannot be reproduced and we do not know why.* No conclusion moves - the argument
runs on 20 against 76.

**F3 fired.** `phillips2021_cr6261` carries 1,887 and 1,842 values in h1 and h9,
161 and 206 short of 2^11, and `PREREGISTRATION_extrapolation.md` files it under
"Complete two-state landscapes". The loader fills a 2^n array with `None` and
never assumes a full cube, so the label is wrong and no result is.

**Two notices worth acting on, three not.** Five DOIs carry comment links; each
was run down rather than counted. `10.1002/bies.201800149` is one side of a
published argument with a reply we have not read (`10.1002/bies.201800208`).
`10.1126/sciadv.aeh3295`, which TRACKING has carried as *abstract only, not
verified in the body*, links its own open preprint at
`10.1101/2025.08.18.670924` - that limitation is removable for free. The other
three are accompanying commentaries and a synopsis of the paper itself, not
criticisms.

**A defect in the audit's own instrument, left visible.** The first scan's regex
excluded `)` and truncated every old-style Elsevier DOI, undercounting 44 as 43.
`SOURCES_EXPECTED` is left at the frozen 43 and `SCAN_UNDERCOUNTED` records why.

**One malformed citation.** `10.1101/2023.05.28.542624v2.full` in TRACKING.md has
a URL suffix glued to the DOI and resolves nowhere as written.

### Still open after this update
- The Weinreich body (*Science* paywall): the only thing that can separate
  "their criterion includes statistical significance" from "the third-party
  recomputation differs from the paper". Not worked around.
- The reply at `10.1002/bies.201800208`, unread.
- The open preprint `10.1101/2025.08.18.670924`, which would close the
  abstract-only limitation on frequency-dependent fitness.
- The malformed bioRxiv DOI in TRACKING.md, unfixed pending a check that the
  stripped DOI is the paper actually meant.
- What this audit cannot do: internally consistent fabrication, image
  manipulation, correct numbers wrongly interpreted, and the choice of sources
  itself. All five limits are in the module, written before it ran.

## Update 70 - F2 resolved: the deposit took means, the paper took medians (2026-12-30)

**The paper was never paywalled. It was unlocated.** A copy of
`science.1123539.pdf` had been sitting in the machine's Downloads folder since
27 December while this file recorded the body as unobtainable behind the Science
paywall. That is a cheaper failure than a paywall and a different one, and the
rule it suggests is: **before filing a source as unread because of a paywall,
check whether a copy is already on the machine.**

**The expected cause was wrong.** Both this audit and its reviewer expected that
Weinreich's accessibility criterion required each MIC step to be *statistically
significant* rather than merely larger, which would have made our gloss of the
criterion the thing to correct. Table 1 does carry four footnotes reading "These
two values not significantly different after Bonferroni correction", which is why
it was plausible. Blocking those four pairs as neutral gives **14** of 120, not
18. The hypothesis is refuted.

**The actual cause is the deposited table.** The paper's own Table 1, under
precisely the criterion `ridge/data/SOURCE.md` states - MIC increases at every
step - gives **exactly 18 of 120**. Our gloss was right all along. The file in
`ridge/data` is a third-party recomputation that reports the **mean of three
replicates where the paper reports the median** (Table 1: "median value across
three replicates shown in mg/ml"), and five of its 32 cells differ:

| genotype | paper median | deposit mean |
| --- | --- | --- |
| 00010 | 0.063 | 0.0713333 |
| 00100 | 0.13 | 0.132667 |
| 00110 | 0.18 | 0.163333 |
| 11100 | 2.0 | 2.06667 |
| 11101 | 1500 | 1700 |

Each is arithmetic, not noise: 0.0713333 is (0.063+0.063+0.088)/3, 0.163333 is
(0.18+0.18+0.13)/3, 1700 is (1500+1500+2100)/3, and every value in those triples
appears elsewhere in the paper's own MIC series. Those five cells are what turn
18 into 20.

**Nothing in the argument moves.** On the paper's medians the counts are 18
strict and **76 non-decreasing**; the non-decreasing figure is identical on both
tables, so `ridge/betalactamase.py`'s strict-against-drift reading holds
unchanged on either.

**What this is worth beyond the repo.** A widely available reprocessed dataset,
honestly labelled as a recomputation, silently changes a published headline by
two trajectories because of a median-to-mean substitution, and nothing in the
chain catches it. That is the concrete form of "do not trust anything unless we
have done it ourselves" - not fraud, not retraction, just a defensible
reprocessing choice that nobody downstream re-derived.

### Open decision for Robert, not a question for me
Whether to replace `weinreich2006_betalactamase_mic.csv` with the paper's own
Table 1. It would make the repository reproduce the published figure exactly, at
the cost of changing the strict count from 20 to 18 wherever it is printed. It
changes an existing result, so it has not been done on an audit's authority.

### Still open after this update
- The reply at `10.1002/bies.201800208`, unread.
- The open preprint `10.1101/2025.08.18.670924`, which closes the abstract-only
  limitation on frequency-dependent fitness for free.
- The malformed bioRxiv DOI `10.1101/2023.05.28.542624v2.full` in this file.
- `PREREGISTRATION_extrapolation.md` still files `phillips2021_cr6261` under
  "Complete two-state landscapes"; the label is wrong, no result is.
- What the audit cannot do: internally consistent fabrication, image
  manipulation, correct numbers wrongly interpreted, and the choice of sources.

## Update 71 - the table is replaced, and the count was six not five (2026-12-30)

Approved and done: `weinreich2006_betalactamase_mic.csv` now holds the paper's own
Table 1 medians, and the superseded third-party recomputation is kept beside it
as `weinreich2006_betalactamase_mic_ogplexus_means.csv`. `python -m
ridge.betalactamase` now prints **18 accessible under strict selection (15%)**
and **76 allowing neutral drift (63%)** - the published figure, recomputed rather
than quoted.

**A correction to update 70: six cells differ, not five.** The first comparison
used a 1 per cent relative tolerance, which hid `01110`, where the paper's 0.80
and the deposit's 0.806667 differ by 0.83 per cent. The cell-by-cell guard in
`kaxis/test_provenance.py` - written specifically to notice a silent revert -
caught it on its first run. The record now uses exact comparison, and
`TOLERANCE_HID_A_SIXTH_CELL` marks why.

| genotype | paper median | deposit mean | 3 x mean |
| --- | --- | --- | --- |
| 00010 | 0.063 | 0.0713333 | 0.214 = 0.063 + 0.063 + 0.088 |
| 00100 | 0.13 | 0.132667 | 0.398 |
| 00110 | 0.18 | 0.163333 | 0.49 = 0.18 + 0.18 + 0.13 |
| 01110 | 0.80 | 0.806667 | 2.42 |
| 11100 | 2.0 | 2.06667 | 6.2 |
| 11101 | 1500 | 1700 | 5100 = 1500 + 1500 + 2100 |

**The knowledge was already in the repository and nothing connected it.**
`ridge/test_dms.py` pinned 20 with a docstring that named the cause correctly -
"sensitivity to how replicate MICs were averaged" - while `kaxis/provenance.py`
printed 18 "as published" and `SOURCE.md` called 18 the result to reproduce.
Three files, two numbers, one correct diagnosis, no connection between them. The
audit's contribution was joining them and establishing the cause exactly instead
of guessing it. That test now pins 18 and carries the history.

**The guard against a silent revert.** Four tests, not one: the canonical file
must recompute to 18; the kept file must still recompute to 20; all 32 cells are
checked individually against both tables, six differing and 26 agreeing; and
`ridge.betalactamase.DATA` is pinned by filename, so a swap that left the
analysis pointed at the old file fails even though every count would still look
right.

**The free win was not available.** The Science Advances paper carried as
*abstract only* links its own open preprint, `10.1101/2025.08.18.670924`. Three
fetches were refused with HTTP 429 and a Retry-After that grew each time - 32,
then 29, then 82 seconds - so bioRxiv is actively throttling automated readers.
The limit was not worked around, so **the abstract-only limitation stands** and
the route is recorded in `advantage.py` instead of the win being claimed.

### The two notice links, as asked
- **Actionable:** `10.1002/bies.201800149`, one side of a published argument whose
  reply at `10.1002/bies.201800208` we have not read. Still open.
- **Actionable but blocked:** `10.1126/sciadv.aeh3295`, open preprint above,
  throttled.
- **Not actionable:** `10.1126/science.1176343` and `10.1126/science.aad6253`
  carry accompanying commentaries, and `10.1371/journal.pbio.0040112` carries a
  synopsis *of* the paper - none is a criticism of it.

### Still open after this update
- The reply at `10.1002/bies.201800208`, unread.
- The preprint body at `10.1101/2025.08.18.670924`, throttled rather than read.
- The malformed DOI `10.1101/2023.05.28.542624v2.full` in this file.
- `PREREGISTRATION_extrapolation.md` still files `phillips2021_cr6261` under
  "Complete two-state landscapes"; the label is wrong, no result is.
- Items 2 to 4 of the programme - the bias audit of our own claims, the coverage
  statistic, and the blind design-detection test - all unstarted.

## Update 72 - the finding under the finding (2026-12-30)

Written into `bitrate/sourceaudit.py` as a section rather than left as a remark,
because it is the clearest argument in this audit for doing the next item.

**The repository already held the diagnosis.** `ridge/test_dms.py` pinned the
accessibility count at 20 and its docstring named the cause correctly -
"sensitivity to how replicate MICs were averaged" - while `kaxis/provenance.py`
printed 18 "as published" and `ridge/data/SOURCE.md` called 18 "the published
result to reproduce". Three files, two numbers, one correct diagnosis, nothing
joining them, for as long as all three have existed.

Nobody had to find anything new to catch this. Somebody had to make two numbers
meet. That is the whole of what the audit contributed here, and it is why a
defect can sit untouched in a repository that is pre-registered, drift-guarded
and tested: **every guard pointed at data, and none pointed at the agreement
between claims.**

The tautological test is the same failure one level down - `(18, 120) ==
(18, 120)` is a claim with nothing cross-checking it, exactly like three files
holding two numbers. Neither is a data-integrity failure, which is all this audit
was pointed at. Both of the defects it found that were *ours* are of that kind,
and it found them by accident.

A sixth limit is therefore added to `what_this_cannot_do()`: it cannot check
whether this repository's own claims agree with each other.
`THIS_AUDIT_DID_NOT_CHECK_CLAIM_AGREEMENT = True`.

### Still open after this update
Unchanged from update 71. Items 2 to 4 of the programme remain unstarted, and
item 2 - auditing our own claims for mutual agreement rather than auditing our
sources - now has a concrete argument behind it rather than a general worry.

## Update 73 - the f cluster withdrawn, and the rule that withdrew it (2027-01-01)

The user read update 55-61's write-up and rejected it in one message: if the
model says more parts and tighter fit make assembly easier, then a randomly 3D
printed part should find a place in a turbofan engine. It does not.

**He was right, and the model says what he said it says.** Recomputed from the
code: on a three-part chain, `modularity.speedup` returns 3.00x at f = 0 and
**4.45x at f = 0.326**. `main()` printed that as "some fit specificity HELPS".

**Two defects, not one.**

1. `joint_block` takes `max()` of the autonomous and interface blocks. That
   charges for the single hardest jump and never for the fact that every block
   must be found AND that the blocks must be mutually consistent. Splitting a
   requirement always shrinks its largest piece, so the metric rewards splitting
   as such.
2. `f` is not fit specificity. `fitfraction.site_bits` splits a **working**
   protein's mutational intolerance into a folding share and a binding share.
   That is partner-dependence of a part that already fits - "survival of the
   fittest, not arrival of the fittest", landing on our own statistic.

**And the quantity the argument needed was a placeholder.** `part_bits` is
100.0 at every call site, every reported figure is a ratio, so the rarity of a
working part **cancels out exactly**. FOUR_TOPICS_PLAIN_ENGLISH.md printed that
cancellation as a reassurance ("it does not matter") and called `u` "the formal
name for your objection". `u` is a count of untestable interfaces. The objection
never had a slot in the model; it had a cancellation. This repository measures
rarity elsewhere and nothing connected the two - **the update 72 failure again,
one level up.**

### What the existing machinery did not do

The rules were frozen before the data was touched, the pre-registered falsifiers
fired as designed, the drift guards held, and `coupling.py`'s statistic was run
against its own null. All of it held. **Pre-registration stops you moving the
goalposts; it gives no protection against freezing the wrong goalposts.** Every
guard pointed at the data and none at whether the quantity meant anything.

### The rule, frozen first (commit `8ce6904`)

`bitrate/groundcase.py`, committed before any module was classified against it:

> A measure this project invented is not reported as a finding until it has been
> run on a case whose answer is known independently of the measure. If no such
> case can be constructed, say so and report the measure as untested.

The technique was never missing. `sourceaudit.py`'s positive control and
`contactgraph.py`'s label-shuffle null both worked, and the second cost us a
headline in our own favour. It had been applied to other people's data and not
to the measures we built for ourselves.

The registry scans for the repository's own finding convention rather than
trusting a hand-written list, so a module added later cannot escape
classification by omission. **Eleven finding-reporting modules are unreviewed
and the count is pinned: a backlog, not a pass.**

### The withdrawal

**Five modules withdrawn**, not four: `modularity.py`, `fitfraction.py`,
`fitreplication.py`, `coupling.py`, `fverdict.py`. `coupling.py` was added on
inspection - it is a reformulation inside the same family and inherits the
defect.

**Withdrawn means never tested, not tried and failed.** Those are different
claims and both the code and the write-ups say which one this is. Nothing is
deleted; the code still runs and announces the withdrawal before any output.

**Three modules marked UNTESTED, not withdrawn** - `fitgeometry.py`,
`bearing.py`, `softmachine.py` are our own measures with no ground case. They
may not be cited as findings. This was not in the approved scope and is flagged
rather than acted on.

**Two dependent sections marked in place.** `contactgraph.py`'s graph
measurements stand - they have a null - but every speedup figure computed
through `modularity.py` goes. `advantage.py` is not withdrawn: its result is
that no single s can be carried anywhere, which does not depend on the model it
was measured for.

### What is NOT reversed

Withdrawing a measure does not turn its negative results into positives.
"A single f does not exist", "the worse-than-together claim is not robust", and
coupling's own null destroying 72% of its raw figure all stand.
`WITHDRAWAL_REVERSES_THE_NEGATIVE_RESULTS = False` in all five modules.

### Still open after this update

Everything from update 72, plus: the three UNTESTED measures need ground cases
or retirement; the eleven unreviewed modules need classifying; and the rarity of
a part that fits and functions - the quantity the user has been asking about
since the piano analogy - is measured elsewhere in this repository and is still
connected to nothing.

## Update 74 - every rarity on one axis, and counting stops at the instrument (2027-01-01)

The user asked for the rarity numbers to be joined onto one axis. Rules frozen
first in `a2aec16` with `ENTRIES = ()`, per the rule frozen this morning.
`bitrate/rarityaxis.py`. It is a join and adds no estimate of its own.

**Two columns nothing had.** `handed_over`, because the five-system gradient
audit found every system measures a property of its own substrate and no figure
anywhere recorded what its substrate supplied free. `denominator`, because a
frequency among sequences that already fold is not the same quantity as one
among all sequences - the error that withdrew `fitfraction.py` - and
`comparable()` refuses it in code.

### The ground cases both did their job

**Positive.** The Avida census (914 in all 26**8 genomes) reproduces at
**27.77 bits / 5.91 mers**, the authors' own value, by two independent units.
Their sampled estimate differs by **0.46 bits**, inside the 1-bit bar set before
either was computed. F1 and F2 did not fire: the unit is sound.

**Negative.** The axis refused **eight** figures, so F5 did not fire.

### The headline, which was NOT predicted

**Counting stops where the instrument runs out, not where biology gets hard.**
The largest protein library whose sequence count was read at source is 6.7e12,
which cannot resolve a frequency rarer than **42.61 bits**. The largest figure
anyone has ever counted is **41.86**. The gap is **0.75 bits**.

So `scaling.py`'s empirical hole begins exactly at the instrument limit, and the
absence of counted figures above it needs no fact about biology to explain it.
Found by putting two numbers from this repository next to each other - the third
time in three days that the finding was already here and nothing joined it.

### F4 fired, as predicted before any value was computed

The whole counted range, across every substrate anyone has used, is **24.99 to
41.86 bits**. Every figure above it is inferred. And the figures that can be
counted *exhaustively* come from substrates that hand over a copy primitive;
every figure from a substrate handing over no copying machinery is an estimate.
**Rarity as measured is a property of the substrate as much as of the target**,
so the join fails as a unification and succeeds as a map of where counting
stops. Recorded as predicted, because it was.

**Adding the digital systems did not fill the hole - it extended the counted
region downward.** Avida and the BFF soup bound land at 26.6 to 27.8 bits,
*below* Keefe-Szostak at 36.5 and Gianni at 41.9, not above.

### What the refusals cost this project

**Axe 2004 is refused**, both ends (176 and 256 bits), on exactly the grounds
that refuse our own BFF ablation: a constraint measured at 40 of 153 positions
of a **working** enzyme and raised to the 153rd power is not a frequency among
all sequences. That was the largest measured-looking figure this project had,
and it was the one putting protein folds above the blind-search limit. Also
refused: Reidhaar-Olson and Sauer 1990, Durston's alignment, Gianni's landscape
product, Taylor's patterned library, the affibody scaffold frequency.

After the refusals **the only survivors above 42 bits are Tian and Best, whose
range was not confirmed at source.** The honest position is that the rarity of a
real protein fold is *unknown*, not that it is large.

**And everything counted is inside blind search's reach.** 25 to 42 bits against
a limit near 130. Nothing that has ever been counted is out of reach.

**Length is not rarity**, refuted with our own data: treating every byte of the
46-byte BFF replicator body as specified gives 368 bits against a measured 56.4,
an overstatement of **6.5-fold**. So the SUBLEQ 480-bit figure is evidence about
what a language makes expressible, not about rarity.

### One error of mine, caught by a guard

`COUNTED_CEILING_GAP_BITS` was recorded as 0.74 from a rounded intermediate;
the computed value is 0.7473, which rounds to 0.75. The drift guard recomputing
it from `scaling.measurement_ceiling` failed on its first run. Same class as the
six-versus-five tolerance error: a rounded print quoted as a value.

### Still open after this update

Everything from update 73, plus: whether any conversion exists between an
already-functional constraint and an all-sequences frequency (the axis refuses
the conversion, it does not show none exists); whether anything would be counted
above 42 bits if a bigger library existed; and the fact that the cleanest
numbers in this area are the least applicable to biology while the most
applicable are the least measured.

## Update 75 - the conversion is valid in one direction, and it is the useless one (2027-01-01)

Update 74 left this as the open question: whether any conversion exists between
a constraint measured on something already functional and a frequency among all
sequences. The axis refused the conversion; it did not show none exists. Taken
up at Robert's steer, on the reasoning that the library-size question is
downstream of it - a bigger library still needs a valid conversion before it
says anything.

Frozen first in `bitrate/conversion.py` with `GROUND_CASES`, `LANDSCAPES` and
`VERDICTS` empty (commit 866d4e1), filled afterwards.

### Writing the step out shows it is two steps, and this repository had already tested one

Step A is the multiplication: from single-site tolerances to the share of
combinations that work. **This was already done here**, preregistered
2026-12-13, in `ridge/EXTRAPOLATION.md`. It mostly works - 0.58x to 2.05x of
the truth on nine complete landscapes, in both directions, and about 7x
overcounting at eight mutations on whole proteins. Not the fatal step, and not
re-run.

Step B is the denominator switch. `EXTRAPOLATION.md` says in its own last
bullet that nothing there tests it. Step B had never been touched.

### The answer

**There is no valid conversion, and the reason is structural.** The product of
site tolerances is computed only from sequences near the one that works. Add
working sequences far away and every measured tolerance is unchanged while the
frequency rises. One local reading is consistent with every frequency from that
island's volume up to 1.

**It is valid in exactly one direction, and that is the direction nobody
needs.** Other islands can only add sequences that work, so a local figure says
rarity is *at most* that much. An argument that search cannot find function
needs rarity to be *at least* something. The conversion cannot supply it.

Four routes were tested. Two refused: the all-sequences reading, and
volume-times-island-count (valid arithmetic, and the island count is not
obtainable by any local method). Two stand: reading the figure as one island's
volume, and **counting hits in an unbiased pool**, which converts nothing
because the denominator is every sequence from the start.

**So update 74 and update 75 meet.** The only sound route to the quantity is
direct counting, and by `rarityaxis.LARGEST_LIBRARY_CEILING_BITS` direct
counting stops at 42.61 bits. The inference everyone uses to get past that has
no valid form in the direction the argument requires.

### The prediction on record failed

`PREDICTED_FALSIFIER` said F3 would hold: the functional set fragments as it
thins. **It does not.** Nothing in this repository had computed the component
structure of a functional set before; now it has, on all nine complete
landscapes:

- The sparsest landscape, CR9114 against influenza B at **0.26% functional**,
  is a **single connected component**.
- The only landscapes that split at all sit at **32% and 43% functional**, and
  they split off singletons at the assay threshold - 19 of 3526, 16 of 2618.
- The largest component not holding the reference, anywhere in the nine, is
  **two sequences**. No rival island was found in any of them.
- **99.39% to 100%** of the functional set is visible from the reference. F4
  fires: measured where the truth is known, step B's error is under 0.61%.

### And the ground case I proposed for step B does not bear on step B

Recorded in the module rather than dropped, because `groundcase.RULE` applies
here too. A complete two-state landscape varies only the 11 to 16 positions
that differ between two *related working* proteins. A subspace built from the
difference between two members of one island cannot contain a second island. So
F4 firing says a local measurement sees nearly all of **its own island**, which
was never the part in dispute. The argument against step B therefore rests on
construction, not on measurement, and `THE_ARGUMENT_AGAINST_STEP_B_RESTS_ON_CONSTRUCTION`
says so.

### What this costs us

Five of the axis's eight refusals are now retired outright, including **Axe
2004 at both ends** - the largest measured-looking figure this project had, and
the only one that put a protein fold past blind search - and **our own BFF
ablation at 56.4 bits**, on identical grounds. Taken with update 74, no figure
this project holds now shows function is rare enough to be out of search's
reach. The honest state above 42 bits is *unknown*, not large.

The other three refusals stand on different grounds and are untouched: Taylor's
patterned library, Dickinson's already-folded denominator, and the SUBLEQ
length, which is not a frequency at all.

Real islands are not hypothetical. `replisome.py` already holds the sourced
case, with Koonin's own later softening recorded: the replicative polymerases of
bacteria and of archaea/eukaryotes "adopt different protein folds as their
catalytic cores" for the same function. More than one island is established.
How many is not, and nothing bounds it.

### One error of mine

I reported pylint 10.00/10 at commit 774e1d1. Two `print_withdrawal` call lines,
in `coupling.py` and `fitfraction.py`, were over 100 characters and I had missed
them while fixing the other three. Wrapped here.

### Still open after this update

Everything from update 74 except the conversion question itself, plus: whether
the 99.4% visible share survives at twenty states per site (every complete
landscape here has two); whether near-total connectivity inside a corridor
between two related proteins generalises at all, which the same caution refuses
to the other side as well; how many islands a given function has; and the
standing one - a system where copying must be built from parts that do not copy.

## Update 76 - copying built from parts that do not copy: registered and running (2027-01-02)

The one experiment the gradient audit named as genuinely open. Taken at
Robert's steer over the library-size question, which stays on the list. Running
on VectorPrime under a 6-core cap while another job holds the machine.
**Arm results are not in yet**; everything below is design, and the design is
frozen in `kaxis/nocopy.py` with `RUNS` and `OUTCOMES` empty.

### The substrate was already here

Reading the authors' own `bff.inc.h`: BFF has eight operative characters and
only two of them duplicate a value - `.` is `tape[head1] = tape[head0]` and `,`
is the reverse. There are no registers, so those two are the whole of copying.
Two facts make removing them a real experiment:

- It removes **every** copy operation.
- Copying stays **assemblable**: `head0` ranges over both halves of the joined
  tape and `+`/`-` act on the byte under it, so `[ - >^k + <^k ]` moves a byte
  with no copy operation at all.

That is the difference from every system in the audit - including the Z80 soup,
where the harness aims the writes and no control removed the block-copy family.
Here the thing being searched for exists in the substrate and must be built.
The diff between the control build and the no-copy build is **two lines**.

### Ground case for the build, passed before anything ran

`main_plain` reproduces the archived slice 16 control log for seed 3 byte for
byte. A build that cannot reproduce the control cannot be trusted to report a
null.

### The feasibility calculation, which is arithmetic and is already in

Moving a byte by the assembled loop costs `value * (2 * distance + 4)`; the
destination sits 64 cells away; operative characters are bytes 43 to 125. The
optimistic figure - destructive transfer only, destination not even zeroed:

**Cheapest assembled self-copy 487,278 steps against a budget of 8,192: 59.5x
over.** So self-replication without a copy primitive is not merely rare at this
tape size, it is close to step-budget-infeasible, and a null in arm N is
therefore mostly about the budget rather than about search. Registered in
advance precisely so it could not be dressed up later.

### Two errors of mine, both caught before results

**A frozen constant was wrong.** The registration put the soup's step budget at
32,768 from the `--run_steps` default. That flag reaches only the interactive
one-program runner; the soup's own execution is a hardcoded 8,192, same as the
detector. Corrected before any arm ran, and it makes the budget *more* binding.

**The same error was already in slice 16's write-up.** `bff_rerun.py` finding 5
explained the tension with the paper's 40% rate two ways, one of which was a
differing step limit. Both are 8,192, so that explanation evaporates. The
finding stands (4 of 5 seeds, p = 0.087, a tension not a refutation) but now
rests on one leg. Fixed in three places including our own tooling README.

### The control sizes the arms, and it killed my own rescoping

Calibrated on archived control logs only, without reading the running arms:

| control seed | started (>=10) | took over (>=1000) | peak |
|---|---|---|---|
| 1 | 4801 | 4833 | 4,859 |
| 2 | 4849 | 4881 | 2,109 |
| 3 | 513 | 529 | 9,545 |
| 4 | 5057 | 5137 | 3,043 |
| 5 | never | never | 3 |

- A sensitive threshold of **1 replicator fires on noise** - seed 5 detects at
  epoch 1 and never exceeds 3. **Ten** separates perfectly: all four takeoff
  seeds, never seed 5. Committed at 1 first, then fixed on evidence.
- **First detection is barely ahead of takeoff** and three of four seeds needed
  over 3,000 epochs to start at all. So an arm under ~6,000 epochs cannot see
  its own positive control. The registered 20,000 for arms D and N is right.
  The 2,000 for arm NB was not, **and neither were either of the rescopings I
  was about to propose** (5x800, 2x2000). Withdrawn before being sent.

### Arm NB dropped

Robert dropped it on this module's own argument: raising the budget to just
above the *cheapest* assembled copy leaves no slack, so a program must find
near-optimal code to be counted, and a null there would be weaker than arm N's
at 15 to 29 hours of a shared machine.

**The limitation that leaves, stated rather than left to be noticed:** this
experiment now never *directly* tests whether search finds assembled copying
when the step budget is not binding. That question is answered by arithmetic -
59.5x - and not by a run. It is the first entry in `what_this_cannot_do()`.

### Still open after this update

Everything from update 75, plus: arm D and arm N results (running, ~10 hours);
whether the no-copy null converts to a bound worth putting on the rarity axis;
the library-size question, deferred not rejected; and whether `nocopy.py`
should be registered in `groundcase.MEASURES`, which currently scans only the
`bitrate` package.
