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

from bitrate.modularity import print_numbered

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

RESULTS = ()
FINITE_RESULTS = ()
SHARP_TRANSITION_ON_REAL_LANDSCAPES = None
ERROR_THRESHOLD_IS_A_SINGLE_PEAK_ARTIFACT = None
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
    return 0


if __name__ == '__main__':
    sys.exit(main())
