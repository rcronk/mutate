""" fitfraction.py - f, measured: how much of a part is fixed by its partner.

WITHDRAWN ON 2027-01-01, under the rule in groundcase.py. This measure was
never tested on a case whose answer is known independently of it. That is a
different claim from "it was tried and failed": no ground case was ever
constructed for it, so it was reported without the one check that could have
refuted it. When such a case was finally applied - a turbofan engine, where
thousands of parts and tight fit plainly do not make a randomly printed part
usable - the model in modularity.py failed it outright.

Nothing below is deleted, and the code still runs. It is kept so the withdrawal
can be checked rather than taken on trust, and so the reasoning that produced it
stays readable. It may not be cited as a finding.

WHAT FAILED. f was described as the share of a part that is decided by what it
bolts onto - fit specificity. What site_bits() actually computes is the split of
a WORKING protein's mutational intolerance into a folding share and a binding
share: of the substitutions that still fold, how many still bind. That is the
partner-dependence of a part that already fits. It is not, and cannot be, a
measure of how rare a part that fits would be among possible parts.

The numbers are not wrong as numbers. 0.116 is a real property of the deposited
RBD data. The identification of it with fit specificity is what is withdrawn,
and everything built on that identification goes with it.


modularity.py showed that the whole parts-must-fit dispute reduces to one
number, `f`, the fraction of a part's specification fixed by what it must mate
with rather than by the part working at all, and recorded that NOBODY HAS
MEASURED IT. This module measures it, from primary data, and the answer is
not the one this project wanted.

SUPERSEDED IN PART, SAME DAY, BY fitreplication.py. The figure below is one
measurement. Ten more were taken on 2026-12-29 under rules frozen in advance,
and f = 0.116 TURNED OUT TO BE THE THIRD-LOWEST OF THE ELEVEN - eight higher,
two lower (0.071 and 0.108) - with the median at 0.167 and
the maximum 0.326, a spread of 4.59x that breaks the threefold falsifier
registered beforehand. So the headline in the next paragraph is not wrong about
this protein, but it is NOT a constant, and it happened to land on the end most
favourable to the modularity argument, which is the end against the user. Read
this module as one data point and fitreplication.py for the distribution.

THE ANSWER IS f = 0.12, AND THAT IS SMALL. Most of what specifies a part
specifies it as a part, not as a match. At the measured value the modularity
speedup survives nearly intact at small part counts, so the claim that
"the complexity of the entire system is still the same, whether you create the
parts individually or together" is WRONG AS STATED.

BUT IT SCALES, AND THAT RESCUES THE OBJECTION AT REAL MACHINE SIZES. The
autonomous term does not grow with part count; the interface term grows with
the number of interfaces. At f = 0.116 (chain topology, no interface testable):

    3 parts    3.39x of a possible  3.00x   113% - better than generic parts
   12 parts    9.40x of a possible 12.00x    78%
   24 parts    9.00x of a possible 24.00x    38%
   24 parts, every part touching every other
               0.75x of a possible 24.00x     3% - WORSE than all at once

So the user is wrong at the scale of his own analogy - a piston, a rod and a
crank really can be built separately - and right at the scale of a molecular
machine. Which is his own standing point about scale (scale.py), turned around
and applied to his own argument.

HOW IT WAS MEASURED. Primary data, not a citation: the per-mutation table from
the deep mutational scan of the SARS-CoV-2 receptor binding domain against
ACE2, which assays every single substitution at every position for TWO things
separately - whether the protein is still expressed, and whether it still binds.
Two independent readouts is what makes the partition possible without a model.

    repository  jbloomlab/SARS-CoV-2-RBD_DMS  (BSD-3-Clause)
    file        results/single_mut_effects/single_mut_effects.csv
    git-lfs oid sha256:45cb4e14db40d9e1bc4873710a5c4af481557ea1a01cc8598fb068ff152ba608
    size        269319 bytes, verified by sha256 against the LFS pointer
    retrieved   2026-12-29

THE DECOMPOSITION. At a site with N substitutions assayed, let F be those that
keep the protein expressed and B those that keep expression AND binding:

    fold bits    = log2(N / F)    what it takes to be a part at all
    partner bits = log2(F / B)    the extra the partner demands on top
    f            = partner bits / (fold bits + partner bits)

Summed over 201 sites: 344.2 fold bits against 45.4 partner bits. A check that
could have gone the other way did not: weighting by bits rather than counting
positions barely moves the answer (0.116 against 0.129), so the small figure is
not an artifact of treating tolerant and intolerant positions alike.

A SEPARATE SYSTEM AGREES, from a paper whose quotes were fetched and
grep-matched by this session. Otwinowski's three-state fit to GB1 binding IgG-Fc
finds the same shape: the sensitive sites are at the interface, and most
interface sites are not sensitive. See GB1_QUOTES. That paper also supplies the
reason NOT to lean on it, in its own words: a two-state model without the
folding/binding separation "fits the data similarly well", so its partition is
weakly identified. The RBD measurement does not have that problem, because both
quantities are measured rather than inferred.

WHAT THIS IS NOT. The RBD binds a receptor. It does not transmit force, hold a
rotational register, or take a place in an assembly whose geometry matters. The
user's objection is about MECHANICAL fit - "a piston won't help you build a
piano" - and a binding affinity is not that. No equivalent measurement exists
for a part in a moving machine, and this module does not supply one. f = 0.12
is a measurement of the cheapest kind of fit there is.

Level 1 of 6 (scale.py): one part against one partner.

Run: python3 -m bitrate.fitfraction
"""


import collections
import csv
import math
import sys

from bitrate import modularity

# --- WITHDRAWN -----------------------------------------------------------
# pylint: disable=duplicate-code
# Machine-readable so the withdrawal cannot be undone by editing prose alone.
# Repeated in each withdrawn module rather than shared deliberately: the guards
# in test_groundcase.py read these from the modules themselves, so that editing
# one shared constant cannot quietly make five modules citable again. The
# failure this rule came out of was exactly a shared claim nothing compared.
WITHDRAWN_ON = '2027-01-01'
WITHDRAWN_UNDER = 'groundcase.RULE'
MEASURE_WAS_NEVER_TESTED_ON_A_KNOWN_ANSWER_CASE = True
MEASURE_WAS_TRIED_AND_FAILED = False      # a different claim; not this one
MAY_BE_CITED_AS_A_FINDING = False
WITHDRAWAL_REVERSES_THE_NEGATIVE_RESULTS = False

Quote = collections.namedtuple('Quote', 'text source locator url verified')

OTWINOWSKI_URL = 'https://arxiv.org/html/1802.08744v2'
OTWINOWSKI = 'Otwinowski, arXiv:1802.08744'

GB1_QUOTES = (
    Quote('We fit a thermodynamic model describing the bound, unbound, and '
          'unfolded states to high quality data of protein G domain B1 binding '
          'to IgG-Fc.',
          OTWINOWSKI, 'Abstract', OTWINOWSKI_URL, True),
    Quote('The three most sensitive sites to binding are at the interface of '
          'the two proteins',
          OTWINOWSKI, 'Results, Inferred energy landscape', OTWINOWSKI_URL, True),
    Quote('but many other sites at the interface are not sensitive',
          OTWINOWSKI, 'Results, Inferred energy landscape', OTWINOWSKI_URL, True),
    Quote('Three of the binding sites (27, 31, 43) have strong effects on binding.',
          OTWINOWSKI, 'Figure 3 caption', OTWINOWSKI_URL, True),
    Quote('With relatively few exceptions, amino acid substitutions in GB1 do '
          'not produce trade-offs between binding and fold stability.',
          OTWINOWSKI, 'Results, Inferred energy landscape', OTWINOWSKI_URL, True),
    Quote('The two state model (bound/unbound) fits the data similarly well to '
          'the three state model',
          OTWINOWSKI, 'Results; this is the hedge AGAINST the paper',
          OTWINOWSKI_URL, True),
    Quote('Olson et al. [ 10 ] mutagenized GB1 to create a library of protein '
          'variants which contained all single amino acid substitutions (1045 '
          'variants) and nearly all double substitutions (536k variants)',
          OTWINOWSKI, 'Results, In vitro selection of protein variants',
          OTWINOWSKI_URL, True),
)

# Every GB1 quote above was fetched and grep-matched against the body by this
# session on 2026-12-29. The Starr et al. paper itself was NOT read: only the
# authors' deposited data file was used, so no quote from it appears here.
RBD_PAPER_READ = False
RBD_PAPER_PUBMED = '32841599'   # from a search listing, unread [summary]

DATA_REPO = 'jbloomlab/SARS-CoV-2-RBD_DMS'
DATA_PATH = 'results/single_mut_effects/single_mut_effects.csv'
DATA_OID = '45cb4e14db40d9e1bc4873710a5c4af481557ea1a01cc8598fb068ff152ba608'
DATA_BYTES = 269319
DATA_LICENCE = 'BSD-3-Clause'
RETRIEVED_ON = '2026-12-29'

# Measured, at the 0.6 tolerance that matches the replicate noise floor.
SITES = 201
MUTATIONS_USABLE = 3998
REPLICATE_SD_BIND = 0.314
REPLICATE_SD_EXPR = 0.331
NOISE_TOLERANCE = 0.6
FOLD_BITS = 344.2
PARTNER_BITS = 45.4
F_BITWEIGHTED = 0.116
F_BY_POSITION = 0.129
# Expression loss explains under half of the binding-score variance, which is
# why the two readouts carry separable information at all.
BIND_EXPR_R_SQUARED = 0.428
CONSTRAINED_SITES = 186
PARTNER_DOMINATED_SITES = 24

# f across tolerances, to show the answer is not a threshold artifact.
F_BY_TOLERANCE = ((0.4, 0.112), (0.6, 0.116), (0.8, 0.119),
                  (1.0, 0.131), (1.5, 0.150))

MEASURED_IN_A_MOVING_MACHINE = False


def parse(path):
    """ :return: {site: [(bind, expr), ...]} from the deposited per-mutation table. """
    by_site = {}
    with open(path, encoding='utf-8') as handle:
        for row in csv.DictReader(handle):
            bind, expr = row['bind_avg'].strip(), row['expr_avg'].strip()
            if bind in ('', 'NA') or expr in ('', 'NA'):
                continue
            by_site.setdefault(int(row['site_SARS2']), []).append(
                (float(bind), float(expr)))
    return by_site


def site_bits(mutations, tolerance=NOISE_TOLERANCE):
    """ :return: (fold_bits, partner_bits) for one site's substitutions. """
    total = len(mutations)
    folded = max(sum(1 for _, expr in mutations if expr > -tolerance), 1)
    both = max(sum(1 for bind, expr in mutations
                   if expr > -tolerance and bind > -tolerance), 1)
    return math.log2(total / folded), math.log2(folded / both)


def measure(path, tolerance=NOISE_TOLERANCE, min_substitutions=10):
    """ :return: (fold_bits, partner_bits, f) summed over every usable site. """
    fold = partner = 0.0
    for mutations in parse(path).values():
        if len(mutations) < min_substitutions:
            continue
        one_fold, one_partner = site_bits(mutations, tolerance)
        fold += one_fold
        partner += one_partner
    total = fold + partner
    return fold, partner, (partner / total if total else float('nan'))


def retained(parts, topology=modularity.CHAIN, fit_fraction=F_BITWEIGHTED):
    """ :return: (speedup, best possible, fraction of the best retained). """
    links = modularity.interfaces(parts, topology)
    gain = modularity.speedup(parts, 100.0, fit_fraction, links)
    best = modularity.speedup(parts, 100.0, 0.0, links)
    return gain, best, gain / best


def the_objection_fails_at_small_scale():
    """ :return: True if a three-part train keeps its full modular advantage. """
    _, _, share = retained(modularity.ENGINE_TRAIN_PARTS)
    return share >= 1.0


def the_objection_holds_at_machine_scale(parts=modularity.FLAGELLUM_CORE_PARTS):
    """ :return: True if a densely-joined machine of this size loses by modularity. """
    gain, _, _ = retained(parts, modularity.CLIQUE)
    return gain < 1.0


def this_cuts_against_us():
    """ :return: What the measurement says against the project's position. """
    return (
        'f = 0.12 HERE, NOT 1.0, though see fitreplication.py: this is the '
        'third-lowest of eleven measurements, with eight higher, and the '
        'median is 0.167. Of 389.6 bits '
        'of specification summed over 201 '
        'sites, 344.2 specify the part and only 45.4 specify the match. The '
        'claim that building parts separately conserves the total complexity '
        'is wrong as stated, by roughly a factor of eight.',
        'THE BIT WEIGHTING DID NOT RESCUE IT. The worry was that counting '
        'positions would understate f, because a partner-determined position '
        'might tolerate fewer residues than a fold-determined one. Weighting '
        'by bits gives 0.116 against 0.129 by position: it moved the answer '
        'the WRONG WAY for us, slightly.',
        'IT IS STABLE ACROSS THRESHOLDS. f runs 0.112 to 0.150 as the '
        'tolerance moves from 0.4 to 1.5. There is no cutoff in that range '
        'that makes the number large.',
        'A SECOND SYSTEM AGREES. Otwinowski on GB1 and IgG-Fc finds the same '
        'shape in a protein unrelated to this one: three sites with strong '
        'binding effects, and "many other sites at the interface are not '
        'sensitive".',
        'MOST INTERFACE SITES ARE NOT PARTNER-DOMINATED. Only 24 of 186 '
        'constrained sites demand more from the partner than from the fold. '
        'Being in an interface is not the same as being specified by it.',
        'SOME FIT SPECIFICITY HELPS, AND THE MEASURED VALUE IS NEAR THE '
        'OPTIMUM FOR SMALL ASSEMBLIES. A three-part train at f = 0.116 does '
        'BETTER than one with wholly generic parts, 3.39x against 3.00x.',
    )


def what_this_does_not_settle():
    """ :return: What the measurement cannot carry. """
    return (
        'THIS IS NOT MECHANICAL FIT. The RBD binds a receptor. It transmits no '
        'force, holds no rotational register and occupies no place in an '
        'assembly whose geometry matters. The objection being tested is about '
        'parts of a machine, and an affinity is the cheapest kind of fit '
        'there is. No equivalent number exists for a moving part.',
        'EXPRESSION IS A PROXY FOR FOLDING, not folding itself. A variant can '
        'be degraded rather than misfolded, which would move bits from the '
        'fold column into neither column.',
        'THE PARTNER ALREADY EXISTED. Every binding measurement here is made '
        'against an ACE2 that is present, which is exactly the TESTABLE case '
        'in modularity.py. It says nothing about an interface searched with no '
        'partner to test against, which is the case the whole argument turns '
        'on.',
        'SINGLE SUBSTITUTIONS ONLY. No epistasis between positions, so a '
        'requirement that only appears in combination is invisible here.',
        'ONE PART AND ONE PARTNER, plus GB1 as a second. Two systems is not a '
        'distribution, and neither is a machine component.',
        'A VIRAL SURFACE PROTEIN IS UNUSUAL. The RBD is under selection to '
        'tolerate change at exposed positions, which could make its interface '
        'more permissive than a buried machine joint. That cuts our way and is '
        'not corrected for.',
        'LEVEL 1 OF 6. One part against one partner. Nothing here touches '
        'hundreds of parts per cell, differentiated cells, organs, '
        'dependencies between organs, or signalling.',
    )


def _print_provenance():
    """ Print where the data came from. """
    print(f'  repository   {DATA_REPO} ({DATA_LICENCE})')
    print(f'  file         {DATA_PATH}')
    print(f'  sha256       {DATA_OID[:32]}...')
    print(f'  size         {DATA_BYTES} bytes, verified against the LFS pointer')
    print(f'  retrieved    {RETRIEVED_ON}')
    print(f'  paper read   {"yes" if RBD_PAPER_READ else "NO - data only, no quote taken"}')
    print()


def _print_measurement():
    """ Print the decomposition. """
    print(f'  {SITES} sites, {MUTATIONS_USABLE} usable substitutions')
    print(f'  replicate noise: bind sd {REPLICATE_SD_BIND}, '
          f'expr sd {REPLICATE_SD_EXPR} -> tolerance {NOISE_TOLERANCE}')
    print(f'  expression explains {100 * BIND_EXPR_R_SQUARED:.0f}% of binding variance')
    print()
    print(f'  fold bits     {FOLD_BITS:7.1f}   what it takes to be a part at all')
    print(f'  partner bits  {PARTNER_BITS:7.1f}   the extra the partner demands')
    print(f'  f             {F_BITWEIGHTED:7.3f}   bit-weighted')
    print(f'  f             {F_BY_POSITION:7.3f}   by position count, for comparison')
    print()
    print('  f across tolerances, to show it is not a threshold artifact:')
    for tolerance, value in F_BY_TOLERANCE:
        print(f'    tolerance {tolerance:4.1f} -> f = {value:.3f}')
    print()


def _print_consequence():
    """ Print what the measured f does to the modularity speedup. """
    print('  What f = 0.116 does to the advantage of building parts separately:')
    print('    parts  topology  speedup   best possible   retained')
    for topology in (modularity.CHAIN, modularity.CLIQUE):
        for parts in (modularity.ENGINE_TRAIN_PARTS, 12,
                      modularity.FLAGELLUM_CORE_PARTS):
            gain, best, share = retained(parts, topology)
            mark = '   WORSE than all at once' if gain < 1.0 else ''
            print(f'    {parts:5d}  {topology:8}  {gain:7.2f}x  {best:12.2f}x'
                  f'  {100 * share:8.0f}%{mark}')
    print()


def main():
    """ Print the measurement and what follows from it. """
    modularity.print_withdrawal(
        'fitfraction.py',
        'f measures partner-dependence of a working part, not fit specificity.')
    print('f, the fraction of a part fixed by its partner, measured.')
    print()
    print('Provenance:')
    _print_provenance()
    print('Measurement:')
    _print_measurement()
    print('Consequence:')
    _print_consequence()
    print(f'Corroborating quotes from a second system ({len(GB1_QUOTES)}, all grep-matched):')
    for quote in GB1_QUOTES:
        print(f'  "{quote.text[:88]}..."' if len(quote.text) > 88
              else f'  "{quote.text}"')
        print(f'      {quote.source} - {quote.locator}')
    print()
    for header, items in (('This cuts against us:', this_cuts_against_us()),
                          ('Not settled here:', what_this_does_not_settle())):
        modularity.print_numbered(header, items)
    return 0


if __name__ == '__main__':
    sys.exit(main())
