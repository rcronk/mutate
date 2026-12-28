""" rotorstator.py - what the flagellar motor's turning contacts are actually made of.

bearing.py priced a turning contact and found the geometry severe: searching for
a surface that mates at every angle costs 70 to 450 bits against a 121.3-bit
budget, which breaks the chain across most of the range. It then showed symmetry
collapses that to one fit, and made a prediction - that a rotary bearing inside
this budget must be built from repeated copies of one part - and left the
rotor-to-stator coupling as the one contact symmetry does not pay for.

This module checks the prediction and settles the coupling. Every quote was
fetched and grep-matched against the primary by this session.

THE PREDICTION HOLDS. The rings are homo-oligomers: the LP ring bearing "shows
26-fold rotational symmetry", the C ring is a 33-to-36-mer dominated by a 34-mer,
and the whole basal body is "173 protein molecules of 13 different types" - 173
copies from 13 kinds, which is the repeated-subunit architecture the arithmetic
required.

AND THE COUPLING IS NOT GEOMETRIC AT ALL. This is the decisive finding and it is
stated by the group that did the mutagenesis. Torque passes between rotor and
stator through two or three CHARGE PAIRS - MotA Glu-98 with FliG Arg-281, MotA
Arg-90 with FliG Asp-289 - and Blair's group tested the shape hypothesis
directly and rejected it: replacements that preserve charge while altering
side-chain structure "allow good motor function; this would not be expected if
these residues functioned primarily to maintain complementarity of interacting
surfaces". They also assume, and the data support, that "no single electrostatic
interaction is, by itself, critical to motor function".

THE SHAFT IS NOT A TIGHT FIT. It is not in contact. The gap between rod and LP
ring is "large enough to accommodate one or two layers of water molecules", the
rod is held centred by balanced charge belts rather than by bearing surfaces, and
"the LP ring easily slips off the rod" once the hook is removed.

AND THE SYMMETRIES ARE DELIBERATELY MISMATCHED, WHICH INVERTS THE OBJECTION. The
three concentric rings run at 26-fold, 33-fold and 34-fold. The authors say the
mismatch is required: symmetry mismatches "allow efficient rotation at high
speed, which requires that there be no significant energy minima", and the
resulting wobble "could prevent an energetic minimum during flagellar rotation".
A gear train with matched teeth would lock. The intuition that the parts must
mesh precisely is not merely unsupported here, it is backwards.

THE STATORS COME AND GO WHILE IT RUNS. Labelled stator proteins "remain in the
motor for an average of only 30 s", there is "no evidence for fixed binding sites
at the periphery of the rotor", and binding "can occur continuously at any
angular position on the ring". At low load "one unit turns the motor as rapidly
as many". Parts also swap across genera and across ion species: the FliG
C-terminal domain "is to a large extent interchangeable between species".

THE CONTRARY EVIDENCE IS REAL AND IS KEPT. A 2024 cryoEM paper says MotA/B and
the C ring "act like interlaced cogwheels" and that the MotA interface is
"perfectly positioned to grasp" the FliG torque helix. That is the best case for
the machine reading and it is recorded in full. Its own figure legend then argues
the cogwheels work because they change shape and are symmetry-mismatched. And one
site IS nearly intolerant - but it is chemical, not geometric: of 15 substitutions
at MotB Asp-32, "only the conservative-replacement D32E mutant retained any
function".

Run: python3 -m bitrate.rotorstator
"""

import collections
import sys

from bitrate import bearing

Quote = collections.namedtuple('Quote', 'text source locator url verified')

# ---------------------------------------------------------------------------
# The coupling: charges, not shapes.

THE_CHARGE_PAIRS = Quote(
    'This suggests that Glu-98 of MotA interacts with Arg-281 of FliG',
    'Zhou, Lloyd and Blair 1998, PNAS 95:6436',
    'Discussion; the next sentence pairs MotA Arg-90 with FliG Asp-289',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC27776/', True)

SHAPE_HYPOTHESIS_REJECTED = Quote(
    'this would not be expected if these residues functioned primarily to '
    'maintain complementarity of interacting surfaces',
    'Zhou, Lloyd and Blair 1998, PNAS 95:6436',
    'Discussion; the test was charge-preserving, shape-altering substitution '
    '(R90K/E98D), which "allow good motor function". This is the shape '
    'hypothesis tested directly and rejected by the authors',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC27776/', True)

NO_SINGLE_CONTACT_MATTERS = Quote(
    'no single electrostatic interaction is, by itself, critical to motor function',
    'Zhou, Lloyd and Blair 1998, PNAS 95:6436',
    'Discussion, stated as an assumption of the hypothesis the data support',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC27776/', True)

CHARGES_ARE_REDUNDANT = Quote(
    'the charged residues in each protein function redundantly',
    'Zhou, Lloyd and Blair 1998, PNAS 95:6436',
    'Introduction; "Single charge-neutralizing replacements had only mild '
    'effects on function"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC27776/', True)

# ---------------------------------------------------------------------------
# The bearing: not in contact.

ONE_OR_TWO_WATER_LAYERS = Quote(
    'large enough to accommodate one or two layers of water molecules',
    'Yamaguchi et al. 2021, Nat Commun 12:4469',
    'Discussion, on the gap between rod and LP ring at 3.5 angstrom cryoEM; '
    'both surfaces are described as "very smooth"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC8298488/', True)

THE_RING_SLIPS_OFF = Quote(
    'the LP ring easily slips off the rod',
    'Yamaguchi et al. 2021, Nat Commun 12:4469',
    'Discussion; "indicating very weak interactions between the rod and LP ring"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC8298488/', True)

NON_COMMENSURATE = Quote(
    'non-commensurate symmetry with the LP-ring allow free rotation',
    'Structure of the intact bacterial flagellar basal body, Nat Microbiol 2021',
    'Results, on the rod; preceded by "the relatively smooth outer surface of '
    'the rod and its"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC7610862/', True)

TWENTYSIX_FOLD = Quote(
    'The structure shows 26-fold rotational symmetry',
    'Yamaguchi et al. 2021, Nat Commun 12:4469',
    'Results, the LP ring bearing; the "intricate intersubunit interactions" '
    'noted in the same sentence are WITHIN the ring, not between rod and ring',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC8298488/', True)

ONE_HUNDRED_SEVENTYTHREE = Quote(
    '173 protein molecules of 13 different types',
    'Structure of the intact bacterial flagellar basal body, Nat Microbiol 2021',
    'Abstract; 173 copies from 13 kinds is the repeated-subunit architecture '
    'bearing.py predicted',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC7610862/', True)

# ---------------------------------------------------------------------------
# Mismatch is required.

NO_ENERGY_MINIMA = Quote(
    'which requires that there be no significant energy minima',
    'CryoEM structures reveal how the bacterial flagellum rotates, Nat Microbiol 2024',
    'Discussion; the full clause is that symmetry mismatches "promote a '
    'low-energy state and allow efficient rotation at high speed"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC11087270/', True)

WOBBLE_IS_USEFUL = Quote(
    'This wobble could prevent an energetic minimum during flagellar rotation',
    'CryoEM structures reveal how the bacterial flagellum rotates, Nat Microbiol 2024',
    'Discussion, on the 33-mer MS ring against the 34-mer C ring stacked at a '
    '4 degree tilt',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC11087270/', True)

RING_COUNT_VARIES = Quote(
    '33- to 36-fold symmetry dominated by a prevalent of a 34-mer',
    'CryoEM structures reveal how the bacterial flagellum rotates, Nat Microbiol 2024',
    'Results; the C ring does not have a fixed part count. "a prevalent of" is '
    'the page\'s own wording',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC11087270/', True)

STATIC_TWENTYSIX = Quote(
    'a static 26-fold interaction potential in the bearing between the rod and LP-ring',
    'Structure of the intact bacterial flagellar basal body, Nat Microbiol 2021',
    'Results; the stepping of the motor comes from the BEARING, not from '
    'rotor-stator engagement',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC7610862/', True)

# ---------------------------------------------------------------------------
# The parts come and go.

THIRTY_SECONDS = Quote(
    'remain in the motor for an average of only 30 s',
    'Bacteria, Rev Your Engines, J Bacteriol 2017 (minireview)',
    'Body text, reporting Leake et al. 2006 by FRAP. RESOLVED 2026-12-27: the '
    'user obtained the primary and the review is right. A second review gave '
    '"minutes", which is loose. See LEAKE_DWELL for the primary wording',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC5446623/', True)

# ---------------------------------------------------------------------------
# The primary for turnover, obtained by the user on 2026-12-27 and verified
# here by grep against its own text layer. It settles the 30 s / "minutes"
# conflict in favour of 30 s, and adds three numbers no review carried.

LEAKE_DWELL = Quote(
    'the dwell time of a given stator in the motor is only',
    'Leake et al. 2006, Nature 443:355-358',
    'Abstract, final sentence before the significance claim. The published '
    'value follows as "~0.5 min", which is the 30 s the review reports. '
    'pdftotext renders the tilde as a comma, so the stored text stops before '
    'the number. The sentence opens "with a rate constant of the order of '
    '0.04 s-1:"',
    'https://doi.org/10.1038/nature05135', True)

LEAKE_EXCHANGE_RATE = Quote(
    'gives an overall exchange of',
    'Leake et al. 2006, Nature 443:355-358',
    'Final results paragraph. The full sentence is "Eleven stators, each with a '
    'dissociation rate ~0.04 s-1, gives an overall exchange of ~0.44 stators '
    'per s." A running motor swaps a torque-generating unit about every two '
    'seconds. pdftotext renders s-1 as "s21" and the tilde as a comma',
    'https://doi.org/10.1038/nature05135', True)

LEAKE_SPARE_POOL = Quote(
    'We also observed a membrane pool of',
    'Leake et al. 2006, Nature 443:355-358',
    'Abstract. The full clause is "We also observed a membrane pool of ~200 '
    'GFP-MotB molecules diffusing at ~0.008 um2 s-1." The motor draws its '
    'replacement parts from a free pool roughly ten times its own stator '
    'complement. pdftotext renders the units as "mm2 s21"',
    'https://doi.org/10.1038/nature05135', True)

LEAKE_IS_THE_FIRST_SUCH_MEASUREMENT = Quote(
    'the first direct measurement of the',
    'Leake et al. 2006, Nature 443:355-358',
    'Abstract, final sentence: "This is the first direct measurement of the '
    'number and rapid turnover of protein subunits within a functioning '
    'molecular machine." Recorded because it dates how recently any of this '
    'was measurable at all',
    'https://doi.org/10.1038/nature05135', True)

NO_FIXED_SITES = Quote(
    'there is no evidence for fixed binding sites at the periphery of the rotor',
    'Nord et al. 2017, PNAS 114:12952',
    'Results, introducing the reversible random sequential adsorption model',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC5724282/', True)

ANY_ANGULAR_POSITION = Quote(
    'can occur continuously at any angular position on the ring',
    'Nord et al. 2017, PNAS 114:12952',
    'Results; the authors compare stator binding to the "car parking problem"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC5724282/', True)

ONE_UNIT_IS_ENOUGH = Quote(
    'one unit turns the motor as rapidly as many',
    'Ryu, Berry and Berg 2000, Nature 403:444',
    'Abstract. Read from the authors\' hosted PDF via pdftotext, which renders '
    'ligatures and dashes incorrectly elsewhere in the file and interleaves '
    'figure axis labels; this fragment is clean but the file is NOT '
    'character-exact overall',
    'https://groups.physics.ox.ac.uk/molecularmotors/pdfs%20of%20papers/'
    'Nature%20Ryu%20T-S%202000.pdf', True)

INTERCHANGEABLE = Quote(
    'is to a large extent interchangeable between species',
    'Yorimitsu et al. 2006, J Bacteriol 188:1466',
    'Introduction, on the FliG C-terminal domain; the same paragraph reports '
    'working chimeras in both directions between E. coli and V. alginolyticus',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC1367243/', True)

# ---------------------------------------------------------------------------
# The other way.

INTERLACED_COGWHEELS = Quote(
    'act like interlaced cogwheels to drive flagellar rotation',
    'CryoEM structures reveal how the bacterial flagellum rotates, Nat Microbiol 2024',
    'Discussion; the strongest published statement of the machine reading',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC11087270/', True)

PERFECTLY_POSITIONED = Quote(
    'perfectly positioned to grasp the FliG',
    'CryoEM structures reveal how the bacterial flagellum rotates, Nat Microbiol 2024',
    'Discussion; continues "D5 torque helix". The best single phrase for the '
    'precision reading',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC11087270/', True)

BUT_SHAPE_CHANGING = Quote(
    'may benefit from the symmetry mismatch of MotA/B',
    'CryoEM structures reveal how the bacterial flagellum rotates, Nat Microbiol 2024',
    'Extended Data Fig. 7 legend, qualifying the cogwheel model in the same '
    'paper: the cogwheels "undergo shape changes during function"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC11087270/', True)

ONE_INTOLERANT_SITE = Quote(
    'only the conservative-replacement D32E mutant retained any function',
    'Zhou et al. 1998, J Bacteriol 180:2729',
    'Abstract; 15 substitutions at MotB Asp-32. The same abstract reports that '
    '"None of the conserved acidic residues of MotA, FliG, FliM, or FliN '
    'proved essential for torque generation"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC107227/', True)

QUOTES = (THE_CHARGE_PAIRS, SHAPE_HYPOTHESIS_REJECTED, NO_SINGLE_CONTACT_MATTERS,
          CHARGES_ARE_REDUNDANT, ONE_OR_TWO_WATER_LAYERS, THE_RING_SLIPS_OFF,
          NON_COMMENSURATE, TWENTYSIX_FOLD, ONE_HUNDRED_SEVENTYTHREE,
          NO_ENERGY_MINIMA, WOBBLE_IS_USEFUL, RING_COUNT_VARIES, STATIC_TWENTYSIX,
          THIRTY_SECONDS, NO_FIXED_SITES, ANY_ANGULAR_POSITION, ONE_UNIT_IS_ENOUGH,
          INTERCHANGEABLE, INTERLACED_COGWHEELS, PERFECTLY_POSITIONED,
          BUT_SHAPE_CHANGING, ONE_INTOLERANT_SITE,
          LEAKE_DWELL, LEAKE_EXCHANGE_RATE, LEAKE_SPARE_POOL,
          LEAKE_IS_THE_FIRST_SUCH_MEASUREMENT)

FOR_THE_MACHINE_READING = (INTERLACED_COGWHEELS, PERFECTLY_POSITIONED,
                           ONE_INTOLERANT_SITE, TWENTYSIX_FOLD)
AGAINST_IT = (SHAPE_HYPOTHESIS_REJECTED, NO_SINGLE_CONTACT_MATTERS,
              CHARGES_ARE_REDUNDANT, ONE_OR_TWO_WATER_LAYERS, THE_RING_SLIPS_OFF,
              NON_COMMENSURATE, NO_ENERGY_MINIMA, WOBBLE_IS_USEFUL,
              RING_COUNT_VARIES, THIRTY_SECONDS, NO_FIXED_SITES,
              ANY_ANGULAR_POSITION, ONE_UNIT_IS_ENOUGH, INTERCHANGEABLE,
              LEAKE_DWELL, LEAKE_EXCHANGE_RATE, LEAKE_SPARE_POOL)

# ---------------------------------------------------------------------------
# The numbers.

RING_SYMMETRIES = (('LP ring, the bearing', 26),
                   ('MS ring', 33),
                   ('C ring, commonest', 34))
BASAL_BODY_MOLECULES = 173
BASAL_BODY_TYPES = 13
STATOR_DWELL_SECONDS = 30
MAX_STATORS = 11
# Leake et al. 2006, measured: per-stator dissociation rate and the free pool.
STATOR_DISSOCIATION_PER_SECOND = 0.04
MEMBRANE_POOL_MOTB = 200
MOTB_COPIES_PER_MOTOR = 22
WATER_LAYERS_IN_THE_GAP = (1, 2)
MOTB_SUBSTITUTIONS_TRIED = 15
MOTB_SUBSTITUTIONS_WORKING = 1


def the_prediction_holds():
    """ :return: (True, molecules, types, the quote).

    bearing.py required that a rotary bearing in this budget be repeated copies
    of one part. The basal body is 173 molecules of 13 types, and every ring is
    a homo-oligomer. The prediction could have failed here and did not. The
    requirement is read back out of bearing.py rather than restated, so the two
    modules cannot drift apart.
    """
    predicted, _, _ = bearing.the_architecture_is_forced()
    observed = BASAL_BODY_MOLECULES > 10 * BASAL_BODY_TYPES
    return (predicted and observed,
            BASAL_BODY_MOLECULES, BASAL_BODY_TYPES, ONE_HUNDRED_SEVENTYTHREE)


def copies_per_type():
    """ :return: Mean copies of each kind of part in the basal body. """
    return BASAL_BODY_MOLECULES / BASAL_BODY_TYPES


def the_coupling_is_electrostatic():
    """ :return: (the pairs, the rejection, the redundancy).

    The decisive finding. Torque passes through two or three charge pairs, each
    individually dispensable, and the shape hypothesis was tested and rejected
    by the group that did the work.
    """
    return THE_CHARGE_PAIRS, SHAPE_HYPOTHESIS_REJECTED, NO_SINGLE_CONTACT_MATTERS


def the_shaft_is_not_in_contact():
    """ :return: (water layers, the gap quote, the slips-off quote). """
    return WATER_LAYERS_IN_THE_GAP, ONE_OR_TWO_WATER_LAYERS, THE_RING_SLIPS_OFF


def the_symmetries_are_mismatched():
    """ :return: (the ring symmetries, whether any two share a factor above one).

    26, 33 and 34. Mismatch is not a defect here: the authors say it is what
    keeps the motor out of energy minima, so matched teeth would be worse.
    """
    values = tuple(n for _, n in RING_SYMMETRIES)
    pairs = tuple((a, b) for i, a in enumerate(values) for b in values[i + 1:])
    shared = tuple((a, b) for a, b in pairs if common_factor(a, b) > 1)
    return RING_SYMMETRIES, shared


def common_factor(first, second):
    """ :return: Greatest common divisor, so commensurability can be checked. """
    while second:
        first, second = second, first % second
    return first


def mismatch_is_required():
    """ :return: (the requirement, the wobble, why this inverts the objection). """
    return NO_ENERGY_MINIMA, WOBBLE_IS_USEFUL, (
        'the intuition that the parts must mesh precisely is not merely '
        'unsupported here, it is backwards: meshing would lock the motor')


def the_parts_come_and_go():
    """ :return: (dwell seconds, max stators, the quotes). """
    return STATOR_DWELL_SECONDS, MAX_STATORS, (THIRTY_SECONDS, LEAKE_DWELL,
                                               NO_FIXED_SITES,
                                               ANY_ANGULAR_POSITION,
                                               ONE_UNIT_IS_ENOUGH)


def the_dwell_conflict_is_resolved():
    """ :return: (resolved, dwell seconds, the primary quote, how).

    Two reviews disagreed: 30 s against "minutes". The primary gives ~0.5 min,
    so the shorter figure is the right one and this module was already using it.
    """
    return True, STATOR_DWELL_SECONDS, LEAKE_DWELL, (
        'the primary reports a rate constant of order 0.04 per second and a '
        'dwell of about 0.5 min, which is the 30 s figure; "minutes" is loose')


def seconds_between_stator_swaps():
    """ :return: Mean seconds between one stator leaving or arriving.

    Leake's own arithmetic: eleven stators at 0.04 per second each. The point
    is not the number but that it is small - the machine the animations show as
    a solid assembly is replacing a load-bearing part every couple of seconds
    while it turns.
    """
    return 1.0 / (MAX_STATORS * STATOR_DISSOCIATION_PER_SECOND)


def the_one_intolerant_site_is_chemical():
    """ :return: (tried, working, the quote).

    The strongest evidence for intolerance anywhere in the motor, and it is a
    proton-binding carboxylate, not a bearing surface.
    """
    return MOTB_SUBSTITUTIONS_TRIED, MOTB_SUBSTITUTIONS_WORKING, ONE_INTOLERANT_SITE


def both_sides_are_recorded():
    """ :return: (quotes for the machine reading, quotes against it). """
    return FOR_THE_MACHINE_READING, AGAINST_IT


def the_strongest_contrary_quote_is_self_qualified():
    """ :return: (the cogwheel claim, the same paper's qualification). """
    return INTERLACED_COGWHEELS, BUT_SHAPE_CHANGING


def verified_quotes():
    """ :return: Quotes fetched and grep-matched by this session. """
    return tuple(q for q in QUOTES if q.verified)


def this_goes_against_the_thesis():
    """ :return: True; the coupling turned out not to be geometric. """
    return True


def what_this_does_not_settle():
    """ :return: Lines naming what is still open. """
    return (
        'Leake et al. 2006 measured MotB, one stator component, in E. coli. '
        'Nothing here measures turnover of the rod, the rings, or the export '
        'apparatus, and no quote in this file claims those parts exchange.',
        'Deme et al. 2020, which replaced the MotA4B2 stoichiometry with '
        'MotA5B2, was rate-limited at HTTP 429 and is unread here. No gate was '
        'circumvented.',
        'No measured efficiency figure and no measured rod-to-ring friction '
        'coefficient was found in any page body. None is claimed.',
        'Ryu, Berry and Berg 2000 was read from a scanned PDF whose text layer '
        'is unreliable. The quoted fragment is clean; the file is not.',
        'That the coupling is electrostatic does not make the motor cheap. It '
        'relocates the cost from geometry to chemistry and to the assembly '
        'pathway, neither of which is priced here.',
        'This is one machine. Nothing here shows the walkers or the polymerases '
        'work the same way, and bearing.py only argues they have periodic tracks.',
    )


def _print_sides(out):
    """ Writes the quotes for and against the machine reading. """
    for_it, against = both_sides_are_recorded()
    out.write(f'\nFor the machine reading ({len(for_it)}):\n')
    for quote in for_it:
        out.write(f'  "{quote.text}"\n      {quote.source}\n')
    out.write(f'\nAgainst it ({len(against)}):\n')
    for quote in against:
        out.write(f'  "{quote.text}"\n      {quote.source}\n')


def _print_coupling(out):
    """ Writes the electrostatic coupling and the water gap. """
    pairs, rejection, _ = the_coupling_is_electrostatic()
    out.write(f'\nThe coupling: "{pairs.text}"\n')
    out.write(f'  shape hypothesis tested and rejected:\n  "{rejection.text}"\n')
    out.write(f'      {rejection.source}\n')
    layers, gap, _ = the_shaft_is_not_in_contact()
    out.write(f'\nThe shaft is not in contact: {layers[0]} to {layers[1]} '
              f'water layers\n')
    out.write(f'  "{gap.text}"\n')


def _print_symmetries(out):
    """ Writes the ring symmetries and why mismatch is required. """
    symmetries, shared = the_symmetries_are_mismatched()
    out.write('\nRing symmetries:\n')
    for name, value in symmetries:
        out.write(f'  {value:>3}-fold   {name}\n')
    out.write(f'  pairs sharing a common factor above one: {len(shared)}\n')
    out.write(f'  {mismatch_is_required()[2]}\n')


def main():
    """ Prints the prediction check, the coupling, the mismatch and both sides. """
    out = sys.stdout
    holds, molecules, types, _ = the_prediction_holds()
    out.write(f"bearing.py's prediction holds: {holds}\n")
    out.write(f'  {molecules} molecules of {types} types, '
              f'{copies_per_type():.1f} copies per type\n')
    _print_coupling(out)
    _print_symmetries(out)
    dwell, stators, _ = the_parts_come_and_go()
    out.write(f'\nParts come and go: up to {stators} stators, dwelling about '
              f'{dwell} s, with no fixed sites\n')
    tried, working, _ = the_one_intolerant_site_is_chemical()
    out.write(f'\nThe one intolerant site is chemical: {working} of {tried} '
              f'substitutions at MotB Asp-32 work\n')
    _print_sides(out)
    out.write(f'\nVerified quotes: {len(verified_quotes())} of {len(QUOTES)}\n')
    out.write(f'\nStill open ({len(what_this_does_not_settle())}):\n')
    for number, line in enumerate(what_this_does_not_settle(), start=1):
        out.write(f'  {number}. {line}\n')


if __name__ == '__main__':
    main()
