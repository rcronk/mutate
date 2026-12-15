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

## What this does and does not show

- It does **not** support "the pipe is too narrow to have written a genome".
  On rate alone, bacterial-scale information fits easily.
- It **does** show two real limits: asexual lineages gain about one choice per
  generation, and mutation load caps what can be held.
- It says **nothing** about whether a climbable path to any particular machine
  exists. Rate is necessary, not sufficient.

Full output: data/rate_and_budget.txt. Run: `python -m bitrate.experiment`,
`python -m bitrate.budget`. Tests: `python -m unittest discover -s bitrate -t .`
