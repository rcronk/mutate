# What the experimenter supplied: an audit of prebiotic RNA experiments

Companion to `ARRIVAL_AUDIT.md` (which covers proteins from random sequence)
and `prebiotic.py` (which does the arithmetic). Written 2026-12-14. Every
statement is tagged by how it was read: **[read]** verbatim from the source,
**[summary]** seen only through a machine summary or a third party's quotation
and not checked at source.

## The question, stated so that it can be answered

"A chemist set it up, so it shows design" is not by itself a sound inference.
Every experiment is set up by someone, including one that measures water
freezing. The sound form of the objection is narrower: for each thing the
experimenter did, is there a natural process on the early Earth that would
have done the same? If yes, the intervention is a stand-in. If no, the
experiment shows what chemists can do, not what unassisted chemistry does.

Both sides accept this test. A mainstream paper proposes it as the standard:
White and Rimmer (2024, Accounts of Chemical Research) define "do-nothing
prebiotic chemistry" as testing reactions "either with no interference from a
chemist" "or with the interference of the chemist minimized and carefully
accounted for", and write that "intervention to achieve such a goal for its
own sake is implausible" **[read]**. They also note that most experiments run
at product concentrations a thousand times above what would let products feed
later steps in nature, and that over a long sequence with competing reactions
"the concentration of the desired products will drop exponentially"
**[read]**. They do not report a new result obtained without intervention;
they cite others' work and say "Further research is necessary" **[read]**.

## The interventions, experiment by experiment

Chain-building (the term `prebiotic.py` depends on). From the comparison table
in Caimi et al. 2025 **[read]**; full rows in `data/rna_polymerization.csv`.

| Experiment | Supplied | Longest chain, by what method |
|---|---|---|
| Ferris and Ertem 1992 | chemically activated nucleotide; washed clay | 10, HPLC |
| Costanzo 2009 | cyclic nucleotides; buffer at 85 C | 35, gel; "No subsequent replication of the results from other groups" |
| Rajamani 2008 | lipids, acid, 90 C cycles | 100 by gel, 50 by nanopore, 10 by HPLC; bases lost |
| Morasch 2014 | cyclic GMP; vacuum drying | 40, gel; "no polymerization in ref conditions" |
| Caimi 2025 | four cyclic nucleotides bought pure, 50 mM; KOH to pH 10-11; water added daily | 10, mass spectrometry; 0.1% by mass |

Reports of chains "tens to hundreds" long (PNAS 2024) and over 2,000 long by
microscopy (Scientific Reports 2022) were seen in search results only; a 2026
paper is reported to say that confirmation of such lengths "is lacking"
**[summary]**. Neither was read.

The self-copying ribozyme (Gianni et al. 2026) **[read, first 40%]**: 1.2e13
chains made by machine; 18 rounds of selection and mutagenesis; purified
three-letter substrates and one six-letter piece; frozen 72 days; strands made
in separate reactions; 0.2% yield.

Protein-free division (Zambrano et al. 2024) **[read]**: fuel added by the
experimenter; no new membrane made; no genome copied.

## The critics

James Tour, a synthetic chemist, in *Inference* (a review whose peer-review
status its pages do not state).

- "Much Ado About Nothing" (2022) **[read]**, on a DNA-forming experiment from
  the Krishnamurthy laboratory. Objections: the starting material was pure and
  of one handedness ("obtained from biological sources or produced in a manner
  with no relevance for prebiotic chemistry"); "How can synthesis outpace
  decomposition at ultralow concentrations?"; the phosphorylating agent "is
  now simply accepted as being prebiotically relevant"; no competing
  substances were present; the products are unstable.
- "Animadversions of a Synthetic Chemist" (2016). Its general points were
  **[read]**: "Few reactions ever afford a one hundred percent yield";
  "Intermediate products are often unstable"; "Nature does not perform
  retrosynthetic analyses". Its specific criticisms of named papers were seen
  **[summary]** only. The same summary reports that he does not argue for
  design in that essay and offers no alternative mechanism.

## The replies

- The criticised authors did not reply in *Inference*. The one published
  letter, from Anthony Futerman (Weizmann Institute), accepts that "the study
  is well performed", agrees the same five objections apply to another
  prominent experiment, and concludes that claims should be "toned down"
  **[read]**. That is a mainstream scientist conceding the point about
  overstatement, not the point about impossibility.
- Steven Benner is reported to have answered that prebiotic chemists "work
  very hard to not make that criticism apply", and to have conceded the
  criticism for experiments that start from ultra-pure materials. This comes
  from a Discovery Institute article paraphrasing a video interview
  **[summary]**; Benner's own words were not read.
- The same outlet quotes Benner (2014, "Paradoxes in the Origin of Life"):
  "organic systems, given energy and left to themselves, devolve to give
  uselessly complex mixtures", and Branscomb and Russell (2018): "On its own,
  chemistry is far too indiscriminate and uncontrollable" **[summary]**.
  (Benner 2014 has since been read in full; see its own section below.)
  Neither paper was read, and both authors go on to propose natural solutions,
  which the article characterises rather than quotes.
- On Totani's calculation, the only critique found is a blog post arguing he
  understates autocatalytic chemistry **[summary]**. No peer-reviewed reply
  was found.

## What the audit shows, and what it does not

Shows:

1. No experiment read here runs from plausible raw materials to a product
   without steps the experimenter performed. The field's own proposed standard
   says so by implication, since it is offered as a reform.
2. Where chain length was measured by mass, the ceiling is about 10 letters.
   Longer claims rest on weaker methods or were not replicated.
3. The only self-copying RNA known is a product of selection run by people
   from machine-made chains.

Does not show:

1. That any of the interventions lacks a natural counterpart. Daily wetting
   has an obvious one (day and night, tides). Pure, concentrated, single-handed
   nucleotides do not have a demonstrated one. Each needs its own evidence.
2. That the chemistry is impossible. The arithmetic in `prebiotic.py` reverses
   depending on a decay rate that has not been measured past length 10.
3. Design. An unexplained step is unexplained. Neither critic read here
   argues from these experiments to a designer in the texts read.

## Update: what theory says about the fall per letter

Tags as above: [read] means the passage was seen verbatim, [summary] means
it reached me only through a machine summary.

**Higgs 2016** (Life 6:24; first 48% read, the rest summary only).

- [read] For reversible chain growth the equilibrium concentration of chains
  of length m "is exponentially decreasing": C_m = a x^(m-1), with x always
  below one. Mean length is 1 / (1 - x).
- [read] Wet-dry cycling "can never do better than this limit". Without
  diffusion in the dry phase the distribution "falls off much more rapidly".
- [read] The paper gives no measured value of x for RNA. Its values of K are
  model parameters.
- [summary] A hydrolysis rate "of order 1e-7 per second" citing Li and
  Breaker 1999. Not verified; the half-life the summary attached to it does
  not match the rate. Li and Breaker 1999 itself could not be fetched.
  **Superseded 2026-12-16**: the rate was found measured elsewhere and is now
  in `decay.py`. See the section below.

So theory supports a constant fall per letter (the shape measured by Caimi
et al. from 4 to 10 letters), not the 1/l! fall of Totani's model. It does
not say what the constant is. `prebiotic.critical_decline` gives the values
that matter for a 45-letter ribozyme at the measured abundance: one expected
per planet at a 2.4-fold fall, one in the observable universe at 9.4-fold.
The measured 2.0-fold is inside the first figure, by a small margin, under
conditions the experimenters chose.

**Song, Simonis, Deamer and Zare 2024** (PNAS 121:e2412784121; first 56%
read; Methods not seen).

- [read] Claims UMP chains "up to 53 nucleotides" by mass spectrometry; the
  Results say 50. Mean lengths 16.3 +/- 10.5 (U) and 14.7 +/- 9.3 (A).
- [read] 85 C, 10 mM, two or three cycles of 30 minutes, glass slide.
- [read] No yield is given. "The intensities of different lengths only
  represent an approximate estimate of the abundances".
- [read] Mixed nucleotides gave "mostly homopolymers"; only short sequences
  were mixed.
- [read] A zero-cycle control still showed dimers and "small amounts of U38
  and U39". Repeated twice by the same group; no independent reproduction is
  mentioned.
- Not seen: pH, the acid, whether 2'-5' and 3'-5' links were told apart,
  base loss.

Without a yield this claim cannot be entered in the calculation, and it is
not in `data/rna_polymerization.csv` as a measured supply.

**Not obtained.** Eiby et al. 2026 (search snippet only: mass spectrometry
cannot necessarily tell links between chains from links within one); a
paper titled "Strong Hydration and Salt Association Complicate Nucleotide
Oligomer Analysis by Mass Spectrometry" (title only); Benner 2014 and
Branscomb and Russell 2018 (both closed access; only catalogue abstracts
seen). A published reply to Branscomb and Russell exists: "It is Neither
Frankenstein Nor a Submarine Alkaline Vent, It is Just the Second Law"
(BioEssays 2018, doi 10.1002/bies.201800149), not read.

## Update: how far the laboratory numbers are from a natural setting

The user's objection: the fall per letter used above was measured under
unrealistic conditions. This section replaces three laboratory inputs with
figures from sources that model or measure the natural case.

**Supply and concentration. Pearce, Pudritz, Semenov and Henning 2017**
(PNAS 114:11327; arXiv version, main text passages read, SI searched).

- [read] A model, not a measurement. Nucleobases reach ponds of radius 1 to
  10 m on meteorite fragments "each carrying up to a few mg of adenine".
- [read] "10-3840" depositions into ponds in the Hadean; with the pond
  count varied tenfold each way, "1-384" to "100-38,400".
- [read] "A maximum adenine concentration of 2 ppm", which is "1-2 orders of
  magnitude lower than the initial adenine concentrations in aqueous
  experiments forming adenosine and AMP".
- [read] Seepage and ultraviolet light remove the base "in one to a few
  wet-dry cycles", so nucleotide synthesis and polymerisation "would need
  to be fast".
- [read] The supporting experiment they cite for polymerisation is the claim
  of chains "possibly greater than 300 monomers", which is one of the
  mass-spectrometry claims without a yield.
- [read] A 10 m pond catches roughly 72 fragments of a strewn field.
- Not covered: bases made on Earth (for example from atmospheric hydrogen
  cyanide), ribose, phosphate, handedness. Later work by the same group on
  those sources is not read.

`prebiotic.pond_supply` turns this into a count: at most about 1e26
molecules of adenine in ponds over the whole Hadean, against the 5e33
nucleotide-cycles of Totani's baseline. With that supply one ribozyme is
expected only if the fall per letter is 1.38-fold or gentler; the measured
fall is 2.0. The peak pond concentration (2 ppm, about 15 micromolar of the
base, not the nucleotide) is about 3,400 times below the 50 mM that Caimi et
al. used.

**Handedness. Schmidt, Nielsen and Orgel 1997** (JACS 119:1494; read in
full, two pages).

- [read] "Prebiotic syntheses of chiral monomers always yield racemic
  mixtures."
- [read] Right-handed activated G alone on a template: "oligomers up to an
  octamer in good yields". A racemic mixture at the same total
  concentration: "up to only a tetramer with yields diminished". Doubling
  the concentration did not help: "the tetramer was still the longest
  detectable oligomer".
- [read] "it now seems unlikely that the choice of a new template, whether
  chiral or achiral, will overcome enantiomeric cross-inhibition".
- [read] Limits stated by the authors: only G was tested; other bases may be
  less affected. The origin of the RNA world "presumably depended on the
  availability of substrates that were chirally-enriched".
- This is template-directed copying with activated nucleotides, not
  untemplated wet-dry growth. No measurement of a racemic mixture under
  wet-dry cycling was found. Caimi et al. used single-handed nucleotides.

**Where the nucleotides come from. Sutherland 2010** (Cold Spring Harb
Perspect Biol 2:a005439; first 49% read) and **Powner and Sutherland 2011**
(Phil Trans R Soc B 366:2870; first 59% read), on the 2009 synthesis.

- [read] Five steps from glycolaldehyde, cyanamide, glyceraldehyde,
  cyanoacetylene and phosphate.
- [read] "purification in between certain steps was carried out to make
  analysis of the chemistry easier."
- [read] "the route as operated thus far in the laboratory is associated
  with several steps, and the conditions for these steps are different."
  "Clearly, these issues need to be addressed before the synthesis can be
  seen as geochemically plausible."
- [read] Single-handed product needs single-handed glyceraldehyde or an
  enrichment step: "A means of enantioenrichment is, therefore, needed at
  some point." A crystallisation that works above about 60% excess is
  proposed.
- [read] Purine nucleotides: conditions "are currently being sought".
- These are 2010 and 2011 statements. The group's later work (2015 on) is
  not read and may answer some of them. The 2009 paper itself is not read.
- Critics: Meyer's blog statement that Sutherland "intervened to purify" at
  each step is seen in a search summary only; Sutherland's own wording is
  "certain steps". No peer-reviewed critique was found in this search.

**What this does to the calculation.** The verdict now depends on which
supply is used as well as on the fall per letter:

| Supply of nucleotides | Fall per letter that still gives one ribozyme |
|---|---|
| Totani baseline, 5e33 | 2.4-fold |
| Pond model, most depositions, 1e26 | 1.38-fold |
| Pond model, central upper figure, 1e25 | 1.29-fold |
| Measured in the laboratory | 2.0-fold |

Under the pond supply the measured fall fails by a wide margin even before
concentration, handedness and purity are considered. That rests on one
model of one source of bases, and on my reading of "a few mg" as 3 mg.

## Update: bases made on Earth

**Pearce, Molaverdikhani, Pudritz, Henning and Cerrillo 2022** (Astrophys J
932:9; arXiv version; abstract, results and discussion passages read). A
model by the group that favours the pond scenario.

- [read] Adenine made in ponds from atmospheric hydrogen cyanide peaks "at
  7.3 nM" for the early, reducing atmosphere and "0.2 pM" for the later,
  oxidising one. The limit without seepage is "0.05 µM".
- [read] These levels "can be sustained for more than 100 million years
  rather than days", unlike the meteorite peak of 10.6 µM.
- [read] Laboratory experiments "typically use 400 µM-100 mM concentrations
  of nucleobases"; the lowest of these "is three orders of magnitude higher
  than the maximum nucleobase concentrations" of the model without seepage.
- [read] "experiments at nanomolar concentrations to produce nucleotides and
  RNA have not been reported". Concentrating mechanisms "would likely be
  necessary"; mineral surfaces and lipid matrices are suggested.
- [read] Ribose and 2-aminooxazole are "in the sub-nM range", against "mM to
  M" in the laboratory.

This corrects the previous section in one respect: the 1e26 figure counted
meteorite delivery only. Bases made on Earth give a larger stock, about
1e30 molecules in all ponds at once by `prebiotic.standing_stock` (my
arithmetic, with generous pond numbers and sizes), at a concentration a
million to ten million times below the laboratory's. How often that stock
is renewed is not given in what was read, so a total supply cannot be
computed and the supply question is open. The concentration gap is the
firm result, and it is stated by the model's own authors.

## Update: Sutherland's later work

**Patel, Percivalle, Ritson, Duffy and Sutherland 2015** (Nat Chem 7:301;
about 60% of PMC4568310 read; Methods and Conclusions not seen).

- [read] Claim: "precursors of ribonucleotides, amino acids and lipids can
  all be derived by reductive homologation of hydrogen cyanide and some of
  its derivatives", driven by ultraviolet light with hydrogen sulfide and
  copper.
- [read] Not one pot: "we had also originally hoped to be able to find
  conditions under which the whole network could operate in one pot ... our
  results now suggested that this would be difficult."
- [read] Order matters: the chemistry "requires the periodic delivery of
  hydrogen cyanide and hydrogen sulfide", and "there are several points in
  the network in which the sequential delivery of other reagents is
  required."
- [read] The proposed natural counterpart is a landscape: streams over an
  evaporite basin after a meteorite impact, where "Convergent synthesis can
  result when streams with different reaction histories merge". This is a
  proposed scenario, not an experiment.
- [read] Step yields are given (roughly 25% to 100%). The new work is on
  precursors; the nucleotides shown are the pyrimidines of the 2009 route.
  No purine nucleotide appears in the text read.
- [read] Nothing on handedness in the text read.
- Not seen: whether intermediates were purified; concentrations.

This does not remove the 2010 concessions; it restates them as a required
sequence of deliveries and proposes a landscape to perform the sequence.
Whether such a landscape existed is a geological claim not tested here.

## Where thread 5c stands

- Established: no experiment read runs from natural-setting inputs to RNA
  chains; modelled pond concentrations are a thousand to ten million times
  below laboratory ones, and the modellers say experiments at those levels
  "have not been reported"; mixed-handed nucleotides halve templated chain
  length; the building-block synthesis needs ordered deliveries; the only
  self-copying-type ribozyme came from a selection run by people.
- Not established: that the step is impossible or improbable. The
  arithmetic depends on a fall per letter and a total supply that have not
  been measured under natural conditions.
- What would settle it: wet-dry chain yields by mass, beyond 10 letters, at
  micromolar or lower concentration, from mixed-handed and impure material.

## Benner 2014 (read in full: the user's PDF, 5 pages)

Orig Life Evol Biosph 44:339-343, "Paradoxes in the Origin of Life". A
conference essay by a working origin-of-life chemist. It reports no new
data and cites few sources for its factual claims. This entry replaces the
earlier [summary] note; the sentence quoted there by the Discovery Institute
article is in the paper, word for word.

**What he says about the field.**

- "That era has produced tens of thousands of papers ... For the most part,
  these papers report 'success' in the sense that those papers define the
  term. And yet, the problem remains unsolved."
- "even if we stipulate that any particular biological molecule can be
  produced in high yield in chiral form without (too much) supervision by a
  graduate student ... it is quite possible that we may still not have in
  hand the solution".
- Lipid compartments form "under the close supervision of a graduate
  student" and are "quite non-robust" to changes in salt, solvent or
  temperature.

**The five paradoxes**, each a pair of accepted statements that together
"suggest that the 'origins problem' cannot be solved".

- Asphalt: "organic systems, given energy and left to themselves, devolve to
  give uselessly complex mixtures". "the literature reports (to our
  knowledge) exactly zero confirmed observations where [evolution] emerged
  spontaneously from a devolving chemical system."
- Water: "RNA requires water to function, but RNA cannot emerge in water,
  and does not persist in water without repair."
- Information need: "by any current theory, biopolymers that might plausibly
  support [evolution] are too long to have arisen spontaneously from the
  amounts of building blocks that might plausibly ... have escaped asphaltic
  devolution in water."
- Single biopolymer: a molecule that carries inheritance should not fold or
  catalyse; a catalyst must do both.
- Probability: "experiments show that RNA molecules that catalyze the
  destruction of RNA are more likely to arise in a pool of random ...
  sequences than RNA molecules that catalyze the replication of RNA". No
  citation is given for this.

**What he does not say.**

- He does not conclude that life's origin was impossible or designed. "the
  concept of 'paradox' should not be daunting. We expect that (hope that?)
  most of these paradoxes will be resolved by experiments that show that the
  theories that generate them are incorrect, incomplete, or inapplicable".
- The paradoxes are offered as a way to choose experiments.
- The paper is from 2014. Whether later work (his own included) claims to
  resolve any of them was not checked in this step.

**Bearing on this project.**

- The information-need paradox is the supply-against-length calculation of
  `prebiotic.py`, stated in words by a specialist: plausible building-block
  amounts give chains too short. It is an assertion here, not a calculation;
  he says the estimates "vary widely".
- The probability paradox names something `prebiotic.py` leaves out: the
  calculation counts chains that copy RNA and ignores chains that cut it.
  Unsourced in this paper, so not used.
- The "supervision by a graduate student" remarks are the investigator-
  interference point, made from inside the field ten years before White and
  Rimmer's "do-nothing" proposal.

## Update: the experiments behind Benner's probability paradox (2026-12-14)

Benner states, without a citation, that "experiments show that RNA
molecules that catalyze the destruction of RNA are more likely to arise
in a pool of random ... sequences than RNA molecules that catalyze the
replication of RNA". I looked for those experiments.

### What was read

| Source | How much read | What it gives |
|---|---|---|
| Ekland, Szostak & Bartel 1995, Science 269:364 | full (8 pages, authors' lab copy) | RNA-joining ribozymes (ligases) from random sequence, with frequencies |
| Tang & Breaker 2000, PNAS 97:5784 (PMC18511) | ~61% verbatim | RNA-cutting ribozymes from random sequence; no frequency |
| Knight & Yarus 2003, RNA 9:218 (PMC1370388) | ~53% verbatim | calculation only: how often known motifs appear in random sequence |
| Nehdi & Perreault 2006, NAR 34:584 (PMC1345697) | ~56% verbatim | the HDV cutting motif is rare |
| Hammann et al. 2012, RNA 18:871 (PMC3334697) | ~36% verbatim | hammerhead review; frequency passage not reached |
| Higgs & Muller 2025, J R Soc Interface 22:20240878 | ~42% verbatim | theory of selection; no measured frequencies seen |

Not read (subscription only): Salehi-Ashtiani & Szostak 2001 (Nature
414:82), the one experiment that searched random sequence for
self-cutting RNA and should hold the frequency; Bartel & Szostak 1993
(Science 261:1411); Benner, Kim & Carrigan 2012 (Acc Chem Res).

### RNA-joining side (measured)

Ekland 1995: a pool of 1.4e15 molecules, each with 220 random letters,
gave after four rounds "65 independent sequences capable of carrying
out this self-ligation reaction at low but detectable levels". My
arithmetic: 65 / 1.4e15 = about 1 in 2e13. Their own calculated
frequencies: smallest class (class III) 8e-12, which they call an
overestimate because it predicts 10,000 in the pool against 65 found;
largest class (class I, 93-letter core) at most 4e-19, so finding it at
all had a calculated chance of 5e-4. They read that as meaning very
many different large structures can do the job.

These are joiners, not copiers. No RNA-copying ribozyme has been
isolated directly from random sequence in anything I read: the first
(Johnston et al. 2001) was built by attaching 76 random letters to the
already-evolved class I ligase and selecting again [search summaries of
PMC3039146 and others; not read at source].

### RNA-cutting side (no measured frequency found)

Tang & Breaker 2000: about 1e14 molecules with 40 random letters
(flanks designed), 20 mM magnesium, 4 hours, conditions the authors
call "exceedingly permissive". At least 12 structural classes of
self-cutting RNA after 6-15 rounds; one was the natural hammerhead.
Rates mostly below 0.05 per minute against about 1e-7 uncatalysed.
No frequency per random sequence is given. Most classes also worked
when split into a separate enzyme and target (so can cut other RNA);
two could not be made to.

Knight & Yarus 2003 (calculation, sequence only, folding ignored): the
hammerhead "may" be found in "tens to hundreds of thousands of
molecules" at its minimum of 11 fixed letters, or need far more at the
upper bound of 37, which they call unrealistic. Hammann 2012 notes the
minimal hammerhead is not active at physiological magnesium, so the
low-end figure describes a weak catalyst.

Nehdi & Perreault 2006: for the HDV cutting motif, "just because a
self-cleaving RNA motif is small does not imply that it occurs easily".

### Verdict

- Direction: supported. Cutting motifs are shorter (a 40-letter pool of
  1e14 gave 12 classes) than joining ones (cores of ~50 to 93+ letters),
  and no copier has come from random sequence at all.
- Size: not established. I found no measured frequency for cutters, so
  no cutter-to-copier ratio can be stated. The calculated hammerhead
  figure is sequence-only and spans many orders of magnitude.
- Missing step: none of these papers tests whether cutters in a mixture
  actually stop a copier from getting started. Self-cutters cut
  themselves; the harm to others depends on the trans activity, the
  concentration and the magnesium level. Ordinary uncatalysed
  breakdown of RNA in water (Benner's water paradox) is a separate and
  probably larger loss.
- Not entered in prebiotic.py: there is no measured number to enter.

### Addendum: Salehi-Ashtiani, Luptak, Litovchick & Szostak 2006 (user's PDF)

Science 313:1788, "A Genomewide Search for Ribozymes Reveals an
HDV-Like Sequence in the Human CPEB3 Gene" (6 pages; relevant passages
read, not the whole paper). This is NOT the 2001 Nature paper: it
selects self-cutting RNA from human genome fragments, not from random
sequence, so it holds no random-pool frequency. It does describe the
2001 result at second hand: of the pool of self-cutters previously
isolated from random sequences, "About 83% of this pool consists of new
ribozymes, and 17% are diverse hammerhead-like sequences", and no
HDV-like fold was found among them. That is the make-up of the
selected pool, not a frequency per random sequence. The 2001 paper
(Nature 414:82-84, doi 10.1038/35102081) is still unread.

### Salehi-Ashtiani & Szostak 2001 (read in full: the user's PDF, 3 pages)

Nature 414:82-84. Read whole, including Methods and Table 1.

- Pool: two random regions of 63 and 65 letters (128 random in all)
  with fixed leader, middle and end segments. The number of distinct
  molecules in the starting pool is NOT stated anywhere in the paper.
- Conditions: 5 mM magnesium, pH 7.8, 26 C; 17-20 hours in rounds 1-5,
  then shortened. A blocking strand prevented cutting during copying.
- No mutagenesis until after round 12, so everything seen up to round
  12 was in the starting pool.
- Round 5: first activity, pool rate about 0.003 per minute. Of 40
  clones sequenced, 1 independent hammerhead and 39 independent
  non-hammerhead sequences: "many unique sequences were present,
  consistent with the high diversity of low-activity ribozymes
  previously observed by Tang and Breaker".
- Later rounds (independent sequences with/without the hammerhead
  motif): round 7, 20/5; round 9, 23/8; round 11, 17/0; round 12, 22/1.
  Fast clones cut at 0.083 to 0.89 per minute.
- Authors' conclusion: the hammerhead is "the simplest RNA motif
  capable of catalysing RNA strand cleavage at rates between 0.1 and
  1.0 min-1". They list alternatives they cannot exclude (other motifs
  copied less well by their procedure, or needing other target
  sequences).
- No frequency per random sequence is given, and none can be computed
  from the paper because the pool size is missing.

What can be said:
- Slow cutters were diverse: 40 clones at round 5 gave 40 different
  sequences with no repeats, so the pool held many more than 40. A
  count cannot be inferred from a sample with no repeats.
- Fast cutters were few in kind: about 20 independent hammerheads and
  one other motif.
- Compared with Ekland 1995 (65 slow joiners counted in 1.4e15
  molecules of 220 random letters): slow cutters look at least as
  numerous, probably more, in a shorter random region. That supports
  the direction of Benner's claim. A ratio still cannot be stated.
- All of these are self-cutters at a designed target site held next to
  the random region; none was tested on other RNA.

Verdict on the probability paradox is unchanged: direction supported,
size not established.

## Update: the loss term, measured (2026-12-16)

The question `Where thread 5c stands` names as decisive — chain breakdown rate
against build rate — now has measured numbers. They are in `decay.py`. This
section records where they came from and how far they can be trusted.

### What was read, and how

**Lönnberg (2018), "Phosphodiester models for cleavage of nucleic acids",
Beilstein J. Org. Chem. 14:1977.** Open access; downloaded and read here in
full. All quotations below are verbatim from that download, not relayed.

- [read] "The predominant buffer-independent reactions of RNA phosphodiester
  linkages at physiological pH (pH 6-8) are pH-independent isomerization to
  2',5'-bonds ... and hydroxide-ion-catalyzed transesterification to a
  2',3'-cyclic phosphate by departure of the 5'-linked nucleoside".
- [read] "The predominant buffer-independent reactions of RNA
  3',5'-phosphodiester linkages under neutral conditions are approximately as
  fast pH-independent isomerization to 2',5'-bonds and
  hydroxide-ion-catalyzed transesterification to a 2',3'-cyclic phosphate."
- [read] "The half-life at pH 6-7 and 25 °C is around 10 years [4,5]". Its
  references 4 and 5 are Kaukinen et al. 2002 (Nucleic Acids Res. 30:468) and
  Linjalahti and Mikkola 2007 (Chem. Biodiversity 4:2938).
- [read] "... in striking contrast to cleavage of RNA which turns
  hydroxide-ion-catalyzed already at pH 5 [44]." First order in hydroxide
  means tenfold per pH unit from pH 5 up.
- [read] On DNA, for contrast: "no reliable estimate for the half-life of the
  cleavage of an individual 3',5'-phosphodiester linkage is available",
  with 31 million years estimated from dineopentyl phosphate. A search summary
  had attached this "no reliable estimate" sentence to **RNA**; it is about
  DNA. Checking the download caught it.

**Lönnberg (2022), The Chemical Record e202200141.** Downloaded (open-access
copy at d-nb.info); only the title page and abstract extracted cleanly, the
body did not. Its abstract agrees that at neutral pH "the predominant
spontaneous reaction is isomerization of the 3',5'-phosphodiester linkages to
their 2',5'-counterparts". Not otherwise used.

**Kaukinen, Lyytikäinen, Mikkola & Lönnberg (2002), Nucleic Acids Res.
30:468-474**, the primary measurement behind the anchor. **Not read here.**
Europe PMC's fullTextXML returned HTTP 500 and the PMC PDF is behind a
JavaScript gate. A subagent read the PMC HTML page under a 125-character
quotation cap and relayed: ">100- and up to 35-fold reactivity differences"
between linkages by flanking base; half-lives of "5, 270 and 160 days" for
three named bonds and a dodecamer range of "2 to >400 days" at pH 8.5 and
35 °C; isomerization "insignificant under these conditions" (that is, at
pH 8.5, where cleavage dominates — consistent with the 2018 review, not
against it). **Table 1 is an embedded image and its rate constants were never
seen.** These figures are therefore marked [summary] and used in `decay.py`
only as a range to check a prediction against, never as an input.

**Li and Breaker 1999** remains unfetched (ACS, subscription). It is no longer
load-bearing: the anchor now comes from a source that was read.

**Not found: any measured Arrhenius activation energy** for cleavage of an
oligoribonucleotide linkage. Two searches returned activation free energies
from QM/MM simulation, which is a different quantity. Temperature is therefore
not modelled in `decay.py`, and the one calculation that needed another
temperature states the factor it would require instead of guessing it.

### What the numbers do

Put together — tenfold per pH unit above pH 5, a pH-independent isomerization
channel about as fast at neutrality, and a ten-year anchor — they give a
length past which a growing chain expects to have lost a linkage before it is
finished. At pH 10-11, the condition Caimi et al. used, and their own implied
rate of about a letter a day, that ceiling is near four letters; reaching 45
would need a letter every eight minutes, 188 times faster than they achieved.
At pH 7 the ceiling clears 45, and no experiment in
`data/rna_polymerization.csv` grows chains at pH 7.

This answers the question thread 5c asked, in one direction and not the other.
It does **not** show the twofold fall per letter cannot continue to 45: a
ceiling of four letters with a measured 0.1%-by-mass tail at ten letters shows
the tail runs past the typical ceiling, which is what a geometric distribution
does. What it shows is that the fall per letter is not a free parameter to be
extrapolated — it is set by a ratio of two rates, both of which move with pH,
and in opposite directions from the experimenter's point of view.

### What is still open

- The dry phase. Removing water must suppress hydrolysis by some factor, and
  no measurement of that factor was found. Higgs 2016 argues cycling "can
  never do better than" the equilibrium limit; that is an argument, not a
  measurement. This is now the largest single gap in the loss term.
- The anchor's own pH range. "pH 6-7" spans a factor of ten in a
  hydroxide-catalyzed rate, so the anchor is uncertain tenfold.
- Kaukinen et al. 2002 Table 1, still unseen.
- Whether any measured ligation rate at neutral pH exists, which is the other
  jaw of the vise and is currently inferred only from the absence of neutral-pH
  entries in `data/rna_polymerization.csv`.

## Update: what the trial count is a count of (2026-12-16)

Prompted by the user's question: are these models counting all the water on
Earth as the venue, when only a vanishing fraction of it can do what the
laboratory does? Answered in `reactive.py`. Totani 2020 was read at source for
this (PMC6997386, via NCBI efetch; Europe PMC was returning 503). Quotations
below are verbatim from that download.

### The objection does not land on the venue

- [read] "Carbonaceous meteorites contain nucleobases with a mass fraction of
  10^-7, and they are deposited into warm little ponds which cover a fraction
  of 10^-6 on the Earth surface."
- [read] "These nucleobases survive for 1 yr, i.e., a seasonal cycle before
  they are destroyed by UV radiation or seepage."
- [read] Alternative Earth-made route: "Assuming a carbon abundance similar to
  the present seawater, we expect 10^27 nucleobases in the ponds assuming
  their depth to be 1 m."
- [read] "We then use N_m = 10^25 as the baseline, though it could be wrong by
  many orders of magnitude".

So the venue is one millionth of Earth's surface, the feedstock is destroyed
and renewed yearly rather than accumulated, and the baseline is *below* his own
Earth-made estimate. An earlier suspicion of mine — that a standing stock was
being multiplied by 5e8 annual cycles — is wrong, and recorded here as wrong:
the yearly renewal is matched to yearly delivery, by his own destruction term.

### Where it does land

- [read] The quantity the formula needs: "N_m is the number of activated
  monomers participating in a cycle of polymerization on a planet".
- The quantity derived is nucleobases delivered into ponds. Nothing in the
  derivation makes them activated, concentrated, or at a reactive pH.
- My arithmetic from his figures: 10^25 nucleobases in 510 km2 of metre-deep
  pond is 3.3e-11 M, about 1.5e9 below the 50 mM Caimi et al. used. Reaching
  50 mM by evaporation needs the same 1.5e9-fold volume reduction: one metre
  down to 0.65 nm, a film 2.3 water molecules thick, at which point the
  nucleotides cover 2% of the floor. Either too dilute or too sparse.

### The parameter set to unity

- [read] "p_r = kappa t is the reaction probability with a monomer up to the
  time t"; "The baseline value of p_r is set to unity in the following
  analysis."
- [read] The grounds: "At the saturated clay-phase monomer concentration, the
  reaction rate is kappa ~ 1 h^-1, and thus p_r ~ 1 is reached within a few
  hours, which is much shorter than the hydrolysis time scale of activated
  monomers."
- [read] And: "Aqueous monomer concentration needs to be higher than a certain
  level to keep kappa large enough for p_r ~ 1, and this may be achieved at
  some points during a cycle, for example, by variable amount of water
  expected in dry-wet cycles around warm little ponds".
- [read] He states it can fall: "If activated monomers are lost earlier by some
  other processes (e.g. hydrolysis), p_r would be smaller than unity."

Since p_r enters as p_r^l, at l = 45 a value of 0.5 costs 45 bits and 0.1 costs
150. It is the most leveraged number in the model and the least measured.

Note also that p_r concerns hydrolysis of the *monomers* only. The growing
polymer has no loss term anywhere in the model, which is the hole `decay.py`
fills.

### Why import from space

- [read, Caimi 2025] Their monomers are "bought pure sodium salts at 50 mM".
- [recorded earlier, Pearce et al. 2022] Earth-made adenine peaks at 7.3 nM
  and is sustained "for more than 100 million years rather than days"; the
  meteorite peak is 10.6 microM; laboratory work uses "400 microM-100 mM".

Import buys about 1,450-fold and leaves about 38-fold, trading a supply that
lasts 100 Myr for one that lasts days. It relocates the concentration problem.
It is also the only branch with physical samples behind it: nucleobases have
been measured in Murchison, Murray and Tagish Lake with contamination controls
(Oba et al. 2022) **[summary only; the paper was not read and its figures are
not used]**.

### A claim checked and NOT used

A search summary asserted that HCN does not form in a weakly reducing CO2/N2
Hadean atmosphere, which would have made the import load-bearing. Checked
against Moldogazieva et al. 2026 (Commun Chem; PMC13046766, read at source):
HCN is listed as forming by "photochemistry in CH4- and NH3-dominated
atmospheres, lightning shock in CO2- and N2-dominated atmospheres, and
meteorite impacts in CO-dominated and N2-rich atmosphere". Multiple routes, so
the claim is too strong and is not used. The same review does describe the
reducing atmosphere as transient and impact-derived, which is noted but not
relied on.

### Still open

- What fraction of a drying pond is at saturation, measured. This is now the
  load-bearing unknown for the whole chain-supply term.
- What fraction of ponds were alkaline enough to react. No number found.
- Toner and Catling 2020 on carbonate-rich lakes: publisher blocked, not in
  PMC, unread. The lake pH range is unverified here.
- Oba et al. 2022 at source, for measured nucleobase abundances in meteorites.

## Update: the calendar the experiments borrow (2026-12-16)

Raised by the user: the wet-dry experiments are run on 24-hour cycles and
Totani's destruction term is called "a seasonal cycle". Were there seasons at
4.0 Ga? Was this before or after the Moon-forming impact? What was the tilt?
Built as `clock.py`.

### Read at source

**Williams 2000, Rev. Geophys. 38:37** (publisher PDF via eoas.ubc.ca, read
here). Late Neoproterozoic Elatina-Reynella tidal rhythmites, South Australia,
quoted verbatim:

> "Paleotidal and paleorotational values provided by late Neoproterozoic
> (~620 Ma) tidal rhythmites in South Australia are validated by these tests
> and indicate 13.1 +/- 0.1 synodic (lunar) months/yr, 400 +/- 7 solar
> days/yr, a length of day of 21.9 +/- 0.4 h, and a relative Earth-Moon
> distance a/a0 of 0.965 +/- 0.005."

and on the Paleoproterozoic banded iron formation of Western Australia:

> "Cyclicity displayed by Paleoproterozoic (2450 Ma) banded iron formation in
> Western Australia may record tidal influences ... and suggests 14.5 +/- 0.5
> synodic months/yr and a/a0 = 0.906 +/- 0.029."

> "suggesting that a close approach of the Moon did not occur during earlier
> time."

**Eulenfeld and Heubeck 2023, JGR Planets** (arXiv 2207.05464, read here). The
oldest tidal record that can be analysed at all:

> "We find that the Earth-Moon distance 3.2 billion years ago was about 70% of
> today's value. The Archean solar day was around 13 hours long."

> "The angular momentum of the Earth-Moon system was initially dominated by
> Earth's rotation with a short solar day of around 5 hours duration."

Their table 2 gives 12.9 h with bounds (11.5, 13.9), a/a0 = 0.703 (0.628,
0.749), and 680 solar days per year. The 5-hour figure is a model, not a
measurement, and is kept out of the anchor set in `clock.py` for that reason.

On obliquity, citing Goldreich 1966 and Rubincam 2016:

> "precise calculations of Goldreich (1966) and Rubincam (2016) suggest
> obliquity variations only down to around 20 degrees for a = 0.6."

**Cuk, Lock, Stewart and Hamilton 2021, PSJ** (arXiv 2107.03353, read here).
The high-obliquity alternative and the constraint on where it lands:

> "when the Moon first formed, at a distance of a few Earth radii, Earth had a
> 5-hour spin period and an obliquity of about 10 degrees."

> "Based on the constraints of the current lunar orbit and terrestrial
> rotation rate, the post-LPT obliquity of Earth would need to have been in
> the range 10 - 15 degrees (Touma & Wisdom 1994b; Rubincam 2016)."

> "Our results demonstrate that a giant impact that left Earth with high
> angular momentum and high obliquity (theta > 61 degrees) is a promising
> scenario..."

Their own simulations put the three secular resonances of the Laplace Plane
transition at 3-11, 13-40 and 44-114 Myr into the run, so the branch closes
within about 114 Myr of the impact.

### Marked as summary, not read at source

The age of the Moon-forming impact: **4.52 to 4.36 Ga, a disputed range**
**[summary only]**. Hf-W work gives ~4.52; a more recent line of argument
favours ~4.36 from lunar magma ocean cumulates and disputes Hf-W for this
purpose. Not read at source, and **the conclusion drawn here does not depend
on which value is right** - every proposed date precedes 4.0 Ga by more than
the 114 Myr the Laplace Plane transition takes.

### What the module concludes

Seasons existed. The impact was over, the obliquity branches had converged, and
every published scenario puts the tilt well away from zero at 4.0 Ga, somewhere
near 10-15 degrees rising toward 23.4. **Totani's year-long destruction cycle
survives the question**, and the year was the same length in absolute time.

What does not survive is the 24-hour day. There is no measurement of Earth's
rotation rate at 4.0 Ga at all; the oldest clock reading in rock is 780 Myr
younger. The day can be bracketed without a tidal model - lunar recession is
monotonic, so the pond era is capped by the oldest measurement at 13.9 h, and
no body spins faster than it holds together, which for Earth is 84 min. Against
that, Caimi's 8-10 h slow-evaporation phase overruns the available daylight by
1.2 to 1.4 times at the most generous day and 3.2 to 4.0 times on the standard
5-hour day.

Stated narrowly, because the broad version would be false: the material could
dry faster. Fast drying is the condition Caimi measured and reported as worse.

### Reported against the argument

A shorter day means more cycles - 680 a year at 12.9 h rather than 365 - and,
if a letter is added per cycle rather than per hour, a faster chain and a 1.36x
better length ceiling. Both are in the module and both are tested. A ten per
cent monomer loss over a 45-mer costs more than the whole correction returns.

## Update: the spherical cow, replaced (2026-12-16)

Also raised by the user: a pond drying uniformly into a 0.65 nm film is not
physical; real water leaves puddles and cracks. Correct, and `reactive.py`'s
film was the weaker form of the claim. Built as `patches.py`.

The replacement is algebraic rather than cited, so there is nothing new to
verify, but the result is worth recording because it went the opposite way from
what the objection suggests. Subdividing the pond leaves every puddle at the
same concentration, because concentration is intensive. Re-wetting a dry
deposit also leaves it unchanged, because the covered fraction cancels out of
`(N*f)/(f*A*d)`. What is left is a transport factor equal to
`depth / critical depth`, which is 1.5 million at a millimetre, and a terminal
puddle that beats it needs `depth * shortfall / evaporation rate` of
uninterrupted inflow - about 420,000 years at a millimetre in a 10 mm/day
climate.

### One figure verified for this

The diffusivity used for the travel-time calculation. Quoted verbatim from
arXiv 1707.06663, read at source here:

> "The diffusion coefficient of D_AMP ~ 0.75 * 10^-5 cm^2 s^-1 was measured
> for a nucleotide adenosine monophosphate (AMP) in aqueous solution [37]."

Their reference 37 is Wang, Kriegs and Wiegand, J. Phys. Chem. B 116:7463
(2012), which is behind an ACS subscription and **has not been read here**, so
the figure is secondary and no temperature is attached to it. A search summary
also offered 7.01e-6 cm^2/s for Na2ATP at 25 C from Physiol. Rev. 81:767, but
that publisher returns 403 and the figure is **not used**.

This value, 7.5e-10 m^2/s, is faster than the 5e-10 first assumed in the
module, and faster is the value that works against the argument, so it is the
one used. The conclusion has about five orders of magnitude of margin and a
test pins it against a tenfold error.

### Still open after this slice

- The collection efficiency of sheet flow across a drying pond floor: what
  fraction of a catchment's deposit actually reaches a surviving puddle. This
  has displaced "what fraction of a drying pond is at saturation" as the
  load-bearing unknown, because it is the same question asked in a form that
  could actually be measured in a flume.
- Whether any natural terminal basin concentrates nucleotides rather than
  salts, and whether nucleotides survive the residence time it takes.
- The length distribution Caimi's chemistry gives under fast drying, which is
  the regime a short day forces. They report that fast drying is worse but
  publish the distribution only for the slow case.

## RETRACTION: Result 6 overstated its scope (2026-12-16)

The user asked for the dry-phase suppression factor to be derived from Caimi's
own length-versus-pH data, on the grounds that it was the honest stress test
and that a large factor would soften Result 6. It did more than soften it.

### The error

`decay.py` measures a rate of hydrolysis in water. `length_ceiling` multiplies
it by the whole elapsed growth time. That silently assumes continuous
immersion, which is not what the source does. Caimi et al., Methods, verbatim
(PMC12464751, read at source):

> "Samples were rehydrated every 24 h by adding 20 uL of deionized water and
> without any pH adjustment and allowed to equilibrate for 10 min before
> withdrawing any material for analysis."

Ten minutes in twenty-four hours: 0.69% of the cycle. Result 6 charged the
chains for the other 99.31%.

### What the correction does

With the real exposure, a Poisson loss model gives an 8-mer at pH 11 a 2.5%
chance of surviving ten cycles intact, against 0.06% at which 8-mers are
detected. Caimi's results are **consistent with** `decay.py` rather than a
counterexample to it. pH 12 still falls short by 13 orders, and that is
recorded rather than hidden; their band statement is "pH 11-12" and their
stated optimum is pH 11, so nothing here leans on 12.

### What is withdrawn

Two claims, both of which were in the README and in `decay.py`'s docstring:

1. **"At the alkaline pH where RNA chains demonstrably grow, they come apart
   faster than the measured chemistry builds them."** False as applied to
   growth. If the hydroxide channel is idle in a dry film, only the
   pH-independent isomerization remains: a linkage half-life of ten years and
   a ceiling near 103 letters, against a 45-mer target.
2. **The "vise" framing** - that the pH which builds the chain destroys it and
   the pH which preserves it builds nothing. Also false. At **pH 8** Caimi
   report their longest products at similar yield ("the polymerization of G at
   pH 8 generated longer products than at pH 12 despite similar Y"), and at
   pH 8 a 45-mer has a half-life of 7.5 days. A workable middle exists.

Both are now pinned by assertions in `test_dryphase.py`
(`test_growth_is_not_the_barrier`, `test_some_ph_both_builds_and_keeps_the_chain`)
so that a later change cannot quietly restore a withdrawn conclusion.

### What was derived, and it is the thing that was asked for

The drying phase is also water, until it is dry. Inverting the reported lengths
and detection fractions gives the water budget each pH permits: no constraint at
pH 8, 116 min/cycle at pH 10, **20 min/cycle at pH 11**. Against that, Caimi's
own evaporation phase is 8 to 10 hours of liquid film:

> "slow evaporation without any gas flow (8 to 10 h, see Methods)
> significantly improved the yield and length distribution of the oligomers."

That overruns the allowance by **24 to 30 times**, and that ratio is the
dry-phase suppression factor, derived from the protocol rather than assumed. It
is a lower bound, since it only requires the chain to survive the window.

**It has not been measured.** No study of oligoribonucleotide cleavage against
water activity was found. The size is what the inversion establishes, not the
value - and the size is small: thirty, not a billion. It is the smallest
unmeasured factor found in this slice and the only one that favours the
scenario.

### A dead end, recorded

The first version of this analysis concluded that the required suppression
tracks the hydroxide concentration tenfold per pH unit, and inferred from that
scaling that the hydroxide channel must be absent rather than slowed. That
inference is **not sound**: the duty-cycle correction above accounts for the
same scaling without needing the channel to be off, and is the simpler
explanation because the protocol states it. The module was rewritten; the
earlier framing is not used.

### What this does not touch

`reactive.py` and `patches.py` are about concentration and geometry, and their
shortfall is a billion-fold, not thirty-fold. `clock.py` is untouched except to
sharpen it: the 8-to-10-hour evaporation that overruns the early-Earth day is
the same window that overruns the hydrolysis allowance, so a shorter day cuts
the water exposure as well as the yield. Those pull in opposite directions and
neither has been measured.

### Early-Earth pH, now folded into decay.py

`OCEAN_PH_4GA = 6.6` with bounds 6.2-7.2, from Krissansen-Totton, Arney and
Catling 2018 (PNAS 115:4105, arXiv 1804.00763, read at source). Marked in the
module as a **reconstruction, not a measurement**, with their own caveat that
"Empirical constraints are scant and conflicting". Against Caimi's "only
negligible oligomerization at pH 6" and their pH 10-11 optimum, that is about
25,000-fold more alkaline than the reconstructed ocean. `decay.py` now names
that case instead of only sweeping pH - and states that Caimi answer it by
pointing at alkaline lakes, which do exist, and that what fraction of ponds
were alkaline remains open here rather than settled.

## Update: the clay phase, audited against our own argument (2026-12-16)

Not prompted by an objection. The question came from re-reading what
`reactive.py` quotes against what it computes.

**The hole.** Totani justifies `p_r ~ 1` with "at the saturated **clay-phase**
monomer concentration". The clay phase is the adsorbed phase. `reactive.py`
computes a concentration in pond water and compares it to Caimi's 50 mM in
solution. Those are different phases, and the invariant in `patches.py`
(`concentration × depth = areal density × sweep`) assumes solute stays in the
water, so it has no term for a surface that binds nucleotides and holds them
while the water leaves. Adsorption buys sweep with binding energy. On the face
of it, the strongest published answer to the dilution problem was sitting
outside the model and inside Totani's own sentence.

**What was checked, and where.** Springer article pages return 403 to this
setup, but `link.springer.com/content/pdf/...` served a PDF when followed with
`-L`; that route got Franchi, Ferris and Gallori 2003 (cation-mediated
adsorption of nucleic acid *polymers*), which turned out not to carry isotherms
and is not used. The isotherm types come from the authors' own abstract of
Hashizume, van der Gaast and Theng 2010, *Clay Minerals* 45:469, read at the
publisher's record. The paired loadings come from Hashizume 2015, *Life* 5:637
(open access, PMC4390872), a later review by one of the same authors. **The
2010 Results section was not read: Cambridge requires purchase.** Every paired
loading is therefore marked `[review]` in `clayphase.MEASURED`, and no
conclusion rests on their values.

**[read, authors' abstract]** "The isotherms for adenine, cytosine and uracil
were of the C-type, the amount adsorbed increasing linearly with the
equilibrium solute concentration."

**[read, authors' abstract]** "The isotherm for phosphate was of the L-type.
The plateau value of about 0.012 mmol g-1 indicated that phosphate adsorbed on
the edge surface of montmorillonite."

**The finding, which goes against the rescue.** A C-type isotherm is constant
partition, `q = K_d·C`, with no plateau in the measured range. So:

1. "Saturated clay-phase monomer concentration" names a state the measurements
   never reach for any of the three bases. The only measured plateau is
   phosphate's, and it needs more than 1.2 mM — which a Totani pond misses by
   3.7e7.
2. A constant of proportionality **cancels in a ratio**. The adsorbed loading
   in a pond falls short of the adsorbed loading in the laboratory by exactly
   the factor the two solutions differ by. `clayphase.py` checks this over the
   measured K_d span (0.0017 to 0.9 L/g) and over hypothetical values from
   1e-6 to 1e9: the shortfall is 1.536e9 in every case, the same number
   `reactive.py` reports.

So the phase mismatch was real and it does not matter. Result 7 survives, and
now it survives for a stated, measured reason instead of by luck.

**The counter-argument, stated at its strongest.** Adsorption collects. At
K_d ≈ 0.02 L/g, 100 g of clay per litre pulls 67% of the dissolved nucleotide
onto a catalytic surface where neighbours are closer than in free solution.
That is Ferris's point and it is not disputed here. But collection is not
concentration: every nucleotide from a litre of 33 pM water, laid on one gram
of clay, gives 3.3e-11 mol/g against the 1.8e-4 mol/g at which the adsorption
was measured — short by 5.5e6 even in that generous case.

**What it does not settle.** The isotherms are equilibrium measurements in
stirred suspension, which is the only condition where a partition coefficient
is a meaningful number. A drying film is not that condition: the solution above
the surface concentrates as water leaves and the adsorbed layer tracks it up.
That route is real and `patches.py` prices it in sweep and in time. Also
unmeasured and now recorded: the surface area of the clay in any of these
studies and the solid-to-solution ratio (neither is reported), any adsorption
measurement below 50 µM let alone picomolar, and the isotherm of an *activated*
nucleotide, which is the species that actually polymerises.

## Update: the copier experiments, through the do-nothing test (2026-12-24)

Seven papers on RNA copying were read between 2026-12-21 and 2026-12-23 (thread
5 in `TRACKING.md`, updates 1 through 7). None of them had been put through the
instrument this file is built on, even though that instrument asks exactly the
question those papers raise. The ledger is now `bitrate/supplied.py`, with 11
tests; the rows below are its contents, notes abridged.

### The scale, and why it has three levels rather than two

"A chemist set it up" is too blunt to be worth scoring. White and Rimmer's test
is narrower: for each thing the experimenter did, is there a natural early-Earth
process that would have done the same? Three answers are possible, and keeping
them apart is what makes the count mean anything.

- **shown** - the experiment used the natural process itself. Freezing is
  freezing; sea ice and winter ponds freeze with nobody present. What gets
  frozen is scored on its own row.
- **cited** - the paper names a natural process that would do the same and
  cites work on it, but the experiment used a laboratory stand-in. Bottled HCl
  and KOH standing in for the pH swings of a geothermal field is this case.
- **supplied** - the paper offers no natural process that would do the same.

### The ledger

| Experiment | Intervention | Verdict | What the paper offers |
|---|---|---|---|
| Attwater 2013 (tC9Y) | the catalyst | supplied | tC9Y from in-vitro selection on R18, itself from a ligase ribozyme |
| | nucleoside triphosphates | supplied | 125 µM of each; activation not addressed |
| | the primer | supplied | extension starts from a supplied primer |
| | the template | supplied | "favourable" repeats with a tethering sequence; the 4-of-5 came from a pool already through four rounds of in-ice selection |
| | 200 mM MgCl2 | supplied | no natural concentration cited; MgSO4 substituted "to enhance activity" in some reactions |
| | 50 mM Tris-HCl pH 8.3 | supplied | a synthetic buffer |
| | the ice phase | shown | ice called "one of a range of heterogeneous prebiotic media" **[read]** |
| Gianni 2026 (QT45) | the catalyst | supplied | the matured fold, which the authors put at 9.5e-17 of random sequences (53 bits) |
| | the starting pool | supplied | 1.2e13 random chains made by machine |
| | selection and mutagenesis | supplied | 18 rounds; 24% per base; recovery via a biotinylated primer on streptavidin |
| | triplet substrates | supplied | purified, 5'-triphosphorylated |
| | CHES-KOH pH 9 | supplied | a synthetic buffer, and not the one 5TU was evolved in |
| | the eutectic ice phase | shown | frozen 72 days for a 0.24% yield |
| | the templates | supplied | a designed handful (24-nt mixed, stem-loops, a hammerhead, its own complement) |
| | the two strands | supplied | made in separate reactions; cycle not closed |
| Attwater 2025 (closed cycle) | the catalyst | supplied | the 5TU/t1 heterodimer, which the paper calls "an artificial heterodimeric ribozyme" **[read]** |
| | fresh catalyst each dilution | supplied | resupplied every fourth cycle; the cycle closes for the template, not the catalyst |
| | all 64 triplet substrates | supplied | 2.5 µM each; >12 µM per triplet to invade hairpins |
| | acidification and neutralisation | cited | geothermal fields, evaporation-condensation cycles, thermophoretic pH gradients, Mariani 2018 **[read]** |
| | heating to 80 C | cited | "present in modern geothermal fields" **[read]**; a heat block was used |
| | flash-freezing and -7 C | shown | flash-freezing also cited as present in geothermal fields |
| | serial dilution | supplied | clears accumulated K+ and Cl-; no flow regime modelled |
| | 0.1 M MgCl2 and Tween-20 | supplied | a synthetic detergent at 0.001-0.05% |
| | Tris-HCl and CHES-KOH | supplied | synthetic buffers under the imposed swing |
| | GC-rich templates | supplied | AU-rich triplets fail at 40% GC; the composition that works was chosen |
| Duzdevich 2024 (nonenzymatic) | no catalyst | shown | the one system here needing no evolved ribozyme |
| | activation chemistry | cited | methyl isocyanide, synthesised by the authors, called prebiotically plausible |
| | the random oligo mix | supplied | a designed helper mix; without it 11 of 64 trimers are absent and the spread is 854x |
| | HEPES and imidazoles | supplied | bought from a supplier |
| | the template construct | supplied | the authors state the hairpin "is not in itself a realistic template" **[read]** |

30 interventions: 4 shown, 3 cited, 23 supplied. Per experiment, the share with
no natural process offered runs 60% (Duzdevich), 70% (Attwater 2025), 86%
(Attwater 2013), 88% (QT45).

### What those percentages are not

They depend on how the interventions were cut into rows, and the cutting was
mine. Splitting "buffers" from "detergent" raises a paper's score; merging them
lowers it. No argument here rests on the percentages, and the test file does not
assert them.

The split that does survive re-cutting is the one between the two halves of
every one of these experiments:

- **Catalyst and substrates: 9 of 11 rows supplied.** The two exceptions are
  Duzdevich's absence of a catalyst and the activation chemistry they argue for.
- **Physical cycling: 2 of 7 rows supplied.** Freezing, the eutectic phase,
  heating and the pH swing all have natural candidates, several of them named by
  the authors.

That is the finding, and it narrows this repository's own objection rather than
confirming it. The complaint about "intelligent designers and machinery" does
not land on the ice, the heat or the pH cycling. Those are real processes, they
occur without anyone present, and - the point that matters for an information
argument - **they carry no sequence information**. A freeze-thaw cycle does not
know what it is copying. Where the complaint lands is on the molecules: an
evolved ribozyme that the experimenters selected over 18 rounds, and purified
triphosphorylated substrates with no route to them in any of these papers.

### Stated against the argument of this repository, and first

**Attwater et al. 2025 say they were not attempting this.** "Although we had not
set out to investigate prebiotic RNA replication scenarios, we note that our RNA
replication strategy is general and robust over a range of temperature and pH
values ... including flash-freezing, present in modern geothermal fields"
**[read]**. Scoring that paper against the do-nothing test measures prebiotic
relevance, which is not the question it set itself. A high supplied-count is
therefore not a criticism of the work.

**The field corrects itself by this very standard.** The same paper writes that
"the availability of specific RNA primers is unlikely in a prebiotic context"
**[read]** - a direct concession about the earlier experiments, including the
primer row scored above for Attwater 2013 - and then removes the primer, running
unseeded pools for 73 cycles. That is the do-nothing criterion being applied by
the authors to their own line of work, without anyone outside pressing them.

**One intervention is answered by data rather than by citation.** Duzdevich's
oligo mix looks like a helper added to make the result come out. The authors
report what happens without it: 11 of 64 trimers absent from the products and an
854x spread, against all 64 present and a 19x spread with it. That is the
missing-control experiment actually run, and published, by the people whose
result it complicates.

### The two theory papers: parameters, not reagents

Kun, Santos and Szathmary 2005 and Hubai and Kun 2016 supply no chemicals, so
the scale above does not apply. What a theory paper supplies is parameters, and
`supplied.PARAMETERS` asks of each whether it was measured or chosen. Of four
recorded for each paper, one was measured:

- **Kun 2005.** Measured: the neutral fraction (0.22-0.26, from 183 and 142
  mutants on two *natural* ribozymes). Chosen: the master advantage s = 318-386,
  back-calculated by inverting their own equation at the thresholds of their own
  simulated landscape; the constancy of s as length grows, untested and carrying
  the whole 7,000-8,000 nt result; ribozyme activity standing for fitness, which
  they concede with "nobody has yet seen or constructed a functional riboorganism"
  and "an admitted leap" **[read]**.
- **Hubai and Kun 2016.** Measured, in the sense of being the model's mechanism
  rather than a free parameter: genes copied one at a time, which is the
  assumption that most *helps* the mainstream case here (per gene the fidelity
  gap is 8.8x, against 300x for 34 genes as one string). Chosen: mutation
  excluded outright ("not investigated here"); replicase affinity assumed equal
  within 1%; and a fitness function written to peak at a uniform gene mix, which
  is DESIGNED in the sense of `kaxis/provenance.py`.

### What this does not settle

The test is "does the paper itself offer a natural process", not "does one
exist". A **supplied** verdict is a statement about these papers, not a claim
that no natural route can be found - and for the triplet substrates in
particular, activation chemistry is an active field that these copier papers
simply do not address, because it is not their subject.

Three things remain unread and would change rows: the Supplementary Methods of
Attwater 2025; the rest of the QT45 supplement, including its Fig. S30 report of
background full-length product forming with no triplets at all; and the Nature
Chemistry 5:987 comment on Attwater 2013. Nothing is scored from a search
summary. Wochner et al. 2011 was read in abstract only and is not in the ledger.
