# Does multiplying per-site tolerances give the right count?

Axe (2004) and Reidhaar-Olson and Sauer (1990) estimated how rare functional
protein sequences are by measuring how well a protein tolerates change at some
positions and multiplying across the protein. This note tests the
multiplication step against datasets where the answer is known.

It does not test whether 1 in 10^77 is right. Every dataset here covers the
neighbourhood of one existing protein and cannot count unrelated sequences that
do the same job.

Rules for the confirmatory part were fixed in
[PREREGISTRATION_extrapolation.md](PREREGISTRATION_extrapolation.md) before the
data was opened. Deviations are listed in its Section 8 and summarised below.

## Result 1: complete landscapes (prediction P1)

Every combination of n mutations was measured, so the true functional fraction
is known. "Site by site" multiplies each site's tolerance measured alone.
Ratio = estimate / truth at full size; below 1 is an undercount of functional
variants. P1 predicted a ratio between 0.1x and 10x under the primary bar.

| Landscape | Sites | Reference | True fraction | Site by site | Clusters of four | P1 |
|---|---|---|---|---|---|---|
| Omicron spike, ACE2 binding | 15 | Omicron | 64% | 0.79x | 0.78x (0.59-0.98) | holds |
| Omicron spike, ACE2 binding | 15 | Wuhan | 81% | 1.23x | 0.82x (0.54-1.08) | holds |
| Fluorescent protein, red | 13 | red parent | 43% | 0.58x | 0.67x (0.44-1.06) | holds |
| Fluorescent protein, blue | 13 | blue parent | 32% | 0.78x | 0.92x (0.78-1.22) | holds |
| CR6261 antibody, H1 | 11 | mature | 74% | 1.35x | 1.34x (1.27-1.35) | holds |
| CR6261 antibody, H9 | 11 | mature | 49% | 2.05x | 1.73x (1.34-2.05) | holds |
| CR9114 antibody, H1 | 16 | mature | 77% | 1.31x | 1.22x (0.98-1.31) | exploratory |
| CR9114 antibody, H3 | 16 | mature | 1.9% | 3.26x | 1.93x (1.34-3.05) | exploratory |
| CR9114 antibody, B | 16 | mature | 0.26% | 0.75x | 0.85x (0.75-1.12) | exploratory |

Ranges are the 5th to 95th percentile over 200 random groupings. Site by site
at full size is exact for the data and has no range.

Secondary bars (same datasets): fluorescent protein at 60% of reference, 0.99x
red and 1.08x blue; CR6261 any binding, 1.13x H1 and 1.25x H9; CR9114 any
binding, 1.03x H1, 4.57x H3, 0.65x B. The Omicron data has no assay floor, so
it has no secondary bar.

**Reading.** P1 held in all six preregistered cases, with ratios from 0.58x to
2.05x, and in both directions. For up to 16 sites with two states each, the
multiplication is a fair approximation.

## Result 2: whole proteins, random multi-mutants (prediction P2)

Four green fluorescent proteins, each with tens of thousands of variants
carrying random amino-acid changes across the whole protein. Independence
predicts a multi-mutant works when each of its mutations works alone. "Over" =
predicted / observed functional fraction; above 1 means independence overcounts.
Functional = at least one fifth of wild-type brightness (primary bar). P2
predicted at least 2x at six mutations, interval excluding 1, and higher at six
than at three.

| Protein | Over at 3 | Over at 6 (95% interval) | Working at 6 | P2 |
|---|---|---|---|---|
| amacGFP | 1.03x | 1.12x (1.08-1.16) | 58% | does not replicate |
| cgreGFP | 1.19x | 2.77x (2.21-3.61) | 9.8% | replicates |
| ppluGFP2 | 1.07x | 1.34x (1.23-1.46) | 43% | does not replicate |
| avGFP | 1.10x | 2.46x (2.32-2.63) | 22% | exploratory |

Secondary bar (60% of wild type), over at six mutations: amacGFP 1.40x, cgreGFP
3.21x, ppluGFP2 1.51x, avGFP 2.12x.

**Reading.** In all four proteins independence overcounts and the overcount
grows with the number of mutations, so the direction replicates. The size does
not: P2's 2x threshold was met in one of three preregistered proteins. The
steep, accelerating overcount first seen in avGFP is a property of some
proteins, not of the fold. The two proteins that fail P2 are also the two that
tolerate six mutations best.

## Earlier exploratory results

- Four sites, twenty states (GB1, TrpB, steroid receptor; `extrapolation.py`):
  site by site undercounted by up to 20x at strict bars, because it cannot see
  functional variants far from the starting protein.
- avGFP under its original bars (`extrapolation_gfp.py`): 1.03x at two
  mutations rising to 6.9x at eight.

## Deviations from the preregistration

- The bootstrap redraws multi-mutant variants only. The preregistered version
  also redrew single mutants, which left too few variants to estimate anything.
  This was changed after a trial run on amacGFP had been seen.
- The assay-floor rule (1% of variants at the minimum) was defined after the
  preregistration was written, before any landscape was analysed.
- Dataset 7, a whole protein that is not a fluorescent protein, was not
  obtained. P2 is untested outside one fold.
- The 13-site fluorescent protein's "brightness" is a sorting enrichment.

## What this does and does not show

- The multiplication step is not wildly wrong on any dataset here. The largest
  errors are a few fold over 11 to 16 sites.
- Around a wild-type protein, single-site tolerance overstates how many
  multi-mutants work, by an amount that varies several fold between proteins.
- The errors go both ways across datasets, so they give no single correction to
  apply to Axe's or anyone else's figure.
- None of this measures how rare function is across all sequences, which is the
  quantity the 10^-11 and 10^-77 estimates disagree about.

## Limits

Two states per site in the complete landscapes, and those sites are the ones
evolution changed. One fold, and overlapping authors, for the whole-protein
data. Mutations there are mostly those one DNA letter can make. Everything is
local to an existing protein.

## Running it

    python3 -m ridge.extrapolation_complete
    python3 -m ridge.extrapolation_multimutant
    python3 -m ridge.extrapolation_gfp
    python3 -m ridge.extrapolation_experiment

Data sources and licences are in [data/SOURCE.md](data/SOURCE.md).
