# Preregistration: does multiplying per-site tolerances give the right count?

**Written:** 2026-12-13, before any of the datasets in Section 3 were opened.
**Status:** in force for the datasets in Section 3. Not registered with any outside
body. It is unrelated to the top-level `PREREGISTRATION.md`, which is on hold.

## 0. Why this exists

The author of this repository holds a strong prior that functional proteins are too rare
for unguided search. The assistant that wrote the code may hold the opposite prior from
its training. Either bias could steer the choice of threshold, reference or subset after
seeing the numbers. Fixing those choices first is the guard against both.

## 1. The question

Axe (2004) and Reidhaar-Olson and Sauer (1990) estimated how rare functional sequences
are by measuring how often a protein tolerates change at some positions and multiplying
those tolerances across the protein. The step being tested here is the multiplication:
**if you know how each site tolerates change alone (or in small groups), does multiplying
give the true fraction of working combinations?**

This is a narrow question. It is not a test of whether 10^-77 is right. Every dataset
below explores the neighbourhood of one existing protein and cannot count unrelated
sequences that do the same job.

## 2. What has already been looked at (exploratory, not confirmatory)

These were analysed before this document existed, with thresholds chosen while looking
at the data. They generate the hypotheses; they do not test them.

- GB1, TrpB, ancestral steroid receptor: 4 sites, 20 states (`extrapolation.py`).
  Site-by-site undercounted by up to 20x at strict bars.
- CR9114 antibody: 16 sites, 2 states (`extrapolation_scaling.py`). Site-by-site within
  0.65x to 4.6x at 16 sites, direction depending on the antigen.
- avGFP random multi-mutants (`extrapolation_gfp.py`). Independence overcounted, by
  1.03x at two mutations rising to 6.9x at eight.

## 3. Datasets to be tested

None has been opened, with one exception noted.

**A. Complete two-state landscapes**

1. Moulana et al. 2022: 15 mutations between the Wuhan and Omicron BA.1 spike
   receptor-binding domain, binding to ACE2.
2. Poelwijk et al. 2019: 13 mutations between two fluorescent proteins, brightness in
   two colours.
3. Phillips et al. 2021, CR6261 antibody: 11 mutations, two antigens (H1, H9). The file
   header and first two rows have been seen; nothing else. Same laboratory and method as
   CR9114, so it is a weak replication.

**B. Whole-protein random multi-mutants, twenty states**

4. to 6. Gonzalez Somermeyer et al. 2022: three further green fluorescent proteins
   (amacGFP, cgreGFP, ppluGFP2). Same fold as avGFP and an overlapping group of authors,
   so these replicate the avGFP result across sequences, not across folds.
7. Any whole-protein multi-mutant dataset for a protein that is not a fluorescent
   protein, if one can be found with single mutants and multi-mutants measured in the
   same assay. Named in Section 8 before it is opened.

If a dataset cannot be obtained or does not contain what is described, that is recorded
in Section 8 and it is dropped, not replaced by a different analysis of it.

## 4. Fixed analysis rules

**Reference.** The method starts from a working protein. For a two-state landscape the
primary reference is the evolved endpoint (all mutations present); the other endpoint is
reported as a secondary analysis. For Poelwijk both parents are references, each in its
own colour. For Section B the reference is the wild type.

**Functional bar.**

- Binding data: primary, within tenfold of the reference affinity. Secondary, any
  binding above the assay floor, where the data has a floor.
- Brightness data: primary, at least one fifth of the reference brightness. Secondary,
  at least 60% of the reference brightness.

Both bars are always reported. No other bar is reported as a headline.

**Unmeasured variants.** Complete landscapes: left out of both the truth and the
estimate (the fraction is taken over measured variants). This differs from the CR9114
exploratory run, which counted them as non-functional.

**Estimators, complete landscapes.** As in `extrapolation_scaling.py`: site by site, and
clusters of four with the true fraction measured jointly inside each cluster, each
compared with the true fraction as estimate / true. Subsets of 4, 8, 12 sites and the
full set; 200 random subsets or groupings each; geometric mean.

**Estimator, multi-mutants.** As in `extrapolation_gfp.py`: a multi-mutant is predicted
functional when every one of its mutations is functional as a single mutant; compared
with the measured fraction among multi-mutants whose singles were all measured, by
number of mutations 2 to 8, with 9 and above pooled. Stop-codon variants excluded.
Reported as predicted / observed. Single mutants with any number of barcodes are used
for the headline; the 5-or-more-barcode restriction is reported beside it where barcode
counts exist.

**Uncertainty.**

- Multi-mutants: 1000 bootstrap resamples of the multi-mutant variants and,
  independently, of the single-mutant calls; 95% percentile interval.
- Complete landscapes: the 5th to 95th percentile of estimate / true across the 200
  random subsets or groupings. At full size the site-by-site figure is exact for the
  data and has no interval.

The same intervals are added to the exploratory results in Section 2.

## 5. Predictions and what counts

**P1 (complete landscapes).** At full size, site-by-site estimate / true lies between
0.1x and 10x under the primary bar. *Holds* for a dataset if it does; *fails* if not.
The direction (over or under) is recorded but no direction is predicted, because the
exploratory data went both ways.

**P2 (multi-mutants).** For each protein, predicted / observed under the primary bar is
at least 2x at six mutations, with a 95% interval excluding 1, and is higher at six
mutations than at three. *Replicates* if so; *does not replicate* if not.

**Reading the outcomes.**

- P1 holding widely means the multiplication step is a fair approximation for a handful
  of sites with two states each. It says little about twenty states or whole proteins.
- P2 replicating means that around a wild-type protein, single-site tolerance overstates
  how many multi-mutants work, and by more the further out one goes.
- P2 failing in the non-fluorescent protein would mean the avGFP pattern may be a
  property of that fold or that assay.
- No outcome here measures how rare function is across all sequences.

## 6. What will be reported

Every dataset in Section 3, every bar in Section 4, hold or fail, in one table. Nothing
is dropped for giving an unwelcome or untidy answer.

## 7. Known limits

Two states per site in group A; one fold in datasets 4 to 6; laboratory and method
overlap as noted; the sites in group A are the ones evolution changed, not a random
sample; all of it is local to an existing protein.

## 8. Deviations and additions

(Recorded here with a date as they occur.)

- 2026-12-13. **Assay floor defined.** Section 4 uses "any binding above the assay
  floor, where the data has a floor" without saying how a floor is recognised. Rule
  added before any landscape was analysed: a floor exists when at least 1% of measured
  variants sit exactly at the minimum value. Under it the Omicron data has no floor, so
  only its primary bar is reported.
- 2026-12-13. **Omicron secondary reference.** The Wuhan endpoint (no mutations) is
  reported as the secondary reference, as Section 4 allows. The antibody germline
  endpoints do not bind and cannot serve as references.
- 2026-12-13. **Bootstrap changed, after seeing a trial run on amacGFP.** Section 4
  called for redrawing single mutants as well as multi-mutants. Redrawing single
  mutants removes about 37% of them per draw, so a six-mutation variant survives a draw
  about 6% of the time and the intervals came out empty or meaningless. The bootstrap
  now redraws multi-mutant variants only. This narrows the intervals, which bears on
  the "interval excludes 1" clause of P2; the point estimates and the "at least 2x"
  clause are unaffected. Noise in single-mutant calls is shown by the 5-or-more
  column instead. The trial run had already shown amacGFP well below 2x at six
  mutations, so this change was not made to rescue a prediction.
- 2026-12-13. **Brightness scale of the 13-site fluorescent protein.** Its "brightness"
  is a normalised sorting enrichment, not a direct brightness measurement. The
  preregistered fractions of the reference are applied to it as given.
- 2026-12-13. **Dataset 7 (a non-fluorescent whole protein): not obtained.** One search
  found a candidate, a bioRxiv preprint (doi:10.1101/2024.04.08.588565) describing a
  random-mutagenesis library of an enzyme with about 12,000 higher-order variants. Its
  data location was not confirmed and nothing was downloaded or opened. P2 therefore
  remains untested outside fluorescent proteins.

## 9. Addendum: ParD3 interface, three sites (written 2026-12-18, before the test below was run)

**What had been looked at before this was written.** `ridge/respecify.py` was run:
counts of variants above fixed fitness cut-offs, the six shortest paths between two
variants, and the distances of the ParE2-specific variants. The independence
comparison below had not been computed.

**Data.** Lite et al. 2020 (GEO GSE153897), 7,882 of 8,000 variants at three sites of
the antitoxin ParD3, fitness `W_ParE3` on the cognate toxin. Reference: wild type DKE,
whose `W_ParE3` is 1.000. A mutation is named by wild-type residue, site (1 to 3) and
new residue, so variant ILK is {D1I, K2L, E3K}.

**Rules, same as Section 4.** Functional means `W_ParE3` at least 0.2 (primary) or at
least 0.6 (secondary) times wild type. A variant with two or three substitutions is
predicted functional when each of its substitutions is functional alone. Only variants
whose singles were all measured are counted. over = predicted / observed functional
fraction, by number of substitutions. Interval: 1,000 bootstrap draws of the multi-
substitution variants, seed 0, the 2.5% and 97.5% points.

**Prediction P3.** At three substitutions over is at least 2.0, its 95% interval
excludes 1, and over at three exceeds over at two. This is P2 with "six" replaced by
"three", because there are only three sites.

**Expectation, stated in advance.** The three further GFPs gave 1.07 to 1.21 at three
mutations, so P3 is expected NOT to replicate. If it does not, that is reported as
the result. A miss here says little about six or more sites: three sites cannot show
the growth with mutation count that P2 was about.

**Exploratory, not preregistered.** The same table on ParE2, where wild type is
nonfunctional, so singles cannot predict: reported only as observed counts by number
of substitutions from wild type.

**Limits stated in advance.** The three sites were picked by the authors through
coevolution analysis as the determinants of specificity; they are not a random subset
of the protein. This tests one toxin-antitoxin interface at three sites, not a whole
protein.

### 9.1 Result of the ParD3 test (run 2026-12-18)

- **P3 does not replicate**, as expected in advance, but not by much of a margin on
  the interval: at the primary bar (0.2) over is 1.09x at two substitutions
  (1.07-1.11) and 1.68x at three (1.64-1.71). It grows, and its interval excludes 1,
  but it is under the registered 2.0. Observed 56.8% of triples functional against
  95.3% predicted.
- **Secondary bar (0.6):** over is 1.28x at two and 11.98x at three (11.01-13.04);
  7.5% of triples observed against 90.4% predicted. This bar was registered as
  secondary and does not enter the verdict.
- **Added after seeing the above (exploratory):** the prediction by the product of
  the singles' fitness instead of "every single functional". It gives 95.2% (bar 0.2)
  and 90.4% (bar 0.6) at three substitutions, the same as the threshold rule, so the
  overcount is not just small single losses adding up; the singles do not combine
  even multiplicatively. This sits uneasily with the authors' remark that "epistasis
  in our library is relatively limited". Not resolved here: wild type and many
  singles may sit at a saturated ceiling, and the paper's statement may refer to a
  different quantity.
- Single substitutions: 57 of 57 possible are measured; 98.2% are tolerated at 0.2.
