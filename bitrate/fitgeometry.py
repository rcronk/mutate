""" fitgeometry.py - the parts have to fit in 3D, and our number does not price that.

The user raised this on 2026-12-27: a twelve-part machine does not need twelve
parts, it needs twelve SPECIFIC parts that fit one another in three dimensions -
not only at their contact residues but in overall shape - so the cost of a fit
must be larger than a binding frequency makes it look.

The objection is correct about this repository. scale.py prices a fit at 19.9 to
33.2 bits, taken from binder-density selections, and its own docstring admits
"Nothing here measures the extra cost of not binding the wrong partners, or of
the precise geometry a moving machine needs." That sentence has been sitting in
the file unpursued. This module pursues it.

THE ANSWER SPLITS INTO FOUR TERMS, AND THEY DO NOT ALL GO THE SAME WAY.

  1. AFFINITY - does A stick to B at all. This is what binder density measures
     and the only term our 19.9-33.2 bits covers.
  2. PLACEMENT - does A stick at the right patch, the right way round. REAL, and
     genuinely absent from our number. But it is arithmetically SMALL: a protein
     surface holds only a handful of interface-sized patches, so choosing the
     right one on each partner plus the rotational register comes to roughly
     6 to 14 bits. See `placement_bits`. That is an honest undercount and it
     does not change any verdict in this repository.
  3. SHAPE - does a complementary surface exist on A at all. This is the heart of
     the objection and it CANNOT BE ADDED to either figure, because both figures
     already contain it. A binder-density frequency contains it with the fold
     held fixed (generous to chance). A whole-sequence figure like 1 in 10^20^N
     contains it by pricing every residue (hostile to chance). Multiplying a
     sequence improbability by a shape factor counts the same constraint twice.
     See `may_be_multiplied`, which refuses.
  4. EXCLUSION - does A avoid the several thousand other proteins in the cell.
     Absent from BOTH figures, and the only one of the four that could be large.
     Its size is set by the nonspecific binding rate and nothing else. See
     `exclusion_bits`.

AND THE NUMBER THE OBJECTION REACHES FOR IS ALREADY IN THE LEDGER. One in 10^77
is 255.8 bits. It is already a row in scaling.py - 'Axe 2004, low end' - already
classified EXTRAPOLATED rather than counted, and it already exceeds the 121.3-bit
budget BY ITSELF, with 134.5 bits to spare. So geometry cannot be what decides
that case: the case is decided, in the objection's favour, before geometry is
mentioned. What is disputed about 10^77 is its provenance, not its size, and the
provenance is recorded in scaling.py as two measured factors out of three
("1e-64 measured at 40 of 153 positions then raised to the 153rd power", plus
"1e-10 theoretical" and "1e-3 assumed"). Geometry is an argument for the figures
that ARE counted, where it adds single-digit bits, not for the figure that is
not, where it adds nothing that matters. See `geometry_cannot_rescue_an_estimate`.

A FIFTH TERM THAT IS NOT A PROBABILITY AT ALL. A part can only host so many
interfaces, because its surface is finite. This is a hard geometric cap, not a
cost, and it bites on hub subunits rather than on the machine as a whole. See
`surface_cap`.

Run: python3 -m bitrate.fitgeometry
"""

import collections
import math
import sys

from bitrate import scale
from bitrate import weakest

# ---------------------------------------------------------------------------
# What each term is, and which figure already contains it.

IN_OUR_NUMBER = 'inside the 19.9-33.2 bits per fit'
IN_A_SEQUENCE_FIGURE = 'inside any whole-sequence improbability'
IN_BOTH = 'inside both, which is why they may not be multiplied'
IN_NEITHER = 'in neither figure'
NOT_A_PROBABILITY = 'a hard cap, not a cost'

Term = collections.namedtuple('Term', 'name question where size')

TERMS = (
    Term('affinity', 'does A stick to B at all', IN_OUR_NUMBER,
         'measured: 19.9 to 33.2 bits for the easy targets, unbounded for 42 of 96'),
    Term('placement', 'does A stick at the right patch, the right way round', IN_NEITHER,
         'arithmetic: roughly 6 to 14 bits'),
    Term('shape', 'does a complementary surface exist on A at all', IN_BOTH,
         'not separable; already priced, twice over, by two incompatible methods'),
    Term('exclusion', 'does A avoid the other proteins in the cell', IN_NEITHER,
         'unmeasured here; set by the nonspecific binding rate'),
    Term('surface budget', 'can one part host every interface it needs', NOT_A_PROBABILITY,
         'a cap of roughly 3 to 18 interfaces per part'),
)

UNPRICED = tuple(t for t in TERMS if t.where == IN_NEITHER)

# ---------------------------------------------------------------------------
# Geometry inputs. THESE ARE NOT SOURCED. They are plausible ranges written down
# so the arithmetic can be run and its sensitivity seen; every function that
# uses them takes them as arguments and every printed figure says so. Replacing
# them with measured interface areas is an open item, not a finished one.

AREAS_ARE_SOURCED = False

SURFACE_AREA_RANGE = (8000.0, 25000.0)      # square angstroms, whole protein
INTERFACE_AREA_RANGE = (800.0, 2500.0)      # square angstroms, one side of a contact
REGISTER_TOLERANCE_RANGE = (10.0, 30.0)     # degrees about the contact normal


def site_bits(surface_area, interface_area):
    """ :return: Bits to choose the correct interface-sized patch on one partner.

    The surface divides into surface/interface patches of the right size; one is
    correct. This is a count of alternatives, not a measurement of anything.
    """
    patches = surface_area / interface_area
    return math.log2(patches) if patches > 1 else 0.0


def register_bits(tolerance_deg):
    """ :return: Bits to get the rotational register about the contact normal. """
    return math.log2(180.0 / tolerance_deg)


def free_body_orientation_bits(tolerance_deg):
    """ :return: Bits to orient a free rigid body to within `tolerance_deg`.

    The Haar measure of a ball of angular radius t in SO(3) is (t - sin t) / pi.
    This is an UPPER BOUND on the placement term and must not be added to
    `site_bits`: choosing which patch meets which patch has already fixed two of
    the three rotational degrees of freedom. It is reported for comparison only.
    """
    t = math.radians(tolerance_deg)
    return -math.log2((t - math.sin(t)) / math.pi)


def placement_bits(surface_area, interface_area, tolerance_deg):
    """ :return: Bits for the right patch on each partner plus the right register. """
    return 2 * site_bits(surface_area, interface_area) + register_bits(tolerance_deg)


def placement_range():
    """ :return: (low, high) bits for placement across the input ranges. """
    low = placement_bits(SURFACE_AREA_RANGE[0], INTERFACE_AREA_RANGE[1],
                         REGISTER_TOLERANCE_RANGE[1])
    high = placement_bits(SURFACE_AREA_RANGE[1], INTERFACE_AREA_RANGE[0],
                          REGISTER_TOLERANCE_RANGE[0])
    return low, high


def placement_is_small_against_affinity():
    """ :return: (True if placement is the smaller term, placement high, affinity low).

    This goes AGAINST the objection that prompted the module. Getting a part into
    the right place on the right partner costs less than getting it to stick at
    all, by the only arithmetic available.
    """
    _, high = placement_range()
    affinity_low = min(scale.BITS_PER_FIT)
    return high < affinity_low, high, affinity_low


# ---------------------------------------------------------------------------
# Exclusion: the cost of not binding the wrong partners.

def exclusion_bits(partners, nonspecific_rate):
    """ :return: Bits to avoid binding any of `partners` at the given per-pair rate.

    Avoiding all of them has probability (1 - p) ** n, so the cost is
    -n * log2(1 - p), which for small p is about n * p * log2(e).
    """
    if nonspecific_rate <= 0:
        return 0.0
    if nonspecific_rate >= 1:
        return float('inf')
    return -partners * math.log2(1.0 - nonspecific_rate)


def exclusion_is_rate_limited(partners=2000):
    """ :return: Rows of (rate, bits) showing exclusion turns on the rate alone.

    At the binder densities this repository holds, exclusion is free. It only
    becomes the dominant term if proteins are far stickier than those selections
    suggest - which is a question about nonspecific binding, not about geometry,
    and it is not answered here.
    """
    return tuple((rate, exclusion_bits(partners, rate))
                 for rate in (1e-6, 1e-4, 1e-3, 1e-2, 1e-1))


# ---------------------------------------------------------------------------
# The surface budget: a cap, not a cost.

def surface_cap(surface_area, interface_area):
    """ :return: Most interfaces one part can host, ignoring packing loss. """
    return int(surface_area // interface_area)


def interface_ends_per_part(fits, parts):
    """ :return: Mean interface ends per part; each fit has two ends. """
    return 2.0 * fits / parts


def the_cap_does_not_bite_on_average(fits=None, parts=24):
    """ :return: (True if the mean part is well inside the cap, mean, tightest cap).

    Also against the objection. The flagellum core averages under two interface
    ends per part, and the tightest cap in the input range is three, so the
    surface budget is not a constraint on the machine as a whole. It can still
    bite on an individual hub subunit, which this does not rule out.
    """
    fits = scale.FITS[0][1] if fits is None else fits
    mean = interface_ends_per_part(fits, parts)
    tightest = surface_cap(SURFACE_AREA_RANGE[0], INTERFACE_AREA_RANGE[1])
    return mean < tightest, mean, tightest


# ---------------------------------------------------------------------------
# The double-count guard.

SEQUENCE_FIGURE = 'whole-sequence improbability'
BINDING_FIGURE = 'binding frequency on a fixed fold'
GEOMETRY_FACTOR = 'geometric specificity factor'

REFUSALS = {
    (SEQUENCE_FIGURE, GEOMETRY_FACTOR):
        'a whole-sequence figure already prices the shape, because the sequence '
        'determines the structure; multiplying by a shape factor counts it twice',
    (SEQUENCE_FIGURE, BINDING_FIGURE):
        'these are two pricings of the same object by incompatible methods, one '
        'with the fold supplied and one with nothing supplied; they are '
        'alternatives, not factors',
}


def may_be_multiplied(first, second):
    """ :return: (True if the two may be combined, reason if not). """
    for key in ((first, second), (second, first)):
        if key in REFUSALS:
            return False, REFUSALS[key]
    return True, None


def geometry_cannot_rescue_an_estimate(bits=255.8, cells=None):
    """ :return: (True if the figure already clears the budget alone, slack bits).

    One in 10^77 is 255.8 bits. It is scaling.py's 'Axe 2004, low end' row, and it
    exceeds the budget on its own, so adding geometry to it changes no verdict.
    What is disputed about it is provenance, which geometry does not touch.
    """
    budget = weakest.budget_bits(cells)
    return bits > budget, bits - budget


# ---------------------------------------------------------------------------
# Honesty.

def what_this_does_not_settle():
    """ :return: Lines naming what the arithmetic here cannot reach. """
    return (
        'The interface and surface areas used are plausible ranges, not measured '
        'values read at a source. AREAS_ARE_SOURCED is False.',
        'Placement is priced as a choice among rigid alternatives. That assumes a '
        'complementary surface exists to choose a placement for, which is the '
        'shape term, which is not separable.',
        'Exclusion is left as a function of the nonspecific binding rate because '
        'no measured rate for a whole proteome has been read here.',
        'Nothing here prices a MOVING contact. A rotor bearing has requirements a '
        'static complex does not, and no figure in this repository addresses them.',
        'The surface cap is computed per part on average. A hub subunit carrying '
        'many contacts at once is not covered.',
    )


def the_objection_holds_in_part():
    """ :return: (terms genuinely missing, the small one, the one that could be large). """
    small = next(t for t in UNPRICED if t.name == 'placement')
    large = next(t for t in UNPRICED if t.name == 'exclusion')
    return UNPRICED, small, large


def _print_terms(out):
    """ Writes the four terms and where each already sits. """
    out.write('Where each term already sits:\n')
    for term in TERMS:
        out.write(f'  {term.name:<15}{term.question}\n')
        out.write(f'  {"":<15}  {term.where}\n')
        out.write(f'  {"":<15}  {term.size}\n')


def _print_placement(out):
    """ Writes the placement arithmetic and the orientation bound. """
    low, high = placement_range()
    out.write(f'\nPlacement (UNSOURCED areas: sourced={AREAS_ARE_SOURCED}): '
              f'{low:.1f} to {high:.1f} bits\n')
    for tol in REGISTER_TOLERANCE_RANGE:
        out.write(f'  free-body orientation to +/-{tol:.0f} deg would be '
                  f'{free_body_orientation_bits(tol):.1f} bits (upper bound, not added)\n')
    smaller, place, affinity = placement_is_small_against_affinity()
    out.write(f'  placement smaller than affinity: {smaller} '
              f'({place:.1f} bits against {affinity} bits)\n')


def _print_exclusion(out):
    """ Writes exclusion against the nonspecific binding rate. """
    out.write('\nExclusion, 2000 partners, by nonspecific binding rate:\n')
    for rate, bits in exclusion_is_rate_limited():
        out.write(f'  rate {rate:.0e}  ->  {bits:8.2f} bits\n')


def _print_guard(out):
    """ Writes the double-count refusal and where 10^77 already sits. """
    over, slack = geometry_cannot_rescue_an_estimate()
    out.write(f'\nOne in 10^77 clears the budget unaided: {over} '
              f'(by {slack:.1f} bits). Geometry adds nothing to it.\n')
    allowed, reason = may_be_multiplied(SEQUENCE_FIGURE, GEOMETRY_FACTOR)
    out.write(f'  may multiply a sequence figure by a geometry factor: {allowed}\n')
    out.write(f'    {reason}\n')


def main():
    """ Prints the decomposition, the arithmetic, and what it does not settle. """
    out = sys.stdout
    _print_terms(out)
    _print_placement(out)
    _print_exclusion(out)
    inside, mean, tightest = the_cap_does_not_bite_on_average()
    out.write(f'\nSurface cap: mean {mean:.2f} interface ends per part against a '
              f'tightest cap of {tightest}; inside it: {inside}\n')
    _print_guard(out)
    out.write('\nWhat this does not settle:\n')
    for line in what_this_does_not_settle():
        out.write(f'  * {line}\n')


if __name__ == '__main__':
    main()
