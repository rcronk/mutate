# Bit rate: how wide is the selection pipe?

The argument under test, stated by the repository's author: selection acts only
through who reproduces, which is a tiny amount of information per generation, so
it cannot have written the information in a genome. This package turns that into
numbers instead of arguing about it.

## Honesty rules (committed with the first result)

1. **The landscape is the easiest possible one**: every correct site is rewarded
   on its own. The measured rate is therefore an upper limit on the pipe. A wide
   pipe here does not show real landscapes can be climbed; a narrow pipe here
   would be decisive, because nothing easier exists.
2. **The engine is checked against the breeder's equation** (R = i x sigma)
   before its rates are trusted.
3. **Both published positions on the rate are shown**, Worden's and MacKay's,
   and the budget does not pick one.
4. **Every real-world input is named and sourced or flagged as an assumption**
   in budget.py.

## Result 1: the rate (experiment.py)

Bits are functional information, I = -log2(fraction of sequences this good), so
a fully specified 1000-site genome holds 1000 bits. N = 1000, 1000 sites.

| survive | one choice is worth | asexual peak bits/gen | sexual peak bits/gen |
|---------|---------------------|-----------------------|----------------------|
| 90%     | 0.15 bits           | 0.25 to 0.28          | 3.3 to 5.0           |
| 50%     | 1.00 bits           | 1.2 to 1.3            | 16 to 19             |
| 10%     | 3.32 bits           | 2.7 to 3.1            | 34 to 36             |

- **Without recombination the pipe really is narrow**: about one selection
  choice per generation, whatever the genome size (0.95, 1.31, 1.31 bits at 250,
  1000, 4000 sites). This is Worden's speed limit, reproduced.
- **With recombination it is far wider and grows with genome size** (7, 16, 34
  bits at 250, 1000, 4000 sites: about half the square root of the site count).
  This is MacKay's result, reproduced.
- **The wide pipe depends on additive fitness**, each site rewarded
  independently. Worden's 2022 postscript makes exactly this objection. So the
  rate question reduces to the gradient question that kaxis/ asks.

## Result 2: what can be held against mutation

Mutation destroys information; selection has to pay to keep it. Bits held at
balance, out of the sites available, keeping the best half:

| sites | mutations per genome | asexual holds | sexual holds |
|-------|----------------------|---------------|--------------|
| 1000  | 1                    | 773           | 981          |
| 1000  | 5                    | 172           | 712          |
| 4000  | 5                    | 694           | 3569         |

An asexual population under five mutations per genome per generation holds under
a fifth of what its genome could carry. The entropy intuition is correct for
that regime: information is capped by mutation load, and recombination is what
lifts the cap.

## Result 3: the budget (budget.py)

Deliverable bits divided by required bits; above 1 the pipe is wide enough.

| scenario                                  | Worden rate | MacKay rate |
|-------------------------------------------|-------------|-------------|
| bacterium, one generation a day           | 138,000     | n/a         |
| bacterium, one generation per 100 days    | 1,380       | n/a         |
| human lineage since the chimpanzee split  | 0.085       | 105         |

Bacterial genomes fit with three to five orders of magnitude to spare even at
the narrow rate. The human-lineage row is tight at Worden's rate: selection
could have placed under a tenth of the constrained sites that differ. That is
consistent with most of those differences being neutral, or with recombination
widening the pipe; this package cannot tell which.

## Result 4: the luck budget (luck.py)

Before anything reproduces, the pipe is closed and information can arrive only
by random trial, which yields log2(trials) bits. With every input stated as an
assumption (water volume, polymer concentration, turnover, years):

| scenario | trials | bits by luck | longest fully specified RNA |
|----------|--------|--------------|-----------------------------|
| modest   | 8e40   | 136          | 68 nucleotides              |
| generous | 1.5e50 | 167          | 83 nucleotides              |

One simple binder (37 bits, Keefe and Szostak) fits easily. Laboratory RNA
polymerase ribozymes are 150 to 300 nucleotides and do not yet copy themselves;
their true functional information is below 2 bits per nucleotide by an unknown
amount. So whether a first replicator fits inside 136 to 167 bits is not known.
This is the unclosed gap in the standard account, stated as a number.

## Result 5: the blind-jump threshold (threshold.py)

Where selection gives no partial credit, only blind trial is left, and it is
capped by the 1e39 to 1e40 cells that have ever lived (Crockford et al. 2023):
about 130 bits, or a rarity of 1 in 1e40, for a single jump.

| estimate of protein rarity | rarity | bits | blind finds in 1e40 tries |
|----------------------------|--------|------|---------------------------|
| Keefe and Szostak 2001     | 1e-11  | 37   | 1e29                      |
| Durston 2007, ankyrin      | 1e-14  | 46   | 1e26                      |
| Taylor 2001                | 1e-23  | 76   | 1e17                      |
| Reidhaar-Olson, Sauer 1990 | 1e-63  | 209  | 1e-23                     |
| Axe 2004                   | 1e-77  | 256  | 1e-37                     |
| Tian and Best 2017, low    | 1e-24  | 80   | 1e16                      |
| Tian and Best 2017, high   | 1e-126 | 419  | 1e-86                     |

The measured estimates differ by 66 orders of magnitude (115 with the computed
Tian and Best range) and straddle the threshold. Reidhaar-Olson and Sauer is
quoted via Hunt 2007, and Tian and Best via Miller and Luskin 2023. If
Axe's figure holds for new protein families, blind trial cannot supply even
one, and a path through working intermediates or a designer is required. If
the others hold, it can. Each figure measures something different, and each is
disputed; see threshold.py.

## Result 6: the loss term (decay.py)

`prebiotic.py` counts chains made and never asks how long one lasts. Totani's
model has no loss term, and the measured extrapolation built on top of it has
none either. This is the other half of the balance: a chain is built one bond
at a time, and every bond already built is exposed for the whole time the rest
is being built.

Two measured reactions destroy a 3',5' linkage, not one. Lönnberg's 2018
review (Beilstein J. Org. Chem. 14:1977, read here in full) states that at
pH 6-8 the predominant buffer-independent reactions are "pH-independent
isomerization to 2',5'-bonds" and "hydroxide-ion-catalyzed transesterification",
and that under neutral conditions these are "approximately as fast". Only
cleavage shortens the chain; isomerization leaves the length alone and
converts the backbone to the linkage the ribozyme abundance was not measured
for. The rate anchor is the same review's "The half-life at pH 6-7 and 25 °C
is around 10 years", a round figure citing Kaukinen et al. 2002 and
Linjalahti and Mikkola 2007.

The pH law is what turns this into a vise. Cleavage "turns
hydroxide-ion-catalyzed already at pH 5", so it rises tenfold per pH unit —
and the experiments that make the longest chains are run alkaline. Caimi et
al. used "KOH to pH 10-11".

| pH | one linkage | 45-mer intact | length ceiling | to reach 45 |
|----|-------------|---------------|----------------|-------------|
| 6.0  | 3320 d | 75.5 d  | 98.4 | clears it |
| 7.0  | 1826 d | 41.5 d  | 73.1 | clears it |
| 8.0  | 332 d  | 7.5 d   | 31.5 | 2x short |
| 8.5  | 112 d  | 2.5 d   | 18.5 | 6x short |
| 9.0  | 36 d   | 0.82 d  | 10.7 | 19x short |
| 10.0 | 3.6 d  | 0.083 d | 3.8  | 188x short |
| 11.0 | 0.4 d  | 0.008 d | 1.6  | 1879x short |

The ceiling is the length at which a growing chain expects to have lost one
linkage, at the growth rate Caimi et al. imply (10-mers after ten days of
daily wetting, so about a letter a day). It is a typical ceiling, not a wall:
rarer chains run past it, which is why a 0.1%-by-mass tail can sit above it.

**At the pH where chains demonstrably grow, the ceiling is about four letters
and reaching 45 would need a letter every eight minutes, 188 times faster than
was measured. At the pH where the ceiling clears 45, no experiment in
data/rna_polymerization.csv grows chains at all.** The hydroxide that forms
the bonds breaks them, by the same power of ten, and the two published numbers
come from opposite ends of that trade.

Going acidic does not escape it. Isomerization is pH-independent, so it floors
the total loss rate at about half its neutral value however far the pH falls.
Only one of the two channels can be turned down.

One independent check: the model predicts a 112-day half-life for a single
linkage at pH 8.5, inside the 2-to-400-day range Kaukinen et al. measured for
individual linkages in dodecamers at pH 8.5 and 35 °C, and slow, as a
ten-degree gap implies. Those figures were relayed under a quotation cap and
that paper's rate table is an image never seen here, so it is a sanity check,
not a validation.

### What this result does not show

- **The race against the measured ribozyme does not go the argument's way.**
  Gianni et al.'s 45-mer needs 72 days to reach 0.2% yield at -7 °C; a 45-mer
  at pH 7 and 25 °C stays intact about 42 days, so freezing need only slow
  loss by 1.7-fold for the molecule to outlast its own reaction. Freezing
  probably clears that. The calculation is printed rather than dropped.
- **The standing-crop correction is large but conditional.** Counting
  cumulatively over 0.5 billion years overstates the number of intact 45-mers
  present at one moment by about 4e9. That bites only where two molecules must
  coexist — a copier and its template. Where one chain arising at any time is
  enough, the cumulative count is the right one.
- **Temperature is not modelled.** No measured Arrhenius activation energy for
  cleavage of an oligoribonucleotide linkage was found; what search returned
  were activation free energies from simulation, a different quantity. Every
  figure is at 25 °C, the temperature of the anchor.
- **It is not a proof of impossibility.** The anchor carries a tenfold
  uncertainty from its own quoted pH range and sequences spread another
  hundredfold. Drying must suppress hydrolysis during the dry phase by some
  factor nobody here has measured; Higgs 2016 argues cycling "can never do
  better than" the equilibrium limit, which is an argument, not a measurement.

What it does establish is that the loss term is not negligible at the
conditions the experiments use, and that leaving it out — as every chain-supply
figure in `prebiotic.py` does — is an assumption with a direction.

Run: `python -m bitrate.decay`. Tests: `python -m unittest discover -s bitrate -t .`

## Result 7: the reactive fraction (reactive.py)

`prebiotic.py` reproduces Totani's trial count and `decay.py` adds the loss
term he omitted. This asks what neither does: of the water where these trials
are supposed to happen, how much is in the state the chemistry requires, and
for how much of the time?

**The common objection is wrong, and worth retiring.** Totani does not count
every drop on the planet. He restricts the venue explicitly — nucleobases
"are deposited into warm little ponds which cover a fraction of 10⁻⁶ on the
Earth surface", one metre deep, about 510 km² of pond on the whole planet. He
also destroys the feedstock on schedule: "These nucleobases survive for 1 yr,
i.e., a seasonal cycle before they are destroyed by UV radiation or seepage."
That accounting is sound.

**Where it breaks is concentration.** The quantity his formula needs is "the
number of activated monomers participating in a cycle of polymerization on a
planet". The quantity he derives is the number of nucleobases delivered into
ponds. Nothing connects the two.

| supply | nucleobases | concentration | below lab | dried coverage |
|---|---|---|---|---|
| meteorite, low | 1e20 | 3.3e-16 M | 1.5e14x | 2e-7 layers |
| **baseline** | **1e25** | **3.3e-11 M** | **1.5e9x** | **0.02 layers** |
| Earth-made | 1e27 | 3.3e-9 M | 1.5e7x | 2.0 layers |
| upper limit | 7e37 | 2.3e2 M | — | 1e11 layers |

Ten to the twenty-five nucleobases in 510 km² of metre-deep pond is **33
picomolar** — about 4 kg of material in 510 billion litres, and 1.5 billion
times below the 50 mM at which Caimi et al. ran the experiment whose chain
lengths `prebiotic.py` extrapolates.

Drying cannot close it. Reaching 50 mM by evaporation needs a 1.5e9-fold
volume reduction: one metre of water down to 0.65 nm, a film about **2.3 water
molecules thick** — a damp surface, not a solution. And that is the same fact
as the coverage column, because at that thickness the nucleotides present
cover only **2% of the pond floor**: mostly isolated molecules, the one
arrangement in which they cannot react with each other. (The module tests that
these two routes to the same number agree.)

**So the material is either too dilute or too sparse.** Drying moves it from
one to the other without passing through the laboratory's condition. Only the
Earth-made figure of 1e27 reaches monolayer coverage.

### The parameter that carries the result

The production rate is `N_m · p_r^l / l!`, and `p_r` — "the reaction
probability with a monomer up to the time t" — has "The baseline value of p_r
is set to unity in the following analysis."

| p_r | cost at length 45 | in bits |
|---|---|---|
| 1.00 | 1 | 0 |
| 0.90 | 115 | 6.8 |
| 0.50 | 3.5e13 | 45.0 |
| 0.10 | 1e45 | 149.5 |

His own grounds for unity are conditional twice over: "At the **saturated
clay-phase** monomer concentration, the reaction rate is κ ~ 1 h⁻¹", and the
needed concentration "may be achieved **at some points during a cycle**". The
model applies it to every monomer in every pond at all times. He states the
number can fall — "If activated monomers are lost earlier by some other
processes (e.g. hydrolysis), p_r would be smaller than unity" — and does not
estimate it.

### Four of six factors are set to one without measurement

| factor | measured? | basis |
|---|---|---|
| ponds, not all water | **yes**, 1e-6 | stated and used |
| feedstock renewed yearly | **yes** | stated and used |
| alkaline enough to react | **no** | no pH in the model; "negligible oligomerization at pH 6" |
| in the productive part of the cycle | **no** | "at some points during a cycle" |
| at a saturated patch | **no** | "the saturated clay-phase monomer concentration" |
| chain survives being built | **no** | no polymer hydrolysis; see `decay.py` |

The empty rows are the finding, not placeholders. The honest value of "how
much of a drying pond is at saturation" is that nobody read here has measured
it.

### Why nucleobases get imported from space

Asked because the import looks like it is doing hidden work. In the pond
scenario's own figures (Pearce et al. 2022), neither route reaches the
chemistry:

| route | peak adenine | duration |
|---|---|---|
| made on Earth, reducing atmosphere | 7.3 nM | >100 Myr |
| delivered by meteorite | 10.6 µM | days |
| weakest laboratory condition | 400 µM | — |

Import buys a factor of about 1,450 against a remaining shortfall of about 38,
and trades a supply lasting 100 million years for one lasting days. It
relocates the problem rather than solving it. Totani's own Earth-made estimate
(1e27) is *larger* than his meteorite estimate, so the model does not depend on
import; import is simply the branch with physical samples behind it.

### What this result does not show

- **The filters are not shown to be small.** Drying does not spread solutes
  evenly — rings, cracks and pores concentrate material locally, which is
  presumably what the scenario intends. An average of 2% of a monolayer does
  not prove no patch reaches saturation. It shows the model assumes the
  productive state everywhere and always, and that the burden of measuring it
  has not been discharged.
- **The monolayer figure is order-of-magnitude.** It takes a nucleotide to
  cover about 1 nm², which is an estimate, not a measurement.
- **A reducing atmosphere is contested, not excluded.** A search summary
  claiming HCN cannot form in a CO₂/N₂ atmosphere was checked and is too
  strong: a 2026 *Communications Chemistry* review lists formation by
  "lightning shock in CO₂- and N₂-dominated atmospheres" among other routes.
  That claim is not used.

Run: `python -m bitrate.reactive`. Tests: `python -m unittest discover -s bitrate -t .`

## What this does and does not show

- It does **not** support "the pipe is too narrow to have written a genome".
  On rate alone, bacterial-scale information fits easily.
- It **does** show two real limits: asexual lineages gain about one choice per
  generation, and mutation load caps what can be held.
- It says **nothing** about whether a climbable path to any particular machine
  exists. Rate is necessary, not sufficient.
- Before cells there is no rate to measure, and there `decay.py` finds the one
  limit a larger universe cannot answer: at the alkaline pH where RNA chains
  demonstrably grow, they come apart faster than the measured chemistry builds
  them. That is a ratio of two rates, not a probability, so more time and more
  planets do not move it.
- `reactive.py` adds the other half of that: the venue these trials are counted
  in is correctly restricted, but the material in it sits about a billion times
  below the concentration the chemistry needs, and four of the six factors in
  the trial count are set to one with no measurement behind them.

Full output: data/rate_and_budget.txt. Run: `python -m bitrate.experiment`,
`python -m bitrate.budget`. Tests: `python -m unittest discover -s bitrate -t .`
