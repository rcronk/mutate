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

## Result 6: the loss term (decay.py) — **partly retracted, see Result 10**

> **Retraction (2026-12-16).** The headline claim below — that at the alkaline
> pH where chains grow they come apart faster than they are built — assumed the
> chain is in water for the whole of its construction. Caimi et al. rehydrate
> for ten minutes per twenty-four-hour cycle. Charged correctly, their results
> are *consistent* with the rates in `decay.py` rather than contradicted by
> them, and growth is **not** blocked. The arithmetic below is unchanged and
> still correct for a chain in solution; its scope was wrong. `dryphase.py`
> works the correction and Result 10 states what survives.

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

## Result 8: the clock (clock.py)

Every wet-dry oligomerization experiment runs on a 24-hour cycle, explicitly as
an analogy to day and night on early Earth. The early Earth did not have a
24-hour day. This slice asks what it did have, and what that does to the
transplanted chemistry.

**Were there seasons?** Yes, and this was checked rather than assumed, because
`reactive.py` quotes Totani using a season as his destruction timescale. The
Moon-forming impact is dated to 4.52-4.36 Ga on a disputed range, so it precedes
the 4.0 Ga pond era on every proposed date. The high-obliquity branch, in which
the impact leaves Earth tipped past 61 degrees, resolves through the Laplace
Plane transition within about 114 Myr of the impact, so by 4.0 Ga either branch
is in the same place: obliquity somewhere near 10-15 degrees, rising toward
today's 23.4. **Totani's year-long cycle survives the question.** The year was
the same length in absolute time. What changed is the day.

**What the rock record says about the day:**

| record | Ma | day (h) | bounds | days/yr | a/a0 |
|---|---|---|---|---|---|
| Elatina-Reynella rhythmites | 620 | 21.9 | 21.5-22.3 | 400 | 0.965 |
| Hamersley banded iron | 2450 | - | - | - | 0.906 |
| Moodies Group tidal bundles | 3220 | 12.9 | 11.5-13.9 | 680 | 0.703 |

The oldest clock reading in rock is 780 Myr younger than the era the model is
about. **At 4.0 Ga there is no measurement of Earth's rotation rate at all.**

**The bracket that needs no tidal model.** Two facts bound it. Lunar recession
runs one way, so the day only lengthens, which caps the pond era at the oldest
measurement. And no body spins faster than it holds together, which for Earth's
own mass and radius is 84 minutes. That gives 1.41 to 13.9 hours with nothing
assumed, or 5.0 to 13.9 if the standard post-impact figure is granted. Every
value in the bracket is shorter than the 24 hours the experiments use.

**What that does to the protocol.** Caimi et al. are specific that the slowness
of their drying is what produced their result: "slow evaporation without any gas
flow (8 to 10 h, see Methods) significantly improved the yield and length
distribution of the oligomers." On the longest day the pond era can have had,
13.9 hours, daylight is about 7 hours.

| day (h) | light (h) | 8 h dry | 10 h dry | verdict |
|---|---|---|---|---|
| 24.0 | 12.0 | 0.67 | 0.83 | fits |
| 21.9 | 10.9 | 0.73 | 0.91 | fits |
| 12.9 | 6.5 | 1.24 | 1.55 | 1.2-1.6x too long |
| 10.0 | 5.0 | 1.60 | 2.00 | 1.6-2.0x too long |
| 5.0 | 2.5 | 3.20 | 4.00 | 3.2-4.0x too long |

This is **not** the claim that the material could not dry. It could dry faster,
and fast drying is precisely the condition Caimi measured and reported as worse.
The claim is narrower: the protocol that produced the published lengths needs
more hours of slow evaporation than the early-Earth day had to give.

**What the shorter day gives back**, reported because it goes the other way: at
12.9 hours there are 680 wet-dry cycles in a year instead of 365 (1.86x), and
if a letter is added per cycle rather than per hour the chain grows faster, which
raises `decay.length_ceiling` by 1.36x. Both are real and both are counted. A
ten per cent monomer loss over a 45-mer costs more than the whole clock
correction gives back, and the ceiling gift is conditional on the chemistry
counting cycles rather than hours, which Caimi's own evaporation result says it
does not.

Run: `python -m bitrate.clock`. 44 tests in `test_clock.py`.

## Result 9: the geometry (patches.py)

`reactive.py` reaches its result by drying one metre of pond into a uniform
0.65-nanometre film. That is a spherical cow, and a fair objection: real water
retreats into puddles, cracks and pores and leaves its solute piled unevenly.
This slice replaces the uniform film with the geometry the objection asks for.
The result is not the one the objection expects.

**Subdividing the pond changes nothing, exactly.** Concentration is intensive.
Split 5.1e11 litres of 33 picomolar solution into a thousand puddles or a
quadrillion and every puddle is still 33 picomolar. The shortfall of 1.5e9 is
invariant under every rearrangement of the water that conserves solute.

**Re-wetting a dry deposit changes nothing either.** Let the pond dry out
completely and a puddle of depth `d` form over a fraction `f` of the floor. It
holds `N*f` molecules in `f*A*d` of water, so `f` cancels:

    concentration = N / (A * d)

A puddle the size of a fingernail and one covering the whole pond reach exactly
the same concentration. **Puddle area is not the variable; only depth is.**

**What is left is a transport requirement.** Define the critical depth as the
depth at which a puddle on its own deposit is already at the target. For
Totani's baseline against Caimi's 50 mM it is 0.651 nm - the same number
`reactive.py` reaches by evaporation, which a test asserts to 12 places. Then
the sweep ratio a puddle must achieve against its own footprint is just
`depth / critical depth`:

| depth (m) | molarity | sweep needed | wet floor | wet area (m2) |
|---|---|---|---|---|
| 1e+00 | 3.26e-11 | 1.54e+09 | 6.51e-10 | 0.33 |
| 1e-02 | 3.26e-09 | 1.54e+07 | 6.51e-08 | 33 |
| 1e-03 | 3.26e-08 | 1.54e+06 | 6.51e-07 | 332 |
| 1e-04 | 3.26e-07 | 1.54e+05 | 6.51e-06 | 3,321 |
| 1e-06 | 3.26e-05 | 1.54e+03 | 6.51e-04 | 332,100 |
| 1e-08 | 3.26e-03 | 1.54e+01 | 6.51e-02 | 3.32e+07 |

A one-square-centimetre puddle a millimetre deep must collect, with no losses,
every nucleotide deposited on 154 square metres of pond floor. Equivalently: at
any instant **no more than one part in 1.5 million of the pond floor may be wet,
and all of the planet's pond feedstock must be in that part** - 332 square
metres out of 510 square kilometres.

**And transport has a clock.** The catchment radius for that puddle is 7 metres.
Molecular diffusion crosses 7 metres of water in about 1,030 years, using the
measured AMP diffusivity. A drying cycle is hours. So the sweep cannot be
diffusive; it needs water running across the floor, which is the filling phase
rather than the drying phase, and its solute delivery has not been measured.

**The one mechanism that genuinely works, and its price.** A terminal puddle:
water runs in, evaporates, and leaves its solute, as every evaporite on Earth
does. The puddle's own volume must pass through it once per factor of
concentration gained, so the area cancels again and the duty is
`depth * shortfall / evaporation rate`. A millimetre-deep puddle in a climate
evaporating 10 mm/day - hotter and drier than the Dead Sea - needs about
**420,000 years of uninterrupted inflow and evaporation** to reach 50 mM. A
one-micron film needs 420 years. Totani's own model destroys the feedstock
annually, and `decay.py` gives a 45-mer a half-life in days at that pH.

**The invariant underneath all of it.** Every geometry is the same equation in
different clothes: `concentration * depth = areal density * sweep`. The areal
density is fixed by how much material fell on the pond, so each mechanism is
only a way of buying sweep, and each has a currency. Subdivision buys none.
Re-wetting buys none. Diffusion buys it with centuries of travel. Bulk flow buys
it with a collection efficiency nobody has measured. Evaporation buys it with
geological time. **The shortfall does not shrink when the picture gets more
realistic. It changes units.**

Run: `python -m bitrate.patches`. 40 tests in `test_patches.py`.

## Result 10: the dry-phase suppression factor, and the retraction (dryphase.py)

This slice set out to put a number on how much the drying phase suppresses
hydrolysis, by inverting Caimi's own length-versus-pH data against `decay.py`.
It found the number, and on the way it overturned Result 6.

**What `decay.py` got wrong.** Every rate in it is a rate in water, and
`length_ceiling` charges the chain for the whole elapsed growth time. Caimi
state their water exposure exactly: "Samples were rehydrated every 24 h by
adding 20 µL of deionized water ... and allowed to equilibrate for 10 min". That
is **0.69% of the cycle**, not 100%. `decay.py` was billing the chains for
twenty-four hours of hydrolysis per cycle and they were paying for ten minutes.

**Corrected, the contradiction disappears.** With the real exposure, a Poisson
loss model gives an 8-mer at pH 11 a 2.5% chance of coming through ten cycles
intact, against the 0.06% at which Caimi detect 8-mers. It fits, with room to
spare, and so does every observation up to their optimum:

| pH | length | survival | detected | verdict |
|---|---|---|---|---|
| 8.0 | 10 | 9.9e-01 | 1e-03 | fits the model |
| 9.0 | 10 | 9.4e-01 | 1e-03 | fits the model |
| 10.0 | 10 | 5.5e-01 | 1e-03 | fits the model |
| 11.0 | 8 | 2.5e-02 | 6e-04 | fits the model |
| 12.0 | 8 | 9.4e-17 | 6e-04 | short by 13 orders |

**The allowance.** Inverting it gives something useful: how much water per cycle
the reported lengths permit. At pH 8, none needed — a 10-mer survives a cycle of
pure water. At pH 10, 116 minutes. At pH 11, **20 minutes**, against a
rehydration step of 10. The protocol sits just inside its own allowance, which
is a consistency check on the paper and the rate law together, and it passes.

**The part that does not fit, and the number.** The drying phase is water too,
until it is dry, and Caimi identify it as load-bearing: 8 to 10 hours of slow
evaporation. Against an allowance of 20 minutes that **overruns by 24 to 30
times**. So either the hydrolysis stops well before the film looks dry — falling
water activity being the obvious candidate — or the rate law over-predicts at
high pH. That ratio is the dry-phase suppression factor, derived from the
experiment's own protocol rather than guessed, and it is a **lower** bound.

It has not been measured; no study of oligoribonucleotide cleavage against water
activity was found. But note the size: **thirty, not a billion.** It is the
smallest unmeasured factor anywhere in this slice and the only one that works in
the scenario's favour.

**What is left of Result 6.** Two tested assertions, both against the argument:

| question | answer |
|---|---|
| does the loss term stop a 45-mer being built? | **False** |
| is there a pH that both builds and keeps it a day? | **True**, pH 8 |

If the hydroxide channel is idle while the film is dry, only the pH-independent
isomerization remains, giving a linkage half-life of ten years and a ceiling
around **103 letters** — the 45-mer target clears it twice over. And at pH 8
Caimi got their *longest* products at similar yield, where a 45-mer has a
half-life of 7.5 days. The claim that no water both builds a chain and keeps it
is simply false.

**What survives is a trade-off, not a wall:**

| pH | 45-mer half-life | where that pH comes from |
|---|---|---|
| 11.0 | 12 minutes | their best yield |
| 10.0 | 119 minutes | other end of the optimum |
| 8.0 | 7.5 days | their longest products |
| 6.6 | 59 days | reconstructed 4.0 Ga ocean |
| 6.0 | 75 days | negligible oligomerization |

Yield rises with alkalinity and product lifetime collapses with it, so the two
optima do not coincide — but a workable middle exists around pH 8 to 9. That is
a real finding against the argument this slice was built to make, and it stands.

Run: `python -m bitrate.dryphase`. 32 tests in `test_dryphase.py`, including
ones that pin both retracted claims so they cannot quietly return.

## Result 11: the clay phase (clayphase.py)

Result 7 compares the nucleotide concentration in a Totani pond, about 33
picomolar, against the 50 mM at which Caimi et al. ran their experiment. That
comparison had a hole in it, and it was found by auditing our own argument
rather than by anyone objecting: Totani's justification for setting the reaction
probability to unity is not about pond water. His words are "at the **saturated
clay-phase** monomer concentration", and the clay phase is the *adsorbed* phase.
Result 7 measured the shortfall in the *aqueous* phase. Worse, the invariant in
Result 9 assumes solute stays in the water, so it prices every mechanism in
sweep — and a mineral surface that binds nucleotides and holds them while the
water leaves buys its sweep with binding energy, for which that invariant has
no term.

The question is empirical, and it is answered. Hashizume, van der Gaast and
Theng (2010, *Clay Minerals* 45:469), in their own abstract:

> "The isotherms for adenine, cytosine and uracil were of the C-type, the amount
> adsorbed increasing linearly with the equilibrium solute concentration."

A C-type isotherm is constant partition, `q = K_d · C`, with no plateau in the
measured range. Two things follow, and the second decides it.

First, there is no saturation to speak of: the phrase "saturated clay-phase
monomer concentration" names a state these measurements never reach for any of
the three bases. The only plateau measured anywhere in the paper is phosphate's,
an L-type isotherm at 0.012 mmol/g, and it sits above 1.2 mM — a concentration a
Totani pond misses by 3.7 × 10⁷.

Second, **a constant of proportionality cancels in a ratio**:

    q_pond / q_lab = (K_d · C_pond) / (K_d · C_lab) = C_pond / C_lab

So the clay-phase shortfall is the *same number* as the aqueous one, 1.536 × 10⁹,
for every measured partition coefficient and for every unmeasured one too. The
module checks this rather than asserting it, across K_d from 0.0017 to 0.9 L/g
as measured and from 10⁻⁶ to 10⁹ as hypothetical.

| K_d (L/g) | pond, mol/g | lab, mol/g | shortfall |
| --- | --- | --- | --- |
| 0.0017 | 5.4e-14 | 8.3e-05 | 1.536e9 |
| 0.0200 | 6.5e-13 | 1.0e-03 | 1.536e9 |
| 0.9000 | 2.9e-11 | 4.5e-02 | 1.536e9 |

**Result 7's number therefore survives the audit — and now it survives for a
stated, measured reason rather than by luck.**

### What the clay does buy, stated because it is the strong counter-argument

Adsorption *collects*. At K_d ≈ 0.02 L/g, 100 g of clay per litre takes 67% of
the dissolved nucleotide out of the water and lays it on a catalytic surface
where neighbours are nearer than in free solution. That is Ferris's whole point
and none of it is disputed here. But collection is not concentration: tipping
every nucleotide from a litre of 33 pM water onto one gram of clay gives
3.3 × 10⁻¹¹ mol/g, against the 1.8 × 10⁻⁴ mol/g at which the adsorption was
actually measured — still short by 5.5 million even in that generous case. The
surface ends up as empty, in proportion, as the water was dilute, and for the
same reason.

### What it does not settle

The isotherms were measured near equilibrium in stirred suspension, which is
the only condition in which a partition coefficient means anything. A drying
film is not that condition: water leaves, the solution above the surface
concentrates as it goes, and the adsorbed layer tracks it upward. That route is
real, and Result 9 prices it in sweep and in time rather than dismissing it.
Also unmeasured: the clay surface area and solid-to-solution ratio in any of
these studies (neither is reported), any adsorption below 50 µM let alone
picomolar, and the isotherm of an *activated* nucleotide — which is the thing
that actually polymerises. The paired loadings used here are quoted from a later
open-access review by one of the same authors, because the 2010 article is
paywalled and its Results section was **not** read; the isotherm *types*, which
are what the conclusion rests on, are the authors' own words.

## What this does and does not show

- It does **not** support "the pipe is too narrow to have written a genome".
  On rate alone, bacterial-scale information fits easily.
- It **does** show two real limits: asexual lineages gain about one choice per
  generation, and mutation load caps what can be held.
- It says **nothing** about whether a climbable path to any particular machine
  exists. Rate is necessary, not sufficient.
- Before cells there is no rate to measure. `decay.py` measured how fast RNA
  linkages come apart and once concluded that chains cannot outlast their own
  construction. **That conclusion is withdrawn** (Result 10): it charged the
  chain for water it was not in. Corrected, growth is not blocked and the loss
  term leaves a workable window around pH 8-9. What the loss term does bound is
  the finished chain's working life in water, which at the pH of best yield is
  about twelve minutes.
- `reactive.py` adds the other half of that: the venue these trials are counted
  in is correctly restricted, but the material in it sits about a billion times
  below the concentration the chemistry needs, and four of the six factors in
  the trial count are set to one with no measurement behind them.
- `clock.py` checks the calendar the experiments borrow. Seasons existed at
  4.0 Ga, so the year-long destruction cycle survives, but the day was at most
  13.9 hours and the drying phase that produced the published chain lengths is
  8 to 10 hours long. It does **not** show that nothing could dry in time; it
  shows the measured protocol does not fit the measured planet.
- `patches.py` answers the spherical-cow objection to the uniform drying film,
  and finds that it does not help: subdividing the pond and re-wetting a dry
  deposit both leave the concentration exactly unchanged, and what remains is
  a transport factor of the same size with a clock attached to it.
- `clayphase.py` settles the one phase question Result 7 left open, and
  settles it in Result 7's favour for a reason that is measured rather than
  assumed: nucleic acid bases adsorb on montmorillonite with a C-type
  isotherm, so the partition coefficient cancels in a ratio and the
  adsorbed-phase shortfall equals the aqueous one exactly. It does NOT show
  that the clay is irrelevant. The clay collects and it catalyses; the one
  thing it does not do is concentrate. Equilibrium isotherms also say nothing
  about a drying film, which is where the open question now sits.

Full output: data/rate_and_budget.txt. Run: `python -m bitrate.experiment`,
`python -m bitrate.budget`. Tests: `python -m unittest discover -s bitrate -t .`

## Several bindings at once (`interfacecount.py`)

The counts from `binderdensity.py` applied to k bindings. If none is useful until all are
present, at most 6, 4 or 3 fit inside 130 bits (bindings found at 10^6, 10^8, 10^10
variants). Chance all k independently drawn targets were hit at 10^10: 0.56 for one, 1.0e-06
for 24. Preprint counts; fold, positions, targets and readout supplied. Run
`python3 -m bitrate.interfacecount`.

## Fits at the scale of a small cell (`scale.py`)

Mycoplasma pneumoniae has 62 homomultimeric and 116 heteromultimeric soluble complexes
(Kuehner 2009, Science), so at least 178 specific fits. With no useful intermediates that is
3,542 to 5,910 bits against 130 available. If intermediates exist, the largest group that
may have to appear together is 6, 4 or 3 fits (at 19.9, 26.6, 33.2 bits per fit), for 23
fits or 178 alike. Run `python3 -m bitrate.scale`.

## Ribosome: partners per part, and what can be removed (`ribosome.py`)

Contacts counted on the E. coli ribosome structure 7K00 (`ribosome_tools/contacts.py`). No
ribosomal protein touches more than 6 partner molecules (median 2); the two large rRNAs
touch 22 and 29 proteins. 22 of the 54 protein genes can be deleted one at a time (Shoji
2011), leaving 32. Contacts are not proven fits and deletion is not assembly. Run
`python3 -m bitrate.ribosome`.

## The copier written in what it copies (`replication.py`)

The smallest built cell keeps 34 genome-preservation genes and 195 gene-expression genes
(229 of 473, Hutchison 2016). A 531 kbp circular chromosome has about 51,000 helical turns
(10.4 bp per turn, Wang 1979). The best ribozyme copier read (QT45, Gianni 2026) is 94.1%
accurate with 0.24% yield in 72 days; the textbook Eigen bound puts 34 average genes about
3,000 times beyond it. Modern minimal cell, textbook bound, no first-copier measurement.
Run `python3 -m bitrate.replication`.

Measured copier errors per nucleotide (read in the papers' text): nonenzymatic copying of random
templates 0.11; QT45 0.059. After a mismatch the next incorporation is also an error 54-75% of the
time (Leu 2012). Kun, Santos and Szathmary 2005 (full text read, critics not read) argue the bound
is looser for ribozymes: their equation 2, L = -ln(s) / ln(q + l - q*l), gives 7,000-8,000 nt at
0.999. Against the plain bound that is x10.8, of which x8.5 is their master-to-mutant advantage
(s = 351, calibrated on their own simulated landscape) and only x1.28 is neutral mutations
(l = 0.22). With their equation, 34 average genes at QT45 accuracy are still about 300 times too
inaccurate, and a 45-nt copier is inside the limit.

The best laboratory-evolved copier read, tC9Y (Attwater 2013): 202 nt, 97.4% accurate (error
0.026 per nucleotide) on favourable repeat templates, 206 nt copied in 60 hours. Against Kun's
equation it is inside the limit for its own length (0.71x), against the plain bound 7.6x
outside. One average gene is 3.9x too inaccurate for it, 34 genes as one string 132x. It is not
a self-replicator, needs templates low in secondary structure and G, and was selected by the
experimenters from a starting ribozyme.

Template copyability on random sequences: no paper found that measures the fraction a
polymerase ribozyme can copy. QT45's tested templates were a designed handful. Two numbers read
count against the argument: the QT45 authors estimate QT folds at 9.5e-17 of random pools
(53 bits), and found three polymerase motifs in a pool of 1.2e13 (at most 42 bits each), both far
below the 130-bit limit; but that is the abundance of a ribozyme that does triplet ligation in
eutectic ice under the lab's conditions, selected by the experimenters. The nearest measurement
of random-template copying is nonenzymatic with a designed oligo mix (Duzdevich 2024): all 64
trimers appear, 19x spread, 0.063 incorrect incorporations.

QT45 supplement (read): the 9.5e-17 abundance is a product, assuming independence, of single-
substitution tolerances (>= 80% activity) over its 45 positions, 16.4 bits from 7 base pairs
and 36.8 bits from 30 single positions; it is the matured QT45 fold. Counting both strands (84
nt), the authors' Eigen calculation needs a master advantage above 166 for QT45 at 94.1%,
11,000 for tC9Y at 97.7% and 2.6 million for the 568-nt polymerase at 97.4%; they say the
advantage a self-replicator would actually have is unknown, and that their fitness values are
proxies for replication rates.

## What the experimenters supplied, scored (`supplied.py`)

The seven copier papers read for `replication.py` had never been put through
`PREBIOTIC_AUDIT.md`'s own instrument - White and Rimmer's (2024) "do-nothing
prebiotic chemistry" test, which both sides accept. This module is that ledger:
30 interventions across the four experimental papers, each marked **shown** (the
experiment used the natural process itself), **cited** (the paper names a natural
process but used a laboratory stand-in) or **supplied** (no natural process
offered). The result is 4 shown, 3 cited, 23 supplied.

The percentages per paper depend on how the interventions were cut into rows, so
nothing rests on them. What survives re-cutting is the split between the two
halves of every one of these experiments: **9 of 11 catalyst-and-substrate rows
are supplied, against 2 of 7 physical-cycling rows**. Freezing, the eutectic
phase, heating and the pH swing have real natural candidates, several named by
the authors themselves, and they carry no sequence information. The evolved
ribozyme and the purified triphosphorylated triplets have no natural route in any
of these papers. The objection lands on the molecules, not on the cycling.

Against the argument here, and recorded in the module's docstring: Attwater et
al. 2025 state "we had not set out to investigate prebiotic RNA replication
scenarios", so the test is not the one they set themselves; the same paper
concedes that "the availability of specific RNA primers is unlikely in a
prebiotic context" and then removes the primer, which is the field applying this
criterion to itself; and Duzdevich et al. 2024 published the control that shows
what their helper oligo mix is doing (11 of 64 trimers absent without it).

The two theory papers supply parameters rather than reagents and are scored
separately: of four recorded for each, one was measured. Kun 2005's master
advantage is back-calculated from their own simulated landscape and held fixed as
length grows, untested; Hubai and Kun 2016 exclude mutation outright and write a
fitness function that peaks at a uniform gene mix.

## The scaling ledger: counted against estimated (`scaling.py`)

Prompted by an analogy - you can throw Scrabble tiles and get a three-letter
word, but not a book. The analogy is quantitative, and both its terms were
already in the repository. This module sorts every published figure for
functional information by **how it was obtained**, and puts the two limits
beside them.

| Figure | Bits | How | vs 133-bit limit |
|---|---|---|---|
| Keefe and Szostak 2001, ATP binding | 37 | counted in a pool | inside |
| Gianni 2026, polymerase motif | 42 | counted in a pool | inside |
| Durston 2007, ankyrin repeat | 46 | alignment | inside |
| Gianni 2026, matured QT45 fold | 53 | landscape | inside |
| Taylor 2001, chorismate mutase | 76 | secondary source | inside |
| Tian and Best 2017, commonest domain | 80 | computed | inside |
| Axe 2004, high end | 176 | extrapolated | **outside** |
| Reidhaar-Olson and Sauer 1990 | 209 | extrapolated | **outside** |
| Axe 2004, low end | 256 | extrapolated | **outside** |
| Tian and Best 2017, rarest domain | 419 | computed | **outside** |

**The method predicts the side of the line, with no exceptions either way.** Not
one counted frequency falls above the blind-search limit; not one figure above
the limit was obtained by counting. The largest frequency anybody has ever
counted in a pool of random sequences is about 42 bits. The smallest claim above
the line is 176 bits. **Between 42 and 176 bits there is no measurement of any
kind, and the entire dispute lives in that gap.** A test asserts this split and
will fail if a figure is ever added that breaks it.

### The correction this module exists partly to carry

The Scrabble argument cannot be about total information. `budget.py`'s own
numbers say cumulative selection has about 1e12 bits to spend over microbial
history against the 9.3e6 bits a bacterial genome needs - a surplus of about
five orders of magnitude. There is no shortage of draws over deep time.

So the argument has to be the other one: whether there is a route in which each
step gets partial credit. That is a claim about the structure of the landscape,
not about the size of the budget. Stated the first way it is refuted by
arithmetic already in this repository; stated the second way it is the open
question that `experiment.py`, `ridge/` and `kaxis/` exist to test.

## Levels of organisation, and where counting stops (`levels.py`)

Prompted by a sharpening of the Scrabble analogy: a book is not merely a long
word. It has character arcs, plots, correspondence to reality. The levels are
not the same kind of thing as the letters.

For some levels a frequency has actually been counted. This is every one of
them, in order:

| Level | Bits | How it was measured |
|---|---|---|
| Turning transcription on | **3.3** | Yona 2018, read at source: 4 of 40 random 103-base sequences were already active promoters |
| A random ORF with a selectable phenotype | ~16 | MazF rescue, ~2,000 hits in ~1e8 random genes `[summary]` |
| An interface to a given target | 20-33 | `binderdensity.py`, 96 targets - but only the 54 where a binder was found at all |
| Binding a small molecule | 37 | Keefe and Szostak 2001, four families in 6e12 |
| A catalytic motif | 42 | Gianni 2026, three motifs in 1.2e13 |
| **Parts that must fit together** | — | **no assay exists** |
| **Coordinated regulation of many genes** | — | **no assay exists** |
| **A system that matches its environment** | — | **no assay exists** |

### Two findings, pointing opposite ways

**Against the argument this repository tests:** every measured level is cheap,
and the cheapest of all is the one that most resembles a plot. Turning
transcription on costs about three bits - 4 of 40 random sequences did it with
no mutation at all, most of the rest needed one, and Yona et al. report that the
stepwise mutations "show no signs of epistasis, as their contribution to the
expression level is largely additive". That is a graded path, measured by
growth rather than by a proxy, at the level where one was said not to exist.

**For it:** nothing above about 42 bits has ever been counted at any level,
because the largest libraries hold about 1e14 sequences (47 bits - see
`scaling.py`). So the three levels the analogy is actually about have **no
measured value at all**. Not a high one. None. The levels are ordered by what an
assay can reach, not by difficulty.

### Why, and it is structural

Every assay in that table selects for a function that produces a selectable
phenotype in one step, inside a cell that already works. There is no assay for
"a system of coordinated parts", because such a system yields no phenotype until
it is assembled - which is the flagellum objection restated in experimental
terms. Neither side can measure there, so the mainstream cannot extend the
cheapness of promoters upward, and this repository cannot put a number on the
levels above. An unfalsified claim is not a confirmed one.

One piece of evidence that what gets measured is selected for measurability: in
`binderdensity.py`'s 96-target survey, **no binder was found for 42 of the 96**
within 1e10 variants. Nearly half the targets were already past the measurable
range, and those are the ones that never become published density figures.

### Has anyone built an assay for a multi-part function?

Asked directly, after the levels table above. The answer is **one, and only for
rewiring**.

Guet et al. 2002 (read at source) built a combinatorial library of gene networks
in *E. coli* and read off their logic behaviour. That is a genuine multi-part
assay. But the parts were "well-characterized genetic elements" - LacI, TetR and
lambda CI with their promoters - and only the **wiring** varied: 13 topologies
among 30 sequenced networks, with the authors noting that "connectivity of a
network does not uniquely determine its behavior". Their own evolutionary
reading is rearrangement rather than origination, and they say so: such changes
"may be achieved in evolution by natural combinatorial mechanisms like
transposition, recombination, or gene duplication".

So the one multi-part assay in existence presupposes the parts. Whether the
parts themselves can be originated is the question it does not address.

**Why no assay reaches the origination case** (arithmetic mine, from
`binderdensity.py`'s measured 20-33 bits per interface, assuming independence -
the same assumption `machine.py` makes, and not established):

| Interfaces required at once | Bits | vs the 47-bit library ceiling |
|---|---|---|
| 1 | 20-33 | countable |
| 2 | 40-66 | **at the edge** |
| 3 | 60-100 | **past it** |

A screen for two simultaneous interfaces is already at the limit of what can be
built, and one for three is beyond it. **The assay does not exist because its
library cannot be built** - not because nobody thought of it. That is a limit on
what can be known, and it binds both sides equally.

## Does anything build past adaptation? (`devolve.py`)

The claim under test, in the user's words: evolution "doesn't build anything
beyond noise/adaptation". An earlier form was "it only tears down things". The
module exists because those are two different claims and they get opposite
verdicts.

| Rung | Cases | Dearest measured cost |
| --- | --- | --- |
| a functional element broken or blunted | 5 | none measured |
| an existing function adjusted, not replaced | 1 | none measured |
| an existing part copied or rerouted | 2 | none measured |
| a new functional element from sequence that had none | 2 | **3.3 bits** |
| several new parts that only work together | **0 cases, and no assay** | — |

**"Only tears down" does not survive.** 38 of 40 random 103-bp sequences evolved
into working *lac* promoters by single additive steps (Yona, Alm & Gore 2018,
read at source). That is construction from sequence that had no function.

**"Nothing beyond noise/adaptation" survives, untested.** The highest rung
anything reaches is a *single* new part. No case exists of several new parts
that only work together — and `levels.py` gives the reason it is not merely
missing: two simultaneous interfaces cost 40–66 bits and three cost 60–100,
against a 47-bit library ceiling.

### Breakage dominance is real, and it is an artefact — by the measuring authors' own control

This does not rest on Behe. Klim, Zielenkiewicz & Kaczanowski 2024 (*Scientific
Reports* 14:7128, CC BY, read at source) meta-analysed 65 short-term evolution
experiments: the nonsense mutation rate exceeded the missense rate in **74%** of
them, and loss-of-function mutations are "almost exclusively adaptive in the
majority of experiments".

Their own control is the more important number. In yeast laboratory isolates
evolving in a *relatively constant* environment, the nonsense rate runs about
**ten times lower** than the missense rate, and they conclude "there are very
strong selection constraints preserving gene content".

So loss-of-function dominance is a property of populations thrown into a novel
condition — which is what an evolution experiment *is*. It cuts both ways:

- Against "evolution only tears down": the headline result is an artefact of the
  setup, established by the people who ran it. It is not a general law.
- For the standing objection that these experiments are toys: here that
  objection is **correct**, and a peer-reviewed control establishes it.

### What Behe and Lenski actually disagree about

Not whether breakage is common. Lenski concedes it: "there are indeed many
examples of evolution in which genes and their functions have been degraded".
The disagreement is over *scoring*. Behe counts the LTEE citrate result as
modification-of-function "because no new functional coded element was gained or
lost, just copied"; Lenski answers that Behe "won't count any newly evolved
function as a gain of function unless some entirely new gene or control region
'poofs' into existence". Both quotations verified at source here.

On that narrow point Lenski is right, and this repository concedes it: a scoring
rule no observable event can satisfy is not a measurement. The rule used in
`devolve.py` is not Behe's, and Yona 2018 clears the new-part rung under it.

## Counting adaptive mutation classes, independently (`tally.py`)

Behe's 2010 *Quarterly Review of Biology* review is the usual source for "adaptive
mutations are overwhelmingly loss or modification of existing function". **That
paper could not be obtained** — the PDF path his own site names now redirects to a
Lehigh department page, discovery.org returns 403, ResearchGate and Academia are
gated. No gate was circumvented.

So this is **not** a reconstruction of his tally. His inclusion list cannot be
known without the paper, and copying the shape of his table while guessing its
contents would manufacture a number and attach his name to it.

It is an independent tally, under a rule fixed before the rows were filled:
peer-reviewed, readable at source, **systematic** (a screen or meta-analysis with
its scope stated as a number, not a chosen set of anecdotes), classifying
adaptive changes by mechanism, counted whichever way it falls. That rule excludes
Behe's own paper as a narrative review — and would exclude it even if obtained.

| Screen | Scope | Finding |
| --- | --- | --- |
| Hottes et al. 2013 | 144 conditions | beneficial null mutation in **139 of 144** |
| Klim et al. 2024 | 65 experiments | nonsense rate above missense in **74%** |
| Payen et al. 2016 | ~all genes, 3 conditions | ~500 losses or amplifications raised fitness |
| Lang et al. *(second hand)* | 141 adaptive mutations | 69 frameshift or nonsense |

**On frequency, the Behe-side claim is correct, and mainstream work that never
mentions him confirms it.** This repository had no business doubting it, and
`devolve.py` now rests on these sources instead of his.

### The three counterweights, from the same screens

1. **Scope.** Every result is adaptation to a *novel* condition over a *short*
   run. Klim's own control: in a relatively constant environment the nonsense
   rate runs about **ten times below** the missense rate, with "very strong
   selection constraints preserving gene content". Hottes calls null mutations
   important "in the early stages of adaption".
2. **Loss is not the only route found.** Payen screened deletions *and*
   amplifications genome-wide. Under sulfate limitation the dominant adaptive
   mutation was an **amplification** of the high-affinity sulfate transporter —
   one of three conditions won by gene copying.
3. **The losses are recessive.** Payen measured 55 beneficial deletions in both
   backgrounds: they "tended to be recessive, causing on average a 9.0% ± 4.6
   greater fitness increase in haploids than in diploids". Haploid screens — most
   of these — are the setup most flattering to adaptive breakage.

### What no screen here establishes

A rate for gain of a **new** functional element. `gain_of_function_denominator()`
returns `None` deliberately. A deletion collection cannot produce one, and a short
run in a simple medium gives it no opportunity — in Lenski's own words about the
LTEE, "having closed the door on nearly all opportunities for new functions to
evolve". The denominator has never been established by any of them. That is the
same hole `levels.py` and `scaling.py` found, reached from the mutation
literature instead.

## How much of a genome looks droppable (`dispensability.py`)

Albalat & Cañestro, *Evolution by gene loss*, **Nature Reviews Genetics**
17:379–391 (2016). Paywalled at Nature and absent from PMC, but the authors
deposited the accepted manuscript in their own university repository (Universitat
de Barcelona, handle 2445/194887) — green open access, read in full here.

It is a **narrative review**, so `tally.py`'s inclusion rule excludes it and no
tally row rests on it. A test pins that. It is used for what a review is good
for: pointers to primary figures, and a mainstream statement of what deletion
screens mean.

| Figure | Scope |
| --- | --- |
| ~90% of bacterial genes dispensable | grown in rich or minimal medium |
| ~80% of yeast protein-coding genes dispensable | systematic deletion screens |
| ~20 homozygous / ~80 heterozygous LOF variants per healthy human | 185 genomes |
| >200 bacterial gene losses tied to adaptation | review cites Hottes 2013 |
| 729 chimpanzee gene losses against 86 in human | same period |

All review-reported; the primaries were not read here.

### The part that matters, and the mainstream is saying it

The review calls these figures the **"gene knockout paradox"** and explains it
with two factors: *"mutational robustness and environment-dependent conditional
dispensability."*

That second factor is the whole objection, in a Nature review. A gene counts as
dispensable because deleting it costs nothing **in the laboratory**, and the
laboratory does not present the conditions under which the gene earns its keep.
The 90% figure is not a statement about the organism; it is a statement about the
assay — "under laboratory conditions" is the review's own phrasing for how the
quantity is obtained.

Three consequences:

1. **For the breakage result:** it holds, and it generalises — >200 bacterial
   losses tied to adaptation, less-is-more mainstream since Olson 1999. But the
   review ties its force to *"drastic shifts of environmental conditions"*. That
   is now a **third** independent source confining the result to populations hit
   with a novel condition.
2. **For `minimal_cell.py`:** "90% dispensable" and a 473-gene minimal cell are
   the same claim seen twice, and both describe a rich, constant, protected
   laboratory environment. Neither prices a genome that has to survive anything.
   This repository had been treating the minimal-cell number as a floor; the
   review supplies the mainstream warning against that.
3. **Against this repository's argument:** gene loss at phylogenetic scale is
   real, large and routine — 10,792 to 16,188 losses after the vertebrate genome
   duplications. Genomes demonstrably shed parts over deep time, and any account
   treating a genome as a fixed parts list that can only grow is wrong.

### And the same hole, from a fourth direction

The review supplies no rate and no counted example of a **new** functional
element arising. Its subject is loss, so that is no criticism of it — but the
denominator `levels.py`, `scaling.py` and `tally.py` all went looking for is
absent here too.

## Behe's own categories, read at source (`fct.py`)

Behe 2010, *Quarterly Review of Biology* 85(4):419–445. Unobtainable through
every route tried here — **the user bought the paper and supplied it**, and it was
read in full. Until then the repository represented his position only through
quotations Lenski makes of the later book, which was not good enough, and two
things it led to were wrong.

**His definition of gain-of-FCT**, verbatim: *"a mutation that produces a
specific, new, functional coded element while adapting an organism to its
environment. The construction by mutation of a new promoter, intron/exon splice
site, or protein processing site are gain-of-FCT mutations. Also included in this
category is the divergence by mutation of the activity of a previously duplicated
coded element."*

**His tally**, verbatim, and the number the repository could not state before:
*"leaving out those experiments with viruses in which specific genetic elements
were intentionally deleted and then restored by subsequent evolution, only two
gain-of-FCT events have been reported"* — a fucose regulatory protein responding
to d-arabinose (Lin & Wu 1984), and antibiotic gene capture by f1 (Sachs & Bull
2005). The exclusion is defensible but is a choice, and it is recorded.

### Correction to this repository

`devolve.py` used to concede Lenski's point that Behe's bar is one no observable
event can satisfy. **That was wrong**, and it was written while the paper was
unobtainable. His definitions admit divergence after duplication, construction of
a new promoter, and the gain of a new binding site — all ordinary observable
events — and he records two cases that cleared the bar. A bar that two events
clear is not unsatisfiable.

What survives is narrower: his scoring of the citrate result follows consistently
from his own categories, since duplication without divergence and rearrangement
sit under modification-of-function by definition. One may think the line is drawn
in the wrong place; it is still a drawn line.

### And a point in his favour, which should be said plainly

Writing in 2010, **before the citrate mechanism was known**, he named his own
falsification conditions in advance: *"If the phenotype is due to one or more
mutations that result in, for example, the addition of a novel genetic regulatory
element, gene-duplication with sequence divergence, or the gain of a new binding
site, then it will be a noteworthy gain-of-FCT mutation."*

### The sharpest result

By Behe's own 2010 definition, *"the construction by mutation of a new promoter"*
is a gain-of-FCT. **Yona, Alm & Gore 2018 constructed working promoters from
random sequence** — 4 of 40 active unmutated, 38 of 40 after single additive
steps. That is a gain-of-FCT under his own rule, measured and peer reviewed,
published eight years after the rule was stated. It is not in his count because it
did not yet exist, and nothing in his definitions excludes it.

He also states the rule more weakly than it travels in the debate: *"a rule of
thumb … a heuristic, useful generalization, rather than a strict law."* And his
rate argument — breakage has far more targets than construction — is sound as far
as it goes, and `tally.py`'s systematic screens confirm the prediction it makes.

## Two cases that clear Behe's own bar, and one that fills nobody's top rung

The *Science* review of *Darwin Devolves* (Lents, Swamidass & Lenski 2019, 363:590)
is one page and eleven references. Its own concessions are the scope point again:
*"There are indeed many examples of loss-of-function mutations that are
advantageous"*, and degradation is *"an expected mode of adaptation to a simple
laboratory environment, by the way."* Two of its references were chased to source.

**Näsvall et al. 2012** (*Science* 338:384) — the innovation-amplification-divergence
experiment. A spontaneous *hisA* mutant kept histidine activity and gained weak
TrpF activity; amplified copies then specialised, in under 3000 generations.

By **Behe's own definition** this is a gain-of-FCT — *"the divergence by mutation of
the activity of a previously duplicated coded element"* — published two years after
his rule and absent from his count. It is the second such case after Yona 2018.

**But our ladder scores it lower**, and that should be said: REDEPLOY, not NEW_PART.
The activity preexisted weakly, and HisA and TrpF *"both catalyse isomerization of a
phosphoribosyl compound"* — same chemistry, different substrate, homologous fold.
*Streptomyces* and *Mycobacteria* naturally carry one enzyme doing both, so the
endpoint is an arrangement nature already has. **On this case our rule is stricter
than Behe's**, and a test pins the asymmetry.

**The pentachlorophenol pathway**, offered against irreducible complexity: *"Neither
pathway can do that job alone, yet there they are together."* At source (Copley et
al. 2012, *Genome Biol Evol* 4:184) the parts were not new — *"the genes encoding the
first three enzymes … were acquired via two different horizontal gene transfer
events"* — and the result works badly: the bacterium *"has patched together a poorly
functioning pathway"*, the first three enzymes are *"unusually ineffective"*, PCP
hydroxylase has *"a very low kcat of 0.02 s⁻¹"*.

So the best multi-part case the mainstream reviewers offer is **assembly from
pre-existing parts moved by horizontal transfer** — the same answer Guet et al. 2002
gave at the network level, now from a second and entirely independent domain. The
reviewers' point stands at the level of assembly and not at origination. The
new-system rung stays empty of cases, and a test pins it.

## Waiting for two mutations (`waiting.py`)

The one place in the whole dispute where both sides compute the same quantity and
disagree, with the reasons stated. Durrett & Schmidt 2008 (*Genetics* 180:1501),
Behe's 2009 letter (181:819), and their reply (181:821) — the reply read in full,
the other two abstract/front-matter only in PMC.

**Their result**, for two mutations with the first neutral:

    T = 1 / (2 N u₁ √u₂)

The square root is the argument. It *"is an important insight from our calculation
and is the main difference between our theory and Behe's naive calculations, which
assume that the two mutations must occur almost simultaneously."* There are of
order 1/√u₂ carriers of the first mutation before the second arrives.

**Behe scored one hit and they granted it outright** — using a binding-site rate
where any of 10 nucleotides could change, rather than a specific nucleotide of a
specific codon, is a 30-fold underestimate: *"Behe is right on this point. This
divides our previously computed overestimate of 5 million by 30."*

They rejected his other three. The "a matching nucleotide could mutate away first"
objection *"is simply wrong since it assumes that there is only one individual in
the population with the first mutation"* — with the Evelyn Adams lottery case,
quoted at 17.1 trillion to 1 against an actual ~1 in 200 per year. Mild
deleteriousness buys only *"a factor of 2 or 3"* — though at a fitness loss of 0.1
the formula becomes 1/(20 N u₁ u₂) and **the square root disappears**, the one
regime where Behe's structure would hold.

### The real disagreement is the divisor

Behe cites their own *"prohibitively long waiting time"* of **216 million years**
for one *prespecified* pair in one human gene. Their answer is to divide by k:
*"there are at least 20,000 genes in the human genome and for each gene tens if not
hundreds of pairs of mutations that can occur in each one"*, and the minimum of k
independent exponentials has its mean divided by k.

| k | 216 Myr ÷ k |
| --- | --- |
| 2×10⁵ | 1,080 years |
| 2×10⁶ | 108 years |

**The entire answer lives in k, not in any mutation rate.** That is the
prespecified-target problem in its sharpest published form.

**Mine, and flagged as mine:** their premise is that *any* of k pairs would do. For
regulatory binding sites that is right and their argument stands — this repository
accepts it. For a part that must *interface* with parts already present, it is the
premise the piston-and-piano objection denies, and k is small by hypothesis.
**Neither side measured k for such a target.** Durrett & Schmidt had no need to;
Behe asserted a small k without measuring it either.

So: the mathematics is settled and it is theirs. The biological input it requires —
how many distinct double mutations would serve a given functional requirement — is
unmeasured by everybody, and it is the fifth independent arrival at the same
missing denominator.

## How many routes, and how many can be walked (`paths.py`)

`waiting.py` ended on a divisor. Durrett and Schmidt divide 216 million years by
k, the number of distinct double mutations any one of which would serve, and
estimate k at 2e5 to 2e6 from "at least 20,000 genes ... and for each gene tens
if not hundreds of pairs". Everything in that argument rides on k, and k was the
one quantity nobody had measured.

Somebody has measured it once. `paths.py` carries that measurement, and keeps it
apart from a second quantity it is constantly confused with.

| quantity | what it asks | measured |
|---|---|---|
| route count (k) | how many distinct solutions exist | 2 (Summers 2014) |
| accessibility | what fraction of orderings to one solution can be climbed | 18 of 120 published (Weinreich 2006); **20 of 120 recomputed from the table we hold, cause unresolved** |

They multiply. Dividing by a counted k assumes every counted route is walkable,
and accessibility is the discount on that assumption. No paper reports both for
the same target, so the product has never been measured at all.

**The route count.** Summers et al. 2014 (*PNAS* 111:E1759-E1767, read in full)
assayed more than 100 variants of the malaria parasite's chloroquine resistance
transporter for chloroquine transport: about 60 reversion variants plus 20
chimeras. Their count: "PfCRT acquires the ability to transport CQ via one of
two main mutational routes, both of which entail the introduction of K76T plus
the replacement of an asparagine (N75 or N326) with an acidic residue." Two, and
not two independent ones, because both need K76T, "a mutation that has been
detected in all CQR parasites characterized to date".

**Neither mutation works alone**, which is the structure the whole waiting-time
dispute concerns, here measured rather than assumed: K76T alone and N75E alone
"did not result in significant uptake of CQ", while "the addition of both
mutations to PfCRT-HB3 produced modest but significant CQ transport activity".

**The two solutions do not combine.** Each half works; together they work worse.
"the combination of N75E and N326D resulted in a decrease, rather than an
increase, in CQ transport activity", and of the 20 chimeras "None of the ET-TD
hybrids tested here possessed CQ transport activities intermediate between the
two parent proteins". Route counts therefore do not add across solutions.

**Order is forced, and the last stretch has no clean route.** The pathway
"followed a constrained progression in which mutations had to be added in a
particular order to avoid significant reductions in CQ transport activity", and
then: "regardless of the order in which the remaining mutations were added to
D16, all pathways resulted in a transient ~20% reduction in CQ transport
activity". That is the regime in which `waiting.py`'s square root disappears.

**Accessibility, enumerated.** Weinreich et al. 2006 (*Science* 312:111,
ABSTRACT ONLY, body not obtained): five point mutations in a beta-lactamase,
all 120 orderings, and "102 trajectories are inaccessible to Darwinian selection
and ... many of the remaining trajectories have negligible probabilities of
realization". Their own conclusion runs the other way from this repository's
interest - they read it as evidence that "the protein tape of life may be
largely reproducible and even predictable" - and that is recorded because it is
their paper.

**The assay is sound.** The oocyte measurement is not a loose proxy: plotted
against the in vitro chloroquine resistance index of the matching parasite
strain it gives R-squared of 0.858 (uptake), 0.889 (Vmax), 0.891 (Km).

**The direction is downhill.** The transporter's normal job "is essential but as
yet unknown", the core change is the loss of a positive charge, resistant strains
"are out-competed by wild-type CQS parasites when CQ is withdrawn", and the
mutations past the working four "further impair the normal function of the
protein". On `devolve.py`'s ladder this is tuning with a fitness cost.

### The elephant

Both measurements start from a protein that already exists, already folds,
already sits where it belongs and already does an essential job. Summers et al.
move an existing transporter's charges around. Weinreich et al. make an existing
enzyme about 100,000-fold better at a job it already did. **Neither paper
measures, or claims to measure, how either protein came to exist.**

So every figure in this module measures the rewiring of connection points
between parts that are already there. The route count for building a part in
the first place is not among them, and `origination_is_not_addressed()` exists
so that stays attached to the numbers when they are quoted.

### The thesis, and a correction to the above

PNAS does not release the supplement to automated requests, but Summers'
own PhD thesis is open access from the Australian National University
(Summers RL 2016, 240 pages, read at source). Chapter 6 is the paper with the
working out left in, and it corrects one claim made above.

**Correction.** The claim that every ordering to the full Dd2 haplotype dips was
too strong. The paper's sentence is scoped to one variant - "regardless of the
order in which the remaining mutations were added to D16" - and the thesis gives
the unscoped version as "several of the routes that lead from D17 entail small
(~20%) but significant transient reductions". It then proposes a route with no
dip at all: "the ET variants may have evolved the ability to transport CQ via
pathways that do not entail significant decreases in CQ transport activity but
which require the addition of most or all of the eight mutations ... each
mutation either maintains or increases the capacity of PfCRT for CQ transport".
That is their hypothesis rather than an observed history, and it costs eight
mutations where the dipping route costs four, but it exists.
`orderings_from_d16_all_dip()` is now scoped as the paper scopes it, and
`dip_free_route_is_proposed()` carries the alternative.

**Epistasis, quantified.** Table 6.4 scores each mutation by what it did across
the backgrounds it was introduced into. I356T went down in 7 of 11 and up in 1.
N326S went up in 5, down in 5, nowhere in 3. K76T, N75E, N326D, C72S and I356L
never once reduced transport. Their reading: "its effect depends on which of the
other Dd2 mutations are already present", and "repurposing the substrate-binding
site and translocation pore of PfCRT for CQ transport requires the rearrangement
of complex interactions between a number of amino acid residues".

**The chimeras, in their own words.** "many of the 20 chimeras ... possess little
or no CQ transport activity, indicating that several mutations from one class
are **not compatible or interchangeable** with mutations from the other."

**How often it happened at all.** "CQ resistance has arisen only five or six
times (in Columbia, Peru, Papua New Guinea, the Philippines, and Southeast Asia
- the latter of which subsequently spread into Africa)", and position 76 "has
been found in all CQ-resistant field isolates". Five or six origins worldwide,
over the whole history of the drug, in a parasite with an astronomical
population, every one of them through the same residue.

**And what PfCRT is.** "PfCRT belongs to a distinct family of related
apicomplexan and plant proteins (the CRT family) within the Drug/Metabolite
Transporter (DMT) Superfamily", ten transmembrane domains, with a solved
relative in the bacterial amino acid exporter SnYddG. The fold, the topology,
the membrane insertion and the translocation pore were in place across
apicomplexans, plants and bacteria long before chloroquine - a twentieth-century
synthetic compound - existed. Nothing in the paper or the thesis asks where that
superfamily came from. The work measured is the repurposing of an existing pore,
and the authors use that word themselves.

## The 473-gene floor, corrected (`minimal_cell.py`)

This module treated 473 genes as a floor, full stop. That was an error of our
own, logged when the gene-loss review was read and fixed here.

**Essentiality is not a property of a gene.** Albalat and Canestro 2016 name the
"gene knockout paradox" and give environment-dependent conditional
dispensability as one of its two explanations: "genes appear to be dispensable
if they are involved in processes that are only required under specific untested
environmental conditions". A gene is essential *in an environment*, and the
environment used to score these counts is the most permissive one available.

**Hutchison's own paper says so.** Their earlier work found that M. genitalium
"contains many genes that are nonessential for growth **in the laboratory**" -
their scoping, not ours. Of syn3.0: "Because our minimal cell is largely lacking
in biosynthesis of amino acids, lipids, nucleotides, and vitamins, it depends on
the rich medium to supply almost all of these required small molecules." And
their own verdict on what 473 means: "JCVI-syn3.0 is a working approximation of
a minimal cellular genome, a compromise between small genome size and a workable
growth rate for an experimental organism."

So 473 is a floor for a cell that is fed, warmed, protected from competitors and
scored on whether it grows in a flask. Every biosynthetic pathway it does not
carry is one the medium carries for it. For a cell that makes its own small
molecules the floor is higher by an amount nothing read here measures, and
`floor_for_a_cell_that_feeds_itself()` returns `None` rather than an invention.

**What changed in the code.** The census now carries an `environment` column, and
`every_count_carries_its_environment()` is pinned by a test, so no count can be
reported without the condition it was measured under.
`smallest_measured_floor()` returns the number *with* its condition, because
returning the number alone is what had to be corrected.

**A second latent error, found while fixing the first.** The census mixed three
different kinds of thing, and `min()` across all of them picked the wrong one.
The 384 essential-or-quasi-essential figure is a gene class inside syn3A, not an
organism - no cell carrying only those genes has ever been made. Rows now declare
`built`, `gene class` or `inferred`, and the smallest built cell is 438 proteins,
not 384. `gene_classes_were_never_built_as_cells()` records why.

The engineered floor sits a factor of 6.1 below the inferred universal ancestor
(2,657 proteins). That is not a correction factor - one is a genome cut down by
engineers and scored in a flask, the other a model estimate for a cell nobody has
seen - but the smaller number is the one that gets quoted.

### The environment effect, measured

Two commits ago this module said no figure existed for how many more genes a
cell needs when it has to make its own small molecules. There is one, in an
organism that does.

Gislason et al. 2017 (*J Bacteriol* 199:e00260-17, read in full) ran Tn-Seq on
*Burkholderia cenocepacia* H111 in three environments. Same organism, same
method, and the counts move:

| condition | genes essential |
|---|---|
| LB rich medium, aerobic | 398 |
| LB rich medium, 0.5% oxygen | 434 |
| AB minimal medium, citrate sole carbon source | 522 (abstract says 526) |
| essential in all three | 339 |

A defined medium costs **156 genes** that broth does not: "Of the 522 genes
identified, 156 genes were specific for autonomous growth in minimal medium
compared with LB. Most of these essential genes are involved in anabolic
processes such as amino acid, fatty acid, purine, pyrimidine" biosynthesis.
A factor of 1.31 on the gene requirement, and the extra genes are exactly the
biosynthesis that syn3.0 does without.

Their framing, worth keeping: "Members of the genus *Burkholderia* are typically
isolated from soil or the plant rhizosphere, where nutrients are limited." The
defined medium is the realistic condition for this organism; the broth is not.

**MINE, not theirs: the core essential set describes no organism that lives.**
Their 339 is the intersection of three condition-specific sets. Rich medium
alone needs 398, so a cell carrying only the 339 is 59 genes short of growing in
broth, and further short of growing in a defined medium. The intersection is
smaller than every environment it was taken across, so nothing can live on it.
They do not claim otherwise - they offer it as a drug-target list. It is
recorded because the smallest number in a table is the one that gets quoted,
which is the error this module had already had to fix once.

The syn3.0 figure is still refused rather than patched with this one:
`floor_for_a_cell_that_feeds_itself()` still returns `None`, now naming the
*Burkholderia* result and saying plainly that it belongs to that organism.

## New genes from sequence that was not a gene (`denovo.py`)

`paths.py` answers the route-count question for *modification*: Summers et al.
counted two. For *origination* nothing had been checked here, so this module
goes to the literature that exists.

Blevins et al. 2021 (*Nature Communications*, PMC7841160, CC BY, read in full):
deep transcriptomics plus synteny across eleven yeast species, rather than the
usual survey of annotated open reading frames.

**The funnel is the result.** After BLAST checks against paralogs cut the
candidates "by about one third":

| stage | count | evidence |
|---|---|---|
| transcribed | 213 | no homologues beyond *S. mikatae*, past ~20 Myr |
| translated | 97 | ribosome profiling, three-nucleotide periodicity (123 proteins) |
| characterised | 1 | AUA1, by mRNA inactivation |

213 is "about 4.4% of all well-expressed *S. cerevisiae* genes" (213 of 4,873),
or 6.2% (436 of 6,986) without their expression cut-off. **The widest stage is
the number that gets quoted.**

**Their most important finding, and it is theirs.** De novo transcripts "are
strongly enriched in transcripts overlapping other genes in antisense
configuration" (Fisher, p < 1e-5), and their conclusion is that these are
"expressed from regions which already harbor other genes in the opposite
orientation ... a large fraction of de novo genes in yeast are likely to
co-evolve with already existing genes."

**The one case with an experiment.** AUA1, 94 amino acids, no homologues beyond
*S. cerevisiae*, partially overlapping another gene on the opposite strand.
"AUA1 mRNA inactivation experiments in yeast indicate that this gene regulates
the transport of amino acids across the plasma membrane."

### Correction: the concession was withdrawn the same day

The first version of this section conceded AUA1 as a new part "from sequence
that was not coding". That was wrong, and the paper's own methods say why.

**Their de novo criterion is absence of detectable homology, not demonstrated
origination.** BLAST the transcript against other yeast transcriptomes and keep
it if there is no hit at E < 0.05, then confirm the genomic region is
**syntenic** - which establishes that the DNA is present in the relatives. What
is missing elsewhere is a detectable homologous *transcript*, which is their own
unit throughout.

**No mutation is identified for AUA1.** No ancestral reconstruction, nothing
showing that substitutions built its start codon or cleared its stops.

**And the sequence was not functionless.** AUA1 "partially overlaps the gene
WWM1", whose product "interacts with a caspase-related protease that regulates
oxidative stress induced apoptosis". Those nucleotides were held in place by
selection for WWM1.

**Their own coding metric agrees.** CIPHER scores codon usage bias against
non-coding sequence. Conserved genes: median 0.23. De novo ORFs: median 0.06,
lower quartile -0.01. By the standard measure of looking like coding DNA, these
barely separate from non-coding sequence.

**And detection is not separated from origination.** These were found because
the authors used deep transcriptomics rather than surveying annotated ORFs, so
an unknown share of the 213 is newly *detected* rather than newly *arisen*.

So AUA1 is a switch, not a construction: DNA that was already present and
already maintained for the gene on the other strand is now transcribed,
translated, and does something. It sits at `REDEPLOY`, and the row says even
that is generous.

**The bar for the top rung, stated so it cannot be moved later:** an ancestral
sequence reconstruction showing the reading frame absent in the ancestor,
together with the substitutions that produced it. Yona 2018 still clears it -
random starting sequences, tracked steps - so the direction form of the claim
rests on that case and not on this one. The BSC4 row is now flagged as never
having faced this test.

**But the raw material was not free sequence.** The commonest form found here
sits on the opposite strand of a gene that already exists and is already
maintained by selection for its own product. The protein is new; the DNA was
already there and already held in place for another purpose. That is narrower
than "new genes arise from non-coding DNA", and it is the authors' own emphasis.

**And it does not answer the question this module went looking for.** 213 counts
OUTCOMES - how many de novo transcripts a lineage ended up with. It does not
count ROUTES - how many stretches of sequence could have produced a working one,
which is the k `waiting.py`'s divisor needs. Counting what happened is not
counting what could have happened, and no paper read here does the second for
origination. `outcomes_are_not_routes()` pins the distinction.

Nothing here is a part that must interface with existing parts to work, so the
top rung stays empty.

## Does anyone name the mutations? Once, and they are one base each

The question carried since the ladder was split: does **any** published case name
the substitutions that built a protein-coding ORF from sequence shown to have had
no function? Four bodies of work were checked at source on 2026-12-26.

**One paper names them.** Knowles and McLysaght 2009, *Genome Research*
19:1752-1759, PMC2765279, read in full. Their method is the inverse of an
ancestral reconstruction and is better for this purpose: find the **disabler**,
the difference that stops the outgroup producing the protein, then show the
outgroups share it. For three human genes they do exactly that, in their words:
"we have documented particular DNA sequence changes in the evolution of three
human-specific ORFs and have demonstrated in each case that at least one critical
mutation that enables the ORF is human-specific because an identical disabled
state is found in chimp, gorilla, gibbon, and macaque."

**What the named changes are.** This is the result worth having.

| Gene | The named enabling change | Bases | What it does |
|---|---|---|---|
| CLLU1 | a 1-base-pair deletion | 1 | shifts the frame, extending the ORF |
| C22orf45 | one base of an in-frame stop codon | 1 | the stop is no longer a stop |
| DNAH10OS | a 10-base-pair insertion | 10 | shifts the frame, extending the ORF |

Not one of them builds a protein. Each removes a stop, and the amino acids that
follow were already spelled out in DNA that was already present in the genome of
every outgroup compared. The largest named creating event in the literature is
**ten bases**, and its contribution is to stop a reading frame from ending.

**No function is demonstrated, and the authors say so.** Five human-lineage
substitutions across all three genes, two of them nonsynonymous; five coding SNPs,
three nonsynonymous. On those numbers: "With such small numbers of SNPs there is
no statistical power to test alternative evolutionary models, such as the action
of selection or constraint." On a sweep: "Evidence of a selective sweep around
these loci would further support the functionality of these genes in human if it
were found. However, we did not detect any such evidence." On the products:
"Little is known about these proteins and none of them has any complex protein
domains annotated."

**And the annotation has moved.** Checked at NCBI Gene on 2026-12-26 by
`Entrezgene_type`, parsed from the XML rather than read off a search summary: all
three are now **ncRNA**. C22orf45 is now *ADORA2A-AS1*, "ADORA2A antisense RNA 1";
DNAH10OS carries the designation "dynein, axonemal, heavy chain 10 opposite
strand (non-protein coding)". Two of the three are antisense to a neighbour —
the same configuration Blevins et al. found de novo yeast transcripts enriched
in, and the same objection raised here against AUA1 before any of this was
checked. This is the current reference annotation, not a retraction of the 2009
analysis, and it is recorded as the first and not the second.

**One of their own caveats, kept.** For CLLU1: "Surprisingly, orangutan also
shares this 1-bp deletion due to a probable parallel mutation." Parallel mutation
at the critical site is the alternative the shared-disabler argument exists to
exclude, so CLLU1 is the weakest of the three, not the strongest.

### The bar gained a third part, because two were not enough

The two-part bar was **too weak**: Knowles and McLysaght clear both halves of it
for three genes that current annotation calls noncoding RNA. A bar a noncoding
RNA can clear is not a bar for a new part. So `FUNCTION_DEMONSTRATED` was added —
"the product is shown to do something in a living organism" — and every candidate
is now scored on three.

### The result: nothing clears all three, and the two best cases are complementary

| Case | ORF absent | Substitutions named | Function shown |
|---|---|---|---|
| BSC4 (Cai et al. 2008) | yes | **no** | yes, synthetic lethal with DUN1/RPN4 |
| Three human genes (Knowles and McLysaght 2009) | yes | yes | **no** |
| Microprotein survey | inferred | **no** | phenotype for 44 of 155 |
| ASR review (49 yeast genes) | yes, at scale | **no** | **no** |

The two strongest cases in the literature clear **opposite** halves. Neither
clears both, and no case read here clears all three parts.

Two supporting checks, both at source. The microprotein survey infers de novo
origin for 155 ORFs and finds a knockout phenotype for 44 — but its own control
nullifies the link: that proportion "is statistically indistinguishable from that
for microproteins of undetermined origin (156/560, X2 P-value=0.98)". And the
ancestral-reconstruction review (Vakirlis et al. 2024, *GBE* evae151) does ORF
absence properly and at scale — "49 genes that can unequivocally be considered de
novo originated since the split of the Saccharomyces genus, including 37
Saccharomyces cerevisiae-specific genes" — while naming the creating mutations for
none of them, and conceding the method "gives ambiguous results for approximately
a quarter of cases".

**Standing as of 2026-12-26: no published case names the substitutions that built
a protein-coding ORF from sequence shown to have had no function AND shows the
product does something.** The one paper that names the substitutions names a
single base in each case, and the three genes it named them for are annotated
noncoding today. `devolve.py`'s `NEW_PART` rung still holds no scored case.

## The 60 that answered them: none left

Wu, Irwin and Zhang 2011, *PLoS Genetics* 7(11):e1002379, PMC3213175, read at
source. This is the paper that answered Knowles and McLysaght with twenty times
as many cases: "we identify 60 new protein-coding genes that originated de novo
on the human lineage since divergence from the chimpanzee", concluding that the
result is "inconsistent with the traditional view that the de novo origin of new
genes is very rare".

**What the 60 is made of, from their own table captions.** Table S1 is "27 de novo
originated protein-coding genes based on human proteins in Ensembl version 56".
Table S2 is "33 de novo originated protein-coding genes identified based on human
protein-coding genes listed in Ensembl **versions 40–55 but deleted in version
56**". Over half the set was annotation that had already been withdrawn before
the paper appeared. That is not buried — it is the title of their own table.

Both tables were downloaded from the publisher here and the Ensembl identifiers
extracted: exactly 27 and 33, matching the captions. (The stored document titles
inside those two files say 22 and 52 — stale drafts. The content matches the
paper, and the content is what is used.)

**Every one of the 60 looked up in Ensembl GRCh38 on 2026-12-26:**

| State today | Count |
|---|---|
| gene model retired from Ensembl | **50** |
| reclassified as lncRNA | 6 |
| still annotated protein-coding | 4 |

**The obvious objection, checked before any claim was made.** A retired Ensembl
ID can mean a rename rather than a removal. Of the 48 retired IDs the archive
endpoint returned history for, exactly **one** has a possible replacement — and
that replacement is *CPTP*, ceramide-1-phosphate transfer protein, a conserved
gene. These are removals.

**The four survivors, by ortholog species count:**

| Gene | Ortholog species | Chimpanzee ortholog |
|---|---|---|
| ZNF843 | 8 | **yes** |
| ANKRD40CL | 140 | no |
| CFAP99 | 169 | **yes** |
| KIRREL1 | 189 | **yes** |

The paper's entry criterion was **no BLASTP hit in chimpanzee**, orangutan,
macaque or marmoset at E < 1e-10. Three of the four survivors now have a
chimpanzee ortholog, and *KIRREL1* — a nephrin-family adhesion molecule found in
189 species — was called human-specific. Ensembl's ortholog calls are
computational, exactly like the paper's BLASTP filter, so this is like-for-like
on seventeen more years of genome data.

**Zero of 60 survive their own definition.**

**They saw the same erosion in 2011, and reported it about the other paper.** On
Knowles and McLysaght's three genes: "c22orf45 and DNAH10OS were no longer
annotated as genes in version 56 of Ensembl, however CLLU1 still was. The
peptide, PAp00140670 (HIIYSTFLSK), that supported the translation of CLLU1,
though, is no longer present in the current build of PeptideAtlas." So the decay
this repository measured at NCBI in 2026 was already visible to these authors in
2011 — while their own 60 were being assembled the same way.

**What they do name.** In fairness: their criterion is that "the chimpanzee and
orangutan sequences must lack an ATG start codon or have frameshift-inducing
indels or nucleotide differences that result in a premature stop codon", and
their dataset gives a disabler *class* per gene, such as "no start codon". That
is a category, not the identified nucleotide change Knowles and McLysaght give.
The gene tables carry IDs, protein length, expression evidence and exon count,
and no column for a mutation.

Scored **0 of 3** on the bar. And their own stated limitation: "many of these
genes may play only weak biological roles, or that their functions are not well
established."

### Are the 50 retired loci still transcribed? Yes — and that was never the question

Logged as open in the slice above and answered the same day, because a retired
gene model says nothing about whether the DNA is read.

Both gene tables list GenBank cDNA accessions per gene. For the retired loci: 47
of the 50 carry at least one, giving 74 accessions. **All 74 still exist in
GenBank** — these are physical sequenced clones from real tissue libraries (FLJ,
HEMBA, NT2RP and similar). The DNA at those loci was certainly transcribed.

What changed is not whether they are read, but what the reading is called. Each
accession was linked to current gene records individually (one request each, so
nothing merges into a single pile):

- **33 of 73** resolved accessions map to **no current gene record of any kind**
- 40 map into just **22** distinct records, which break down as:

| What it is now | Count |
|---|---|
| noncoding RNA | 12 (six of them explicitly antisense to a neighbour) |
| a conserved protein-coding gene that already existed | 8 |
| pseudogene | 2 |

The eight conserved genes are *BBIP1, CCDC85C, CPTP, KCNK10, KLHDC4, ST6GAL2,
YIF1B, ZNRF3*. A clone landing in one of those means the "new human gene" was a
transcript of something old.

**The point this makes.** Every step of the de novo literature read here —
Blevins' 213 transcripts, BSC4's already-transcribed ancestor, these 47 loci —
establishes that DNA gets read. None of it establishes that a new part was built.
Transcription is the cheap part. A sequence that does something useful is the
expensive part, and that is the part nobody has caught in the act of arriving.

### Are the unannotated loci translated? No — not one is accepted as a protein

The open item from the transcription check, closed the same day. The paper claimed
proteomic support for all 60 genes, so the test is whether that support still
stands — the identical test these authors applied to CLLU1's peptide when they
checked a rival's genes.

**Method.** Their Datasets S3 and S5 list the supporting peptides per gene, from
PRIDE and PeptideAtlas. Downloaded, and the peptides extracted for the 26 retired
loci whose clones map to no current gene record: **23 of the 26 carry peptides, 49
unique sequences.** Each went through UniProt peptide search restricted to human
with unreviewed entries included; every matched entry was then fetched and its
sequence matched against the peptides locally, so attribution is exact rather
than read off a merged result.

**Result.**

- **21 of the 49 peptides occur in no human UniProt entry at all** — reviewed or not
- 28 match something, landing in just **12** entries
- Of those 23 testable loci: **11 have no peptide matching any entry**, 12 have at least one

**And the 12 entries carry no protein-level evidence:**

| UniProt protein existence | Entries |
|---|---|
| Evidence at **protein** level (PE 1) | **0** |
| Evidence at transcript level (PE 2) | 11 |
| Uncertain (PE 5) | 1 |

The "Uncertain" one carries the note *"CAUTION: Product of a dubious CDS
prediction."* Ten of the twelve are unreviewed. And **eleven of the twelve are
named after the cDNA clone rather than after any protein** — *"cDNA FLJ20306 fis,
clone HEP06881"*, *"Hypothetical gene supported by BC067869"*, *"Putative
uncharacterized protein FLJ46792"*. The record is of a clone that was sequenced,
not of a protein that was observed.

**Stated carefully:** UniProt declines to accept protein-level evidence for any of
these. That is a curatorial judgement on evidence quality, not proof that no
peptide was ever recorded. It is the relevant judgement, and it is the same
standard the authors themselves used.

**The shape of the whole thread, in one line.** Transcription: demonstrated
everywhere, by physical cDNA clones. Translation: claimed by peptide hits, and
accepted for none of the abandoned loci fifteen years on. Function: never reached
at all. **Each step of the ladder loses the evidence of the step before it.**

### Correction, same day: my parser dropped half the file

Checking the three loci that appeared to have no peptides turned up an error of
mine, not the paper's. These `.doc` files store some text as 8-bit and some as
**UTF-16**, and my first extraction read only the 8-bit strings — silently
dropping part of the document.

Re-extracted with both encodings:

| | First parse | Corrected |
|---|---|---|
| loci carrying peptides | 23 of 26 | **25 of 26** |
| peptides tested | 49 | **51** |
| UniProt entries matched | 12 | **14** |
| peptides matching nothing | 21 | 21 |
| entries at **protein** level | **0** | **0** |

*(A third pass with a proper `.doc` parser later moved these again, to 49
tested and 19 matching nothing — see the next section. The entry count and
the zero at protein level did not move.)*

The two recovered peptides both match something, which *raises* the matched count.
Both entries they match are themselves `Evidence at transcript level` and
`Uncertain` (the latter carrying "Product of a dubious CDS prediction"), so the
conclusion is unchanged and marginally stronger: **still zero entries with
protein-level evidence, now out of 14 instead of 12.**

Recorded because the error ran in the direction easiest to miss — it understated
the evidence *against* this repository's own position. Two function names were
also corrected: 21 of 51 and 33 of 73 are large minorities, not majorities, and
the names said "most".

**And exactly one locus genuinely has no peptide anywhere.** ENSG00000227316 —
from Table S1, the half drawn from *current* annotation rather than from
already-deleted annotation — supported by a single cDNA clone, AK074445.1, and by
no peptide in either protein-evidence dataset in either encoding. The paper states
each of the 60 "has both transcriptional and proteomic evidences supporting their
functionality." For this one the proteomic half is not in the supplement.

### Asking PRIDE and PeptideAtlas directly

The open item above was that neither database had been queried — only UniProt's
acceptance of their evidence. Both were queried on 2026-12-26. **Two of the four
findings go against this repository's position, and one of the corrections is
again mine.**

**First, the parser.** Datasets S3 and S5 were re-read with a real Word 97
piece-table reader instead of `strings`. Reading the piece table gives the
document in order and handles both encodings by construction. It recovered a
locus whose identifier `strings` had truncated mid-number, a 5-residue peptide it
had dropped, and a **misattribution**: two peptides filed under ENSG00000232330
actually belong to ENSG00000221972, which is not one of the 26 loci at all. So
the count for the 26 goes from 51 back to **49**, and peptides-matching-nothing
from 21 to **19**. Both of the misattributed peptides had matched nothing, so
this correction makes the case here slightly *weaker*. The locus counts, the 14
entries and the zero at protein level are unchanged.

**Which database actually carried the claim.** The paper credits "two proteomic
databases, PRIDE and PeptideAtlas". Counted per gene, PeptideAtlas contributed
two peptides to **one** of the 60. The other **59 rest on PRIDE alone**.

**PRIDE: every citation is accurate.** All 72 cited experiments are still in
PRIDE's legacy archive as the per-experiment XML deposited in 2010. Each was
downloaded, verified with a gzip integrity test, and its identifications
extracted. Then every one of the **181** (locus, experiment, peptide) claims was
looked up in the experiment it names. **All 181 confirmed — 147 of 147 distinct
peptides, zero citation errors.** Whatever else is true of this paper, its
bookkeeping for the proteomic evidence is sound, and saying so is part of
checking it.

**PeptideAtlas: none of it reproduces.** Eleven downloadable human builds were
checked — two main builds and nine plasma builds, the oldest from November 2009,
*before* the paper. Every file was size-verified against its `Content-Length`.
Not one of the 148 claimed peptides appears in **any plasma build at any date**,
although the source experiments are plasma datasets. One locus is the exception:
ENSG00000214707 has three peptides in the current main build. The two peptides
the paper itself cites to PeptideAtlas (`PAp00005606`, `PAp00377577`) are absent
from every build, as is `PAp00140670` — the CLLU1 peptide these authors
themselves reported had already dropped out.

**So the distinction is not "right or wrong", it is reported versus reproduced.**
PRIDE is a submission repository: it holds what a submitter deposited, at
whatever confidence the submitter used. PeptideAtlas reprocesses raw files
uniformly and keeps what clears one threshold (FDR 0.0002 in 2016, 0.00008 now).
This paper answers "has a peptide been reported" for all sixty genes, correctly.
Nobody has answered "has it been reproduced under uniform, FDR-controlled
reanalysis" for any of them. That is weaker than saying the evidence was wrong,
and it is what the data support.

**What the evidence is made of.** The ten most-cited experiments cover 44 of the
60 loci, and all ten are human blood plasma — the hardest matrix in proteomics.
Nine of the ten are one submission labelled `Human Plasma Proteome profile(YPRC)`
carrying **no publication reference** at all. Eighteen of the 60 are claimed on a
single peptide, and fifteen of those on one peptide seen in one experiment.
PeptideAtlas calls a protein canonical on "two distinct, uniquely mapping
peptides"; eighteen of these are below that line. The paper never claimed
canonical status, so this is a comparison to a stated standard, not a complaint.

**Uniqueness: the worry does not hold.** All 49 peptides were matched against
every reviewed human entry, isoforms included (42,560 sequences). **42 occur in
no reviewed protein; 7 occur in exactly one — and in all seven that entry is the
locus's own.** None is shared with a different, well-characterised protein, so no
identification here is explained away by a better candidate. This closes the
second open item, in the paper's favour.

**And the peptideless locus has a mundane explanation.** Table S1 and Dataset S3
are both 27 long and are not the same 27: ENSG00000227316 is in Table S1 with no
peptide row anywhere, and ENSG00000230891 has a peptide row in S3 and is not in
Table S1. That reads as one substitution while assembling the supplement.

### Is that absence worth anything? Two holes, both closed

The section above had two holes, and the number could not be used until both were
closed. **One of them required walking back part of my own emphasis.**

**Could PeptideAtlas have found them at all?** A search engine only reports
peptides present in the protein database it searches. If these predicted ORFs
were not in that database, their absence is guaranteed by construction and means
nothing. So the 2010-05 plasma build's own search database was downloaded and
checked: **131 of the 148 claimed sequences are in its real entries**, decoys
excluded, and not one matches only a decoy. PeptideAtlas was looking for these
sequences. (For the other 17 the absence is uninformative, and they are not
counted.)

**Are the claimed peptides a fair sample?** No — and this was the serious
objection. These 148 were selected *because* they map to unannotated ORFs, so
they are the obscure tail of the data by construction, while most peptides in a
plasma run belong to abundant, well-studied proteins that any reanalysis
redetects. Some shortfall is expected for reasons with nothing to do with
identification quality.

**The control.** Every peptide from all 72 experiments was pooled (315,078
distinct) and bucketed by how many of those experiments contain it — a
within-data proxy for how solid the identification was, requiring no annotation
at all. Claimed peptides are then compared only against other peptides seen in
the *same number of the same experiments*.

| seen in | other peptides | recovered | rate | claimed | recovered | rate |
|---|---|---|---|---|---|---|
| 1 experiment | 250,817 | 72,510 | **28.9%** | 120 | 0 | **0.0%** |
| 2 | 42,030 | 13,949 | 33.2% | 18 | 2 | 11.1% |
| 3–5 | 18,752 | 6,876 | 36.7% | 8 | 1 | 12.5% |
| 6–10 | 2,794 | 1,367 | 48.9% | 0 | 0 | — |
| 11+ | 538 | 432 | 80.3% | 1 | 0 | 0.0% |

**Expected 44.4, observed 3** (P ≈ 8×10⁻¹⁶). The selection effect does not
explain the shortfall: matched against peptides of equal reproducibility from
the identical experiments, these are recovered at a small fraction of the
expected rate.

**And the walk-back.** The previous section leaned on "zero in any plasma build
at any date", including builds predating the paper. That is true but nearly
empty. The 2009-11 and 2010-05 plasma builds are small enough that the matched
expectation is only **3.0 peptides**, so observing zero carries P ≈ 0.05 and
settles nothing. The current plasma build gives expected 8.3, P ≈ 2×10⁻⁴ —
suggestive, not strong. **The result that actually holds is against the current
main build**, which is where the bulk of the reprocessed evidence is. The older
plasma builds are consistent with the finding, not support for it, and the
earlier framing overstated them.

### The calibration, redone exactly — and it got stronger

When the current build's search database finished downloading, the section above
turned out to have two faults. **The correction makes the result stronger, which
is the direction that deserves the most suspicion here**, so both the method
fault and the revised numbers are recorded rather than quietly swapped in.

**Fault one, mine: `grep -oF -f patterns` reports non-overlapping matches.** With
315,078 patterns, a peptide nested inside another matching peptide is never
printed, so membership testing by grep silently *undercounts*. It placed 148,719
pooled peptides in the search space; exact Aho-Corasick matching, which reports
every overlapping hit, places **178,065** there — a fifth more. (The 2010 figure
of 131 was computed by whole-blob substring tests, not grep, and is exact. It
stands.)

**Fault two: the search space was only ever checked for 2010.** The strong claim
is against the *current* main build, whose database is a different and much
smaller search space for these sequences — **95 of the 148, not 131**. So the
previous section left its own headline comparison carrying exactly the hole it
had just closed elsewhere. Part of the modern absence is simply that these
sequences are no longer being looked for: they have been leaving the protein
databases for the same reason the annotation retired their genes.

Redone with both groups restricted to the current search space, exact matching:

| seen in | other peptides | recovered | rate | claimed | recovered | rate |
|---|---|---|---|---|---|---|
| 1 experiment | 141,334 | 72,418 | **51.2%** | 81 | 0 | **0.0%** |
| 2 | 23,410 | 13,937 | 59.5% | 10 | 2 | 20.0% |
| 3–5 | 10,918 | 6,869 | 62.9% | 3 | 1 | 33.3% |
| 6–10 | 1,836 | 1,364 | 74.3% | 0 | 0 | — |
| 11+ | 472 | 432 | 91.5% | 1 | 0 | 0.0% |

**Expected 50.3, observed 3, among 95 searchable claimed peptides** (P ≈ 3×10⁻¹⁸).
Restricting *raised* the baseline rather than lowering it — from 28.9% to 51.2%
for peptides seen once — because roughly half of all these experiments' peptides
are unsearchable in the current database too, and the earlier unrestricted
baseline was diluted by them. The earlier figure (expected 44.4, P ≈ 8×10⁻¹⁶) was
therefore conservative rather than inflated, but it was computed the wrong way
and is superseded.

**What would overturn it.** The comparison still assumes that two peptides seen
in the same number of the same experiments are comparably easy to redetect. It
does not model length, charge or ionisation efficiency, and these claimed
peptides run longer than average (median 17, up to 46 residues). A control
matched on physicochemical detectability rather than on reproducibility could
shrink the gap. That control has not been run, and until it is, this is the
honest ceiling on the claim.

### The detectability control: the last gap, closed

The section above named one objection it could not answer: a mass spectrometer
does not see all peptides equally, so if the claimed peptides were physically
harder to detect than the ones they were compared against, the shortfall would be
chemistry rather than evidence quality. That control has now been run.

**First — and this corrects me — the claimed peptides are not unusual.** The
previous section offered length as the likely confound, saying they "run longer
than average". They do not. Against the 177,970 searchable background peptides
from the same 72 experiments:

| | claimed (95) | background (177,970) |
|---|---|---|
| median length | **16** | **16** |
| mean length | 17.7 | 16.9 |
| ends in K/R | 88.4% | 91.3% |
| no missed cleavage | 38.9% | 42.2% |
| mean basic residues | 2.14 | 2.05 |
| contains cysteine | 44.2% | 33.8% |

The medians are identical and the means differ by 0.8 of a residue. I had
compared the claimed median against nothing and asserted a difference that is not
there — and it was the specific reason I gave for doubting the result, which is
why it is named rather than quietly dropped. The only real difference is
cysteine, ten points higher.

**The control.** Each claimed peptide is now compared only against background
peptides sharing its length band, whether it ends in K or R, its missed-cleavage
count, whether it contains cysteine, and how many of the 72 experiments saw it.

**Expected 46.6, observed 3** (P ≈ 1×10⁻¹⁶), with all 95 peptides finding strata
holding at least 30 controls. Requiring at least 100 controls per stratum
instead: 92 peptides matched, expected 45.9, still 3 observed. Adding
detectability to the match moved the expectation from 50.3 to 46.6 — about seven
percent. The confound is real and it is small.

**How big would an unmeasured property have to be?** Matched controls are
recovered 49.1% of the time; these peptides 3.2%. Any remaining physical
explanation would have to suppress detection roughly **fifteenfold**, in peptides
that are otherwise compositionally ordinary, while leaving the underlying
identifications genuine. That is the shape of the claim now, and no further
confound has been named.

## Going after the raw spectra

The detectability control closed every confound that a peptide's sequence can
show. One was left: something about how a peptide behaves inside the mass
spectrometer that no sequence feature captures. Only the instrument's own output
can settle that, so all 72 cited PRIDE experiments were downloaded in full — 0.5
GB, every file gzip-verified, 0 failures — and their `mzData` sections opened.

### Most of this evidence has no measurement attached

Legacy PRIDE let a submitter deposit identifications with or without the spectra
behind them. Most of these chose without.

| | count |
|---|---|
| cited experiments | 72 |
| deposited any spectrum | 35 |
| **deposited none at all** | **37** |
| claims resting on an experiment with no spectra | **139 of 181** |
| **loci with no spectrum behind any claim** | **33 of 60** |

Every one of the seventeen experiments in the YPRC plasma cluster — the single
largest source of the paper's evidence, and the submission carrying no
publication reference — deposited **zero** spectra.

For 139 of the 181 claims there is nothing to re-examine. Not by PeptideAtlas,
not by the authors, not here. The measurement was never deposited anywhere.

### What is deposited answers the question anyway

Every identification, spectra or not, carries its search engine's scores. A
SEQUEST Xcorr *is* a measure of how well a spectrum matched a sequence — the
very thing the raw data was wanted for. Across 843,622 identifications:

Against the criteria of the era — Washburn, Wolters & Yates 2001, *Nature
Biotechnology* **19**:242, read at source and not recalled: ΔCn ≥ 0.1 regardless
of charge, +1 Xcorr ≥ 1.9, +2 Xcorr 2.2–3.0 (or >3.0 regardless), +3 Xcorr >3.75
— **1 of 195** scored claims qualifies. Tryptic status was not required here, so
this is the most lenient possible reading and the failure count is a lower bound.

**And the control nearly erases that result, so it is stated plainly:** only
**2.29%** of the 742,460 other identifications in the same files qualify either.
These deposits were not filtered — the YPRC files declare `<Threshold>0.0</Threshold>`
outright. The claimed peptides sit at the **42nd percentile** of their own files:
entirely ordinary members of a population that is itself almost all below the
bar its own era set.

That is the finding. The claimed identifications are not unusually bad. The
whole deposit is unfiltered search output, and the claims are typical of it.

### The 47 spectra that do exist

Each claimed identification with a spectrum was scored by how much of that
spectrum its assigned sequence explains, using b/y ions at ±0.5 Da, with the same
sequence **reversed** and **shuffled** as decoys. All masses were derived from
NIST monoisotopic atomic masses combined with residue elemental compositions —
no recalled mass table — and the pipeline was validated by reproducing the
deposited precursor masses as the expected 0/+1/+2/+3 Da isotope ladder.

| | share of top-50 peaks explained |
|---|---|
| claimed, assigned sequence | **5.3%** |
| claimed, sequence reversed | 2.4% |
| claimed, sequence shuffled | 1.8% |
| matched controls, assigned sequence | **7.6%** |

The claimed spectra beat their own decoys — 34 of 47 individually, paired
permutation *p* < 0.0001. **These are not noise.** But matched controls from the
same file, same charge state and same length band explain more (*p* = 0.0027),
and **not one of the 47** explains even a fifth of its own top peaks, a bar 6.9%
of controls clear.

### The confound was answered backwards

The worry was that these peptides are physically hard to see. They are not —
the detectability control already showed they are ordinary, and the spectra that
exist do support their assignments above chance. The problem is different and
worse: three quarters of this evidence was deposited with no measurement
attached, and what remains was deposited without being filtered.

This does **not** undercut the earlier recovery calibration. That comparison
pooled peptides from these same 72 experiments, so both arms share the missing
raw data equally. Controls reach PeptideAtlas because *other* studies also saw
them, not because these files carried spectra — neither group's did.

## Attacking our own best case: BSC4 revisited

BSC4 is this repository's highest-scoring candidate for a new part — 2 of 3 on
the stated bar, and the only entry on rung 5 with any function evidence at all.
The point of this slice was to attack it, not defend it. Three things were found
at source, and two of them weaken our own case.

### The gene is named for stop-codon bypass

This was never recorded here. Namy et al. 2003 (*Nucleic Acids Res* **31**:2289,
PMC154216) searched the yeast genome for **SORFs** — two open reading frames
separated by a single stop codon — and named the hits **BSC, for Bypass of Stop
Codon**. BSC4 is their YNL269W.

Their table gives ORF1 = **396 bp**, which is exactly the **132 codons** this
repository already recorded as BSC4's length — the same gene, confirmed
independently — with a further **321 bp** beyond the stop. BSC4 alone among the
BSC genes carries the `STOP-CAA N(-A)A` context "very similar to the sequence
first identified in the TMV virus", and an 18 bp fragment of it alone gave **9%
readthrough**. Only IMP3 and BSC4 responded to Sup35p depletion, making both
bona fide eRF3-dependent readthrough.

So roughly a tenth of what this locus produces is a longer protein, running on
through DNA that the 132-codon figure does not include.

### The half of the bar BSC4 passes is contested

From Weisman 2022 (*J Mol Evol* **90**:244), an author sympathetic to de novo
genes, on the synthetic lethality that is the whole of BSC4's function evidence:

> It is not clear if BSC4, and not some other feature captured by the deletion,
> is responsible for this phenotype.

SGD's own curation, queried 2026-12-27 through its REST API, shows how thin that
evidence is:

| | |
|---|---|
| curated interaction records for YNL269W | 141 |
| **classified high-throughput by SGD** | **141 of 141** |
| genetic records | 139 (131 from Costanzo 2016 alone) |
| synthetic lethals — the whole function case | **2**, both from Pan et al. 2006, nothing since |
| physical records | 2, both **Affinity Capture-RNA** |
| **proteins known to dock with Bsc4p** | **0** |

Twenty years on, the entire function case is two records out of 141, from a
single 2006 genome-wide screen, never replicated in a dedicated experiment — and
the only physical evidence pulls down the *transcript*, not the protein.

**The half is NOT flipped to failing, and the reasoning matters more than the
call.** Pan et al. confirmed both interactions by random spore analysis inside
their own study, which is real evidence. Flipping it would also be
over-correcting in exactly the direction that suits this repository's thesis —
the bias this work exists to guard against. It is recorded as **contested**, and
both scores are reported: **2 of 3 as scored, 1 of 3 if the caveat stands.**

### What the product actually is

Bungard et al. 2017 (*Structure* **25**:1687, abstract at source; Elsevier body
paywalled) did the structural work. Both sides belong in the record:

- **Native-like:** soluble compact oligomers, high β-sheet content, a hydrophobic
  core, cooperative reversible denaturation.
- **Non-native-like:** no specific quaternary state, a continuous distribution of
  oligomer sizes, binds dyes indicative of amyloid oligomers or molten globules.

Their own summary: **"a rudimentary fold"**.

### The ancestor may not even have been untranslated

Cai et al. already established that the orthologous noncoding sequences in
*S. paradoxus*, *S. mikatae* and *S. bayanus* are transcribed. Weisman adds
ribosome-profiling signal at the *S. paradoxus* locus, ~0.2 RPKM, which she calls
"suggestive of ancestral 'leaky' translation".

Weight that as weak, and it is labelled weak here: it is the review author's own
reanalysis of McManus et al. 2014, hedged, with no methods given, at a level near
any profiling noise floor. It is not the data authors' own conclusion. But it
points the same way as the transcription finding — the raw material was not inert
DNA, and may not have been untranslated DNA either.

## Knowles and McLysaght's three, given the sixty's test

The same proteomics test that emptied Wu, Irwin and Zhang's sixty, applied to
the only other case on rung 5 that names its creating substitutions. Two of the
three go the way the sixty went. **The third does not**, and that is the result
this section exists to report.

### None of the three is at protein level

UniProt, queried fresh 2026-12-27. Lengths match the 121–163 aa range Knowles
and McLysaght reported, so these are their ORFs. NCBI annotates all three as
ncRNA today.

| gene | accession | length | protein existence |
|---|---|---|---|
| CLLU1 | Q5K131 | 121 aa | Evidence at transcript level |
| C22orf45 / ADORA2A-AS1 | P86434 | 159 aa | **Uncertain** — *"CAUTION: Product of a dubious CDS prediction."* |
| DNAH10OS | P0CZ25 | 163 aa | Evidence at transcript level |

### PeptideAtlas, both downloadable main builds

| | CLLU1 | C22orf45 | DNAH10OS |
|---|---|---|---|
| 2016-01 build (1,166,164 peptides) | 0 | 0 | 0 |
| 2026-01 build (5,367,334 peptides) | **0** | **3** | 1 |

**HIIYSTFLSK (PAp00140670)** — the peptide the literature itself named as
evidence for CLLU1's translation — is **absent from both builds**. That
independently confirms Wu, Irwin and Zhang's note, reached here by a separate
route for the second time.

### The finding that cuts against this repository

PeptideAtlas's own canonical rule is *"proteins seen with 2 distinct, uniquely
mapping peptides"*. **C22orf45 has three.**

Uniqueness was tested the hard way, against PeptideAtlas's **own search
database** rather than a convenient subset:

| | |
|---|---|
| entries in the 2026-01 search database | 2,445,796 |
| of which decoys | 1,052,602 |
| **real entries searched** | **1,393,194** |
| entries containing each of the four peptides | **exactly one — its own protein** |

So the gene that UniProt calls a dubious CDS prediction, and NCBI annotates as
noncoding RNA, **clears the proteomics bar that all sixty of Wu, Irwin and
Zhang's genes failed.**

Three authorities disagree about one locus:

- **PeptideAtlas:** three uniquely mapping peptides, above its own canonical rule.
- **UniProt:** "Uncertain", *"Product of a dubious CDS prediction."*
- **NCBI:** ncRNA, ADORA2A-AS1.

This repository records the disagreement rather than picking the congenial side.
DNAH10OS's single peptide is below a rule that needs two; CLLU1 has nothing.

## Red team: this repository against itself

Every other module here audits somebody else's figures. After four days spent
dismantling the evidence for sixty claimed human genes, the honest counterpart is
to turn the same treatment on the two numbers every conclusion leans on — the
measurement ceiling and the blind-jump limit. `bitrate/redteam.py` is that audit.

Six findings. **Two were defects and are fixed in place, and both fixes make this
repository's argument weaker.**

| # | target | problem | status |
|---|---|---|---|
| 1 | `scaling.empirical_hole` | claimed emptier than it is | **fixed** |
| 2 | `scaling.LARGEST_DNA_LIBRARY` | unverified and 10× low | **fixed** |
| 3 | `scaling.hole_is_unreachable` | unexplained +5 bit slack | documented |
| 4 | `threshold.jump_limit` | one trial per cell, unstated | stated |
| 5 | best-measured-building | measures target, not building | stated |
| 6 | cells-ever | abstract only, conversion inferred | already honest |

### Finding 1 — the hole was overstated, in our favour, in our own words

`scaling.py` said *"no measurement of any kind exists"* between 42 and 176 bits.
Its own table contradicts that **three lines above**, and four entries sit inside
the interval:

| bits | method | entry |
|---|---|---|
| 46.0 | alignment | Durston 2007, ankyrin repeat |
| 53.2 | landscape | Gianni 2026, matured QT45 fold |
| 76.4 | patterned | Taylor 2001, chorismate mutase |
| 79.7 | computed | Tian and Best 2017, commonest |

The true claim is that nothing has been **counted in a pool** there. Fixed, and
`scaling.what_is_inside_the_hole()` now reports the four so the overstatement
cannot come back.

### Finding 2 — the ceiling rested on a constant we never checked

`LARGEST_DNA_LIBRARY` was `1e14` and carried this repository's own `[summary]`
marker — surveyed, never read at source — while the entire measurement ceiling
and the "unreachable hole" claim rested on it.

Checked at source: Komarova & Kuznetsov 2019, *Molecules* **24**:3598 — *"it is
generally believed that a library comprising 10¹⁵ molecular species is enough for
successful aptamer isolation and, at the same time, is relatively simple to obtain
during chemical synthesis"*, and larger libraries are used, though they *"are not
fully represented"*.

So the constant was an order of magnitude low and the ceiling moved **46.5 → 49.8
bits**. The uncomfortable consequence: there is now an **8-bit band, 42 to 50
bits, that existing libraries can reach and in which nothing has been counted
anyway.** The instrument limit does not explain that part of the hole.

The protein figure (`1e13`) is still unverified and still carries its `[summary]`
marker; a test now enforces that it keeps it.

### Finding 4 — one trial per cell, never stated

`jump_limit(cells)` is `log2(cells)`: one draw per cell, for one target. It cuts
both ways and neither direction is bounded here.

- **Upward:** a cell replicates its genome and presents mutations at many loci, so
  one cell can offer many trials. Every 1000× in trials per cell adds ~10 bits.
- **Downward:** cells in a lineage share ancestry, so a clonal population of 10¹²
  is nowhere near 10¹² independent draws at one locus — potentially removing far
  more orders than the first consideration adds.

`window.py` already makes the larger correction (*which* cells can count, taking
10⁴⁰ down to 10³⁵–10³⁸ for the flagellum), so the limit is not used naively. The
per-cell trial count is simply never addressed.

### Finding 5 — the 3.3-bit headline measures the target, not the building

`devolve.py` reports "best measured case of building … at 3.3 bits". The figure
comes from Yona 2018: **4 of 40 random 103-base sequences were active promoters
with no mutation at all**, so F = 0.1 and I = 3.3 bits.

That is the information content of *being a promoter* — correct for `levels.py`,
which asks what each level of function costs. It is **not** the information
evolution supplied. For 4 of the 40, evolution supplied **none**.

The accurate statement is stronger for this repository's thesis, not weaker: *the
most expensive thing anyone has watched evolution build is a function so common
that a tenth of random sequence already has it.*

### What survives

| | claim |
|---|---|
| **holds** | nothing has been counted above about 42 bits |
| **shrinks** | the hole is beyond reach of any experiment — 42 to 50 bits is reachable and uncounted |
| **holds** | the blind-jump limit caps a single simultaneous draw near 130 bits (but bounds all-at-once only, which nobody claims) |
| **holds** | measured construction tops out far below the hard cases |

**No conclusion is overturned. One is shrunk, and it is the centrepiece.**

## The experiment that would price a first interface

Thread 5's standing verdict is that **no measured cost exists** for a first
protein–protein interface arising unguided: all four items in the interface table
supply design, and two are re-specification of something that already worked.
Since the data does not exist, the contribution is to specify the experiment
exactly — `bitrate/firstinterface.py`.

### What it must satisfy

Each condition is here because one of the four existing items fails it. This is
not a wish list; it is the list of ways the question has been dodged.

| # | condition | the study that fails it |
|---|---|---|
| 1 | no scaffold — random sequence, not a folded natural framework | PANCS-Binder uses an affibody |
| 2 | no computational triage between library and assay | Yang 2026 triages by docking |
| 3 | target fixed, not co-evolved or induced | the complementarity test, applied to the experiment |
| 4 | a **first** interface, not a re-specified one | ParD3/ParE re-specifies between recent paralogs |
| 5 | readout fixed before the library is seen | engineered readouts choose the threshold |

### How big it has to be

Platform capacities read at source from Fan et al., *Acta Pharm Sin B*
(PMC11365444): yeast display 10⁷, phage display 10¹⁰, ribosome/mRNA display
10¹². **Sources disagree by orders of magnitude** — other reviews put cell-free
display at 10¹³–10¹⁵ — so both figures are carried and the verdict can be read
either way.

| density | bits | library for 3 hits | reachable now | if optimistic |
|---|---|---|---|---|
| 10⁻⁸ | 26.6 | 3×10⁸ | yes | yes |
| 10⁻¹⁰ | 33.2 | 3×10¹⁰ | yes | yes |
| 10⁻¹¹ | 36.5 | 3×10¹¹ | **yes** | yes |
| 10⁻¹² | 39.9 | 3×10¹² | no | yes |
| 10⁻¹³ | 43.2 | 3×10¹³ | no | yes |
| 10⁻¹⁵ | 49.8 | 3×10¹⁵ | no | no |

The wall sits at **3×10⁻¹² (38.3 bits)** on verified capacity, or 3×10⁻¹⁵ (48.2
bits) if the optimistic reviews hold.

### The uncomfortable answer

This repository's own anchors imply a density around 10⁻¹¹ — because 42 of 96
targets in the best existing study gave nothing in 10¹⁰ trials *with* a designed
scaffold, and an undesigned library must do worse than that.

**At 10⁻¹¹, the experiment is reachable today.** A 3×10¹¹-member library is
inside cell-free display's verified capacity. So the wall is not where the money
runs out.

*Correction, the same day.* The first draft of this section went on to say that
the experiment was therefore "possible and nobody has run it." **That was wrong,
and the next section says why.**

What stops it is not money or materials: 10¹² molecules is about 1.7 picomole of
DNA, a routine quantity. The binding constraint is carrying that many *distinct*
sequences through synthesis, translation and several rounds of selection without
losing diversity — which is exactly why transformation caps the cell-based
platforms and why the cell-free ones exist.

### A negative result would still be a measurement

A library of N with no hits bounds the density below 3/N at about 95% — the rule
of three, which `binderdensity.py` already uses. **Zero at a stated N is the
number thread 5 has never had.**

### What this would and would not settle

Per the standing framing note in `TRACKING.md`: this prices **one** interface.
That is level 1 of six. It says nothing about hundreds to thousands of parts per
cell working together, trillions of differentiated cells in a body, organs with
distinct functions, dependencies between them, or the signalling that connects
them — and nothing about whether any of it fits the available time. A number here
would close the smallest gap in the stack, not the stack.

## Why nobody has run it — except that somebody did

The user asked the obvious next question: *why has nobody run the 3×10¹¹ library
experiment?* The first thing to do with a question like that is test whether its
premise is true, and it is not. The premise came from this repository's own
four-item interface table rather than from the literature.

### Somebody ran it, at thirty times the scale, in 2001

Wilson, Keefe & Szostak 2001 (*PNAS* 98:3750–3755, PMC31124, read at source)
selected from **6.7×10¹² displayed peptides of 88 random amino acids**,
explicitly "without the aid of disulfide bridges or engineered scaffolds",
against **streptavidin** — a protein target — and recovered **20 distinct
binders** with dissociation constants down to **5 nM**.

That is conditions 1 (no scaffold), 2 (no triage) and 4 (not a re-specification)
satisfied, at **22×** the library size this module said was required.

*Second correction, also the same day.* My first pass at this section was written
from the abstract and got four numbers wrong, so I read the Methods and Results.
The corrections are below, and two of them matter a great deal. **The abstract's
"≈10¹³" is a rounding**; Methods says "we estimated the number of displayed
peptides in the sample to be 6.7 × 10¹²", and calls that the library's complexity
"because it contains virtually no redundancy" — an assertion, not a census.

### The count is a floor, not a frequency

I divided 20 by the library size and reported a density. **That was wrong in
kind.** The 20 is the number of *distinct sequences among 33 clones picked after
seven rounds of selection*, by which point **61% of the pool bound and eluted**.
Seven rounds of exponential amplification plus a 33-clone sample destroys the
starting frequency.

What survives is one-directional and still valuable: **at least 20 distinct
members of 6.7×10¹² could bind streptavidin**, so the density is **at least**
3×10⁻¹² and the information content is **at most 38.3 bits**. There is no upper
bound on the density from this experiment, because the pool was never counted
before round one. Note where 38.3 bits lands: **below** the 42-bit floor of the
empirical hole, so it does not intrude on that claim.

### What survives on the target, and it is narrower and better evidenced

Condition 3 is the one the study dodges, and it dodges it in the choice of
target:

- **19 of the 20 binders carry an HPQ motif** (not all 20, as I first wrote), and
  the paper states that "The HPQ motif inserts itself into the biotin-binding
  cleft", citing crystal structures. The selection found a pocket, not a surface.
- **5 of 20 carry two HPQ motifs** (not "most", as I first wrote), spanning two of
  streptavidin's four biotin sites — so avidity on a tetramer is part of the
  nanomolar figures for those clones, but it is a quarter of them, not a majority.
- **HPQ was already known** to bind streptavidin "with micromolar affinity", and
  Strep-tag II is an optimisation of that same consensus. So the selection
  **rediscovered** a known ligand-mimicking motif.
- Context still matters: the non-selected `HPQ`–19–`HPQ` construct bound at
  **0.16%** against selected clone SB1's **86%** at the same spacing. *That
  comparison is this repository's*, read off one column of Table 2; the authors'
  own comparison is that the construct "bound only 4-fold better than the single
  Strep-tag II sequence."

### And the library was biased toward the answer — the authors say so

This is the strongest thing in the paper for thread 5, and it is the authors'
own observation, not a hostile reading.

| Where | Incidence of HPQ |
| --- | --- |
| Reading frame 1 | 1 in 45,000 |
| **Reading frame 3** | **1 in 64** |
| Unbiased random sequence | 1 in 193 |

**Frame 3 is the frame the selection enriched.** The winners got there by
frameshifts — which also destroyed the library's designed secondary-structure
patterning, and that patterning was not incidental either: **89% of the library
was binary-patterned** for helix (44%) or strand (45%), with only **11%**
unpatterned random sequence. So condition 1 is satisfied only in the weaker sense
that no *natural* framework was used.

Put together: the largest unconstrained protein selection ever run was decided by
a **3-fold compositional enrichment** of a three-residue motif that was *already
known to fit the target's pocket*, in a reading frame that the library's own
construction made motif-rich.

### The caveat is contemporaneous, not hindsight

Larry Gold's commentary in the same journal three weeks later (*PNAS* 98:4825–
4826, PMC33119, read at source) lists among the contributors to the low *K*d
values "the slight bias in favor of HPQ sequences in their libraries (given that
HPQ was a known consensus motif for streptavidin binding from previous work)."
He credits the affinities **mainly to library diversity**, and he is enthusiastic
about the method — "The present work is a large step forward" — so this is not a
critic's framing. **The HPQ qualifier was visible to the field in 2001.**

So the experiment prices *rediscovery of a known motif in a deep, famous ligand
pocket, from a library enriched for that motif*. It does not price
**complementarity to an arbitrary protein surface**, which is the thing thread 5
has never had a number for.

### The other mega-library success is optimisation, not a first interface

The MDM2 work (PMC3057987) also selects from large random libraries, but
explicitly to improve on **DI**, a known phage-derived binder, at MDM2's known
**p53-binding cleft**. Same pattern: a peptide-accommodating pocket, and a
starting point that already bound. It fails condition 4 outright.

### The denominator is unpublishable

Even if the experiment were run against an arbitrary surface and found nothing,
the result would likely never appear. Verified at source — Trifonov, Sames &
McAllister 2026, *Biochemistry* 65:1998, PMC13348032: "It is likely that this is
a much more common occurrence than is suggested by reports in the literature, as
'failed selections' are not easily publishable."

**This is the structural reason the number does not exist.** The field publishes
hits. A frequency needs the misses.

### And condition 5 is incompatible with ordinary good practice

Selections are *tuned* — stringency, number of rounds, counter-selection — until
enrichment appears. That is necessary to get anything at all, and it is exactly
what makes the resulting hit count uninterpretable as a frequency. Condition 5
(report the raw count at a stated N, tuned or not) asks experimentalists to do
something that would make their own paper weaker. Nobody does it, and the reason
is not conspiracy; it is incentive.

### Where this leaves the thread

| Was | Is |
| --- | --- |
| No experiment at this scale has been run | One has, at 6.7×10¹², in 2001 |
| The gap is scale | The gap is **target choice**, **library composition** and **the missing denominator** |
| 3×10¹¹ would settle it | 3×10¹¹ against a *pocket-free* surface, from an *unpatterned* library, might |
| 20 binders / 10¹³ = a density | 20 survivors of 7 rounds = a **floor** on density, so a **ceiling** of 38.3 bits |

The specification in the previous section stands unchanged — all five conditions
still name real dodges. What changed is which condition does the work. It is
condition 3, not the library size, and the honest statement of thread 5's gap is
now: **the scale is routine; the target has never been arbitrary, and the
failures have never been counted.**

## How many trials does a cell actually offer?

The red team's fourth finding was that `threshold.jump_limit(cells) = log2(cells)`
quietly assumes **one trial per cell**, and that the assumption cuts both ways
with *neither direction bounded*. `trials.py` bounds both. The answer runs
against this repository's interest, which is why it is here.

### At one locus there is no multiplier at all

A cell carries **one allele** of any given locus. So at one locus, one cell is one
trial, and the trial count cannot exceed the division count, which is the cell
count. Mutations elsewhere in the genome are not trials at *this* locus. The
upward correction the red team worried about — "a cell presents mutations at many
loci, so one cell is many trials" — **does not apply to a specific-locus target.**

### And when you widen the target, the two terms cancel exactly

It applies only if the function may arise at *any* locus. Then trials multiply by
L, the number of loci: **+log2(L) bits**. But the moment you say "any locus," the
rate governing the supply of new variants is the **whole-genome** rate, and the
per-locus rate is that divided by the same L: **−log2(L) bits**.

| Loci | Wider target | Diluted supply | Net |
| --- | --- | --- | --- |
| 64 | +6.0 bits | −6.0 bits | **0** |
| 4,000 | +12.0 bits | −12.0 bits | **0** |
| 4,000,000 | +21.9 bits | −21.9 bits | **0** |

What is left is a bound with **no locus count in it at all**:

> distinct variants ever tried ≤ **μ × divisions**

where μ is mutations per genome per generation, and one cell is one division.

### So the correction is log2(μ), and it is usually negative

Cells-ever counts **cells, not genotypes**. Sibling cells carry their parent's
sequence; a new variant appears only in the division where a mutation occurs.

| μ | Correction | Corrected limit at 10⁴⁰ cells | Is `log2(cells)` generous? |
| --- | --- | --- | --- |
| 10⁻³ | −10.0 bits | 122.9 | **yes** |
| 10⁻² | −6.6 bits | 126.2 | **yes** |
| 10⁻¹ | −3.3 bits | 129.6 | **yes** |
| 1 | 0.0 bits | 132.9 | no |
| 10 | +3.3 bits | 136.2 | no |
| 10² | +6.6 bits | 139.5 | no |

**Whenever μ < 1, `log2(cells)` over-counts the real search.** The standing
~133-bit blind-jump limit is therefore already *too kind* to unguided search, and
this says by how much. The case that goes the other way — μ > 1, which
large-genome organisms are usually said to be in — is included rather than
hidden, and it is still only +log2(μ) bits.

**Bounded: −10 to +6.6 bits**, against the ~133 bits it corrects. Not unbounded,
and small.

### μ, measured

Drake 1991 (*PNAS* 88:7160–7164, PMC52253) — **read at source, body included.**
PMC serves the 1991 body only as page images; the user supplied the PDF, and the
body settles the one thing the abstract left open.

**The denominator.** The abstract's "the entire genome (or its nonfrivolous
fraction)" reads like it might mean coding DNA only. It does not describe the
calculation. Methods state it outright: the rate is "the mutation rate μ<sub>g</sub>
of the entire genome (multiplying μ<sub>bp</sub> by the number of base pairs per
genome)", and the quantity sought is "the mutation rate per entire genome per
round of DNA replication." **Whole genome, per replication.** No coding-fraction
correction is in it.

**The value and its spread.** Drake estimated 13 genomic rates and set aside 2 as
"outliers by both biological and statistical criteria". The remaining **eleven**
were read out of the body one at a time:

> 0.00187, 0.00192, 0.00238, 0.00238, 0.00326, 0.00334, 0.00375, 0.00381,
> 0.00417, 0.00432, 0.00463

**That set checks itself against Drake's own summary.** Its mean is **0.00326**
against his stated 0.0033, and its spread is **2.476-fold** against his stated
"approximately 2.5-fold". Both reproduce, so these are his eleven.

| | |
| --- | --- |
| Correction at the mean | **−8.3 bits** |
| Across all eleven rates | −9.1 to −7.8 bits (**1.3 bits wide**) |
| Genome sizes spanned | **6,500-fold** |
| Per-base rates spanned | **16,000-fold** |
| Sign flips only above | **303×** Drake's mean |

**The invariance is the real result.** Genome sizes vary 6,500-fold and per-base
rates 16,000-fold, yet the per-genome rate varies 2.5-fold — **1.3 bits of spread
across the whole set.** That makes this one of the better-pinned numbers in the
repository. The correction is **−8.3 bits**, and it would take a 300-fold error
in μ before it even changed sign.

### What this does not settle

Drake covers **DNA-based microbes only** — no RNA virus and no multicellular
eukaryote figure is established here, so the μ > 1 end of the sweep rests on
nothing read at source. His rates come from cells "growing in an often rich
mixture of nutrients in a usually aerobic environment," so stress-induced and
starvation mutagenesis are outside them. And *per round of DNA replication* is
not *per generation* once a lineage runs more than one replication per division.
It also assumes every division is an independent draw — **clonal
interference and selective sweeps both violate that**, in the direction of fewer
effective trials still. And it resizes the search without saying anything about
what is being searched for, or whether the variants are reachable from one
another; that last is `paths.py`, and it is a separate cut.

## What a round of selection actually selects for

The other open question from update 30: **has anyone deposited round-by-round
counts that would supply the missing denominator?** Two papers now sequence the
naive library and every selection round. The answer is still no, and the reason
is more interesting than the absence. `enrichment.py`.

### Enrichment is not evidence of binding — and the authors say so

Plessers et al. 2021 (*Int J Mol Sci* 22:5513, PMC8197208) sequenced naive, round
1, round 2 and round 4 of two phage display selections.

**The FTO selection:**

| Clone | Naive | R1 | R2 | R4 | Fold | |
| --- | --- | --- | --- | --- | --- | --- |
| FTO canonical | 67.69% | — | — | **5.74%** | 0.08× | the intended clone |
| FTO INS25 | 1.06% | 19.88% | 25.24% | **28.49%** | 27× | insertion artifact |
| FTO INS1 | 0.01% | — | — | **8.05%** | **805×** | frameshift artifact |
| FTO DEL2 | **0%** | — | — | **7.39%** | n/a | frameshift artifact |

The clone the experiment was built around **lost twelvefold**. A frameshift mutant
that was *undetectable in the naive library* reached 7.39%. Their verdict,
verbatim: **"This amplification bias appeared to be stronger than affinity-based
target selection."** The cause was "loss of expression of the FTO-ssG3P fusion
product rather than target binding."

**And the motifs a sequencing-only analysis would have published as hits:**
`xxxLR` went 1.32% → 34% and `xxxSI` went 0.06% → 26%. The authors call them
"not m6A affinity-enriched, but **false positives**."

### The point this adds: the artifacts enriched *harder* than the hits

| | Fold enrichment |
| --- | --- |
| Best "hit" motif (`xxxSI`) | 433× |
| Best frameshift artifact (`INS1`) | **805×** |

**So the magnitude of enrichment cannot separate a binder from a propagation
advantage.** The artifact wins. And in a growth competition with **no target and
no induction**, a phagemid still rose **10,000-fold overnight** in pure culture.

### But not always — which is why this is not a general debunk

The same paper's AlkB selection went the other way: the canonical clone rose from
77.09% to 85.79% and the insertion mutant fell from 17.22% to 4.28%. The authors
write that "the observed AlkB patterns potentially result from phenotypic
selection for genuine target binding." **One of two selections in one paper was
dominated by amplification.** That is a reason to demand controls, not to dismiss
selections.

### The physical library is not the advertised library — measured

Sloth et al. 2022 (*Viruses* 14:2402, PMC9697088) titred a commercial NEB Ph.D.-12
library against its own specification, over 5,418,602 clean reads:

> "each unique sequence has 100 copies in 10 µL (10¹¹ pfu), which is the standard
> recommended input for biopanning. However, the in-house titer determination
> suggests that there are only **2.3 copies** of each unique sequence in 10 µL."

**A 43-fold shortfall**, in the lot they measured (2.3×10¹¹ pfu/mL against a
reported 1×10¹³).

### And its composition is not random — also measured

Serine appears at **11.04%** and cysteine at **1.65%** — a sevenfold spread where
a uniform library would put every residue near 5%. Arginine is 3.8% below its own
codon-model expectation. A non-random wild-type clone, `AETVESCLAKSH`, made up
**44% of the removed reads** (670,000).

**This is the general form of the Wilson 2001 frame-3 result** recorded earlier:
library composition departs from random, it is measurable, and it is not a
one-paper curiosity. The authors state the consequence: "Overrepresentation can
result in the propagation-related enrichment of nonspecific peptides during
panning, whereas underrepresentation and censorship can deplete the library of
some promising hits."

And of that wild-type clone, which "has been reported to show target binding in
some of the papers": **"the isolation of this peptide in biopanning on different
targets casts doubt over the genuine target binding of this sequence."** A
published binder is a suspect.

### So why isn't this a denominator?

1. It measures the frequency of a **sequence** in the naive pool, not the
   frequency of a **function**. You cannot tell which naive sequences bind
   without assaying them one at a time.
2. The enrichment ratio **conflates binding with propagation advantage**, and
   Plessers shows the second can dominate the first.
3. Neither paper deposits its round-by-round reads **under an archive
   accession** — Sloth's data sits behind a university data-share link.
4. The naive library **is not the advertised library** (43-fold short).
5. Its composition is not random, so a motif's naive frequency is not its
   frequency in sequence space either.

### What would supply one

- a stated N of **distinct** sequences, **titred rather than advertised**
- a target with **no known peptide-binding pocket**
- a binding assay on **individually expressed clones**, not enrichment
- a **no-target arm** carried through the same number of rounds
- the raw count reported **whether it is zero or not**

### The limit of this evidence, stated plainly

Plessers' mechanism is **phage biology**: amplification happens by host cell
infection and helper-phage rescue, and the winning artifacts were ones that
stopped expressing a fusion protein burdening the host. **Cell-free display has no
host and no growth competition, so this does not transfer to mRNA or ribosome
display as it stands.** Wilson, Keefe & Szostak 2001 is mRNA display. **This does
not impeach it.**

What it does establish is narrower and still useful: that "hits recovered" is a
quantity which, in at least one well-studied platform, is measurably dominated by
something other than binding — so **treating a hit count as a frequency needs an
argument, not an assumption.**
