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

MAVEDB = 'MaveDB, api.mavedb.org'
KRAS_URL = 'https://api.mavedb.org/api/v1/score-sets/urn:mavedb:00000115-a-{n}/scores'
INSR_URL = 'https://api.mavedb.org/api/v1/score-sets/urn:mavedb:00001239-a-{n}/scores'
RBD_URL = 'https://github.com/jbloomlab/SARS-CoV-2-RBD_DMS'

# AMENDMENT TO RULE 7, made 2026-12-29 BEFORE any f was computed, and recorded
# because an amendment made afterwards would be worthless. The frozen rule names
# the literal value 0.6 where replicate columns are absent, but 0.6 was derived
# on the RBD readout's scale, where a dead variant sits near -4.8. The KRAS
# fitness scores run from 0 to about -1.1, so 0.6 there would call almost
# nothing affected. The amendment: where replicate columns are absent, the
# tolerance is 2 x the pooled median standard error of the deposited scores.
# ONE tolerance is applied to BOTH readouts of a comparison. Using each file's
# own noise instead would have set a larger threshold for abundance than for
# binding, which moves bits out of the fold column and into the partner column
# and INFLATES f in this project's favour. That is why it was not done.
RULE_7_AMENDED = True
AMENDMENT_BEFORE_VALUES = True

RESULTS = (
    Dataset('RBD-ACE2', 'SARS-CoV-2 RBD', 'ACE2', RECEPTOR, 'author deposit',
            RBD_URL, 201, 344.2, 45.4, 0.116, 0.6,
            'the original measurement, fitfraction.py'),
    Dataset('KRAS-K55', 'KRAS', 'DARPin K55', DESIGNED, MAVEDB,
            KRAS_URL, 153, 274.0, 79.3, 0.224, 0.16, 'measured fitness, not ddG'),
    Dataset('KRAS-K27', 'KRAS', 'DARPin K27', DESIGNED, MAVEDB,
            KRAS_URL, 148, 259.5, 47.4, 0.154, 0.16, 'measured fitness, not ddG'),
    Dataset('KRAS-SOS1', 'KRAS', 'SOS1', TRANSIENT, MAVEDB,
            KRAS_URL, 136, 233.4, 113.1, 0.326, 0.16, 'highest of the ten'),
    Dataset('KRAS-PIK3CG', 'KRAS', 'PIK3CG RBD', TRANSIENT, MAVEDB,
            KRAS_URL, 144, 252.3, 98.2, 0.280, 0.16, 'measured fitness, not ddG'),
    Dataset('KRAS-RALGDS', 'KRAS', 'RALGDS RBD', TRANSIENT, MAVEDB,
            KRAS_URL, 134, 228.9, 65.0, 0.221, 0.16, 'measured fitness, not ddG'),
    Dataset('KRAS-RAF1', 'KRAS', 'RAF1 RBD', TRANSIENT, MAVEDB,
            KRAS_URL, 152, 274.9, 54.3, 0.165, 0.16, 'measured fitness, not ddG'),
    Dataset('INSR-insulin', 'insulin receptor', 'insulin', RECEPTOR, MAVEDB,
            INSR_URL, 827, 237.5, 54.8, 0.188, 0.6,
            'sweep unstable: 0.394 at tolerance 0.1 down to 0.188 at 0.6'),
    Dataset('INSR-mAb83-07', 'insulin receptor', 'mAb 83-07', DESIGNED, MAVEDB,
            INSR_URL, 835, 242.9, 48.8, 0.167, 0.6, 'replicate columns present'),
    Dataset('INSR-mAb83-14', 'insulin receptor', 'mAb 83-14', DESIGNED, MAVEDB,
            INSR_URL, 840, 254.8, 19.4, 0.071, 0.6, 'lowest of the ten'),
)

# Looked at and excluded, each citing the rule. An exclusion decided by a rule
# before seeing f is legitimate; one decided after would not be.
EXCLUDED = (
    ('KRAS free-energy score sets (urn:mavedb:00000115-a-1..a-7)',
     'rule 1: these are ddG values fitted by a thermodynamic model, not '
     'measured readouts. The same study\'s measured fitness sets were used '
     'instead, which is why KRAS still appears above.'),
    ('GB1-IgG-Fc (Otwinowski, arXiv:1802.08744)',
     'rule 1: the folding/binding split is model-inferred, and the author '
     'states a model without the split fits similarly well. It remains '
     'qualitative corroboration in fitfraction.py but is not a data point.'),
    ('C. thermocellum and C. cellulolyticum cohesin-dockerin '
     '(urn:mavedb:00000077)', 'rule 1: both deposited score sets are binding '
     'replicates; no abundance or stability readout. This is the loss that '
     'hurts most, because a cohesin-dockerin pair is the nearest thing '
     'available to an OBLIGATE interface.'),
    ('Ubiquitin-E1 (urn:mavedb:00000038)',
     'rule 1: limiting and excess E1 are two binding conditions, not a '
     'separate abundance readout.'),
    ('YAP65 WW domain (urn:mavedb:00000002)',
     'rule 1: nucleotide and amino acid scores of one binding assay.'),
    ('PSD95 PDZ3 (urn:mavedb:00000053)',
     'rule 1: pairwise and single mutants of one binding assay.'),
)

# The prediction stated in advance could NOT be tested: no qualifying dataset
# has an obligate complex. Recorded as a failure to test, not as a null result.
OBLIGATE_TESTED = False

# The obligate search, run 2026-12-29 at the orchestrator's request, under the
# same frozen rules. 2167 MaveDB experiments were searched in three passes:
# 213 named both a binding and an abundance readout, 82 named an obligate-type
# assembly with an abundance or stability readout, and 15 matched all three of
# obligate assembly, explicit binding readout and abundance readout. Every one
# of the 15 was examined and every one failed rule 1.
OBLIGATE_SEARCH_RUN_ON = '2026-12-29'
EXPERIMENTS_SEARCHED = 2167
OBLIGATE_CANDIDATES_EXAMINED = 15
OBLIGATE_QUALIFYING = 0

OBLIGATE_NEAR_MISSES = (
    ('BRCA1 RING - BARD1 heterodimer (urn:mavedb:00000093)',
     'A genuine obligate heterodimer, and the best candidate found. One score '
     'set only: heterodimerization with BARD1 by mammalian two-hybrid. No '
     'abundance readout, so rule 1 excludes it.'),
    ('Ribosomal protein proteolysis scans (S15, L20, rpsS, rplI and variants, '
     'psaE, bchB, Cops4)',
     'Subunits of obligate assemblies, and stability IS measured. But only '
     'stability: there is no binding readout to a named partner, so rule 1 '
     'excludes them from the other side.'),
    ('LMNA in cardiomyocytes (urn:mavedb:00001333)',
     'Five abundance readouts across cell types plus a fitness readout. '
     'Fitness is not binding to a partner; rule 1 excludes it.'),
    ('hTpoR (urn:mavedb:00001214)',
     'Surface presentation plus ligand response. Activation is signalling, '
     'not binding, and a receptor-ligand pair is not obligate anyway.'),
    ('PYL1 (urn:mavedb:00001287..00001300)',
     'Has both stability and dose-response binding to ABI1, so it may qualify '
     'on rules 1 to 5 - but the interaction is hormone-dependent and '
     'TRANSIENT, not obligate. It would add a transient point, not the '
     'missing one. Left for a later pass rather than counted here.'),
    ('alpha-synuclein (urn:mavedb:00001249); GPR68 (urn:mavedb:00001207)',
     'Aggregation and signalling readouts respectively, not binding to a '
     'named partner. Rule 1.'),
)

# WHY THE GAP IS STRUCTURAL AND NOT AN ACCIDENT OF WHAT HAS BEEN DEPOSITED.
# The decomposition needs three populations at a site: all substitutions N,
# those still folded and present F, and those folded AND bound B. It charges
# log2(N/F) to the fold and log2(F/B) to the partner. That requires F - FOLDED
# BUT NOT NECESSARILY BOUND - to be a population that can actually exist.
# For a strictly obligate subunit it cannot: the subunit does not fold or stay
# stable without its partner, so any abundance readout already depends on the
# partner and the two measurements collapse into one. For the case that matters
# most to the machine-parts objection, f as defined here is not merely
# unmeasured but may be UNDEFINED, and would need a different formulation.
OBLIGATE_MAY_BE_UNDEFINED = True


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


def the_falsifier_fired():
    """ :return: True if the spread broke the threshold frozen in advance.

    It did. This is recorded as a function rather than a sentence because the
    verdict was committed before the values and must not be softened now.
    """
    return not a_single_number_is_defensible([item.f for item in RESULTS])


def what_the_first_measurement_got_wrong():
    """ :return: How fitfraction.py's headline reads after ten measurements. """
    return (
        'f = 0.116 WAS THE SECOND-LOWEST OF TEN: eight are higher and one, '
        'INSR-mAb83-14 at 0.071, is lower. The median is 0.177, about 1.5 '
        'times the figure this project published earlier the same day, and '
        'the maximum is 0.326, nearly three times it. CORRECTED 2026-12-29 '
        'after a peer session caught this module calling 0.116 the lowest '
        'in prose while the test beside it correctly asserted rank 2.',
        'IT WAS n = 1 AND IT LANDED ON THE FAVOURABLE END. The single system '
        'first measured happened to give the value most favourable to the '
        'modularity argument, which is the direction AGAINST the user. Had the '
        'first dataset been KRAS-SOS1 the headline would have read f = 0.33 '
        'and the write-up would have gone the other way. That is the argument '
        'for replicating before building, and it was not this session\'s idea.',
        'THE SPREAD BREAKS THE PRE-REGISTERED THRESHOLD. 0.071 to 0.326 is '
        '4.59x against a falsifier set at 3x. By the rule frozen before any '
        'value was seen, a single f is NOT defensible and modularity.py must '
        'be read as a curve with no measured point on it.',
        'THE VIRAL-TOLERANCE CAVEAT WAS RIGHT AND IT CUT OUR WAY. '
        'fitfraction.py already recorded that a viral surface protein under '
        'selection to tolerate change might be unusually permissive. The RBD '
        'is indeed at the permissive end, and the caveat has now been '
        'confirmed by measurement rather than merely stated.',
    )


def what_this_does_not_settle():
    """ :return: What ten measurements still do not establish. """
    return (
        'NO OBLIGATE COMPLEX WAS TESTED. The prediction stated in advance - '
        'that permanent complexes should show the highest f - could not be '
        'tested, because every qualifying dataset is a transient, receptor or '
        'designed interface. The cohesin-dockerin pair would have been the '
        'nearest available and was excluded by rule 1 for having no abundance '
        'readout. This is a failure to test, not a null result.',
        'THE GROUPS OVERLAP HEAVILY. Transient interfaces have the highest '
        'median at 0.251 against 0.161 designed and 0.152 receptor, but the '
        'ranges cross and there are at most four of each. No claim that '
        'interface type predicts f is supported.',
        'STILL NOT MECHANICAL FIT. All ten are binding interactions. Not one '
        'part transmits force, holds a register, or occupies a place in an '
        'assembly whose geometry matters. The objection being tested is about '
        'machine parts and no dataset here is one.',
        'STILL THE TESTABLE CASE. Every partner existed during every '
        'measurement, so all ten price an interface that can be assayed as it '
        'is searched. The untestable case, which the argument turns on, '
        'remains unmeasured.',
        'ONE DATASET IS UNSTABLE UNDER ITS OWN SWEEP. INSR-insulin runs from '
        '0.394 at tolerance 0.1 to 0.188 at 0.6. Its value is reported at the '
        'frozen tolerance, but it should carry less weight than the others.',
        'THREE PROTEINS, NOT TEN. The ten values come from three proteins; '
        'the six KRAS figures share one protein and one method, so they are '
        'not six independent samples of how proteins behave.',
        'SINGLE SUBSTITUTIONS ONLY, in every dataset. No epistasis.',
        'LEVEL 1 OF 6. One part against one partner.',
    )


def _print_results():
    """ Print every dataset, including the ones that disagree. """
    print('  dataset         type       sites   fold  partner      f   tol')
    for item in RESULTS:
        print(f'  {item.name:15} {item.interface_type:9} {item.sites:6d} '
              f'{item.fold_bits:6.1f} {item.partner_bits:8.1f}  '
              f'{item.f:.3f}  {item.tolerance}')
    print()


def _print_groups():
    """ Print f by interface type, naming the group that was not tested. """
    grouped = by_interface_type()
    for kind in INTERFACE_TYPES:
        values = grouped[kind]
        if not values:
            print(f'  {kind:10} NOT TESTED - no qualifying dataset')
            continue
        measured = spread(values)
        print(f'  {kind:10} n={len(values)}  median {measured[1]:.3f}  '
              f'range {measured[0]:.3f} to {measured[2]:.3f}')
    print()


def the_sample_is_biased_towards_low_f():
    """ :return: True - and the bias runs against the user, which is why it is here.

    Every measurable system is one where the part has an autonomous existence
    to measure, because that is what the decomposition requires. Parts with no
    autonomous existence - the ones whose specification is most entangled with
    a partner, and the closest analogue of a machine component - are exactly
    the ones excluded by the method. So the measured range 0.071 to 0.326
    samples the regime where f is low BY CONSTRUCTION, and the true
    distribution over all interfaces is very likely wider at the top than this
    one. That favours the user's side of the argument and is not a correction
    this project can apply, only one it can declare.
    """
    return OBLIGATE_MAY_BE_UNDEFINED and not OBLIGATE_TESTED


def _print_obligate_search():
    """ Print the obligate search and why it came back empty. """
    print(f'  searched {EXPERIMENTS_SEARCHED} MaveDB experiments on '
          f'{OBLIGATE_SEARCH_RUN_ON}, three passes')
    print(f'  candidates matching obligate + binding + abundance: '
          f'{OBLIGATE_CANDIDATES_EXAMINED}')
    print(f'  qualifying under the frozen rules: {OBLIGATE_QUALIFYING}')
    print()
    for name, reason in OBLIGATE_NEAR_MISSES:
        print(f'  {name}')
        print(f'      {reason}')
    print()
    print('  The gap is STRUCTURAL. The decomposition needs a folded-but-'
          'unbound')
    print('  population to charge bits against. A strictly obligate subunit '
          'has none,')
    print('  so f as defined here may be undefined for exactly the case the')
    print('  machine-parts objection cares about - and the measured range '
          'therefore')
    print('  samples the low-f regime by construction, which favours the '
          'other side.')
    print()


def _print_excluded():
    """ Print what was excluded and under which rule. """
    for name, reason in EXCLUDED:
        print(f'  {name}')
        print(f'      {reason}')
    print()


def main():
    """ Print the replication, the spread, and the verdict frozen in advance. """
    print('Replication of f across systems. Rules frozen '
          f'{RULES_FROZEN_ON}, before any value was computed.')
    print()
    print('Qualifying datasets:')
    _print_results()
    values = [item.f for item in RESULTS]
    low, median, high, ratio = spread(values)
    print(f'  n = {len(values)}   min {low:.3f}   median {median:.3f}   '
          f'max {high:.3f}   spread {ratio:.2f}x')
    print(f'  falsifier frozen in advance: spread above '
          f'{SPREAD_THAT_WOULD_FALSIFY_A_SINGLE_NUMBER:.0f}x')
    print(f'  VERDICT: a single f is '
          f'{"NOT defensible - the falsifier fired" if the_falsifier_fired() else "defensible"}')
    print()
    print('By interface type, classified before computing:')
    _print_groups()
    print('The obligate search, run at the orchestrator\'s request:')
    _print_obligate_search()
    print('Excluded, each citing a rule:')
    _print_excluded()
    for header, items in (
            ('What the first measurement got wrong:',
             what_the_first_measurement_got_wrong()),
            ('Not settled here:', what_this_does_not_settle())):
        print(header)
        for index, item in enumerate(items, 1):
            print(f'  {index}. {item}')
        print()
    return 0


if __name__ == '__main__':
    sys.exit(main())
