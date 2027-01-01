""" modularity.py - what building parts separately actually buys, as a function of fit.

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

WHAT FAILED. `joint_block` takes max() of the autonomous block and the interface
block, which charges for the single hardest jump and never for the fact that
every block must be found AND that the blocks must be mutually consistent.
Splitting a requirement always shrinks its largest piece, so the metric rewards
splitting as such. At f = 0.326 on a three-part chain it returns 4.45x against
3.00x at f = 0, and main() printed that as "some fit specificity HELPS".

AND THE QUANTITY IT NEEDED WAS A PLACEHOLDER. `part_bits` is passed as 100.0 at
every call site, and every figure reported from this module is a RATIO, so the
absolute rarity of a working part cancels out exactly. The rarity of a part that
fits and functions - the quantity the user was asking about throughout - was
never in the model. This repository measures rarity elsewhere and nothing
connected the two.


The user raised this on 2026-12-29, against our own proposed next step rather
than against the literature: if you build an engine part by part instead of all
at once, the standard accounting says you have turned A**(n*L) into n*(A**L).
But that accounting assumes the parts are GENERIC - that *a* piston is what you
need, rather than *the* piston matching that bore, that rod journal, that
stroke. If the parts must be specific to one another, the information
specifying the fit has been MOVED, not removed.

He is right, and it is provable rather than merely arguable. This module proves
it, and also marks the two places where the objection is too strong and the one
place where the field's answer is legitimate.

THE MODEL. Split each part's specification into the fraction that makes it a
working part standing alone and the fraction fixed by what it must mate with.
Call that second fraction `f`. The point of the split is a claim about
TESTABILITY, not about bookkeeping:

  - The autonomous portion can be tested on the part alone, so a search can
    retain it. It ratchets. Only one part's worth is ever in flight at once.
  - The interface portion CANNOT be tested on the part alone. There is no assay
    on a lone piston that reports whether it matches a crankshaft nobody has
    built. So a search retains a part correct on its autonomous positions and
    random across its interface positions, and pays the interface cost at
    assembly, all of it together, because what cannot be tested cannot be kept.

So the quantity that matters is the largest block of bits that has to be found
with no selectable intermediate available inside it:

    joint block = max( (1-f) * part_bits ,  untestable_interfaces * f * part_bits )

and the speedup from modularity is monolithic cost / joint block.

WHAT THE CURVE SHOWS. For a chain of n parts (piston - rod - crank: n-1
interfaces), the speedup runs from n at f = 0 down to n/(n-1) at f = 1. At
f = 1 that is a factor of about 1: NOTHING. The user's conservation claim is
exactly right in the limit, and the standard argument evaluates the curve at
f = 0 without saying that it has done so.

For a clique, where every part must match every other, n(n-1)/2 interfaces
exceed n parts once n > 3, so at high f building the parts separately is WORSE
than building them together. That is stronger than the user's claim, not weaker.

WHERE THE OBJECTION IS TOO STRONG, AND THIS REPOSITORY HAS THE DATA AGAINST
ITSELF. complementarity.py measured the shape term and it did not discriminate:
a purely crystallographic contact scores Sc = 0.69 and a lattice dimer of no
biological relevance scores Sc = 0.73, both ABOVE the real CAR-JAML signalling
interface at 0.64, with ribosomal interfaces lower still at 0.56. If accidental
contacts fit as well as functional ones, then the geometric part of f is SMALL,
and modularity really does buy most of what it claims. The objection holds for
whatever specificity is real; it does not establish that the specificity is
large, and our own best measurement says one component of it is not.

WHERE THE FIELD'S ANSWER IS LEGITIMATE. Parts need not be built in isolation and
introduced afterwards. A part built in the PRESENCE of its partner has testable
interface positions - the assay is whether it mates - so that interface
ratchets like an autonomous position. `testable` in the functions below is that
count. Every interface with an already-existing partner is payable in
instalments. The dispute therefore compresses to one countable thing: HOW MANY
INTERFACES MUST BE SATISFIED WITH NO SELECTABLE TEST AT THE TIME THEY ARE
SEARCHED. That is the same question as "a flagellum is only selectable in a cell
that already divides", reached from the arithmetic side.

AN ASSUMPTION OF OURS THAT THIS CORRECTS. machine.py adds interface bits as an
EXTRA on top of each part's cost, at 0, 10 or 20 bits per part. That is a
different model from this one and it is generous to modularity in a way nobody
flagged: under an additive model the total always divides by the number of
parts, so building separately always helps. Under the partition model it need
not. machine.py's figures were our choice, not a measurement, and its docstring
says so; this module does not inherit them.

NOTHING HERE IS A MEASUREMENT. `f` has never been measured for any real machine
interface, and the count of untestable interfaces has never been established for
any machine. This module says what follows from a value of f, not what f is.
Level 1 of 6 (scale.py): one machine's parts, not a cell, a tissue or an organ.

Run: python3 -m bitrate.modularity
"""


import sys

from bitrate import threshold
from bitrate.machine import FLAGELLUM_CORE_PARTS, PART_BITS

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

# Fit fractions shown. Not measured; the whole point is that the answer moves.
FIT_FRACTIONS = (0.0, 0.1, 0.25, 0.5, 0.75, 0.9, 1.0)

# Contact-graph shapes. Real machines are sparse, between chain and clique.
CHAIN = 'chain'
RING = 'ring'
CLIQUE = 'clique'
TOPOLOGIES = (CHAIN, RING, CLIQUE)

# The user's own example, which is a chain: piston, rod, crank.
ENGINE_TRAIN_PARTS = 3

MEASURED_F = None            # never measured, for any interface
MEASURED_UNTESTABLE = None   # never counted, for any machine


def interfaces(parts, topology):
    """ :return: Contacts that must be satisfied for `parts` in `topology`. """
    if parts < 2:
        return 0
    if topology == CHAIN:
        return parts - 1
    if topology == RING:
        return parts
    if topology == CLIQUE:
        return parts * (parts - 1) // 2
    raise ValueError(f'unknown topology: {topology}')


def partition(part_bits, fit_fraction):
    """ :return: (autonomous, interface) bits for one part at this fit fraction. """
    if not 0.0 <= fit_fraction <= 1.0:
        raise ValueError(f'fit fraction out of range: {fit_fraction}')
    return part_bits * (1.0 - fit_fraction), part_bits * fit_fraction


def joint_block(part_bits, fit_fraction, untestable):
    """ :return: Largest block of bits that must be found with no intermediate.

    The autonomous portions ratchet one part at a time. The untestable
    interface portions cannot be kept separately, so they are paid together.
    """
    autonomous, per_interface = partition(part_bits, fit_fraction)
    return max(autonomous, untestable * per_interface)


def monolithic_block(parts, part_bits):
    """ :return: Bits to find every part of the machine in one jump. """
    return parts * part_bits


def speedup(parts, part_bits, fit_fraction, untestable):
    """ :return: How many times smaller the modular jump is than the monolithic one.

    Below 1.0 means building the parts separately is WORSE than together.
    """
    block = joint_block(part_bits, fit_fraction, untestable)
    if block <= 0:
        return float('inf')
    return monolithic_block(parts, part_bits) / block


def feasible_fit_band(part_bits, untestable, limit_bits):
    """ :return: (low, high) fit fractions whose joint block fits the limit, or None.

    Low end: the autonomous portion must fit, which bounds f from BELOW,
    since a smaller f leaves more to find about the part itself.
    High end: the untestable interfaces must fit, which bounds f from above.
    None means no fit fraction works and the machine is out of reach at this
    part cost however the search is sequenced.
    """
    if part_bits <= 0:
        return 0.0, 1.0
    low = max(0.0, 1.0 - limit_bits / part_bits)
    high = 1.0 if untestable == 0 else limit_bits / (untestable * part_bits)
    high = min(1.0, high)
    if low > high:
        return None
    return low, high


def collapse_fraction(parts, untestable):
    """ :return: Fit fraction at which modular costs as much as monolithic, or None.

    None means the collapse never happens: with this few untestable interfaces
    the modular jump stays smaller than the monolithic one at every f, so the
    user's conservation claim holds only in the limit and not exactly.
    """
    if untestable <= 0:
        return None
    ratio = parts / untestable
    if ratio > 1.0:
        return None
    return ratio


def best_fit_fraction(untestable):
    """ :return: Fit fraction that MINIMISES the joint block.

    The two terms move oppositely: raising f makes each part easier to find
    alone and the assembly harder. They cross at 1/(1+untestable), and that
    crossing is the cheapest the machine can be made. This is a point in
    modularity's favour that falls out of the model rather than being put in:
    there is a nonzero amount of fit specificity that HELPS, because
    specification carried in the interface is specification each part no
    longer has to carry by itself.
    """
    if untestable <= 0:
        return 1.0
    return 1.0 / (1.0 + untestable)


def best_case_speedup(parts, untestable):
    """ :return: Speedup at the cheapest fit fraction, which beats f = 0. """
    return speedup(parts, 100.0, best_fit_fraction(untestable), untestable)


def the_speedup_vanishes_on_a_chain(parts=FLAGELLUM_CORE_PARTS):
    """ :return: (at_zero, at_one) speedup for a chain, showing the collapse. """
    links = interfaces(parts, CHAIN)
    return (speedup(parts, 100.0, 0.0, links),
            speedup(parts, 100.0, 1.0, links))


def this_cuts_against_us():
    """ :return: Reasons the conservation argument is weaker than it looks. """
    return (
        'THE SHAPE TERM DOES NOT DISCRIMINATE, AND WE MEASURED THAT OURSELVES. '
        'complementarity.py: a crystallographic contact scores Sc = 0.69 and a '
        'lattice dimer of unestablished relevance 0.73, both above the real '
        'CAR-JAML interface at 0.64, with ribosomal interfaces at 0.56. '
        'Accidental contacts fit as well as functional ones, so the geometric '
        'component of f is small and modularity keeps most of its advantage.',
        'CO-EVOLUTION IS A REAL ANSWER, NOT AN EVASION. An interface searched '
        'while its partner exists is testable, so it ratchets. Only interfaces '
        'with no partner yet present are paid jointly, and nobody has shown '
        'that a machine must be assembled in the order that maximises those.',
        'RQ135 IS A REAL JOIN THAT WAS NEARLY FREE. One interface, no fold and '
        'no mating surface required, both donors already in the pool. It sits '
        'at f near 0 with a test available, which is the cheapest corner of '
        'this whole space - so the corner is not empty. See rq135.py.',
        'EVEN AT f = 1 A CHAIN STILL GAINS A LITTLE. With n-1 interfaces and n '
        'parts the modular jump is n/(n-1) times smaller, not equal. The '
        'conservation claim is exact only in the limit of many parts; for the '
        'three-part train it is a factor of 1.5, not 1.',
        'THE PARTITION ITSELF IS AN ASSUMPTION. Treating interface positions as '
        'a clean fraction of a part\'s specification is a modelling choice. '
        'Real residues can serve folding and binding at once, which would make '
        'the two portions overlap rather than partition, and overlap favours '
        'modularity by letting one success pay for two requirements.',
    )


def what_this_does_not_settle():
    """ :return: What remains unmeasured after this module. """
    return (
        'f HAS NEVER BEEN MEASURED for any machine interface. This module says '
        'what follows from a value, not what the value is.',
        'THE UNTESTABLE INTERFACE COUNT has never been established for any '
        'machine. It is the quantity the whole dispute reduces to and both '
        'sides assert it rather than count it.',
        'REAL CONTACT GRAPHS are neither chains nor cliques. The topologies '
        'here bracket the answer; no real machine\'s graph is used.',
        'ORDER OF ASSEMBLY is not searched. Which interfaces are testable '
        'depends on the order parts arrive, and the best order would favour '
        'modularity more than any figure here.',
        'PART REUSE is not priced. A part taken from elsewhere costs only the '
        'change that makes it fit, which is a different and smaller quantity.',
        'LEVEL 1 OF 6. One machine. Nothing here touches hundreds of parts per '
        'cell, differentiated cells, organs, dependencies or signalling.',
    )


def what_to_verify():
    """ :return: Claims to check at source before any of this is published. """
    return (
        'The canonical statement of the modularity speedup - stable '
        'subassemblies turning a long search into a short one - needs to be '
        'read and quoted at source rather than paraphrased from memory. It is '
        'attributed to a 1962 parable about two watchmakers, but this module '
        'does NOT cite it: nothing here depends on the attribution, and it has '
        'not been fetched or grep-matched. UNVERIFIED.',
        'Whether anyone has published a measurement of what fraction of an '
        'interface residue set is fixed by the partner rather than by the '
        'fold. Not searched for yet.',
    )


def _print_curve(parts, topology):
    """ Print the speedup curve against fit fraction for one topology. """
    links = interfaces(parts, topology)
    print(f'  {topology} of {parts} parts: {links} interfaces, none testable')
    print('    fit fraction   joint block   speedup over all-at-once')
    for fraction in FIT_FRACTIONS:
        block = joint_block(100.0, fraction, links)
        gain = speedup(parts, 100.0, fraction, links)
        verdict = '' if gain >= 1.0 else '   WORSE than together'
        print(f'    {fraction:12.2f}   {block:9.0f}     {gain:8.2f}x{verdict}')
    best = best_fit_fraction(links)
    print(f'    cheapest at f = {best:.3f}, '
          f'{best_case_speedup(parts, links):.2f}x - some fit specificity HELPS')
    collapse = collapse_fraction(parts, links)
    if collapse is None:
        print('    never reaches parity: modularity always gains something here')
    else:
        print(f'    parity with all-at-once at f = {collapse:.2f}')
    print()


def _print_testability(parts, part_bits, limit):
    """ Print how the joint block moves as interfaces become testable. """
    links = interfaces(parts, CHAIN)
    print(f'  chain of {parts} parts at {part_bits} bits per part, '
          f'limit {limit:.0f} bits')
    print('    testable   untestable   joint block at f=0.5   fits limit')
    steps = sorted({0, links // 4, links // 2, 3 * links // 4, links - 1, links})
    for testable in steps:
        untestable = links - testable
        block = joint_block(part_bits, 0.5, untestable)
        print(f'    {testable:8d}   {untestable:10d}   {block:20.0f}   '
              f'{"yes" if block <= limit else "no"}')
    print()


def _print_bands(parts, limit):
    """ Print the feasible fit band for each published part cost. """
    links = interfaces(parts, CHAIN)
    print('  bits per part from          feasible fit fractions (chain, none testable)')
    for name, part_bits in PART_BITS:
        band = feasible_fit_band(part_bits, links, limit)
        if band is None:
            print(f'  {name:27} none: out of reach at every f')
        else:
            print(f'  {name:27} {band[0]:.3f} to {band[1]:.3f}')
    print()


def print_withdrawal(module, what_failed):
    """ Print the withdrawal notice at the head of a withdrawn module's output.

    Printed first, so that running the module cannot present its old findings
    as if they were live. Shared by every module in the withdrawn f cluster.
    """
    print('=' * 72)
    print(f'  {module} IS WITHDRAWN as of {WITHDRAWN_ON}, under groundcase.RULE.')
    print('  The measure was never tested on a case whose answer is known')
    print('  independently of it. That is not the same as tried and failed.')
    print(f'  {what_failed}')
    print('  Everything below is kept so the withdrawal can be checked, and')
    print('  may not be cited as a finding.')
    print('=' * 72)
    print()


def print_numbered(header, items):
    """ Print a numbered list under a header. Shared with fitfraction.py. """
    print(header)
    for index, item in enumerate(items, 1):
        print(f'  {index}. {item}')
    print()


def print_closing(heading, findings, against, unsettled, cannot):
    """ Print the four closing sections every result module ends with, in the
    order they are meant to be read: what was found, what it costs us, what is
    still open, and what the method cannot do at all.

    :param heading: The header for the first section, which differs per module.
    :param findings: Callable returning the findings.
    :param against: Callable returning what cuts against the project.
    :param unsettled: Callable returning the open questions.
    :param cannot: Callable returning the standing limits. """
    print_numbered(heading, findings())
    print_numbered('THIS CUTS AGAINST US', against())
    print_numbered('WHAT THIS DOES NOT SETTLE', unsettled())
    print_numbered('WHAT THIS CANNOT DO', cannot())


def main():
    """ Print the modularity accounting. """
    print_withdrawal(
        'modularity.py',
        'The metric rewards splitting a requirement, and part size cancels out.')
    limit = threshold.jump_limit(threshold.CELLS_EVER[1])
    print('What building parts separately buys, as a function of how specific')
    print('the fit has to be. Part cost is held at 100 bits so the ratios show.')
    print()
    for topology in TOPOLOGIES:
        _print_curve(ENGINE_TRAIN_PARTS if topology == CLIQUE else 12, topology)
    print('How much a testable interface helps:')
    _print_testability(FLAGELLUM_CORE_PARTS, 100.0, limit)
    print('Whether any fit fraction is reachable at published part costs:')
    _print_bands(FLAGELLUM_CORE_PARTS, limit)
    for header, items in (('This cuts against us:', this_cuts_against_us()),
                          ('Not settled here:', what_this_does_not_settle()),
                          ('To verify at source:', what_to_verify())):
        print_numbered(header, items)
    return 0


if __name__ == '__main__':
    sys.exit(main())
