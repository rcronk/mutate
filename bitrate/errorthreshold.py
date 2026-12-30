""" errorthreshold.py - can the error catastrophe be tested at all?

The error threshold is the most-cited quantitative barrier in this whole area.
Eigen's result says a replicator copying at per-site fidelity q cannot maintain
a genome longer than about ln(sigma)/(1 - q), where sigma is how much fitter
the master sequence is than its mutants.  Below the threshold the population
sits around the master sequence; above it, information is lost.  Pair it with
the observation that a replicase is longer than the threshold allows and you
get Eigen's paradox, which is where this project's interest in it begins.

TRACKING has carried one line about it for weeks: never demonstrated
experimentally, and a simulation of it risks being circular.  THE CIRCULARITY
IS THE WHOLE PROBLEM.  Eigen's threshold is a theorem about the quasispecies
model on a particular fitness landscape.  Simulating that model reproduces the
theorem.  A simulation that "confirms the error threshold" has confirmed its
own premise and nothing else, and this project has already withdrawn one
headline for exactly that kind of mistake.

So the condition set for this topic was: BUILD IT ONLY IF A TEST THAT CAN FAIL
CAN BE DESIGNED.  Sections 1 and 2 are that design, and section 3 says what
would make it fail.  EVERYTHING BELOW IS COMMITTED BEFORE ANY SIMULATION IS
RUN, with RESULTS empty.  The discipline has caught five errors in this line of
work, four of which would have favoured the position this project argues
against.  It is kept.

SCALE.  Level 1 of 6: one replicating sequence of a few tens of sites.  Levels
2 to 6 - thousands of parts per cell, differentiated cells, organs,
dependencies between organs, signalling - are untouched by anything here.

================================================================================
1. WHAT MAKES THIS TEST CAPABLE OF FAILING
================================================================================

Two things, and without both of them there is no test.

  THE LANDSCAPE IS NOT MODELLED.  Eigen's derivation needs a fitness landscape,
  and the classical one - a single peak, with the master sequence fitter than
  every mutant and all mutants equal - is an assumption, not an observation.
  This test replaces it with landscapes where EVERY GENOTYPE'S PHENOTYPE WAS
  MEASURED IN A LABORATORY.  Three combinatorially complete datasets qualify:
  every one of the 2^L sequences was assayed, so there is no interpolation, no
  fitted model of epistasis, and no landscape of our choosing anywhere in the
  calculation.  The dynamics are run on the measured numbers.

  THE CONTROL ARM MUST SUCCEED.  The same solver is first run on the classical
  single-peak landscape, where the threshold has a closed form.  If it does not
  reproduce that closed form, the solver is broken and NO CONCLUSION IS DRAWN
  from the measured arm.  This is what separates "the error threshold is not a
  general property of real landscapes" from "our code does not work", and it is
  the reason a negative result here can mean anything at all.

A test with the first and not the second cannot fail informatively.  That is
the trap this module exists to avoid.

================================================================================
2. THE THREE ARMS
================================================================================

  ARM A, CONTROL.  Swetina-Schuster single peak on L binary sites: fitness
  sigma for the master sequence, 1 for all 2^L - 1 others.  Deterministic
  mutation-selection equilibrium.  The closed form is

      mu* = 1 - sigma ** (-1 / L)

  and the solver must land within CONTROL_TOLERANCE of it, at every L and
  sigma in the frozen grid, or the run stops there.

  ARM B, MEASURED LANDSCAPES, PRIMARY.  The same solver on each qualifying
  dataset.  Fitness is a monotone transform of the measured phenotype, and
  because that mapping is a choice rather than a measurement, the whole
  analysis is repeated under every transform in FITNESS_TRANSFORMS and the
  SPREAD is reported, never one number.

  ARM C, FINITE POPULATION, SECONDARY.  Wright-Fisher sampling of N
  individuals on the same landscapes.  The classical threshold is a property of
  an infinite deterministic population, and whether it survives finite N is a
  standing criticism of the whole construction.  Reported as secondary and
  never used to overturn arm B on its own.

THE PREDICTION IS COMPUTED FROM THE DATA, NOT FROM THE SIMULATION.  For each
measured landscape, sigma is taken as the fittest genotype's fitness divided by
the mean fitness of the rest, and mu_pred = 1 - sigma ** (-1/L).  That number
is fixed before the dynamics are run on that landscape, so the comparison is a
prediction and not a fit.

================================================================================
3. WHAT WOULD FALSIFY WHAT, DECIDED NOW
================================================================================

  F1. CONTROL FAILS. The solver does not reproduce mu* on the single peak.
      Then nothing is concluded, the module says so, and the fault is ours.
      This is a live possibility and not a formality.
  F2. SHARP TRANSITION AT THE PREDICTED RATE on the measured landscapes - the
      master frequency collapses over less than TRANSITION_WIDTH_DECADES of
      mutation rate, within PREDICTION_FACTOR of mu_pred.  The error threshold
      is then a real feature of real landscapes, Eigen's paradox has its teeth,
      and THAT COUNTS FOR THIS PROJECT.
  F3. NO SHARP TRANSITION, or one far from mu_pred - the master frequency
      decays smoothly with mutation rate instead of collapsing.  The error
      threshold is then an artifact of the single-peak assumption, the paradox
      loses its quantitative force, and THAT COUNTS AGAINST THIS PROJECT and
      must be reported exactly as plainly as F2 would be.
  F4. THE ANSWER DEPENDS ON THE FITNESS TRANSFORM. If the verdict flips across
      FITNESS_TRANSFORMS, the result is about our phenotype-to-fitness mapping
      and not about the landscape, and NEITHER conclusion follows.
  F5. CENSORING DRIVES IT. One dataset floors non-binders at a detection limit.
      If excluding the floored genotypes changes the verdict, the result is
      about the assay's dynamic range, not about evolution.

================================================================================
4. WHAT THIS CANNOT DO, WHATEVER IT RETURNS
================================================================================

Listed before the answer is known, so the limits are not chosen to fit it.
"""

import collections
import sys

from bitrate.modularity import print_numbered, print_closing

RULES_FROZEN_ON = '2026-12-29'
SIMULATIONS_RUN_BEFORE_RULES = False

# --- Section 1: the datasets that qualify ------------------------------------
# Combinatorially complete and redistributable. Every one of the 2^L genotypes
# was measured, so no landscape is modelled anywhere in this analysis.
Landscape = collections.namedtuple(
    'Landscape', 'name path sites genotypes column licence note')
LANDSCAPES = (
    Landscape('CR9114 antibody, influenza H1',
              'ridge/data/phillips2021_cr9114.csv.gz', 16, 65536, 'h1',
              'eLife, CC BY 4.0',
              'log10 Ka; non-binders are FLOORED at 6.0, see falsifier F5'),
    Landscape('Omicron BA.1 RBD, ACE2',
              'ridge/data/moulana2022_omicron.csv.gz', 15, 32768, 'ace2',
              'repository licence MIT',
              'binding affinity across the 15 Wuhan-to-BA.1 substitutions'),
    Landscape('mTagBFP2 to mKate2, red channel',
              'ridge/data/poelwijk2019_fp.csv.gz', 13, 8192, 'red',
              'Nature Communications, CC BY 4.0',
              'brightness; the only qualifying landscape that is not binding'),
)
REQUIRE_COMBINATORIALLY_COMPLETE = True
REQUIRE_REDISTRIBUTABLE = True
# The restricted tables in ridge/data are deliberately NOT used here, so that
# nothing in this analysis depends on a file this repository may not carry.
RESTRICTED_TABLES_USED = ()

# --- Section 2: the arms -----------------------------------------------------
CONTROL_SIGMAS = (2.0, 5.0, 10.0, 100.0)
CONTROL_SITES = (13, 15, 16, 20)
CONTROL_TOLERANCE = 0.05          # relative, on mu*
FITNESS_TRANSFORMS = ('identity', 'linear-rescaled', 'exponential', 'rank')
FINITE_POPULATIONS = (1000, 10000, 100000)
MUTATION_GRID_PER_DECADE = 20
MUTATION_RANGE = (1e-5, 0.5)

# --- Section 3: the falsifier thresholds -------------------------------------
TRANSITION_WIDTH_DECADES = 0.5    # narrower than this counts as "sharp"
PREDICTION_FACTOR = 3.0           # within 3x of mu_pred counts as "at" it
COLLAPSE_FRACTION = 0.5           # master frequency falling through this

# Filled in by a LATER commit. Empty here on purpose.
# --- ARM A RESULTS, AND AN AMENDMENT TO THE FROZEN RULES ----------------------
# The control arm did its job: it found two defects in the criteria frozen
# above, BEFORE any measured landscape was run. Both are in the criteria, not
# in the solver, and both are recorded here rather than quietly repaired.
#
# DEFECT 1. The frozen COLLAPSE_FRACTION of 0.5 does not locate mu*. At mu*
#   itself the master sequence frequency on a true single peak is 0.00033 to
#   0.046 across the frozen grid - nowhere near 0.5. So requiring the solver to
#   reproduce mu* through a 0.5 crossing asked for something the model does not
#   do, and the frozen rules were internally inconsistent: F1 fired as written,
#   with a ratio of 0.16 to 0.43 that tracks sigma and barely moves with L.
#
# DEFECT 2. A TRUE SINGLE PEAK IS NOT SHARP by the frozen 0.5-decade rule at
#   any L in the frozen grid: its transition width is 0.69 to 0.84 decades.
#   Eigen's threshold is sharp in the L -> infinity limit, and 13 to 20 sites
#   is not that limit. Had this gone unnoticed, the measured landscapes would
#   have been declared "not sharp" and scored as F3 AGAINST this project, on a
#   criterion that the very model F3 is about cannot meet either.
#
# THE SOLVER IS SOUND. It reproduces an independent closed form for the
# single-peak model, x_master = (sigma*(1-mu)**L - 1)/(sigma - 1), to 2e-4 at
# sigma = 100, with the residual growing smoothly as sigma falls and mu rises -
# exactly where that formula's own neglect of back-mutation to the master
# breaks down. The exact Hamming-class reduction used at L = 20 was checked
# against the full 2^L solver at L = 13 and agreed to 1e-13.
#
# AMENDMENT, made 2026-12-29 after arm A and BEFORE arm B was run, which the
# commit history shows: the control arm is used as a CALIBRATION rather than as
# a pass/fail against mu*. The identical criterion is applied to the single
# peak and to the measured landscapes at matched L, and a measured landscape is
# compared with what a true single peak does under that same criterion. This
# does not require the criterion to coincide with mu*, and it keeps the
# comparison symmetrical. The original F1/F2/F3 wording is left above exactly
# as frozen so that the change is visible.
CONTROL_AMENDED = True
AMENDMENT_BEFORE_ARM_B = True
FROZEN_CRITERIA_WERE_INTERNALLY_INCONSISTENT = True
CONTROL_VALIDATED_AGAINST_SECOND_CLOSED_FORM = True
CLASS_REDUCTION_VERIFIED_TO = 1e-13
MASTER_FREQUENCY_AT_MU_STAR = (0.00033, 0.046202)   # (min, max) over the grid
SINGLE_PEAK_WIDTH_DECADES = (0.691, 0.838)          # (min, max) over the grid
SINGLE_PEAK_IS_SHARP_BY_THE_FROZEN_RULE = False

Control = collections.namedtuple(
    'Control',
    'sites sigma mu_star mu_half ratio width_decades master_freq_at_mu_star')
CONTROL_RESULTS = (
    Control(13, 2.0, 0.051922, 0.022409, 0.4316, 0.695, 0.046202),
    Control(13, 5.0, 0.116446, 0.038934, 0.3344, 0.762, 0.019444),
    Control(13, 10.0, 0.162322, 0.045188, 0.2784, 0.794, 0.010000),
    Control(13, 100.0, 0.298296, 0.051226, 0.1717, 0.831, 0.001523),
    Control(15, 2.0, 0.045158, 0.019386, 0.4293, 0.694, 0.038578),
    Control(15, 5.0, 0.101740, 0.033783, 0.3320, 0.763, 0.015532),
    Control(15, 10.0, 0.142304, 0.039252, 0.2758, 0.796, 0.007578),
    Control(15, 100.0, 0.264358, 0.044547, 0.1685, 0.833, 0.000907),
    Control(16, 2.0, 0.042397, 0.018160, 0.4283, 0.693, 0.035649),
    Control(16, 5.0, 0.095696, 0.031685, 0.3311, 0.763, 0.014116),
    Control(16, 10.0, 0.134036, 0.036833, 0.2748, 0.796, 0.006748),
    Control(16, 100.0, 0.250106, 0.041820, 0.1672, 0.835, 0.000713),
    Control(20, 2.0, 0.034064, 0.014497, 0.4256, 0.691, 0.027398),
    Control(20, 5.0, 0.077319, 0.025386, 0.3283, 0.764, 0.010392),
    Control(20, 10.0, 0.108749, 0.029551, 0.2717, 0.798, 0.004722),
    Control(20, 100.0, 0.205672, 0.033595, 0.1633, 0.838, 0.000330),
)
CONTROL_PASSED = False            # as literally frozen: F1 fired
CONTROL_PASSED_AS_CALIBRATION = True
CONTROL_FAILURE_CAUSE = 'the frozen criteria, not the solver'

# --- ARM B, COMPLETE ---------------------------------------------------------
# All three landscapes have now run under all four frozen transforms. The two
# log-affinity landscapes finished on 2026-12-29. The partial state that came
# before is in the git history rather than rewritten away here: commit c743558
# recorded one landscape complete and two still computing, and the numbers it
# predicted for the two unfinished ones - sigma and mu_pred, which need no
# dynamics - are unchanged below.
ARM_B_COMPLETE_FOR = ('mTagBFP2 to mKate2, red channel',
                      'CR9114 antibody, influenza H3',
                      'Omicron BA.1 RBD, ACE2')
ARM_B_STILL_COMPUTING = ()
CR9114_H1_EXCLUDED = (
    'the frozen LANDSCAPES tuple named the h1 column, which is 442 genotypes '
    'short of combinatorially complete; EXCLUDED under the frozen '
    'completeness rule. h3 is run in its place as a POST-FREEZE addition, '
    'labelled as one, with its single missing genotype of 65536 set to the '
    'observed minimum.')
CR9114_IS_COMPROMISED = True
CR9114_FLOORED_FRACTION = 0.891      # of h3, at the assay detection limit
# 89 per cent of that landscape sits on one value, which makes it near
# single-peak BY CONSTRUCTION - the very shape that manufactures the signature
# being tested for. This was committed as the expected reading before its
# dynamics finished, and it holds whichever way its numbers come out.

Measured = collections.namedtuple(
    'Measured',
    'name sites transform sigma mu_pred mu_half ratio width defined')
RESULTS = (
    Measured('BFP->Kate red', 13, 'identity', 7.312407, 0.141908, 0.011394,
             0.080, 0.710, True),
    Measured('BFP->Kate red', 13, 'linear-rescaled', 8.084307, 0.148507,
             0.011569, 0.078, 0.711, True),
    Measured('BFP->Kate red', 13, 'exponential', 62.550743, 0.272508,
             0.037883, 0.139, 0.790, True),
    # Ran to 49 converged points and never crossed: UNDEFINED IN RANGE, with
    # the highest master frequency it reached recorded below in
    # MAX_MASTER_FREQUENCY, rather than chased to a crossing it cannot reach.
    # defined=False means measured and no crossing.
    Measured('BFP->Kate red', 13, 'rank', 2.000242, 0.051931, None, None,
             None, False),
    # The two log-affinity landscapes, finished 2026-12-29. A width of None
    # beside defined=True means the half-point was bracketed but one of the
    # 0.9 / 0.1 ends of the transition was not reached inside the solver's
    # budget, so the width is left UNMEASURED rather than extrapolated from
    # the end that was reached.
    Measured('Omicron/ACE2', 15, 'identity', 1.159192, 0.009800, 0.000761,
             0.078, None, True),
    Measured('Omicron/ACE2', 15, 'linear-rescaled', 1.454078, 0.024649,
             0.001735, 0.070, 0.767, True),
    Measured('Omicron/ACE2', 15, 'exponential', 4.485900, 0.095219, 0.009311,
             0.098, 0.775, True),
    Measured('Omicron/ACE2', 15, 'rank', 2.000059, 0.045160, None, None,
             None, False),
    Measured('CR9114/H3', 16, 'identity', 1.480822, 0.024239, None, None,
             None, False),
    Measured('CR9114/H3', 16, 'linear-rescaled', 28.695720, 0.189251,
             0.003603, 0.019, None, True),
    Measured('CR9114/H3', 16, 'exponential', 157.745561, 0.271168, 0.016121,
             0.059, 0.893, True),
    Measured('CR9114/H3', 16, 'rank', 2.000029, 0.042398, None, None,
             None, False),
)
# The highest master frequency each cell reached anywhere in the frozen grid,
# recorded for ALL TWELVE cells and not only for the ones that crossed, so
# that "never reached a majority" is a number in the table rather than a
# claim. (name, transform, highest master frequency.)
MAX_MASTER_FREQUENCY = (
    ('BFP->Kate red', 'identity', 0.9011),
    ('BFP->Kate red', 'linear-rescaled', 0.9026),
    ('BFP->Kate red', 'exponential', 0.9080),
    ('BFP->Kate red', 'rank', 0.0143),
    ('Omicron/ACE2', 'identity', 0.7116),
    ('Omicron/ACE2', 'linear-rescaled', 0.9041),
    ('Omicron/ACE2', 'exponential', 0.9091),
    ('Omicron/ACE2', 'rank', 0.0275),
    ('CR9114/H3', 'identity', 0.1973),
    ('CR9114/H3', 'linear-rescaled', 0.6994),
    ('CR9114/H3', 'exponential', 0.9054),
    ('CR9114/H3', 'rank', 0.0029),
)

# --- FALSIFIER F4 FIRED ------------------------------------------------------
# sigma, the superiority parameter the whole formula rests on, is not a
# measured quantity. It is an artifact of the units the phenotype is reported
# in. The same Omicron landscape gives sigma = 1.159 reading its log-affinity
# values at face value and sigma = 1.454 after a linear rescale; CR9114 goes
# from 1.481 to 28.696 to 157.746; and the fluorescence landscape runs from
# 7.312 to 62.551 across transforms. mu_pred moves with it, from 0.0098 to
# 0.273. Nobody measures sigma - it is chosen, usually implicitly, by deciding
# what scale to call fitness. These twelve values need no dynamics at all:
# sigma is the landscape's maximum over the mean of the rest, so F4 is settled
# for all three landscapes even though two of them are still solving.
F4_FIRED = True
SIGMA_RANGE_ACROSS_TRANSFORMS = (1.159192, 157.745561)
MU_PRED_RANGE_ACROSS_TRANSFORMS = (0.009800, 0.272508)
# The rank transform is worse than merely different: with ranks spread evenly
# on (0, 1] the mean is 0.5 and the maximum 1, so sigma is 2 for EVERY
# landscape, up to a finite-size correction. Measured here it is 2.000242 at
# 8192 genotypes, 2.000059 at 32768 and 2.000029 at 65536, which is 1 /
# mean-of-the-rest with the top rank removed from that mean, and it goes to
# exactly 2 as the number of genotypes grows. Under
# that transform sigma carries no information about the landscape at all,
# which is a clean demonstration that it is a property of the mapping rather
# than of the biology. (Recorded to six places because the module's own drift
# guard recomputes mu_pred from it, and 2.000 does not.)
RANK_SIGMA_IS_ALWAYS_TWO = True
RANK_SIGMA_MEASURED = (2.000029, 2.000059, 2.000242)
RANK_SIGMA_GENOTYPES = (65536, 32768, 8192)
# sigma also fails to predict whether a master sequence dominates - though
# finishing the run CORRECTED THE EVIDENCE FOR THAT CLAIM, and the correction
# is left visible. While CR9114 was still computing this module said its
# fittest genotype "never approached a majority" under the linear rescale at
# sigma = 28.7. That was wrong: finished, it reaches 0.699. The claim survives
# on a cleaner comparison, like for like at the SAME transform. Under identity,
# Omicron at sigma = 1.159 reaches 0.712 and crosses its half-point, while
# CR9114 at the HIGHER sigma of 1.481 never gets past 0.197. A larger
# superiority producing less dominance is the failure, and it now rests on two
# landscapes read on the same scale rather than on two scales of one landscape.
# Master-versus-mean is simply the wrong summary of a real landscape: what
# governs the dynamics is how good the master's NEIGHBOURS are, which sigma
# does not see.
SIGMA_PREDICTS_DOMINANCE = False
SIGMA_DOMINANCE_CLAIM_WAS_CORRECTED = True

# --- THE SECONDARY STATISTIC, ADDED AFTER THE FREEZE --------------------------
# The frozen statistic was the master sequence's equilibrium frequency. That
# measures whether ONE GENOTYPE keeps a majority. Eigen's claim is that
# INFORMATION IS LOST, which is a claim about the population, not about one
# sequence, and on a landscape with good neighbours those come apart. Mean
# population fitness is therefore measured as well. Declared as a post-freeze
# addition, reported alongside the frozen statistic and never used to overturn
# it.
MEAN_FITNESS_IS_A_POST_FREEZE_ADDITION = True
# (transform, mu where master frequency halves, mu where mean fitness halves,
#  the ratio, master transition width, mean-fitness transition width), all on
#  the one complete landscape.
MEAN_FITNESS_RESULTS = (
    ('identity', 0.011394, 0.090313, 7.93, 0.710, 1.256),
    ('linear-rescaled', 0.011569, 0.089195, 7.71, 0.711, 1.241),
    ('exponential', 0.037883, 0.052836, 1.39, 0.790, 0.860),
)
# Reading it: on the measured scale the population keeps half its function to
# about EIGHT TIMES the mutation rate at which the best single sequence loses
# its majority, and it loses it over nearly twice as many decades - 1.25 against
# 0.71. By the frozen sharpness rule the master's collapse is as sharp as a
# true single peak's (control band 0.691 to 0.838), while the population's
# decline is not sharp by that rule at all.
POPULATION_OUTLASTS_THE_MASTER_BY = (7.71, 7.93)   # on the measured scale
# The exponential transform is the internal check on the mechanism: distorting
# a real landscape towards a single peak narrows the gap from about 8x to
# 1.39x, which is what should happen if the gap is caused by the master having
# functional neighbours. The more single-peak the landscape is made, the more
# Eigen's picture holds.
EXPONENTIAL_NARROWS_THE_GAP = True

# --- THE DISTRIBUTION BEHIND THAT MEAN ---------------------------------------
# A mean can be held up by a minority of near-master sequences while most of
# the population is dead, and if that were what is happening here then "the
# collapse happens and the loss of function does not" would be an artifact of
# summarising a distribution by its mean - the barrier would still bite for any
# organism that needs MOST of its copies to work. So the distribution was
# measured, with the cutoffs declared before the run rather than chosen after
# seeing it. Function is normalised as (f - floor) / (peak - floor) on the
# as-measured values, so the assay's nonzero background is not counted as
# function, and the share of the population above 0.5, 0.25 and 0.1 of that
# scale is reported along with the median copy and the share at the floor.
DISTRIBUTION_CUTS = (0.5, 0.25, 0.1)
DISTRIBUTION_CUTS_DECLARED_BEFORE_THE_RUN = True
# (transform, mu, master frequency, mean function, median copy's function,
#  share >= 0.5, share >= 0.25, share >= 0.1, share at the floor), at the two
#  mutation rates that matter and at full randomisation. The mu values are the
#  frozen grid points nearest the measured half-points, not the half-points
#  themselves, so they are reported as the grid gives them.
DISTRIBUTION = (
    ('identity', 0.044668, 0.013313, 0.6342, 0.7461, 0.787, 0.847, 0.872,
     0.0012),
    ('identity', 0.089125, 0.003300, 0.4955, 0.5998, 0.610, 0.709, 0.761,
     0.0024),
    ('identity', 0.501187, 0.000122, 0.1236, 0.0629, 0.079, 0.126, 0.240,
     0.0070),
    ('exponential', 0.044668, 0.436357, 0.5559, 0.4137, 0.447, 0.700, 0.816,
     0.1301),
    ('exponential', 0.089125, 0.152893, 0.3085, 0.2469, 0.173, 0.484, 0.641,
     0.2518),
    ('exponential', 0.501187, 0.000183, 0.0136, 0.0012, 0.001, 0.018, 0.041,
     0.8756),
)
# THE ANSWER TO THE OBJECTION. The median copy tracks the mean almost exactly:
# half the population falls below half function at mu = 0.123587, and the
# median copy crosses the same level at mu = 0.123279, a difference of 0.3 per
# cent. The mean is not being held up by a minority - at the mutation rate
# where mean function halves, 61 per cent of copies are still above half
# function, the median copy is at 0.60, and 0.24 per cent are at the floor.
MEAN_IS_PROPPED_UP_BY_A_MINORITY = False
MEDIAN_AND_SHARE_CROSSINGS = (0.123279, 0.123587)   # median copy, >=0.5 share
# Even on the strictest reading - most copies must work - the population
# outlasts the master by an order of magnitude rather than eightfold: mu where
# most copies drop below half function is 0.123587 against the master's
# 0.011394.
MOST_COPIES_FAIL_AT = 0.123587
POPULATION_OUTLASTS_THE_MASTER_BY_STRICT = 10.85
# AND HERE IS WHAT CUTS THE OTHER WAY, from the same run. At mu = 0.5 per site
# the population is uniform over all 8192 genotypes, and on this landscape a
# uniformly random genotype still retains 12.4 per cent of peak function, with
# 24 per cent of copies above a tenth of peak and only 0.7 per cent at the
# floor. So on THIS landscape randomisation is not death, and part of the
# reason function survives is that the 13 varying sites lie between two
# working fluorescent proteins - a benign neighbourhood, not a general fact
# about proteins. The exponential transform shows what the other case looks
# like: there randomisation puts 87.6 per cent of the population at the floor.
RANDOM_GENOTYPE_RETAINS = 0.1236
RANDOM_GENOTYPE_AT_FLOOR = 0.0070
LANDSCAPE_IS_A_BENIGN_NEIGHBOURHOOD = True

# --- THE SAME MEASUREMENT ON ALL THREE LANDSCAPES ----------------------------
# Run 2026-12-29 to 2026-12-30, after the two log-affinity landscapes finished,
# with the same script, the same frozen grid and the same cutoffs declared
# before the BFP run. Columns: the mutation rate where the master's frequency
# halves (from RESULTS above), and where the floor-normalised MEAN function,
# the MEDIAN copy and the SHARE of copies above half function each cross a
# half. None means the series never crossed anywhere in the grid, not that it
# was not looked for.
#  (name, transform, master_half, mean_half, median_half, share_half)
CROSSINGS = (
    ('BFP->Kate red', 'identity', 0.011394, 0.087314, 0.123279, 0.123587),
    ('BFP->Kate red', 'linear-rescaled', 0.011569, 0.089195, 0.126381,
     0.126393),
    ('BFP->Kate red', 'exponential', 0.037883, 0.052648, 0.039357, 0.038753),
    ('Omicron/ACE2', 'identity', 0.000761, None, None, None),
    ('Omicron/ACE2', 'linear-rescaled', 0.001735, None, None, None),
    ('Omicron/ACE2', 'exponential', 0.009311, 0.070171, 0.078863, 0.079004),
    ('CR9114/H3', 'identity', None, 0.018924, 0.021741, 0.021787),
    ('CR9114/H3', 'linear-rescaled', 0.003603, 0.070548, 0.081953, 0.082170),
    ('CR9114/H3', 'exponential', 0.016121, 0.045648, 0.046634, 0.047241),
)
# THE REVERSAL IS NOT PECULIAR TO THE FLUORESCENCE LANDSCAPE. In every cell
# where both a master half-point and a population half-point exist, the
# population outlasts the master on the strictest reading - most copies must
# work - by the folds below. On Omicron's two untransformed scales the
# population NEVER loses half its function anywhere in the grid, so only a
# lower bound can be given.
#  (name, transform, share_half / master_half)
STRICT_FOLD = (
    ('BFP->Kate red', 'identity', 10.85),
    ('BFP->Kate red', 'linear-rescaled', 10.93),
    ('BFP->Kate red', 'exponential', 1.02),
    ('Omicron/ACE2', 'exponential', 8.49),
    ('CR9114/H3', 'linear-rescaled', 22.81),
    ('CR9114/H3', 'exponential', 2.93),
)
#  (name, transform, lower bound on the fold, set by the top of the grid)
STRICT_FOLD_LOWER_BOUNDS = (
    ('Omicron/ACE2', 'identity', 658.6),
    ('Omicron/ACE2', 'linear-rescaled', 288.9),
)
REVERSAL_GENERALISES_BEYOND_THIS_LANDSCAPE = True
# The one cell where the gap nearly vanishes, 1.02-fold, is the fluorescence
# landscape under the exponential transform - the deliberate distortion towards
# a single peak. The mechanism check holds on the enlarged set: the more
# single-peak the landscape is made, the more Eigen's picture is recovered.
SMALLEST_FOLD_IS_THE_SINGLE_PEAK_DISTORTION = True

# --- AND WHAT DOES NOT GENERALISE, WHICH MATTERS MORE -------------------------
# "Randomisation is not death" was true of the fluorescence landscape and is
# FALSE of CR9114/H3, where the median copy is dead and 89.2 per cent of copies
# sit at the floor at the top of the grid. Two of three landscapes are benign
# neighbourhoods and one is lethal.
RANDOMISATION_IS_DEATH_ON = ('CR9114/H3',)
BENIGN_NEIGHBOURHOOD_GENERALISES = False
# AND THE CORRECTION THAT GOES WITH IT, against our own earlier framing. At
# mu = 0.5 every site is random and the population is uniform over all
# genotypes, so "what a random genotype retains" is IDENTICALLY the landscape's
# own mean normalised function. It is not a result about mutation at all. The
# three landscapes give 0.1238, 0.6877 and 0.0349, recomputed directly from the
# data files and matching the sweep's top row to four places. That number is
# fixed by WHICH SITES the experimenters chose to vary and how the assay was
# scaled - a factor of 20 across three published datasets - so quoting 12.4 per
# cent as a finding about randomisation, as the earlier write-up did, credited
# the sweep with something that is arithmetic on the input.
#  (name, mean normalised function of the landscape, share at the floor)
RANDOM_BASELINE = (
    ('BFP->Kate red', 0.1238, 0.0070),
    ('Omicron/ACE2', 0.6877, 0.0000),
    ('CR9114/H3', 0.0349, 0.8918),
)
RANDOM_BASELINE_IS_THE_LANDSCAPE_MEAN = True
# Which leaves the size of the reversal in the same position as sigma: it runs
# from 1.02-fold to more than 658-fold across three datasets and four scales,
# and the spread is a property of the data chosen rather than of evolution. The
# direction is robust on everything measured here; the magnitude supports no
# quantitative claim in either direction.
REVERSAL_SIZE_IS_SET_BY_THE_DATASET = True

# --- WHAT THE COMPLETED WIDTHS AND RATIOS SHOW -------------------------------
# Eight of the twelve cells located a half-point, and six of those eight also
# resolved a full transition width. Those six run 0.710 to 0.893 decades
# against a single-peak control band of 0.691 to 0.838, so FIVE sit inside the
# band and ONE sits above it: CR9114/H3 under the exponential transform, at
# 0.893, which is 6.6 per cent broader than the broadest true single peak.
# Above the band, not below it - so it makes that one cell LESS sharp than the
# textbook rather than more, and it is the compromised landscape under the
# transform that distorts hardest. Recorded as an exception rather than
# averaged into the others.
WIDTHS_MEASURED = (0.710, 0.711, 0.767, 0.775, 0.790, 0.893)
ALL_MEASURED_WIDTHS_ARE_SHARP_BY_CALIBRATION = False
WIDTH_OUTSIDE_THE_BAND = ('CR9114/H3', 'exponential', 0.893)
# Every measured half-point still arrives EARLIER than the closed form allows,
# and completing the two landscapes widened the gap rather than closing it.
# The eight measured ratios run 0.019 to 0.139 of mu_pred; the single-peak
# control runs 0.163 to 0.432. The two bands do not overlap anywhere. How much
# less tolerance of copying error that amounts to depends on which ends are
# compared, so both are given instead of one convenient figure: 1.17-fold
# comparing the most tolerant measured cell against the least tolerant control
# cell, and 22.72-fold comparing the extremes the other way.
MEASURED_RATIO_RANGE = (0.019, 0.139)
TOLERANCE_SHORTFALL_FOLD = (1.17, 22.72)

SHARP_TRANSITION_ON_REAL_LANDSCAPES = True    # of the MASTER's frequency
SHARP_TRANSITION_OF_POPULATION_FITNESS = False
ERROR_THRESHOLD_IS_A_SINGLE_PEAK_ARTIFACT = False  # the collapse is real
ERROR_THRESHOLD_MEANS_LOSS_OF_FUNCTION = False     # but it is not that

FINITE_RESULTS = ()
A_TEST_THAT_CAN_FAIL_WAS_POSSIBLE = True   # the design above; see section 1


def analytic_threshold(sigma, sites):
    """ :return: Swetina-Schuster error threshold, mu* = 1 - sigma**(-1/L). """
    if sigma <= 1.0:
        raise ValueError(f'a master sequence must be fitter: sigma={sigma}')
    if sites < 1:
        raise ValueError(f'need at least one site: {sites}')
    return 1.0 - sigma ** (-1.0 / sites)


def superiority(master_fitness, mean_other_fitness):
    """ :return: sigma, the master sequence's edge over everything else. """
    if mean_other_fitness <= 0:
        raise ValueError('mean fitness of the rest must be positive')
    return master_fitness / mean_other_fitness


def predicted_threshold(master_fitness, mean_other_fitness, sites):
    """ :return: mu_pred for a measured landscape, from the data alone. """
    return analytic_threshold(
        superiority(master_fitness, mean_other_fitness), sites)


def is_sharp(width_decades):
    """ :return: Whether a transition is sharp by the frozen definition. """
    if width_decades is None:
        return None
    return width_decades < TRANSITION_WIDTH_DECADES


def is_sharp_by_calibration(width_decades):
    """ The amended criterion: as sharp as a true single peak at matched
    genome length, rather than sharp by the frozen 0.5-decade rule that a
    single peak itself cannot meet.

    :return: Whether a transition is as sharp as the control arm's. """
    if width_decades is None:
        return None
    return width_decades <= max(SINGLE_PEAK_WIDTH_DECADES)


def agrees_with_prediction(observed, predicted):
    """ :return: Whether an observed threshold sits at the predicted one. """
    if observed is None or predicted is None or predicted <= 0:
        return None
    ratio = observed / predicted
    return 1.0 / PREDICTION_FACTOR <= ratio <= PREDICTION_FACTOR


def verdict(sharp, agrees):
    """ :return: Which falsifier the measured arm fired, by the frozen bands.
    """
    if sharp is None or agrees is None:
        return 'not measured'
    if sharp and agrees:
        return 'F2: a real threshold at the predicted rate, COUNTS FOR THE USER'
    if not sharp:
        return ('F3: no sharp transition, a single-peak artifact, '
                'COUNTS AGAINST THE USER')
    return ('F3: sharp but not where predicted, the formula fails, '
            'COUNTS AGAINST THE USER')


def control_passed(observed, expected):
    """ :return: Whether the solver reproduced the closed form. """
    if expected <= 0:
        raise ValueError('the closed form must be positive')
    return abs(observed - expected) / expected <= CONTROL_TOLERANCE


def what_this_cannot_do():
    """ :return: Limits fixed before the answer is known. """
    return (
        'IT IS STILL A MODEL OF REPLICATION. No sequence is copied in a tube '
        'anywhere in this module. What is replaced by measurement is the '
        'LANDSCAPE, not the replication, and the error threshold remains '
        'experimentally undemonstrated whatever comes out here.',
        'PHENOTYPE IS NOT FITNESS. Binding affinity and brightness are what '
        'was measured; survival and reproduction are what the model needs. '
        'The mapping between them is our choice, which is why every result is '
        'run under four transforms and reported as a spread.',
        'THESE ARE PROTEINS, NOT REPLICATORS. The landscapes are of folded '
        'proteins under selection for a function, not of self-copying '
        'molecules. The argument is about the copier itself, and no '
        'combinatorially complete landscape of a replicase exists to run.',
        'FIFTEEN SITES IS NOT A GENOME. The threshold is about genome LENGTH, '
        'and the longest complete landscape available has sixteen varying '
        'sites against the hundreds or thousands the paradox concerns. '
        'Whether the behaviour extrapolates is exactly what cannot be checked '
        'by measuring more of a small landscape.',
        'IT CANNOT SETTLE THE PARADOX. Even a clean F3 would remove a '
        'quantitative barrier, not supply a route from chemistry to a '
        'replicase. Removing an argument for a conclusion is not an argument '
        'against it, and this project should not treat it as one in either '
        'direction.',
        'IT IS ONE SEQUENCE. Level 1 of 6, as everywhere else in this '
        'project.',
    )


def what_the_landscapes_show():
    """ :return: Numbered findings. Arm B is complete for one landscape. """
    return (
        'The error catastrophe is REAL on real measured landscapes, and '
        'about as sharp as the textbook version. Six of the twelve cells '
        'resolved a full transition width, and they run 0.710 to 0.893 '
        'decades of mutation rate against the 0.691 to 0.838 band a true '
        'single peak gives at matched genome length. Five sit inside that '
        'band; one - CR9114 under the exponential transform - sits 6.6 per '
        'cent ABOVE it, which makes that cell less sharp than the textbook '
        'rather than more. Whatever else follows, the collapse is not an '
        'artifact of the single-peak assumption, and the pre-registered '
        'expectation that it might be was wrong.',
        'It happens EARLIER than the formula says, on all three landscapes. '
        'The eight measured half-points sit at 0.019 to 0.139 of the '
        'predicted rate, against 0.163 to 0.432 for a true single peak at '
        'matched superiority, and the two bands do not overlap anywhere. In '
        'fold terms that is between 1.2 and 23 times less tolerance of '
        'copying error than Eigen\'s expression allows, depending which ends '
        'are compared - both are given because picking one would be picking '
        'the convenient one. Finishing the two log-affinity landscapes WIDENED '
        'that gap rather than closing it. If what must be preserved is one '
        'specific sequence, a real landscape is harsher than the textbook, '
        'and THAT COUNTS FOR THIS PROJECT.',
        'But the population does not lose its function when the best sequence '
        'loses its majority. Mean population fitness still holds half of peak '
        'at about EIGHT TIMES the mutation rate at which the master halves, '
        'and it declines over 1.25 decades rather than 0.71 - not sharp at '
        'all by the frozen rule. The population slides onto a functional '
        'neighbourhood instead of falling off the peak.',
        'And that mean is not a minority propping up an average. The '
        'distribution was measured with its cutoffs declared beforehand: at '
        'the rate where mean function halves, 61 per cent of copies are still '
        'above half function, the MEDIAN COPY is at 0.60, and 0.24 per cent '
        'sit at the floor. Half the population falls below half function at '
        'mu 0.1236 and the median copy crosses the same level at 0.1233, a '
        'difference of 0.3 per cent. On the strictest reading - most copies '
        'must work - the population outlasts the master by an ORDER OF '
        'MAGNITUDE, 10.9-fold rather than eightfold.',
        'Those two findings are the same measurement read against two '
        'statistics, and the difference between them is the whole dispute. '
        '"The error threshold" names a collapse in one sequence\'s share. '
        '"Information is lost" names a collapse in function. On a measured '
        'landscape the first happens and the second does not, so a barrier '
        'argued from the first does not transfer to the second. THAT COUNTS '
        'AGAINST THIS PROJECT, and it is the more important of the two.',
        'The limit on all of that, from the same run and cutting the other '
        'way: at the top of the mutation range the population is uniform over '
        'all 8192 genotypes, and a uniformly random genotype on this '
        'landscape still retains 12.4 per cent of peak function, with only '
        '0.7 per cent of copies at the floor. RANDOMISATION IS NOT DEATH '
        'HERE. Part of why function survives is that the 13 varying sites lie '
        'between two working fluorescent proteins, which is a benign '
        'neighbourhood rather than a general fact about proteins. Under the '
        'exponential transform, where the floor matters, randomisation puts '
        '87.6 per cent of the population at it.',
        'The open question that limit raised is now ANSWERED, and it answers '
        'against this project. The share-of-copies measurement was repeated on '
        'all three landscapes with the same script, the same grid and the same '
        'cutoffs. Wherever both a master half-point and a population '
        'half-point exist, the population outlasts the master on the '
        'strictest reading: 10.85 and 10.93-fold on fluorescence, 8.49-fold '
        'on Omicron, 22.81 and 2.93-fold on CR9114. On Omicron read at face '
        'value and after a linear rescale the population NEVER loses half its '
        'function anywhere in the grid, so those two give lower bounds of 659 '
        'and 289-fold instead of a figure. The reversal is a property of real '
        'measured landscapes, not of the one landscape.',
        'The one cell where the gap nearly disappears, at 1.02-fold, is the '
        'fluorescence landscape under the exponential transform - the '
        'deliberate distortion towards a single peak. That is the mechanism '
        'check passing on three landscapes instead of one.',
        'But "randomisation is not death" does NOT generalise, and working out '
        'why corrects our own framing. On CR9114 the median copy is dead at '
        'the top of the grid and 89.2 per cent of copies sit at the floor: '
        'there, randomisation IS death. And the reason the three differ is '
        'arithmetic rather than biology. At mu = 0.5 every site is random and '
        'the population is uniform over all genotypes, so what a random '
        'genotype retains is IDENTICALLY the landscape\'s own mean function. '
        'Recomputed straight from the data files it is 0.1238, 0.6877 and '
        '0.0349, matching the top row of the sweep to four places. Quoting '
        '12.4 per cent as a finding about randomisation, as the earlier '
        'write-up did, credited the simulation with a fact about which sites '
        'the experimenters chose to vary.',
        'Which puts the SIZE of the reversal exactly where sigma already is. '
        'It runs from 1.02-fold to more than 658-fold across three datasets '
        'and four scales. The direction survives everything measured here; the '
        'magnitude is a property of the dataset chosen and supports no '
        'quantitative claim in either direction, this project\'s included.',
        'The mechanism checks out internally. Distorting the real landscape '
        'towards a single peak with an exponential transform narrows the gap '
        'from eightfold to 1.39-fold, which is what must happen if the gap is '
        'caused by the master having good neighbours. The textbook picture is '
        'recovered exactly to the extent the landscape is made textbook.',
        'Falsifier F4 fired, and harder than expected. Sigma, the superiority '
        'the whole formula depends on, is not measured by anyone - it is set '
        'by choosing what scale to call fitness. The same Omicron landscape '
        'gives 1.159, 1.454 or 4.486; CR9114 gives 1.481, 28.696 or 157.746; '
        'the fluorescence landscape runs 7.312 to 62.551. The predicted '
        'threshold moves with it from 0.0098 to 0.273, a factor of 28. This '
        'part needs no dynamics - sigma is just the landscape maximum over '
        'the mean of the rest - so it is settled for all three landscapes '
        'already.',
        'Under the rank transform sigma is 2 for every landscape - 2.000242, '
        '2.000059 and 2.000029 on the three measured here, the difference '
        'being only the number of genotypes - because evenly spread ranks '
        'have mean 0.5 and maximum 1 whatever the biology underneath. Three '
        'unrelated proteins, three genome lengths, one value. A parameter '
        'that does that is measuring the transformation, not the biology.',
        'Sigma does not even predict what it is for - and the evidence for '
        'that was CORRECTED when the run finished, which is left on the '
        'record rather than quietly replaced. The partial write-up said '
        'CR9114 rescaled, at sigma 28.7, never approached a majority; '
        'finished, it reaches 0.699, so that sentence was wrong. The claim '
        'stands on a like-for-like comparison instead: read on the identity '
        'scale, Omicron at sigma 1.159 reaches 0.712 and crosses its '
        'half-point, while CR9114 at the HIGHER sigma of 1.481 never passes '
        '0.197. What drives the dynamics is how good the master\'s '
        'NEIGHBOURS are, and master-versus-mean cannot see that.',
        'Arm B is COMPLETE FOR ALL THREE landscapes under all four frozen '
        'transforms. CR9114 is still compromised whichever way it landed, '
        'exactly as was committed before its dynamics finished: 89 per cent '
        'of it sits on the assay detection limit, which makes it '
        'near-single-peak by construction - the exact shape that manufactures '
        'the signature being tested for. Its out-of-band width and its early '
        'half-point are both read with that discount applied, not without it.',
    )


def this_cuts_against_us():
    """ :return: What this takes away from the project's position. """
    return (
        'The headline barrier does not say what it is used to say. A collapse '
        'in the best sequence\'s share is not a loss of function, and on ALL '
        'THREE landscapes measured here the population keeps most of its '
        'working copies well past the mutation rate at which that share '
        'collapses - by 2.9 to 22.8-fold where both points exist, and without '
        'ever losing half its function at all on two of the nine scales.',
        'The pre-registered guess that the sharp transition would turn out to '
        'be a single-peak artifact was WRONG. The collapse is real and sharp '
        'on a real landscape. Being wrong in the direction of this project\'s '
        'own scepticism is worth recording as plainly as the reverse.',
        'The objection that the mean might be propped up by a minority was '
        'checked rather than waved through, and it did not hold: the median '
        'copy tracks the mean to 0.3 per cent, which hardens the finding '
        'against this project rather than softening it.',
        'The superiority parameter is a modelling choice, not a measurement, '
        'so any specific genome-length limit quoted from the formula inherits '
        'a factor of 28 of pure convention. That cuts against quoting the '
        'barrier quantitatively at all, in either direction.',
    )


def what_this_does_not_settle():
    """ :return: Open questions, listed with the answers in hand. """
    return (
        'Whether any of this holds for a replicator. These are folded '
        'proteins selected for binding or brightness. Eigen\'s argument is '
        'about the copier copying itself, and no combinatorially complete '
        'landscape of a replicase exists to run.',
        'Whether it holds at genome length. Thirteen varying sites is not the '
        'hundreds or thousands the paradox concerns, and the textbook '
        'threshold is sharp only in the limit of long genomes - which is '
        'exactly why the control arm had to be run at matched length.',
        'What happens in a finite population. Arm C was designed and not run. '
        'The classical threshold is a property of an infinite deterministic '
        'population and whether it survives finite N is a standing criticism '
        'of the construction.',
        'Whether any of these three landscapes resembles anything under '
        'natural selection. Their mean function runs from 0.035 to 0.688 and '
        'their floored fraction from 0 to 89 per cent, which is the whole '
        'range from lethal to nearly indestructible; the reversal holds across '
        'all of it, and nothing here says which end a real protein sits at.',
        'Whether a heavily censored assay can say anything here at all. '
        'CR9114 is 89 per cent floored, and a landscape that flat is '
        'near-single-peak by construction.',
        'Eigen\'s paradox itself. Removing a quantitative barrier is not a '
        'route from chemistry to a replicase, and this project should not '
        'treat it as one in either direction.',
        'Everything above level 1 of 6.',
    )


def main():
    """ Print the frozen design, and results once they exist. """
    print('Can the error catastrophe be tested at all? Rules frozen '
          f'{RULES_FROZEN_ON}, before any simulation was run.')
    print()
    if not RESULTS:
        print('  RESULTS is empty. This commit holds the design only.')
        print()
        print('  the circularity: Eigen\'s threshold is a theorem about the')
        print('                   quasispecies model on a single-peak')
        print('                   landscape. Simulating that model proves the')
        print('                   theorem and nothing else.')
        print('  the way out:     measured landscapes, every genotype assayed,')
        print('                   plus a control arm the solver MUST pass')
        print(f'  arm A control:   single peak, sigma {CONTROL_SIGMAS}, '
              f'L {CONTROL_SITES},')
        print(f'                   must match 1 - sigma**(-1/L) to '
              f'{CONTROL_TOLERANCE}')
        print('  arm B primary:   ' + ', '.join(
            f'{data.name} (2^{data.sites})' for data in LANDSCAPES))
        print(f'  arm C secondary: Wright-Fisher at N {FINITE_POPULATIONS}')
        print(f'  transforms:      {FITNESS_TRANSFORMS}, reported as a spread')
        print(f'  sharp means:     collapse within '
              f'{TRANSITION_WIDTH_DECADES} decades of mutation rate')
        print(f'  at the rate:     within {PREDICTION_FACTOR}x of mu_pred, '
              'computed from the data')
        print()
        print_numbered('WHAT THIS CANNOT DO', what_this_cannot_do())
        return 0
    print(f'  control: {CONTROL_FAILURE_CAUSE}; used as calibration '
          f'({len(CONTROL_RESULTS)} cells)')
    print(f'  single-peak width band at matched L: '
          f'{SINGLE_PEAK_WIDTH_DECADES} decades')
    print(f'  arm B complete for: {ARM_B_COMPLETE_FOR}')
    print(f'  still computing:    {ARM_B_STILL_COMPUTING or "none"}')
    print()
    print('  landscape      L transform         sigma   mu_pred  mu_half '
          '  ratio  width')
    for r in RESULTS:
        def shown(v, places=6):
            return '-' if v is None else format(v, f'.{places}f')
        print(f'  {r.name:14}{r.sites:2d} {r.transform:16} {r.sigma:8.3f} '
              f'{shown(r.mu_pred):>9} {shown(r.mu_half):>8} '
              f'{shown(r.ratio, 3):>7} {shown(r.width, 3):>6}')
    print(f'\n  F4 fired: {F4_FIRED}. sigma across transforms '
          f'{SIGMA_RANGE_ACROSS_TRANSFORMS}, mu_pred '
          f'{MU_PRED_RANGE_ACROSS_TRANSFORMS}')
    print(f'  rank sigma is always 2.000: {RANK_SIGMA_IS_ALWAYS_TWO}; '
          f'sigma predicts dominance: {SIGMA_PREDICTS_DOMINANCE}')
    print('\n  post-freeze secondary statistic, mean population fitness:')
    print('    transform         master mu50   fitness mu50   ratio   '
          'widths (master, fitness)')
    for name, mm, fm, ratio, mw, fw in MEAN_FITNESS_RESULTS:
        print(f'    {name:17} {mm:11.6f} {fm:14.6f} {ratio:7.2f}   '
              f'{mw:.3f}, {fw:.3f}')
    print('\n  the distribution behind that mean, cutoffs declared first:')
    print('    transform            mu    master  mean_fn  median   >=0.5'
          '  >=0.25   >=0.1   floor')
    for row in DISTRIBUTION:
        print(f'    {row[0]:14} {row[1]:9.6f} {row[2]:9.6f} {row[3]:8.4f} '
              f'{row[4]:7.4f} {row[5]:7.3f} {row[6]:7.3f} {row[7]:7.3f} '
              f'{row[8]:7.4f}')
    print(f'  mean propped up by a minority: '
          f'{MEAN_IS_PROPPED_UP_BY_A_MINORITY}; median and share crossings '
          f'{MEDIAN_AND_SHARE_CROSSINGS}')
    print(f'  most copies fail at mu {MOST_COPIES_FAIL_AT}, which is '
          f'{POPULATION_OUTLASTS_THE_MASTER_BY_STRICT}x the master')
    print(f'  a random genotype retains {RANDOM_GENOTYPE_RETAINS} of peak, '
          f'{RANDOM_GENOTYPE_AT_FLOOR} at the floor: benign neighbourhood '
          f'{LANDSCAPE_IS_A_BENIGN_NEIGHBOURHOOD}')
    print(f'  master collapse is sharp:     '
          f'{SHARP_TRANSITION_ON_REAL_LANDSCAPES}')
    print(f'  population collapse is sharp: '
          f'{SHARP_TRANSITION_OF_POPULATION_FITNESS}')
    print(f'  a single-peak artifact:       '
          f'{ERROR_THRESHOLD_IS_A_SINGLE_PEAK_ARTIFACT}')
    print(f'  means loss of function:       '
          f'{ERROR_THRESHOLD_MEANS_LOSS_OF_FUNCTION}')
    print_closing('WHAT THE LANDSCAPES SHOW', what_the_landscapes_show, this_cuts_against_us,
                  what_this_does_not_settle, what_this_cannot_do)
    return 0


if __name__ == '__main__':
    sys.exit(main())
