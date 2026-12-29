""" fitreplication.py - does f = 0.12 hold across other systems? Rules first.

fitfraction.py measured f = 0.116 in one protein against one partner, with GB1
agreeing. Two systems is not a distribution, and both are simple binding pairs.
This module replicates across more published datasets.

THE RULES BELOW WERE WRITTEN AND COMMITTED BEFORE ANY VALUE WAS COMPUTED. The
git history is the evidence: this file was committed with RESULTS empty, and the
values were added in a later commit. That ordering is the point. A partition
threshold chosen after seeing which choice gives the wanted answer is worthless,
and f is exactly the kind of quantity where it would be easy to do by accident.

INCLUSION RULES, frozen.

  1. TWO MEASURED READOUTS. The dataset must report, per variant, both a
     binding or interaction readout AND a separate readout of whether the
     protein is present and folded - abundance, expression, display level or
     stability. Both must be MEASURED. A dataset where stability is predicted
     computationally, or inferred from the binding readout by a model, is
     excluded. This is what disqualifies the GB1 three-state fit from counting
     as a second independent measurement, by its own author's hedge.
  2. AT LEAST 20 ASSAYED POSITIONS, with most substitutions attempted at each.
     Below that the per-site bit estimate is too noisy to sum.
  3. AT LEAST 10 SUBSTITUTIONS AT A SITE for that site to contribute, matching
     fitfraction.measure's existing floor.
  4. PUBLICLY DOWNLOADABLE without circumventing any paywall, bot check or
     download gate. A gated dataset is reported as gated and excluded, never
     worked around.
  5. DEPOSITED BY THE AUTHORS, or in a recognised variant-effect repository.
     Numbers transcribed out of a figure or a PDF table do not qualify.

ANALYSIS, frozen.

  6. THE SAME DECOMPOSITION as fitfraction.site_bits, unchanged:
     fold bits = log2(N/F), partner bits = log2(F/B), f = partner / total.
  7. TOLERANCE from the dataset's own replicate noise where replicate columns
     exist, as 2 x the standard deviation of the replicate difference, rounded
     to one decimal. Where no replicates exist, 0.6 is used, the value derived
     that way in fitfraction.py. The tolerance is NEVER chosen by looking at
     what f it produces.
  8. SENSITIVITY REPORTED over tolerances 0.4 to 1.5 for every dataset, not
     only at the chosen value.
  9. SPREAD REPORTED, not only a central value: minimum, maximum and median
     across datasets, and every dataset listed individually including ones
     that disagree.
 10. NO DATASET IS DROPPED AFTER ITS VALUE IS SEEN. A dataset that meets rules
     1 to 5 is reported whatever it says. Any exclusion must cite a rule.

INTERFACE TYPE, classified before computing f, from how the source describes
the complex and not from the result:

  OBLIGATE   subunits that do not exist apart - a permanent complex.
  TRANSIENT  partners that associate and dissociate as part of the function.
  RECEPTOR   a ligand or surface protein binding a receptor, the RBD case.
  DESIGNED   an engineered or selected binder with no natural partner.

The prediction worth stating in advance, so it can fail: if f tracks how
permanent the complex is, OBLIGATE interfaces should show the highest f, since
a subunit that never exists alone has no reason to carry an autonomous
specification separate from its partner. If f is flat across interface types,
then interface specificity is a property of binding in general and the
distinction does not matter.

WHAT WOULD FALSIFY THE USE OF A SINGLE NUMBER. If the spread across qualifying
datasets exceeds roughly threefold, then "f = 0.12" is not a usable constant and
modularity.py must be read as a curve with no measured point on it, rather than
as a curve evaluated at a measured value. That verdict is recorded in advance.

Run: python3 -m bitrate.fitreplication
"""

import collections
import sys

OBLIGATE = 'obligate'
TRANSIENT = 'transient'
RECEPTOR = 'receptor'
DESIGNED = 'designed'
INTERFACE_TYPES = (OBLIGATE, TRANSIENT, RECEPTOR, DESIGNED)

MIN_POSITIONS = 20
MIN_SUBSTITUTIONS_PER_SITE = 10
DEFAULT_TOLERANCE = 0.6
TOLERANCE_SWEEP = (0.4, 0.6, 0.8, 1.0, 1.5)
SPREAD_THAT_WOULD_FALSIFY_A_SINGLE_NUMBER = 3.0

RULES_FROZEN_ON = '2026-12-29'
VALUES_SEEN_BEFORE_RULES = False

Dataset = collections.namedtuple(
    'Dataset', 'name protein partner interface_type source url '
               'sites fold_bits partner_bits f tolerance note')

# Filled in by a LATER commit. Empty here on purpose: see the module docstring.
RESULTS = ()

# Datasets that were looked at and did not qualify, with the rule that excluded
# them. Also filled in later; an empty tuple here is not a claim that none exist.
EXCLUDED = ()


def qualifies(sites, has_both_readouts, publicly_downloadable, author_deposited):
    """ :return: True if a candidate dataset meets the frozen inclusion rules. """
    return bool(has_both_readouts
                and publicly_downloadable
                and author_deposited
                and sites >= MIN_POSITIONS)


def spread(values):
    """ :return: (minimum, median, maximum, ratio) across dataset values. """
    if not values:
        return None
    ordered = sorted(values)
    middle = len(ordered) // 2
    median = (ordered[middle] if len(ordered) % 2
              else (ordered[middle - 1] + ordered[middle]) / 2)
    low, high = ordered[0], ordered[-1]
    return low, median, high, (high / low if low > 0 else float('inf'))


def a_single_number_is_defensible(values):
    """ :return: True if the spread is tight enough to quote one f. """
    measured = spread(values)
    if measured is None:
        return False
    return measured[3] <= SPREAD_THAT_WOULD_FALSIFY_A_SINGLE_NUMBER


def by_interface_type(results=None):
    """ :return: {interface type: [f, ...]} for the datasets held. """
    grouped = {kind: [] for kind in INTERFACE_TYPES}
    for item in (RESULTS if results is None else results):
        grouped[item.interface_type].append(item.f)
    return grouped


def main():
    """ Print the frozen rules and whatever results exist. """
    print('Replication of f across systems. Rules frozen '
          f'{RULES_FROZEN_ON}, before any value was computed.')
    print()
    if not RESULTS:
        print('  RESULTS is empty. This commit holds the rules only; the')
        print('  values are added in a later commit so that the git history')
        print('  shows the rules came first.')
        print()
        print(f'  inclusion: both readouts measured, >= {MIN_POSITIONS} positions,')
        print(f'             >= {MIN_SUBSTITUTIONS_PER_SITE} substitutions per site,')
        print('             public, author-deposited')
        print(f'  falsifier: spread above '
              f'{SPREAD_THAT_WOULD_FALSIFY_A_SINGLE_NUMBER:.0f}x means no single f')
        return 0
    values = [item.f for item in RESULTS]
    low, median, high, ratio = spread(values)
    print(f'  {len(RESULTS)} qualifying datasets')
    print(f'  f: min {low:.3f}, median {median:.3f}, max {high:.3f}, '
          f'spread {ratio:.1f}x')
    print(f'  single number defensible: '
          f'{"yes" if a_single_number_is_defensible(values) else "NO"}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
