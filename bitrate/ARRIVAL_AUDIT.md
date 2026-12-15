# Arrival audit: what has been obtained from random sequence, and what was supplied

The landscape work in `ridge/` starts from a protein that already works. This
note records the experiments that start from random sequence instead, and for
each one what the experimenters supplied and how far the result fell short of a
natural protein. It is the evidence behind the "1 in 10^11" end of the range in
`threshold.py`.

Each entry says how it was checked. "Read" means the paper's own text was read;
"summary" means only search summaries were seen.

## Keefe and Szostak 2001 (read: author manuscript, PMC4476321)

- **Start:** 6 x 10^12 proteins, each with 80 random amino acids. The DNA
  library was "specifically constructed to avoid stop codons and frameshift
  mutations". Short fixed tags flank the random region.
- **Found:** four unrelated families that bind ATP after eight rounds of
  selection and copying. Binding only; no catalysis is reported.
- **Quality before improvement:** only 5 to 15% of each selected protein bound
  ATP, which the authors attribute to "inefficient folding".
- **Improvement:** three rounds of deliberate mutagenesis and ten more rounds of
  selection. One family took over. Its best member binds ATP at 100 nM, needs
  one bound zinc, and was too insoluble to study except as a fusion to a
  natural protein.
- **The figure:** "roughly 1 in 10^11 of all random-sequence proteins have
  ATP-binding activity comparable to the proteins isolated in this study". It
  is four hits in 6 x 10^12, multiplied by ten for an assumed 90% loss of
  potentially functional sequences that failed to fold.
- **Supplied:** the copying, translation and selection machinery; a library
  with stop codons designed out; the definition of success (stick to ATP on a
  column).

## Tong, Lee and Seelig 2021 review (read: full text)

Written by researchers who do this work and who conclude it succeeds. Their own
statements of the limits:

- "To date, the structure of this ATP binder remains the only example of a de
  novo globular protein that was isolated from naive random sequence space.
  Without additional examples, it is premature to draw general conclusions
  about the distribution of functions in random protein sequence space."
- "there is still no structure of a genuine enzyme isolated from random
  sequences."
- Natural-enzyme levels of activity are "still rarely achieved for de novo
  enzymes".
- The RNA ligase enzymes (Seelig and Szostak 2007) came from 4 x 10^12
  variants, but "the starting library was based on a small stable protein
  domain of 77 amino acids", so they did not come from random sequence.
- The Hecht laboratory's rescuing proteins, including the enzyme Syn-F4, came
  from a library with "a binary pattern of polar and non-polar side chains"
  designed to fold into four-helix bundles. About 10^6 variants were tested.
- Short random peptides that confer antibiotic resistance do so by inserting
  into the membrane and lowering drug uptake.
- One further ATP binder, from a random library using 15 amino acids, has
  "potentially ATP hydrolysis activity" on "preliminary characterization".

## Hayashi et al. 2006 (read: PMC1762315)

- **Start:** a virus with one domain of a coat protein replaced by a single
  arbitrary 139-residue random sequence. Everything else in the virus is
  natural. The random part contributed "little to infectivity".
- **Found:** infectivity rose 240-fold in seven rounds with about ten mutants
  per round, then stalled. Raising the library to 10^6 per round brought the
  total to 1.7 x 10^4-fold after 20 rounds.
- **Shortfall:** the final clone sat at 0.52 on the authors' scale where the
  natural domain is about 1.0. It was still 7.6 units of ln(infectivity) short
  of wild type.
- **The authors' extrapolation:** "adaptive walking requires a library size of
  10^70 with 35 substitutions to reach comparable fitness. Such a huge search
  is impractical and implies that evolution of the wild-type phage must have
  involved not only random substitutions but also other mechanisms, such as
  homologous recombination."
- **The authors' optimistic reading:** "it is possible for most random or
  primordial sequences to evolve with relative ease up to the middle region of
  the fitness landscape".
- **Caveats they state:** recombination was left out; the ruggedness estimate
  "may be an overestimate"; the 10^70 is an extrapolation from a model fit,
  not a measurement.

## Neme et al. 2017 (summary only)

Claimed that many random peptides affect bacterial growth. Weisman and Eddy,
and Knopp and Andersson, argued the effects come from the expression vector
and expression level. The original authors conceded part of this and maintain
that bioactivity is common. Unsettled.

## What the audit shows

- The one protein of known structure obtained from fully random sequence binds
  a small molecule. It does not catalyse anything.
- Every enzyme in this literature started from a fold that was either natural
  or designed in.
- The 10^-11 figure therefore measures something easier than what Axe (2004)
  set out to estimate (a working enzyme fold), and Axe's figure measures
  something narrower than all sequences with that function. The two numbers
  are not measurements of the same quantity.
- Climbing from a random start has been shown to work partway and then stall,
  in the one case where it was pushed.

## What it does not show

- It does not show that enzymes cannot be found in random sequence. Libraries
  of 10^12 to 10^13 are the practical ceiling, so anything rarer than about
  1 in 10^13 would not have been seen either way.
- Nucleic-acid enzymes have been isolated from random pools; that is a
  different molecule and is not covered here.
- Not yet read in full: Seelig and Szostak 2007, the Hecht laboratory papers,
  Axe 2004, Taylor 2001.

## Update: two more experiments read

### Seelig and Szostak 2007 (read: about 59% of PMC4476047, main text and methods)

Nature 448:828. An enzyme that joins two RNA strands, selected from a
library.

- Starting point: "a two zinc finger domain" of a human protein (hRXRα),
  "with two loop regions that are replaced by segments of 12 or 9 random
  amino acids". The authors call it "a scaffolded library".
- Library: "4×10^12 unique mRNA-displayed proteins".
- Procedure: 17 rounds of selection. After round 8 the experimenters
  recombined the two halves and applied error-prone copying "at an average
  mutagenic rate of 3.8% at the amino acid level".
- Result: rate "at least 2 × 10^6-fold faster than the uncatalyzed
  reaction", measured as 0.65 per hour. "several families" plus "multiple
  unrelated single isolates"; no count is given.
- The scaffold did not survive intact: "just 16% of the clones (8 of 49)
  retained the cysteine pattern as originally designed", and "the majority
  of the proteins have undergone a substantial structural rearrangement".
- Stated limits: five of seven tested enzymes "precipitated or aggregated"
  when made alone; structure evidence is "preliminary"; selection was
  single-turnover.
- No frequency of function is stated by the authors in the text read.
- Not seen: scaffold length, final enzyme length, supplementary sequences.

What it bears on: 21 positions were random and the rest of a folded,
zinc-binding human protein was supplied, then mutation and recombination
were applied by the experimenters. It is not a draw from random sequence.
It does show a new catalytic activity, absent from the starting protein,
arising in about 4e12 variants plus mutagenesis. No bit figure is entered
in `threshold.ESTIMATES` because the authors give no frequency and the
scaffold's contribution cannot be separated from what was read.

### Fisher, McKinley, Bradley, Viola and Hecht 2011 (read: about 47% of PMC3014984)

PLoS ONE 6:e15364. Designed proteins that let crippled bacteria grow.

- Library: about 1.5×10^6 sequences "designed to fold into 102-residue
  4-helix bundles" by a fixed pattern of water-loving and water-avoiding
  positions. The authors call it "semi-random". Not random sequence.
- Screen: 27 strains of E. coli each missing one gene needed on minimal
  food. Four were rescued (ΔserB, ΔgltA, ΔilvA, Δfes); 23 were not.
- Frequency of rescuers in the library (their Table 1): about 1/50,000,
  1/1,000,000, 1/3,000 and 1/10,000.
- The rescuers were not shown to be enzymes: "We tested these purified
  proteins for the enzymatic activities deleted ... but were unable to
  detect activity that was reproducibly above the controls."
- "we do not yet know the precise mechanisms by which the novel proteins
  rescue these four deletions". Possibilities they list include partnering
  with a native protein and "a different mechanism".
- Growth is poor: "even when the de novo protein is expressed at ∼400-fold
  higher levels than the natural protein, cells grow much more slowly."
- Follow-up read at source (Murphy, Greisman and Hecht 2015, J Mol Biol
  428:399, PMC4744525, about 46% read): "It is tempting to assume the
  SynRescue proteins rescue the deletion strains in a direct manner by
  performing the same biochemical activity as the deleted protein. However,
  this need not be the case." A rescuer may work "by increasing the
  expression, enhancing the activity, or altering the specificity of an
  endogenous E. coli protein." The rescuers are "structurally dynamic", not
  well-ordered folds.
- Follow-up, search summary only (Digianantonio and Hecht 2016, PNAS; not
  read, no working link found): one serB rescuer "does not rescue the
  deleted activity by catalyzing hydrolysis of phosphoserine. Instead, [it]
  upregulates hisB", a native gene. A talk abstract, also summary only,
  says a Fes rescuer does catalyse the missing reaction. Both need reading
  at source.

What it bears on: the 1-in-3,000 to 1-in-a-million figures are frequencies
of "lets a cell grow somehow" in a designed, pre-folded library inside a
cell that still has all its other genes. The group's own later paper says the rescue
need not be by the missing activity; a search summary of a further paper
says one rescuer works by turning up an existing gene. The figures are not estimates of how rare an enzyme
is in random sequence and are not entered in `threshold.ESTIMATES`.

## Axe 2004 (read in full: the user's PDF, 21 pages; supplement not seen)

J. Mol. Biol. 341:1295. "Estimating the Prevalence of Protein Sequences
Adopting Functional Enzyme Folds". The source of the 1-in-1e77 figure.

**What was done.**

- Starting point: the larger domain (153 residues) of a natural
  penicillin-destroying enzyme, TEM-1.
- It was first weakened on purpose: 33 substitutions, leaving 0.3% of
  natural activity at 25 C and 0.01% at 37 C. Reason given: a healthy enzyme
  can "absorb" damage, which would make it look more tolerant than a barely
  working one.
- Four sets of ten neighbouring positions were then randomised, one set at a
  time, allowing only amino acids of the water-loving or water-avoiding
  kind seen at each position in 44 related natural enzymes (the
  "signature").
- Pass rates (their Table 2): 0.03%, below 0.002%, about 0.001%, 0.03%.
  Two of the four are bounds: "No functional variants could be isolated
  following randomization of set 2", and set 3 gave none on the test plates.
- The bar for "working" was set to exclude a weaker resistance seen at a
  lower antibiotic level. A mutant missing 36 residues and two catalytic
  residues still passed that lower bar; its mechanism "differs
  fundamentally", and "A preliminary randomization experiment shows the
  constraints to be very low (unpublished results)".

**How 1e77 is reached.** Checked in `test_threshold.TestAxeArithmetic`.

| Step | Factor | Kind |
|---|---|---|
| Four pass rates averaged per position | 0.38 | measured (two are bounds) |
| Raised to the 153rd power | 1e-64 | extrapolated from 40 positions to 153 |
| Sequences with any fold-like pattern | 1e-10 | theory (Lau and Dill 1990) |
| Folds suited to the job | 1e-3 | "A reasonable estimate" |
| Product | 1e-77 | |

His stated result is a range: "one in 1e77 to one in 1e53". The 1e53 end
swaps the measured 1e-64 for Taylor's chorismate mutase figure scaled to
153 residues (1e-40). He calls 1e-64 "an upper-bound estimate". For this
one fold, without the any-fold allowance, his figure is 1e-97.

**What the paper itself concedes or leaves open.**

- "Simplifying assumptions will therefore always be essential"; the figure
  is "at least a tentative" one, "bearing in mind the uncertainties".
- Random-library studies finding function common are explained by a
  hypothesis (his Figure 9b), described as "the more plausible", not shown.
- "about one in four random single-residue changes are functionally
  neutral", so gradual divergence of an existing enzyme is not in question.
  The claim is about getting a new fold.

**My reading of where the weight rests.** Not from a critic; labelled as
mine.

- Thirteen of the 77 orders of magnitude (1e-10 and 1e-3) are not measured.
- The measured part rests on 59 resistant colonies in two experiments and
  two bounds.
- Each set of ten was randomised jointly, so interactions inside a set are
  measured; independence between sets is assumed. Thread 2
  (`ridge/EXTRAPOLATION.md`) tested multiplying single-site tolerances
  around healthy proteins, which is not quite this design; its "clusters of
  four" column is the nearer analogue and was within a few fold.
- "Function" is defined as catalysis by a folded active site. The weaker,
  easily obtained resistance is set aside by definition. Whether such weak
  activities can be improved into folded enzymes is the real disagreement
  with the random-library studies, and the paper does not test it.
- Both ends of his range (176 and 256 bits) are beyond the blind-jump limit
  of about 133 bits, so the conclusions drawn from his figure in
  `machine.py` do not depend on which end is used.
- Taylor 2001, as Axe describes it, searched only sequences keeping the
  natural pattern and all active-site residues. If so, its "1 in 1e24" is
  not a fraction of random sequences. Taylor is still unread.

**Published criticism.** Not re-checked in this step. Earlier notes mark
the method as disputed (Hunt 2007, a web essay). Those criticisms should be
set against the paper's own text now that it has been read.

## Axe 2004: published criticism checked against the paper (2026-12-14)

### What was read

| Source | Kind | How much read |
|---|---|---|
| Hunt 2007, "Axe (2004) and the evolution of enzyme function", Panda's Thumb | web essay, not peer reviewed; critic | whole text via fetch agent; figures not seen |
| Miller 2019, "A Dentist in the Sahara", Science and Culture Today | advocacy article; defender | whole text via fetch agent |
| Miller & Luskin 2023, "Defending Douglas Axe on the Rarity of Protein Folds", same site | advocacy article; defender | whole text via fetch agent |
| Peaceful Science forum thread 4711 (2019) | forum; critics | whole thread via fetch agent |

I found no peer-reviewed paper written to rebut Axe 2004, and no written
reply by Axe to Hunt (a piece titled "Correcting Four Misconceptions"
is referred to elsewhere but my search did not find it). Hunt says Axe
"graciously helped me with early drafts".

### Hunt's points against the paper's own words

1. **Weakened starting protein.** Hunt: Axe "deliberately identified and
   chose for study a temperature sensitive variant ... that would be
   exquisitely sensitive to mutation". Accurate as a description; the
   paper says so itself and gives the reason: a natural protein buffers
   damage, so variants "scored active may actually carry significant
   structural disruption"; a reference with "virtually no capacity to
   buffer" forces the randomised region to stay as good as it was. The
   disagreement is over meaning. Hunt: the result describes "the
   apparent isolation of the low-activity variant", not a normal
   enzyme. Axe: it estimates what is "just sufficiently favourable to
   support low-level enzyme function". My reading: Axe's rationale is
   coherent for the question he asks (a sequence that only just works
   has no spare stability anywhere), so this criticism alone does not
   overturn the per-position figure.
2. **Low-level function not assessed.** Hunt: the design "would preclude
   a proper assessment of the constraints governing low-level
   function". The paper agrees it excludes weaker activity on purpose,
   and says why: its threshold is set "at a level that seems to require
   a working active site", and activity below that may not mark a
   native-like mechanism. Axe states both possibilities himself
   (Figure 9): if weak activities can be improved step by step to the
   real enzyme ("global ascent") his threshold gives "a considerable
   underestimate"; if not ("local ascent") a lower threshold gives "a
   considerable overestimate". He calls his choice "a reasonable
   hypothesis". So critic and author agree on where the question lies;
   neither has data that settles it.
3. **One enzyme family.** Hunt: unrelated beta-lactamase families are
   not counted, and results are "tied to a single family". The paper's
   1e-77 does include an allowance for other folds (the 1e-3 factor),
   but that factor is an assumption, not a measurement.
4. **Range of estimates.** Hunt: literature spans 1e-10 to 1e-63 and
   Axe "does not extend or narrow the range"; scaled to similar size
   Axe's figure is about 1e-59. The low-rarity end (1e-10 to 1e-15) is
   from experiments selecting any binding or weak activity from random
   libraries; the high-rarity end is from mutating existing folds. The
   two ends measure different things, which is point 2 again.
5. **What the paper claims.** Hunt does not say the paper is wrong in
   its measurements; he says the use made of it is "exaggerated". The
   paper itself calls its figure tentative.

Hunt's description of the arithmetic (0.38^153 = 1e-64; 1e-33 signature
factor; 1e-97 for the fold) matches the paper. He does not discuss how
1e-77 is built.

### Other claims, not verified

- Forum (J. Mercer, no source given): beta-lactamase activity can be
  found by "screening less than 10^8 clones" of an unselected antibody
  library. No citation; not used.
- Miller 2019: Tokuriki & Tawfik (Nature, cited without year) show a
  protein is disabled once under 10% of its sequence has changed at
  random; forum critics reply that this is what happens without
  purifying selection and does not bear on rarity. Paper not read.
- Miller & Luskin 2023: Tian & Best 2017 put ten protein domains at
  1e-24 to 1e-126 by a different method (statistics of natural
  families). If accurate this is an independent estimate in the same
  range as Axe. Not read; worth reading next.
- Same article concedes "some proteins are easier to evolve than
  others" and that chorismate mutase (Taylor 2001) is much less rare.

### Where this leaves the Axe figure

- The measurements (four pass rates) are not disputed by anyone I read.
- The extrapolation to 1e-77 rests on three things no critic or
  defender has measured: independence across positions (0.38^153), the
  theoretical 1e-10 factor, and the assumed 1e-3.
- The decisive open question is the one Axe names: whether crude
  activity below his threshold can be improved by selection into a
  folded enzyme. Unchanged from the earlier note.

### Tian & Best 2017 (independent estimate; ~34% read verbatim)

Biophys J 113:1719 (PMC5647607). Read: abstract, introduction, methods,
Table 1, part of Results. Not read: rest of Results, conclusions,
references, supplement. Peer reviewed; authors are not design
proponents and do not mention Axe in the part read.

Method: a statistical model fitted to alignments of natural members of
each family, calibrated against measured stabilities, then used to
count how many sequences would fold to that structure. Not a
laboratory measurement.

Table 1 (fraction of all sequences of that length that fold to the
structure):

| Domain | Length | Fraction | Bits |
|---|---|---|---|
| WW | 35 | 2.9e-24 | 78 |
| Villin | 35 | 4.7e-33 | 108 |
| Titin I27 | 89 | 3.2e-38 | 125 |
| TNfn3 | 90 | 6.9e-39 | 127 |
| PDZ | 94 | 5.8e-50 | 164 |
| NTL9 | 56 | 4.4e-54 | 177 |
| IM7 | 87 | 1.1e-86 | 286 |
| IFABP | 131 | 1.1e-111 | 369 |
| alpha-LA | 123 | 1.0e-121 | 402 |
| OmpA | 171 | 2.6e-126 | 417 |

(Bits are my arithmetic.) Against the 130-133 bit blind-jump limit:
four of ten fall under it, six exceed it. The defenders' statement
"seven of ten below 1e-38" is accurate for their threshold.

Authors' words: the number of foldable sequences is "extremely large,
exceeding the Avogadro constant", while the fraction "is an extremely
tiny number and is strongly anti-correlated with the protein length".
They frame it as a trade-off in evolution, not as a barrier.

Cautions:
- Counts sequences for one given fold, so it corresponds to Axe's
  fold-specific figure (1e-97), not to "any working protein".
- Fitted to natural families ("parameterized using a limited set of
  sequences compared with the total number of sequences that can
  fold"), so sequences that fold the same way but look unlike the
  family may be missed; direction of that error is toward overstating
  rarity. My inference, not the authors' statement.
- The text and Table 1 disagree for the WW domain (text 4.5e-22; table
  2.9e-24). Both as printed.
- False-positive rate for WW 31%; authors call the results
  order-of-magnitude.
- Not entered in threshold.ESTIMATES until the rest is read.
## The open question tested: can a crude starting point be improved into a natural-grade protein? (2026-12-14)

Axe's Figure 9 poses the question: if weak activities can be improved
step by step into the real thing, his figure understates how common
function is; if they stall, it does not. Three experimental lines bear
on it. All three were found by me, not named by Axe or his critics.

### Hayashi et al. 2006, PLoS ONE 1:e96 (main text read in full)

Yomo's group, Osaka; open access (PMC1762315); peer reviewed; not
design proponents. This is the most direct test I have found.

- Start: a virus (phage fd) with one necessary 139-residue domain
  replaced by a single arbitrary random sequence. Barely infective:
  "the infectivity of fd-RP was comparable to that of the deletion
  mutant phage lacking the D2 domain".
- Method: 20 generations of random substitution and selection, with
  the number of mutants tried per generation raised from 10 to 1e6
  whenever progress stalled.
- Result: infectivity rose 1.7e4-fold, but remained far below the
  natural domain: "Before reaching a level comparable to that of
  wild-type phage, the fitness must increase by 7.6". On their scale
  that is a further factor of about 2,000.
- Their reading of the shape: smooth and easy to climb for the first
  40% of the way up, rugged above that. "it is possible for most random
  or primordial sequences to evolve with relative ease up to the middle
  region of the fitness landscape by adaptive walking with only single
  substitutions."
- The stopping point: "In practice, the maximum library size that can
  be prepared is about 10^13. Even with a huge library size, adaptive
  walking could increase the fitness ... up to only 0.55." The final
  clone reached 0.52.
- Their extrapolation to the natural level: "we estimated that adaptive
  walking requires a library size of 10^70 with 35 substitutions to
  reach comparable fitness. Such a huge search is impractical and
  implies that evolution of the wild-type phage must have involved not
  only random substitutions but also other mechanisms, such as
  homologous recombination."
- They did not approach the natural sequence: "No convergence to the
  wild-type D2 domain was detected", and they conclude the walk climbed
  "a different mountain".

Bearing on Axe: this is experimental support for BOTH halves of his
Figure 9. Improvement from a random start is real and easy at first
(against the view that random sequences are stranded), and it halts
well short of a natural domain under substitution alone (against the
view that a low threshold can be improved indefinitely). 1e70 is far
past both the 1e13 laboratory limit and the ~1e40 cells-ever limit,
though it is an extrapolation from a fitted model, not a measurement,
and it is for substitutions only: the authors themselves name
recombination as the missing mechanism.

Cautions I note: fitness here is infectivity of a virus, not enzyme
catalysis; n-k model parameters are fitted, with k estimated at 18-24;
"relative fitness" is defined within their own fitted landscape, so
0.52 does not translate directly into bits.

### Seelig & Szostak 2007 + Chao et al. 2013 (the same enzyme, before and after)

Chao et al. 2013, Nat Chem Biol 9:81 (PMC3552148; ~60% read verbatim,
rate constants and round count not seen). Peer reviewed; not design
proponents.

- The enzyme is "ligase 10C", descended from the 2007 selection already
  in this file: a natural two-zinc-finger domain with two loops
  randomised, not a random library.
- What the structure showed: "revealed that the evolved ligase lost the
  original zinc finger scaffold, adopting an entirely novel structure",
  with "two well-defined regions" but "the large loop encompassing
  residues 36-48 was completely unstructured", and overall
  "substantially fewer secondary structure elements such as alpha-
  helices and beta-strands" than a natural enzyme. Without zinc it is a
  molten globule.
- Their conclusion: "a primordial fold with suitable flexibility is
  sufficient to carry out enzymatic function", and the structure "can
  therefore be considered an early or primordial catalytic fold".
- On the next step, they state a prospect and not a result: "Further
  evolution of this enzyme in vitro or inside a cell will explore if
  incremental mutations lead to structural and dynamic properties more
  similar to natural enzymes." As of this paper that experiment had not
  been done. I have not checked for later work.
- A trade-off they name: flexibility "reduces overall protein
  stability; a trade-off which enzymes must balance during evolution."

Bearing on Axe: this is a real catalyst (reported elsewhere as over
2e6-fold acceleration) that is NOT a well-packed fold. It therefore
counts against treating "a working active site" as proof of native-like
tertiary structure, which is the assumption Axe uses to set his
threshold. It does not show that such a catalyst can become a natural
enzyme; the authors list that as future work.

### Hecht's group: Syn-IF to Syn-F4 (Kurihara et al. 2023, PNAS; passages read)

PMC10515146, open access; peer reviewed; not design proponents.

- Lineage: a designed binary-patterned library (not random) gave
  Syn-IF, a promiscuous protein that rescued several knockout strains.
  Random mutagenesis and selection for faster rescue gave Syn-F4, which
  rescued the Fes knockout much faster and lost the unrelated activity:
  a specialist evolved from a generalist.
- Rate: kcat 0.60 per hour, "~1,000-fold slower than that of a natural
  Fes enzyme".
- Structure: a dimeric four-helix bundle, "completely different from
  the structures of the naturally evolved Fes". No serine anywhere in
  the sequence; it uses water as the nucleophile instead of the natural
  serine-histidine-aspartate triad.

Bearing on Axe: improvement from crude to useful happened, and the
result is a definite folded structure, but it stopped 1,000-fold short
of the natural enzyme and reached a different mechanism. The starting
library was designed, so this says nothing about how common such
sequences are in random sequence.

### What these three together say

- Improvement from a crude start is real and repeatable. Nobody should
  claim a weakly functional sequence is stranded.
- In all three cases improvement stopped well short of the natural
  protein: 2,000-fold short of a natural domain (Hayashi), 1,000-fold
  short of a natural enzyme (Hecht), and without a natural-grade fold
  (Seelig/Chao).
- Only Hayashi 2006 estimates what reaching the natural level would
  need, and gets 1e70 by substitution alone, which exceeds every
  resource limit we use; the authors read that as evidence that
  recombination, not that evolution fails.
- None of these experiments is the clean test. That test would start
  from activity below Axe's threshold in the SAME system he used and
  ask whether selection can raise it above the threshold. I have not
  found such an experiment.

### Effect on the project's numbers

None yet. Nothing is added to threshold.ESTIMATES: these are not
estimates of how rare functional sequences are. The 1e70 figure is the
one candidate for later use and would need the fitted model checked
first.
### Update: the Seelig ligase WAS evolved further, twice (2026-12-14)

The 2013 structure paper named further evolution as future work. It had
in fact already been done once, and was done again later. Both papers
are open access and were read from the publisher's own full text.

**Step 1: more selection (Morelli, Haugner & Seelig 2014, PLoS ONE
9:e112028, PMC4230948; read in full).** The output library of the 2007
room-temperature selection was put through five more rounds of
selection, this time at 65 C.

- Result, ligase 10C: melting temperature 72 C, "which was 35 degrees
  higher than the T m of ligase #6 (37 C), and 24 degrees higher than
  the T m of ligase #7 (48 C)". The authors note that engineered
  improvements are "commonly between 2 to 15 degrees" and call this
  comparable to "record-setting stabilizations".
- Activity also rose: k_obs 0.165/h against 0.0174/h and 0.0207/h for
  its two closest relatives, "an 8 to 10-fold increased activity ...
  even at 23 C". They call the activity gain "an added benefit", since
  they selected for heat tolerance, not speed.
- Cause: the sequence differences "were found in or near the structured
  region responsible for zinc coordination", including a 13-residue
  deletion that lets the two ends of the protein touch.
- Still not a natural-type fold: "the three-dimensional structure of
  ligase 10C recently solved by NMR revealed that alpha-helices and
  beta-strand regions are essentially absent in ligase 10C".

**Step 2: domain fusion (Tong, Kanwar, Morrone & Seelig 2022, Nucleic
Acids Res 50:11175, PMC9638898; read in full).** Natural nucleic-acid
binding domains were fused to one or both ends of ligase 10C.

- Best result: "ligase en-10C-R 4 had a k obs of 10.3 +/- 0.6 h^-1 ...
  corresponding to a 12- and 9-fold improvement in rate compared to
  ligase 10C with a k obs 0.83 +/- 0.04 h^-1".
- Against natural enzymes: "The catalytic efficiency (k cat / K M) of
  the majority of enzymes in nature ranges between 10^3 and 10^6 M^-1
  s^-1 ... en-10C-R 4 with a k cat / K M of 397 +/- 159 M^-1s^-1, which
  is just below this range by only 3-fold."
- Not everything helped: "The effect of the fused domains on catalytic
  activity varied greatly, yielding severalfold increases but also
  reductions caused by domains that previously enhanced nucleic acid
  binding in other protein engineering projects."
- Their claim: "an artificial, primordial-like enzyme can be optimized
  through domain fusion", suggesting "domain fusion likely has played an
  important role already in early protein evolution."

**What this does to the open question.** It weakens the "improvement
stalls" reading considerably, and I had leaned that way in the previous
note. A catalyst whose structure lacks regular secondary structure was
improved to within a factor of three of the ordinary range of natural
enzyme efficiency. That is the closest thing I have found to an answer,
and it points the other way from where Axe's threshold argument leads.

Qualifications that are real and that I checked:

- Step 2 was not selection. Natural domains were chosen deliberately and
  attached by hand; the gain came from borrowing parts that already
  work, not from search. Whether a blind process would find the same
  fusions is untested. Note, though, that the mechanism they are
  imitating (recombination of existing domains) is exactly the one
  Hayashi 2006 names as the missing ingredient for closing its own gap,
  so the two papers agree on what matters and neither measures how
  often it succeeds.
- The comparison is to k_cat/K_M, not to the same substrate. No natural
  enzyme is known for this reaction, so "within 3-fold of the natural
  range" compares a specialist at its own reaction to a general
  distribution of other enzymes at theirs.
- The fold is still not a natural-type fold, so Axe's narrower claim,
  that this particular class of tightly packed structures is rare, is
  untouched. What is undercut is the step in his reasoning that treats
  a working active site as evidence of a native-like fold.
- The starting library was a natural zinc-finger domain with two loops
  randomised, so nothing here says how often such catalysts occur in
  random sequence.

## Blind selection over domain fusions: what has actually been measured (2026-12-14)

Opened because the Tong 2022 result (ARRIVAL_AUDIT, above) got its last
12-fold gain from a *hand-designed* fusion, and because Hayashi 2006
names recombination as the mechanism its own 1e70 gap would need. The
question logged in TRACKING.md was: has anyone run blind selection, not
design, over domain fusions, and how often does joining parts help?

Answer: yes, three times, with real numbers. All three join parts that
already work. None joins random sequence to random sequence.

### Sources and how much of each was read

| Source | Read |
|---|---|
| Ostermeier, Nixon, Shim & Benkovic 1999, PNAS 96:3562 | ~68% verbatim via fetch agent (39,944 of 58,354 chars; abstract, methods, results, both tables) |
| Nadler, Morgan, Flamholz, Kortemme & Savage 2016, Nat Commun 7:12266 (PMC4974565) | full text, Europe PMC XML |
| Coyote-Maestas et al. 2021, Nat Commun 12:7114 (PMC8654947) | full text, Europe PMC XML |
| Ostermeier, Shim & Benkovic 1999, Nat Biotechnol 17:1205 (the ITCHY hybrid paper proper) | NOT READ. Lab PDF returns HTTP 403; journal is subscription. Numbers from a search summary only, so not used here. |

### 1. Random bisection: 0.67% of cut points work

Ostermeier 1999 (PNAS) cut the E. coli enzyme PurN at every position by
exonuclease digestion and asked which two-fragment pairs still work as a
heterodimer in a cell that needs the activity to live. Not design: every
cut point, selection does the choosing.

- Library "105-106 transformants" (i.e. 1e5-1e6 as printed in the PDF text).
- Library A: "the frequency of functional heterodimers and recombination
  were 0.67% and <0.04%, respectively."
- Best pieces retain real activity: "Based on k_cat/K_m (GAR), the
  heterodimers A46 and B13 have 5-10% of the activity of wild-type
  monomer PurN."
- Where the survivors cut: "Cut-points generally were found near the
  surface of the protein and tended to cluster within loops." And a hard
  constraint: "no heterodimers were discovered that result from a
  complete break in an alpha-helix or beta-sheet."

**My arithmetic, not theirs:** 0.67% is 7.2 bits. Finding a working place
to split a folded enzyme costs about seven bits of search.

### 2. Random insertion: ~3% of sites give a working sensor

Nadler 2016 used a transposon to drop circularly permuted GFP into every
position of maltose-binding protein, then sorted cells by fluorescence.
Again blind: the transposon picks the site, not the experimenter.

- "In all, 210 (of 370 possible) productive insertions were detected in
  the final library."
- "Two 96-well plates were screened from each library, and twelve unique
  cpGFP insertion sites were found to have marked activity".
- The good ones were good: dF/F of 2.4, 1.6 and 2.5 against 0.5 for "the
  best-reported MBP-cpGFP biosensor" built by hand. Blind beat design.
- Transfer failed, though: MBP and TMBP are 28% identical, yet
  "functional insertion sites for each protein did not overlap
  substantially". The permissive sites are not a property of the fold.

**My arithmetic:** 12 of 370 possible sites is 3.2%, i.e. 5.0 bits. 12 of
the ~192 clones actually screened is 6.3%, i.e. 4.0 bits. The true figure
is between, since the screen did not cover every site (site 170 was
missed by screening but caught by sequencing, and worked when built).

### 3. 300,000 fusions at once, and a match to genome history

Coyote-Maestas 2021 inserted 759 donor motifs at all 435 positions of the
potassium channel Kir2.1: "over 300,000 variants", scored by whether the
channel still reaches the cell surface.

- The pattern: "Most (~65%) productive short peptide insertions are found
  in the middle of Kir2.1, whereas 72% of productive promiscuous domain
  insertions occur at either N- or C-termini."
- The part worth staring at: "Interestingly, this number is very close to
  the reported number of evolutionary domain gains at protein termini in
  the human genome (~71%)."

A purely biophysical tolerance measurement, made with no reference to
genomes, reproduces the positional bias of actual domain gains in the
human genome to within one percentage point. Two independent ways of
asking where domains can be added give the same answer.

### What this does and does not settle

Three things I checked rather than assumed.

**It is an upper bound, not a success rate.** The authors say so
themselves: folding and trafficking "are only two among likely many other
properties (e.g., ion conductance) that are under selection pressure...
However, they are absolutely required and therefore represent a hard
constraint". A variant that folds may still do nothing. So the measured
tolerance is a ceiling on how often recombination is useful.

**The 71%/72% match is weaker than it first looks.** The human-genome
figure comes from their reference 67, which I have not read. And the
genomic bias has a known non-biophysical cause they name: "Genomic events
(recombination, retroposition) that result in a domain insertion into the
middle of a protein are rare." Two causes pointing the same way means the
agreement cannot be scored entirely to biophysics. Their own argument for
separating them is that the lab experiment is not subject to the genomic
constraint, which is fair but does not disentangle the numbers.

**None of this touches where the parts came from.** Every donor and every
recipient in all three experiments is a natural, already-folding domain.
Nobody has fused random sequence to random sequence and counted. That
experiment does not appear to exist.

### The number this puts in the project's hands

Combining parts that already work is cheap: 7.2 bits to find a viable
split, roughly 5 bits to find a viable insertion site. Single digits.
Against the 130-133 bit blind-jump ceiling, recombination of working
parts is nearly free.

That cuts both ways and should be stated both ways.

- Against the rarity argument as a barrier to *assembly*: if you have
  working domains, you do not need a large search to combine them. The
  Tong 2022 hand-designed fusion is not doing something a blind process
  could not have found; 1 in 150 to 1 in 30 is within reach of any
  population.
- For the arrival argument: the entire cost sits in the parts, not the
  joining. Nothing measured here produces a domain. Each experiment
  starts with folded, functional protein and asks only how it may be
  rearranged. So these numbers cannot be subtracted from Axe's threshold,
  Tian & Best's figures, or the Hayashi 1e70 gap. They apply to a
  different step.

This is the sharpest form of the project's standing objection I have
found so far, because here the concession is specific: the recombination
step is measured, blind, and cheap, and it still leaves the arrival of
the first domain entirely unaddressed.

**Effect on the project's numbers:** none directly; no estimate in
threshold.ESTIMATES or prebiotic.py changes. But 7.2 and 5.0 bits are the
first measured figures for the recombination step and should be recorded
as such if that step is ever modelled.

**Open:** reference 67 of Coyote-Maestas (source of the ~71% genomic
figure) not read. Ostermeier's Nat Biotechnol ITCHY paper not read (403 /
paywall), so the one experiment that fused two *different* genes at
random crossover points is still unchecked. No experiment fusing random
sequence to random sequence found.
