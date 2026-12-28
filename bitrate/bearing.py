""" bearing.py - a shaft turning inside a sleeve, priced.

The user's objection of 2026-12-27, and it is a different objection from the one
fitgeometry.py answered. A static interface has to mate in ONE pose. A bearing
has to mate at EVERY angle through a full revolution, or the parts jam. The
animations of the flagellar motor, of polymerases, of walking motors and of
cargo transport all show exactly that: shafts inside sleeves, rotors inside
stators, feet on tracks. complementarity.py priced static fits and said in its
own closing lines that nothing in the project prices a moving contact. This
module prices it.

THE OBJECTION IS QUANTITATIVELY RIGHT, AND BY A LARGE MARGIN. Searching shape
space for a surface that mates at every angle is far dearer than searching for
one that mates once. A bearing surface sampled at M angular positions and K
axial rings, each at A distinguishable levels, is rotationally invariant only if
every angular sample carries the same profile, which costs

    K * (M - 1) * log2(A) bits

and that runs from 70 bits to 450 bits across any reasonable parameter range -
against a budget of 121.3 bits and a static fit of 19.9 to 33.2. Most of that
range BREAKS THE CHAIN. On this route the objection wins outright, and it is the
first term in the whole project that does. See `blind_search_breaks_the_budget`.

AND THEN SYMMETRY COLLAPSES IT TO ONE FIT. A ring assembled from n copies of one
subunit is n-fold rotationally symmetric BY CONSTRUCTION, at no cost beyond the
one self-interface that makes a subunit stick to a copy of itself. The clash
condition goes with it: a clash avoided at one angle is avoided at every angle,
because the angles are the same object. So the bearing costs 19.9 bits, not 70
to 450, and the entire difference is paid for by using the same part repeatedly
instead of designing a shape.

THE ARITHMETIC THEREFORE MAKES A PREDICTION, WHICH IS WORTH MORE THAN EITHER
NUMBER. An asymmetric ring of n distinct parts costs n fits: 219 bits at 11
parts, 677 at 34. Every such ring is far outside the budget. So IF a rotary
bearing exists in a cell at all, the arithmetic says it must be built from
repeated identical subunits - and that is a structural claim about real motors
which can be checked, and which would have falsified the whole approach had it
come back the other way. See `the_architecture_is_forced`.

THE SAME ARGUMENT COVERS THE WALKERS AND THE TRACKS. A walking motor does not
have to match its track along the track's whole length; it has to match one
repeat, because the track is periodic. A 10-micrometre microtubule at an 8-
nanometre repeat is 1,250 copies of the same binding site. Matching each
independently would be about 24,900 bits. Matching one is 19.9, and locating
which repeat you are on costs 10.3 bits of description, not of search. The
polymerases and the ribosome run on substrates with uniform backbones for the
same reason. See `periodic_track_discount`.

WHAT IS GENUINELY NOT PRICED HERE, and it is the residue of the objection that
survives: the rotor-to-stator coupling is NOT a symmetric-ring-against-
symmetric-ring contact. Stators are discrete units arranged around the rotor,
so symmetry does not obviously pay for that one interface, and it is the
interface that actually transmits the torque. That is where the question now
lives.

Run: python3 -m bitrate.bearing
"""

import collections
import math
import sys

from bitrate import scale
from bitrate import weakest

STATIC_FIT_BITS = min(scale.BITS_PER_FIT)       # 19.9, the cheapest counted fit

# Sampling parameters for a bearing surface. These are a MODEL, not measurements:
# a height field at M angular positions by K axial rings, quantised to A levels.
# They are varied across a range precisely because none of them is measured.
LEVELS = (4, 8)
ANGLES = (8, 12, 16)
RINGS = (5, 10)

Pricing = collections.namedtuple('Pricing', 'levels angles rings bits')


def surface_of_revolution_bits(levels, angles, rings):
    """ :return: Bits to hit a rotationally invariant surface by blind search.

    Invariance requires the same axial profile at all `angles` angular samples.
    One profile is free; the other angles - 1 must agree with it, at `rings`
    samples each, to within one of `levels` levels.
    """
    return rings * (angles - 1) * math.log2(levels)


def pricing_table():
    """ :return: Every combination of the model parameters, as Pricing rows. """
    return tuple(Pricing(a, m, k, surface_of_revolution_bits(a, m, k))
                 for a in LEVELS for m in ANGLES for k in RINGS)


def blind_search_breaks_the_budget(cells=None):
    """ :return: (rows that break the budget, rows total, budget).

    The objection, scored. This is the first term in the project where the
    arithmetic comes down on the objection's side, and it does so across most of
    the parameter range rather than at one corner of it.
    """
    budget = weakest.budget_bits(cells)
    rows = pricing_table()
    return tuple(r for r in rows if r.bits > budget), rows, budget


def symmetric_ring_bits():
    """ :return: Bits for a bearing made of identical subunits.

    One self-interface. The n-fold symmetry, and therefore the clash-free
    condition at every angle, follows from using the same part n times.
    """
    return STATIC_FIT_BITS


def asymmetric_ring_bits(parts):
    """ :return: Bits for a ring of `parts` distinct subunits, each needing a fit. """
    return parts * STATIC_FIT_BITS


def symmetry_discount(levels=8, angles=12, rings=10):
    """ :return: (blind bits, symmetric bits, bits saved). """
    blind = surface_of_revolution_bits(levels, angles, rings)
    return blind, symmetric_ring_bits(), blind - symmetric_ring_bits()


def the_architecture_is_forced(sizes=(11, 26, 34), cells=None):
    """ :return: (True if every asymmetric ring is unaffordable, the rows, budget).

    The prediction. If a rotary bearing exists inside this budget, it cannot be
    an assembly of distinct parts; it has to be repeated copies of one part. That
    is checkable against real motor structures, and it is the kind of claim that
    could have gone the other way.
    """
    budget = weakest.budget_bits(cells)
    rows = tuple((n, asymmetric_ring_bits(n)) for n in sizes)
    return all(bits > budget for _, bits in rows), rows, budget


def clash_is_free_under_symmetry():
    """ :return: Why the jamming requirement costs nothing once parts are identical.

    The objection's sharpest form is that parts will hit each other when they
    turn. Under n-fold symmetry the configuration at angle 2*pi*k/n is the same
    physical configuration as at angle 0, so there is one clash condition, not n.
    """
    return ('a clash avoided at one angle is avoided at every angle, because '
            'under n-fold symmetry those angles are the same configuration')


# ---------------------------------------------------------------------------
# Periodic tracks: the walkers and the polymerases.

Track = collections.namedtuple('Track', 'name length_um repeat_nm')

TRACKS = (
    Track('microtubule', 10.0, 8.0),
)


def repeats(track):
    """ :return: Copies of the repeating unit along the track. """
    return track.length_um * 1000.0 / track.repeat_nm


def periodic_track_discount(track=None):
    """ :return: (repeats, bits if each were independent, bits for one, locator bits).

    A walker matches one repeat. Which repeat it is standing on is a question of
    description, not of search: log2(repeats) bits name the position, and naming
    a position costs nothing to find.
    """
    track = TRACKS[0] if track is None else track
    count = repeats(track)
    return count, count * STATIC_FIT_BITS, STATIC_FIT_BITS, math.log2(count)


def what_symmetry_does_not_cover():
    """ :return: Lines naming the parts of the objection that survive. """
    return (
        'The rotor-to-stator coupling is not ring-against-ring. Stators are '
        'discrete units around the rotor, so symmetry does not obviously pay '
        'for the one interface that actually transmits torque.',
        'Symmetry makes a bearing cheap GIVEN a subunit that binds a copy of '
        'itself. It does not price that self-interface, which is the 19.9 bits.',
        'Nothing here measures a tolerance. The model prices hitting a '
        'rotationally invariant surface, not how invariant it has to be.',
        'A surface may be invariant and still bind too tightly to turn. '
        'Affinity and mobility pull in opposite directions and no figure in '
        'this project prices the trade.',
        'Hydration is ignored. Whether a protein bearing is in contact at all, '
        'or separated by structured water, is not settled here.',
    )


def what_this_does_not_settle():
    """ :return: Lines naming the limits of the model itself. """
    return (
        'LEVELS, ANGLES and RINGS are a model of a surface, not measurements. '
        'No measured angular tolerance for a protein bearing was found.',
        'The structural claim that real rotary motors are built from repeated '
        'identical subunits is a prediction here; see the evidence module and '
        'the quotes attached to it before relying on it.',
        'The periodic-track argument assumes the repeats are identical. Real '
        'tracks carry modifications, and those are not priced.',
        'Blind search for a surface of revolution is the WRONG model if shapes '
        'are reached by modifying an existing shape rather than by sampling. '
        'The same objection this project makes to other blind-search figures '
        'applies to this one, and it is made here against our own number.',
    )


def _print_pricing(out):
    """ Writes the blind-search table and how much of it breaks the budget. """
    breaking, rows, budget = blind_search_breaks_the_budget()
    out.write(f'Blind search for a surface that mates at every angle '
              f'(budget {budget:.1f} bits):\n')
    for row in rows:
        mark = 'BREAKS' if row.bits > budget else 'inside'
        out.write(f'  {row.levels} levels, {row.angles:>2} angles, '
                  f'{row.rings:>2} rings  {row.bits:>6.0f} bits  {mark}\n')
    out.write(f'  breaking the budget: {len(breaking)} of {len(rows)}\n')


def _print_symmetry(out):
    """ Writes the symmetry collapse and the forced architecture. """
    blind, symmetric, saved = symmetry_discount()
    out.write(f'\nSymmetry collapses it: {blind:.0f} bits -> {symmetric} bits '
              f'(saved {saved:.0f})\n')
    out.write(f'  {clash_is_free_under_symmetry()}\n')
    forced, rows, budget = the_architecture_is_forced()
    out.write(f'\nAsymmetric rings, against a budget of {budget:.1f}:\n')
    for parts, bits in rows:
        out.write(f'  {parts:>2} distinct parts  {bits:>6.1f} bits\n')
    out.write(f'  every asymmetric ring unaffordable: {forced}\n')
    out.write('  PREDICTION: a rotary bearing in this budget must be repeated '
              'copies of one part.\n')


def main():
    """ Prints the bearing pricing, the symmetry collapse, and what survives. """
    out = sys.stdout
    _print_pricing(out)
    _print_symmetry(out)

    count, independent, one, locator = periodic_track_discount()
    out.write(f'\nPeriodic track ({TRACKS[0].name}, {TRACKS[0].length_um} um at '
              f'{TRACKS[0].repeat_nm} nm):\n')
    out.write(f'  {count:.0f} repeats; matching each independently '
              f'{independent:,.0f} bits\n')
    out.write(f'  matching one repeat {one} bits, naming which one '
              f'{locator:.1f} bits of description\n')

    out.write('\nWhat symmetry does not cover:\n')
    for line in what_symmetry_does_not_cover():
        out.write(f'  * {line}\n')
    out.write(f'\nLimits of this model ({len(what_this_does_not_settle())}):\n')
    for number, line in enumerate(what_this_does_not_settle(), start=1):
        out.write(f'  {number}. {line}\n')


if __name__ == '__main__':
    main()
