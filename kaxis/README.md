# K-axis: buildability as a function of coordination number

This package generalizes the protocell build/degrade question into a single
controlled experiment, and grounds it against mainstream population genetics
before making any claim.

## The one control variable

The protocell work established a distinction that matters: **tuning** an existing
function (a gradient exists, and evolution climbs it easily) is not the same as
**creating** a new coordinated structure (where nothing works until several
specific things are simultaneously right). The disagreement in the field is not
about tuning; it is about creation, and specifically about whether the fitness
landscape supplies a gradient of functional intermediates or not.

So we make that the knob. **K** is the coordination number: how many specific
things must be simultaneously right before *any* reward exists.

- **K = 1** is pure tuning. A gradient is present everywhere; structure is built
  easily.
- **K large** is irreducible: no functional intermediate, so selection is blind
  to progress and only mutation supply and neutral drift can cross the gap.
- **Selection strength** is a second dial. Turn it to zero and there is no
  differential reproduction at all, which is the **origin-of-replicator** limit,
  where "no gradient" is a logical necessity rather than a modeling choice.

The two questions the author cares about, de novo origin of coordinated function
and the origin of the replicator, are therefore two settings of one apparatus,
not two models.

## Honesty rules (bias guards, committed before results are trusted)

1. **No authored intermediate rewards.** Selection sees only whole-organism
   survival and reproduction. We never hand-pay a half-built structure to lead it
   toward the goal; injecting a gradient is injecting the conclusion. If we study
   how a gradient changes buildability, the gradient is an explicit, reported
   variable, never a hidden default.
2. **Neutral intermediates are the honest hard case**, and the default.
3. **Validate the engine against mainstream math before using it.** We do not get
   to claim "evolution cannot build this" on an engine no population geneticist
   would accept. Slice 5 does this validation first.
4. **Report buildability as a function of K and selection strength**, a curve,
   never a single universal verdict. Where real biology sits on the K-axis is a
   separate empirical question we do not prejudge.

## Slice 5 (this PR): the engine is trustworthy

A minimal Wright-Fisher engine (population.py) for a K-step structure with
neutral intermediates, checked against the analytic waiting time (analytic.py):

- **K = 1**: reproduces the exact geometric appearance time (ratio 0.997).
- **K = 2**: reproduces the Durrett-Schmidt drift-assisted law. Cutting the
  second mutation rate by 16 lengthens the wait by about sqrt(16) = 4, not by 16.
  The slope of log(wait) vs log(u2) is -0.56, the square-root law, not the naive
  -1. See data/waiting_validation.txt.

Because the engine matches the waiting time a population geneticist would compute,
it cannot be dismissed as rigged. That is the foundation the buildability(K)
slice stands on. Run it: `python -m kaxis.validate`.

## Slice 6: buildability(K), and what the gradient assumption is worth

With the engine trusted, slice 6 asks the real question. Building a K-part
structure is run in two regimes on the same engine and the same mutation supply:
no gradient (every intermediate neutral, nothing rewards a half-built structure)
and gradient (each completed step is itself beneficial). The selection dial is
first validated on its own: a beneficial mutant fixes at about Haldane's 2s
(`population.fixation_fraction` vs Kimura's formula in analytic.py).

Result (mean generations to build, N=1000, step rate 5e-4, selection 0.1):

| K | no gradient | gradient | cost ratio |
|---|-------------|----------|------------|
| 1 | 2.5         | 2.5      | 1.0x       |
| 2 | 101.8       | 39.4     | 2.6x       |
| 3 | 646.0       | 79.9     | 8.1x       |
| 4 | 2015.0      | 125.9    | 16.0x      |
| 5 | 3509.0      | 179.5    | 19.5x      |
| 6 | 4900.1      | 222.6    | 22.0x      |

With a gradient the cost grows about **linearly** in K; without one it grows far
faster, so the **cost ratio widens with every added part**. That widening is the
measured worth, in generations, of the gradient assumption. In a mutation-limited
regime (Nu << 1) the no-gradient case does not merely slow down, it stops
finishing within a fixed resource budget while the gradient still always builds
(see data/buildability_curve.txt). Run it: `python -m kaxis.buildability`.

This does not decide where real biology sits on the K-axis (how often a partial
structure is actually rewarded). It makes that the measurable question, which is
the honest and un-dismissable form of the argument.

## Slice 7: where real biology sits on the K-axis

The apparatus turns the whole argument into one empirical question: does biology
supply a gradient of rewarded intermediates, or not? Slice 7 answers it with
measured data (reusing the ridge/ analyses), not assumption. Weinreich's
accessibility criteria map exactly onto the kaxis regimes: a strictly uphill path
is the GRADIENT regime (cheap), a non-decreasing path crossable only through
neutral steps is the NEUTRAL-INTERMEDIATE regime (the Durrett-Schmidt square-root
law, steep in K), and a forced fitness drop is a deleterious valley.

- **Tuning end** (GB1 deep scan): the accessible-path share falls with the number
  of sites that must change together, 43% (K=2), 15% (K=3), 12% (K=4). Real
  protein data shows gradient availability declining with K.
- **Beta-lactamase (K=5)** splits into 17% strict gradient, 47% neutral-drift,
  36% deleterious valley: most of it is not the cheap regime.
- **De novo end** (Keefe and Szostak 2001): about one ATP binder per 10^11 random
  sequences, so I = -log2(F) = 37 bits reachable by chance alone. A single simple
  binder is findable by luck; coordinated machines carry far more information, and
  scans (all adjacent to an existing enzyme) cannot reach that end.

Placement: landscapes next to an existing enzyme sit in the buildable regime at
low K (which is why tuning is observed), gradient availability declines with K,
and where biology's large coordinated machines fall is bracketed by real numbers
on both ends rather than assumed. Run it: `python -m kaxis.biology`.

### Slice 7 correction: indirect paths

The figures above count direct paths only (each differing site changed once,
straight to its final amino acid). Wu et al. (2016), the source of the GB1 data,
showed that detours through other amino acids bypass many blocked direct paths.
`ridge/indirect.py` measures this on the same targets. Share of fitter variants
reachable from the wild type without ever losing fitness:

| landscape | K | direct | detours, any amino acid | direct, one DNA letter | detours, one DNA letter |
|-----------|---|--------|-------------------------|------------------------|-------------------------|
| GB1       | 2 | 43%    | 64%                     | 14%                    | 33%                     |
| GB1       | 3 | 15%    | 55%                     | 3%                     | 13%                     |
| GB1       | 4 | 12%    | 53%                     | 2%                     | 16%                     |
| TrpB      | 2 | 32%    | 64%                     | 10%                    | 23%                     |
| TrpB      | 3 | 14%    | 58%                     | 3%                     | 17%                     |
| TrpB      | 4 | 2%     | 44%                     | 1%                     | 12%                     |

What changes, and what does not:

- **The steep decline with K was largely an artefact of counting direct paths.**
  With detours it nearly flattens (64%, 55%, 53% for GB1).
- **TrpB's global peak, reported as unreachable (0 of 24 direct paths), is
  reached in five steps by a detour**, strictly uphill, using only single-letter
  changes.
- **The steroid receptor's new function is reachable without a dead step**: all
  59 new-function helices (51 by single-letter changes) can be reached with the
  receptor active on the old or the new element throughout, via two helices
  that work on both. The earlier reading, that every path must descend a valley
  on the old function, does not hold on this data. (Some of these values are
  model-imputed in the source; see ridge/data/SOURCE.md.)
- **A large share stays blocked.** Under the realistic rule, one DNA letter per
  step, only 12% to 17% of targets three or four sites away are reachable
  without a fitness loss. A population would have to cross a valley, or have a
  double mutation, to reach the rest.

These are still tuning landscapes: every target sits within four sites of a
working protein. Run it: `python -m ridge.indirect_experiment`.

## Slice 9: the gradient audit (`avida.py`)

Slices 6 and 7 established that the gradient assumption carries the cost of
building a K-part structure, and asked where real biology sits on that axis.
This slice turns the question on the experiment most often cited as having
settled it the other way, and which is unusual in having run both regimes in
the same system: Lenski, Ofria, Pennock & Adami (2003), "The evolutionary
origin of complex features", *Nature* 423:139 (read in full).

The audit does not dispute the result. It asks how much of the answer the
reward structure supplied. Run it: `python -m kaxis.avida`.

**1. The two treatments are the two K-axis regimes.** EQU needs a minimum of
five NAND operations and the reward table pays at each of those five levels, so
"reward-all" is the gradient regime at K = 5 and "only EQU rewarded" is the
no-gradient regime at K = 5. Published outcomes: 23 of 50 populations and 0 of
50. The unfitted apparatus puts the cost of removing the gradient at about 22x
at K = 5. Because the split depends on where a shared budget falls, the budget
is swept rather than chosen:

| generations | gradient | no gradient |
|---|---|---|
| 200 | 75% | 0% |
| 500 | 100% | 0% |
| 1,000 | 100% | 3% |
| 2,000 | 100% | 23% |
| 10,000 | 100% | 98% |
| 30,000 | 100% | 100% |

The published split sits inside a wide band, so it needs no lucky budget. The
top of the sweep matters too: without a gradient the structure is not
unbuildable, only about 20x dearer.

**2. The 0 of 50 is a floor, not a measurement.** Zero successes in 50 runs
bounds the no-gradient success rate at p < 0.058 and no further. Against the
genotypes each arm actually tested (1.22e7 and 2.15e7 per population, both
published), the design can show the gradient was worth **at least 3.8 bits**,
whatever it was really worth. Resolving 20 bits would need about 3.9 million
replicate populations; 103 bits would need about 4e31. The headline comparison
is qualitative by construction.

**3. The paper's own functional genomics measures what its treatments cannot.**
From the null-mutation array: 35 instructions were required for EQU, and "of
the 35 instructions required for EQU, 22 were needed for simpler functions". At
log2(26) = 4.70 bits per instruction:

| | instructions | bits |
|---|---|---|
| required for EQU | 35 | 165 |
| held by the rewarded simpler functions | 22 | **103** |
| left as EQU's own problem | 13 | 61 |

So the reward schedule held 63% of the information budget. For scale the
blind-jump ceiling is about 130 bits (`bitrate/threshold.py`), so the 103 bits
the schedule held is of the same order as every blind trial life ever ran, while
the 61 bits left over sits comfortably inside that ceiling — the residual being
findable is consistent with EQU being found.

**What this does not show.** Avida is not biology and its reward table is not a
claim about any organism; the authors do not present it as one. Finding 3 treats
each required instruction as needing exact specification, which overstates the
cost wherever instructions are substitutable, and the required-35 set was found
by null mutation, which tests necessity and not sufficiency. The reading is that
the reward structure carried most of the information budget in this experiment,
so the experiment does not measure what blind search can do — and was not
designed to.

## Slice 10: how sparse and how flat can the reward be? (`sparsity.py`)

Slice 9's finding 2 was that Avida's design resolves only the two extremes of
its own variable — pay for every stage, or pay for none. This measures the
range in between on the validated engine, where replicates are cheap. Run it:
`python -m kaxis.sparsity`.

One structural point decides what counts as an intermediate: the engine records
the target the moment it appears, so **a reward on the target cannot help the
target be found**, only keep it once found. The schedule space is therefore the
2<sup>K-1</sup> = 16 subsets of stages 1–4, and all 16 are run, not sampled.

| rewarded | n | neutral runs | mean generations |
|---|---|---|---|
| 1,2,3,4 | 4 | 1 | 43 |
| 1,2,3 | 3 | 2 | 134 |
| 2,3,4 | 3 | 1,1 | 143 |
| 2,3 | 2 | 1,2 | 221 |
| 2,4 | 2 | 1,1,1 | 252 |
| 3,4 | 2 | 2,1 | 664 |
| 2 | 1 | 1,3 | 676 |
| 1,4 | 2 | 2,1 | 737 |
| 1 | 1 | 4 | 1,794 |
| 4 | 1 | 3,1 | 1,900 |
| none | 0 | 5 | 3,350 |

**1. The number of rewards is not the governing variable.** One reward at stage
2 costs 676 generations; two rewards at stages 1 and 4 cost 737. More rewards,
placed badly, is worse.

**2. No single-variable summary survives.** The longest neutral run is the
obvious candidate and it fails: `[2,3]` and `[1,4]` have the same number of
rewards *and* the same longest run of 2, yet sit 3.3× apart. Both counterexamples
are found by searching the measured sweep, so if a future parameter regime
removed them the module would say so rather than assert the claim anyway.

**3. Removing one reward is cheap, which is why Avida's middle arm saw almost
nothing.** Each of the four single omissions roughly triples the cost, and a
tripled cost is still far inside any budget the full schedule finishes in — the
exact shape of the 36-environment arm, where 124 of 360 populations still
reached EQU, "only slightly less" than reward-all. Stripping the schedule right
down is not cheap: the sparsest cost over forty times the full one.

**4. Flatness, and this is the finding that costs the objection most.**

| reward per stage | mean generations | vs no gradient |
|---|---|---|
| 0% | 3,350 | 1.0× |
| 1% | 744 | 4.5× |
| 5% | 279 | 12.0× |
| 20% | 108 | 31.0× |
| 100% (Avida) | 43 | 77.4× |
| 200% | 33 | 101.7× |

A **1% advantage per stage** — far below anything Avida grants, and well inside
what real populations experience — already multiplies the speed 4.5-fold.
Avida's doubling is more generous than it needed to be, but the effect does not
rest on the generosity.

**Reading.** The reward schedule cannot be dismissed as unrealistically dense or
unrealistically steep. The result survives stripping most of the rewards out and
shrinking the rest a hundredfold; what it does not survive is removing the
gradient altogether. So the live question is not how steep a gradient the real
case offers but **whether it offers one at all** — which is where `biology.py`
left it, and where, for the arrival of a first working part, it remains open.

## Next slices

- **Lit-check** (Tierra, and the waiting-time literature) before any write-up.
- **The placement law.** Finding 2 shows placement governs cost and that no
  obvious summary captures it. Whether there is a clean law here, and whether it
  matches the Durrett–Schmidt treatment already in `analytic.py`, is unexamined.

## Slice 12: Tierra audited (`tierra.py`)

The second system in the gradient audit. Tierra has no reward table: Ray says
the simulator imposed no explicit selection. The module reads what the designer
still supplied, from quoted sentences and Standish's transcribed Table 1. Four
findings: the reaper and slicer rules are set by the experimenter; the 80-instruction
ancestor is hand-written and already replicates, and Ray 1991 has no run from
random code; the instruction set was designed for evolvability; and in Standish's
one measured run no archetype exceeded the ancestor's complexity (about 350 bits
against the 130-bit blind-jump limit). That last figure is a floor under one
phenotype definition and one run. Run it: `python -m kaxis.tierra`.

## Slice 13: Computational Life audited (`computational_life.py`)

The audit's third system, and the first with no ancestor and no reward: random
programs, paired and run, from which replicators arise in about 40% of runs
(arXiv 2406.19108, preprint). The module reads the authors' code for the
arithmetic: 16k epochs is about 1e9 executions, 30 bits, against a printed
replicator of 128 bits, so this is a ratchet and not a blind jump, and the
project's blind-jump limit is the wrong bound for such a substrate. What supplies
the ratchet is the language (a copy primitive, code and data on one tape), and
the SUBLEQ variants, with 200-480 bit replicators, showed none. Run it:
`python -m kaxis.computational_life`.

## Slice 14: Avida's replicator census (`avida_origin.py`)

Nitash et al. 2017 ran every one of the 26^8 genomes of the minimum replicator
length in Avida and found 914 that replicate: a measured price of 27.8 bits. The
module recomputes the paper's own figures, splits the price into holding the three
replication instructions (6.1 bits) and arranging them (21.6 bits, a derivation of
mine), and keeps density figures apart from the exact cost of one chosen replicator
when comparing it with the other audited systems. Run it:
`python -m kaxis.avida_origin`.

## Slice 15: the digital primordial soup (Z80, 2026)

`digital_soup.py` audits Cicala et al. (arXiv 2607.09211 v2, preprint). Replicators
arise from random tapes in about 1e2 epochs, but through a designed store instruction
aimed by a harness-set stack pointer, and later a designed block copy (LDIR). The
control that removes LDIR lets LDD, the same family, appear. The task test is
designed fitness and is not what produces replication. Bit figures are my floors, not
the paper's. Run `python3 -m kaxis.digital_soup`.

## The gradient audit in one table

Slices 9 to 15 are summarised, system by system, in the "Gradient audit, one table"
section of `TRACKING.md`: what each measures, what is designed, what it prices and what
it does not show, with the points that count against the project's position stated.

## Slice 16: Computational Life re-run with the authors' code

`bff_rerun.py` records runs of the authors' CuBFF (BFF with heads, their defaults), built
on this machine without OpenMP or brotli (`bff_rerun_tools/`, two disclosed changes). Four
of five seeds took off by epoch 5089 (2^25.0 to 2^28.3 pair executions). The first
replicator appeared fully formed, completed by another program's execution, and its exact
specification (56.4 and 49.5 bits) exceeds the executions that found it. Run
`python3 -m kaxis.bff_rerun`.

## Slice 17: a control that removes the write into the partner's tape

`bff_readonly.py` records a control on the authors' CuBFF: after the first program runs, the
partner's half is restored (`bff_rerun_tools/readonly_partner.patch`), so a running program
can read the partner but leaves nothing in it. Normal rule: 4 of 5 seeds reach 1,000
replicators by epoch 5137. Control: 0 of 5 reach 1,000 in 17,153 to 19,713 epochs (one seed
drifted past 100 at epoch 14,609 and peaked at 154); p = 0.024, not a pure 2x slowdown. Tandem
repeats still form in the control. One language, five seeds each. Run
`python3 -m kaxis.bff_readonly`.

## Slice 18: how much of the partner's tape must be writable

`bff_partial.py` keeps writes into the partner's first N bytes only. Takeoffs of 5 seeds for
N = 0, 16, 32, 48, 64: 0, 0, 2, 5, 4 (exact trend p = 7.6e-05). Rates per epoch carry exact
intervals; a zero is an upper bound. Run `python3 -m kaxis.bff_partial`.
