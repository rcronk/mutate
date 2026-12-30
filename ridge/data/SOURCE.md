# Data sources

## What may and may not be redistributed

Checked at source on 2026-12-16, because this repository is public and pushing
it is the act of publishing. Three of these tables are **not** in the repository
and are listed in `.gitignore`; `python3 -m ridge.fetch_restricted` rebuilds
them from their sources and checks the result against the digest of the file
the published analysis ran on.

| File | Grant | In this repository |
| --- | --- | --- |
| `weinreich2006_betalactamase_mic.csv` | the paper's own Table 1 | yes |
| `weinreich2006_betalactamase_mic_ogplexus_means.csv` | superseded third-party recomputation, kept for checking | yes |
| `gb1_wu2016_landscape.csv` | eLife, CC BY 4.0 | yes |
| `herrera2025_ancSR1_RH.csv.gz` | authors' repository | yes |
| `johnston2024_trpb_landscape.csv` | Zenodo deposit | yes |
| `phillips2021_cr9114.csv.gz` | eLife, CC BY 4.0 | yes |
| `phillips2021_cr6261.csv.gz` | eLife, CC BY 4.0 | yes |
| `moulana2022_omicron.csv.gz` | repository licence MIT | yes |
| `poelwijk2019_fp.csv.gz` | Nature Communications, CC BY 4.0 | yes |
| `sarkisyan2016_gfp.tsv.gz` | **use and text-mining only** | **no, fetch it** |
| `somermeyer2022_gfps.tsv.gz` | **GPL-3.0 on the file taken** | **no, fetch it** |
| `lite2020_pard3.csv.gz` | **GEO deposit, no licence stated; submitters may claim rights** | **no, fetch it** |

The first two refusals are recorded under their own entries below; the third
is recorded in the docstring of `ridge/fetch_restricted.py` (GEO GSE153897,
Lite et al. 2020, eLife 9:e60924; checked 2026-12-17). Nothing here is
legal advice; it is a record of what each publisher's own statement says.

## weinreich2006_betalactamase_mic.csv

Minimum inhibitory concentration (MIC, ug/mL) of cefotaxime for all 32
combinations of five mutations in TEM-1 beta-lactamase, from:

  Weinreich DM, Delaney NF, DePristo MA, Hartl DL (2006).
  "Darwinian evolution can follow only very few mutational paths to fitter
  proteins." Science 312:111-114.

The five mutations are the promoter mutation g4205a and the amino-acid
substitutions A42G, E104K, M182T, G238S. Wild type (all zeros, "gAEMG") has
MIC 0.088; the full mutant (all ones, "aGKTS") has MIC 4100.

Obtained from the processed dataset at https://github.com/OgPlexus/DEFPreflect
(file "1. FINAL_DataBinary_MIC.csv"), which recomputes values from the original
paper. The published result to reproduce: of the 120 mutational trajectories
from wild type to full mutant, only 18 are selectively accessible (MIC
increases at every step).

**IT DOES NOT REPRODUCE. Found by the source audit, 2026-12-30.** Recomputing
from this table under the criterion stated above gives **20** of 120, not 18,
and `python -m ridge.betalactamase` has been printing 20 all along. The two
numbers sat in different files in this repository without ever being compared,
and the test that claimed to check the published count asserted
`(18, 120) == (18, 120)`, which cannot fail.

**RESOLVED the same day, by reading the paper.** It was never paywalled - a
copy had been in the machine's Downloads folder since 27 December while
`TRACKING.md` recorded it as unobtainable.

The expected cause was that the accessibility criterion required each MIC
increase to be *statistically significant*; Table 1 carries four footnotes
reading "These two values not significantly different after Bonferroni
correction", which made that plausible. **That was wrong** - blocking those four
pairs gives 14 of 120, not 18.

**The cause was the old table.** The paper's own Table 1 gives *exactly 18 of
120* under precisely the criterion stated above, so the gloss in this file was
correct all along. The superseded deposit was a third-party recomputation
reporting the **mean of three replicates where the paper reports the median**
(Table 1: "median value across three replicates shown in mg/ml"). Six of its 32
cells differed:

| genotype (g4205a,A42G,E104K,M182T,G238S) | paper median | deposit mean | 3 x mean |
| --- | --- | --- | --- |
| 00010 | 0.063 | 0.0713333 | 0.214 = 0.063 + 0.063 + 0.088 |
| 00100 | 0.13 | 0.132667 | 0.398 |
| 00110 | 0.18 | 0.163333 | 0.49 = 0.18 + 0.18 + 0.13 |
| 01110 | 0.80 | 0.806667 | 2.42 |
| 11100 | 2.0 | 2.06667 | 6.2 |
| 11101 | 1500 | 1700 | 5100 = 1500 + 1500 + 2100 |

Each is arithmetic rather than noise: three times the deposit's value is a sum of
three MIC readings, and in the clearest cases every value in the triple appears
elsewhere in the paper's own MIC series. Anyone doubting the replacement can
check that in a minute.

*Six, not the five first reported.* The initial comparison used a 1 per cent
relative tolerance and missed `01110`, where the two differ by 0.83 per cent. The
cell-by-cell guard in `kaxis/test_provenance.py` - written to notice exactly this
class of thing - caught it, and the record now uses exact comparison.

**Resolved by replacing this file, 2026-12-30.** `weinreich2006_betalactamase_mic.csv`
now holds the paper's own Table 1 medians, so the repository *recomputes* the
published 18 of 120 rather than quoting it. The third-party recomputation is kept
alongside as `weinreich2006_betalactamase_mic_ogplexus_means.csv`, so the
discrepancy stays checkable instead of being erased, and the tests pin **both**
files cell by cell: 18 from the medians, 20 from the means. Putting the old file
back under the canonical name fails loudly.

The non-decreasing count is **76 on both tables**, which is why no conclusion
moved: `ridge/betalactamase.py` argues from strict selection against neutral
drift, and only the strict figure changed, from 20 to 18.

## weinreich2006_betalactamase_mic_ogplexus_means.csv

The superseded third-party recomputation described above, from
https://github.com/OgPlexus/DEFPreflect (file "1. FINAL_DataBinary_MIC.csv").
Kept **only** so the mean-versus-median discrepancy remains checkable. Nothing
analyses it; one test recomputes 20 of 120 from it to prove it is still the file
it was. Do not use it as a data source.

## gb1_wu2016_landscape.csv

Binding fitness of all four-site combinatorial variants of the IgG-binding
domain of protein G (GB1) at positions V39, D40, G41, V54, from:

  Wu NC, Dai L, Olson CA, Lloyd-Smith JO, Sun R (2016).
  "Adaptation in protein fitness landscapes is facilitated by indirect paths."
  eLife 5:e16965.

Two columns: `variant`, a four-letter string of the amino acids at the four
sites (wild type is VDGV), and `fitness`, the enrichment-based binding fitness
normalised so wild type equals 1.0 (the paper's I20fit column, IgG selection).

Obtained from the authors' repository https://github.com/wchnicholas/ProteinGFourMutants
(file result/Mutfit, column I20fit). Restricted here to the 149361 variants that
use only the twenty standard amino acids and have a measured (non-NA) fitness,
out of the 20^4 = 160000 possible (93.4% coverage). Variants containing stop
codons or non-standard residues, and variants with no measurement, are dropped.

The empirical global maximum of this column is FWAA at fitness 8.76. The
landscape is rugged: it has 198 local maxima under single-substitution moves,
reproducing the paper's central finding that direct adaptive paths are often
blocked.

## herrera2025_ancSR1_RH.csv.gz

Function (mean fluorescence, a readout of transcriptional activation) of every
combination of twenty amino acids at four recognition-helix sites of the
reconstructed ancestral steroid receptor AncSR1, measured on two DNA response
elements, from:

  Herrera-Alvarez S, Patton A, Thornton JW (2025).
  "The structure of an ancient genotype-phenotype map shaped the functional
  evolution of a protein family."

Five columns: `variant`, the four-letter recognition-helix string (the
ancestral helix is EGKA); `ERE_meanF` and `ERE_active`, function and an
active/null call on the ancestral response element ERE; and `SRE_meanF` and
`SRE_active`, the same on the derived response element SRE1. This is an
origin-of-new-function landscape: AncSR1 with helix EGKA is active on ERE and
null on SRE, and SRE binding is the new function that evolved later in the
sibling lineage AncSR2. Only 59 of the 160000 helices are active on SRE.

Obtained from the authors' repository https://github.com/JoeThorntonLab/RH-RE_scanning
(file results/missing_variants/AncSR1_complete_data_corrected.csv.gz), the
complete corrected AncSR1 landscape, restricted here to the ERE (GT) and
SRE1 (AA) response elements and the twenty standard amino acids (all 160000
combinations are present). Values typed "predicted" in the source are
model-imputed for genotypes missing from the raw sort-seq measurements, so
individual meanF values away from measured genotypes are model estimates, not
direct readings. The source also holds SRE2 (GA), 14 other response elements,
and the derived AncSR2 background, not included here.

## johnston2024_trpb_landscape.csv

Enzyme activity (a growth-based relative fitness) of all four-site combinatorial
variants at active-site positions 183, 184, 227, 228 of the tryptophan synthase
beta-subunit TrpB, from:

  Johnston KE, Almhjell PJ, Watkins-Dulaney EJ, Liu G, Porter NJ, Yang J,
  Arnold FH (2024). "A combinatorially complete epistatic fitness landscape in
  an enzyme active site." PNAS 121(32):e2400439121.

Two columns: `variant`, the four-letter string of amino acids at the four sites
(the wild-type parent enzyme Tm9D8* has VFVS), and `fitness`, a growth rate in a
tryptophan-starved E. coli auxotroph, normalised so the fittest variant equals
1.0. More active enzymes let the host grow faster.

Obtained from the SSMuLA landscape collection on Zenodo
(https://doi.org/10.5281/zenodo.13910506, file data.zip, path
data/TrpB/fitness_landscape/TrpB4.csv), which curates the processed landscape
from the paper above; the primary deposit is CaltechDATA
(https://doi.org/10.22002/h5rah-5z170). Restricted here to the 159129 variants
that use only the twenty standard amino acids and have a measured fitness, out
of the 20^4 = 160000 possible (99.5% coverage).

The empirical global maximum is AIKG (fitness 1.0), four substitutions from the
wild type. The landscape is the most rugged of the three, with 802 local maxima,
and its global peak is not reachable from the wild type by any direct
non-decreasing path, matching the paper's finding that epistasis prevents
directed evolution from reaching the optimum.

## phillips2021_cr9114.csv.gz

Binding affinity of all 2^16 = 65536 combinations of the sixteen heavy-chain
mutations separating the germline from the mature broadly neutralising
anti-influenza antibody CR9114, to three antigens, from:

  Phillips AM, Lawrence KR, Moulana A, Dupic T, Chang J, Johnson MS, Cvijovic I,
  Mora T, Walczak AM, Desai MM (2021). "Binding affinity landscapes constrain
  the evolution of broadly neutralizing anti-influenza antibodies."
  eLife 10:e71393.

Four columns: `genotype`, sixteen characters of 0 (germline state) or 1 (mature
state), one per mutation; and `h1`, `h3`, `fluB`, the mean -log10(Kd) over three
replicates for influenza H1, H3 and B haemagglutinin. The assay floor (no
detectable binding) is 7.0 for H1 and 6.0 for H3 and B. A blank is a genotype
with no mean reported in the source: 442 for H1, 1 for H3, 2 for B.

Obtained from the article's Figure 1 source data 1
(https://cdn.elifesciences.org/articles/71393/elife-71393-fig1-data1-v3.csv,
CC BY 4.0), reduced here to the genotype and the three mean columns, rounded to
four decimals and sorted by genotype. The authors' repository is
https://github.com/klawrence26/bnab-landscapes.

## sarkisyan2016_gfp.tsv.gz

Sarkisyan et al. (2016), "Local fitness landscape of the green fluorescent
protein", Nature 533:397-401. Fluorescence (log10 brightness) of avGFP variants
carrying 1 to 15 random amino-acid changes.

- Source: figshare, doi:10.6084/m9.figshare.3102154.v1, file
  `amino_acid_genotypes_to_brightness.tsv`
  (https://ndownloader.figshare.com/files/4820647).
- Licence: **no redistribution grant; this file is not in the repository.**
  The figshare record carries no licence at all: the API returns
  `"license": {"value": null, "name": null, "url": null}`, so nothing is
  granted there. The publisher's terms, as they appear on the PubMed Central
  copy (PMC4968632), read: "Users may view, print, copy, and download text and
  data-mine the content in such documents, for the purposes of academic
  research, subject always to the full Conditions of use." That covers
  downloading and analysing it, which is what this repository's code does. It
  does not cover republishing the table, so the table is gitignored and
  `ridge/fetch_restricted.py` downloads it instead.
- Changes: the `std` column dropped, brightness rounded to four decimals,
  header renamed to `mutations`, `barcodes`, `brightness`, gzipped.
- Mutation notation is the authors': `SA108D` is a substitution of A by D at
  zero-based position 108. `*` marks a stop codon. The empty first row is the
  wild type (3645 barcodes, brightness 3.7192).
- 54,025 rows; 51,715 without a stop codon.

## moulana2022_omicron.csv.gz

Moulana et al. (2022), "Compensatory epistasis maintains ACE2 affinity in
SARS-CoV-2 Omicron BA.1", Nature Communications 13:7011. All 2^15 combinations
of the 15 receptor-binding-domain mutations between Wuhan Hu-1 and Omicron BA.1.

- Source: https://github.com/desai-lab/compensatory_epistasis_omicron, file
  `Analyze/generating-figures/data/cleaned_Kds_RBD_ACE2.tsv`. Repository
  licence: MIT.
- Changes: kept `geno` (as `genotype`) and `log10Kd` (as `ace2`, rounded to
  four decimals), gzipped. `ace2` is -log10 of the dissociation constant.
- Genotype 000000000000000 is Wuhan Hu-1, 111111111111111 is Omicron BA.1.
  32,768 rows, none blank.

## phillips2021_cr6261.csv.gz

Phillips et al. (2021), eLife 10:e71393 (same paper as the CR9114 entry). The
11 mutations of antibody CR6261, binding to H1 and H9.

- Source: https://cdn.elifesciences.org/articles/71393/elife-71393-fig1-data2-v3.csv
  (CC BY 4.0).
- Changes: kept `genotype`, `h1_mean` (as `h1`), `h9_mean` (as `h9`), rounded
  to four decimals, gzipped. 1,917 of the 2,048 genotypes are present.
- **Per column it is thinner than that**, found by the source audit on
  2026-12-30: `h1` carries 1,887 values and `h9` carries 1,842, which is 161
  and 206 short of 2,048. The row count alone understates the gap because some
  present rows are blank in one antigen column.
- `PREREGISTRATION_extrapolation.md` lists this file under the heading
  "**A. Complete two-state landscapes**", and it is not complete. The *code* is
  unaffected - `ridge/extrapolation_complete.py` fills a 2**n array with `None`
  where unmeasured and never assumes a full cube - so this is a defect in the
  label, not in any result. It is recorded rather than quietly reworded.

## poelwijk2019_fp.csv.gz

Poelwijk, Socolich and Ranganathan (2019), "Learning the pattern of epistasis
linking genotype and phenotype in a protein", Nature Communications 10:4213.
All 2^13 combinations of 13 mutations between mTagBFP2 (blue) and mKate2 (red).

- Source: Supplementary Data 3 of the article
  (`41467_2019_12130_MOESM7_ESM.xlsx`).
- Licence: **CC BY 4.0, redistributable with credit.** Crossref records CC BY
  4.0 for the version of record, and the article's own statement (read on the
  PubMed Central copy, PMC6746860) extends it to the article's material: "The
  images or other third party material in this article are included in the
  article's Creative Commons license, unless indicated otherwise in a credit
  line to the material." The supplementary file carries no separate credit
  line, so it travels under the article's licence. Credit: Poelwijk,
  Socolich and Ranganathan 2019, Nature Communications 10:4213, CC BY 4.0.
- Changes: kept the binary genotype and the red and blue "brightness" columns,
  rounded to five decimals, gzipped.
- "Brightness" is a normalised sorting enrichment, not a direct measurement.
  Genotype 0000000000000 is the blue parent, 1111111111111 the red parent.

## somermeyer2022_gfps.tsv.gz

Gonzalez Somermeyer et al. (2022), "Heterogeneity of the GFP fitness landscape
and data-driven protein design", eLife 11:e75842. Random multi-mutants of
amacGFP, cgreGFP and ppluGFP2.

- Source: https://github.com/aequorea238/Orthologous_GFP_Fitness_Peaks, file
  `analysis/ML/_02_RawData/amac_cgre_pplu_aa_genotype_indexed_clean_CDF_april2020.txt`.
  Repository licence: GPL-3.0. **This file is not in the repository.**

  The article itself is CC BY 4.0 (eLife 11:e75842, whose statement permits
  "unrestricted use and redistribution provided that the original author and
  source are credited"), so the obvious move is to take the table from the
  article instead and be free of the GPL question. That does not work: the
  article's own deposit, Source Data 3
  (`https://cdn.elifesciences.org/articles/75842/elife-75842-data3-v3.xlsx`,
  sheet `aminoacid_genotypes`), is a **different table**. Compared on
  (gene, mutations) on 2026-12-16: 90,783 genotypes appear in both, 1,605 only
  in the repository file used here, 3,142 only in the CC BY deposit, and of the
  genotypes in both, **23,926 carry a different brightness**. The repository
  file is named `..._clean_CDF_april2020`, so it is a later reprocessing. The
  CC BY grant therefore cannot be borrowed for it, and the file is gitignored
  and fetched by `ridge/fetch_restricted.py`.

  That difference is a provenance question in its own right, independent of the
  licence: `extrapolation_multimutant.py` calls a variant functional by
  comparing brightness against a fraction of the wild type, and a quarter of
  the shared genotypes carry a different brightness in the published deposit
  than in the file used.

  **Checked on 2026-12-17, and the preregistered result does not depend on which
  table is used.** The CC BY deposit was rebuilt into the same four columns and
  the whole preregistered test re-run on it. All three registered verdicts are
  unchanged at both bars:

  | protein | over at six, GitHub | over at six, eLife | verdict, both |
  | --- | --- | --- | --- |
  | amacGFP | 1.12 (1.08-1.16) | 1.13 (1.09-1.18) | does not replicate |
  | cgreGFP | 2.77 (2.21-3.61) | 3.08 (2.46-3.97) | replicates |
  | ppluGFP | 1.34 (1.23-1.46) | 1.33 (1.23-1.46) | does not replicate |

  Wild-type brightness, which sets every threshold, agrees to within 1.2%; the
  tolerated single-mutant fraction to within one point. cgreGFP's `over` moves
  most, from 2.77 to 3.08, in the direction that strengthens the published
  claim rather than weakening it. So the 23,926 differing brightness values are
  real but do not reach any call the test depends on.
- Changes: kept `gene`, `aa_genotype_native` (as `mutations`, empty for the
  wild type), `n_replicates` (as `replicates`), `replicates_mean_brightness`
  (as `brightness`, linear, one decimal), gzipped. 92,388 rows.
- `*` in a mutation refers to the stop codon; those variants are excluded by
  the analysis.
