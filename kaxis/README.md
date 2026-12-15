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

## Next slices

- **A protocell demonstration** of the same K contrast in readable code, so a
  layperson can see the structure that did or did not get built, not only the
  curve.
- **Lit-check** (Avida, Tierra, and the waiting-time literature) before any
  write-up.
