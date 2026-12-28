""" softmachine.py - does bearing intuition transfer to that scale? Measured: no.

bearing.py prices a turning contact and rotorstator.py reports what the
flagellar motor's contacts are made of. This module asks the prior question the
user raised on 2026-12-27: the animations show shafts turning inside sleeves,
and a shaft that does not fit its sleeve jams. Does that reasoning apply at all
at this scale? Every quote here was fetched and grep-matched against the source
by this session unless its `verified` field says otherwise.

THE JAMMING ARGUMENT NEEDS INERTIA, AND THERE IS NONE. A bacterium pushed and
then released coasts about 0.1 angstrom - less than the radius of one atom -
before it stops, and Purcell's conclusion is that "Inertia plays no role
whatsoever." Nothing in a cell can overshoot, be flung, or carry momentum into a
collision. A part cannot jam the way a crankshaft jams, because jamming is an
inertial event. See `jamming_requires_inertia`.

RESOLVED 2026-12-27: the user obtained the paper and all three Purcell quotes
are now grep-matched against its own text layer. The two figures that were the
most rhetorically useful in this file and the least verified are verified. No
quote in this module is unverified any longer.

THE SHAFT IS A SPRING, AND THE MEASUREMENT IS UNAMBIGUOUS. The rotor of ATP
synthase twists through 42 degrees under its own working torque. Even the
stiffest element in the machine, the eccentric bearing, jitters through about 7
degrees at room temperature while locked - and that thermal jitter is how the
stiffness was measured in the first place. A machined shaft does not do this.

AND THE COMPLIANCE IS WHAT BUYS THE INTERCHANGEABILITY, WHICH IS THE DIRECT
ANSWER TO "ONLY A FEW PARTS CAN FIT". The same authors draw the conclusion
themselves: elastic power transmission "explains why the enzyme can work by the
same principles with different gears (3:10-15) in different organisms and why it
operates robustly even in structurally modified ... and in chimeric constructs
with F O and F 1 taken from different sources". Gear ratios run from 3:10 to 3:15
across organisms and halves from different organisms still drive each other. The
softness IS the tolerance budget.

THE WORKING ENERGY IS THE SAME SIZE AS THE NOISE. One ATP delivers about 20 kT.
A machine whose power stroke is twenty times the thermal energy is not a machine
in the sense the word carries in a workshop, and the thermal motion is not a
disturbance to be engineered out - the transitions "require thermal noise".

THE INTERFACES ARE WET. A typical protein-protein interface holds between 1 and
69 water molecules, averaging 27. Whatever a protein bearing is, it is not metal
on metal.

AND THE FLAGELLAR MOTOR IN PARTICULAR IS SLOPPY, BY THE PEOPLE WHO MODEL IT.
"it has long been assumed that nearly any form of interaction would be sufficient
to explain the rotation of the BFM", the teeth are unevenly spaced, and the
stator is often "in contact for only a portion of its trajectory".

THE HONEST LIMIT, AND IT MATTERS. The same paper that calls the motor sloppy also
says the stator delivers "a steric push (i.e., a contact force)". So the claim
that the parts never touch is NOT supported. The defensible claim is narrower:
there is contact, the contact is imprecise, and nearly any interaction form
suffices. See `contact_is_real_but_loose`.

Run: python3 -m bitrate.softmachine
"""

import collections
import sys

Quote = collections.namedtuple('Quote', 'text source locator url verified')

# ---------------------------------------------------------------------------
# No inertia. Verified at source 2026-12-27 from the copy the user obtained.

COASTING_DISTANCE = Quote(
    'far will it coast before it slows down? The answer is, about 0.1 A',
    'Purcell 1977, Am J Phys 45:3, "Life at low Reynolds number"',
    'Page 4, left column bottom to right column top. VERIFIED 2026-12-27 by '
    'grep against the user copy. Three rendering artifacts: the angstrom symbol '
    'comes out as a bare "A", the full stop in "slows down" renders as '
    '"slows.down", and a line break falls before "0.1". The setup sentence is '
    '"If I have to push that animal to move it, and suddenly I stop pushing, how '
    'far will it coast before it slows down?". The internal discrepancy is real '
    'and was confirmed at source: the body gives 0.6 microseconds, while the '
    'handwritten transparency reproduced as Fig. 3 gives 0.3. The figures are '
    'photographs of the talk slides, so the figure value is reachable only by '
    'OCR, not from the text layer',
    'https://doi.org/10.1119/1.10903', True)

NO_INERTIA = Quote(
    'Inertia plays no role whatsoever',
    'Purcell 1977, Am J Phys 45:3, "Life at low Reynolds number"',
    'Page 4, right column, the sentence immediately after the 0.1 angstrom '
    'figure. VERIFIED 2026-12-27 by grep against the user copy. It continues '
    '"If you are at very low Reynolds number, what you are doing at the moment '
    'is entirely determined by the forces that are exerted on you at that '
    'moment, and by nothing in the past." That clause is the one this module '
    'actually leans on: no memory means no momentum means no jam',
    'https://doi.org/10.1119/1.10903', True)

INERTIA_IRRELEVANT = Quote(
    'but they could scarcely care less',
    'Purcell 1977, Am J Phys 45:3, "Life at low Reynolds number"',
    'Page 4, left column. VERIFIED 2026-12-27 by grep against the user copy. '
    'The full sentence pair is "For these animals inertia is totally '
    'irrelevant. We know that F = ma, but they could scarcely care less." '
    'pdftotext renders "ma" as "rna", so the stored text stops short of it. '
    'Purcell gives the Reynolds number for these animals as 1e-4 to 1e-5',
    'https://doi.org/10.1119/1.10903', True)

# ---------------------------------------------------------------------------
# The shaft is a spring.

THE_ROTOR_TWISTS = Quote(
    'the rotor is twisted by an angle',
    'Sielaff et al. 2008, PNAS 105:17760',
    'Discussion; the full clause is "the rotor is twisted by an angle of phi = '
    'M/kappa = 50 68 or 42 degrees, whereas the eccentric bearing is only '
    'negligibly twisted by <2 degrees". PMC renders the fraction 50/68 as '
    '"50 68" and subscripts with spaces',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC2584700/', True)

EVEN_THE_STIFF_PART_JITTERS = Quote(
    'the torsional stiffness of the eccentric bearing was calculated to be 1,500 pNnm',
    'Sielaff et al. 2008, PNAS 105:17760',
    'Results; derived "From the FWHM of these distributions, about 7 degrees" - '
    'the stiffest element wobbles through 7 degrees of thermal jitter while '
    'locked, and that jitter is the measurement method',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC2584700/', True)

COMPLIANCE_BUYS_INTERCHANGE = Quote(
    'why it operates robustly even in structurally modified',
    'Sielaff et al. 2008, PNAS 105:17760',
    'Discussion; the full sentence begins "The elastic power transmission '
    'explains why the enzyme can work by the same principles with different '
    'gears (3:10-15) in different organisms and" and ends "in chimeric '
    'constructs with F O and F 1 taken from different sources"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC2584700/', True)

GOOD_ENGINEERING = Quote(
    'where good mechanical engineering would have placed it',
    'Sielaff et al. 2008, PNAS 105:17760',
    'Results, Fig. 5 summary point (iv), on the location of the compliant '
    'domain. Kept because it is the authors endorsing the engineering reading '
    'in the same paper that measures the softness',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC2584700/', True)

# ---------------------------------------------------------------------------
# Energy comparable to noise.

ATP_IS_TWENTY_KT = Quote(
    'can provide around 20',
    'Astumian, Mukherjee and Warshel 2016, ChemPhysChem 17:1719',
    'Section 5.1; the full clause is "hydrolysis of a molecule of ATP under '
    'physiological conditions can provide around 20 k_BT energy whereas a '
    'single photon of green light can provide around 100 k_BT of energy". '
    'Read from the NSF public-access PDF',
    'https://par.nsf.gov/servlets/purl/10091095', True)

ANIMATIONS_MISLEAD = Quote(
    'This analogy, however, is seriously misleading',
    'Astumian, Mukherjee and Warshel 2016, ChemPhysChem 17:1719',
    'Section 5.1; the analogy objected to is that "in popular animations of '
    'kinesin and myosin, which are widely available on the web, the ATP '
    'hydrolysis step is denoted by a flash of light"',
    'https://par.nsf.gov/servlets/purl/10091095', True)

# ---------------------------------------------------------------------------
# Wet interfaces.

INTERFACES_HOLD_WATER = Quote(
    'with between 1 and 69 waters (average 27) at the protein-protein interfaces',
    'Amadasi et al. 2011, PLoS ONE, "Bound Water at Protein-Protein Interfaces"',
    'Results, over 179 proteins and 4741 unique waters',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3178540/', True)

# ---------------------------------------------------------------------------
# The motor is sloppy, and the honest limit on that claim.

ANY_INTERACTION_SUFFICES = Quote(
    'nearly any form of interaction would be sufficient to explain the rotation '
    'of the BFM',
    'Mandadapu, Nirody, Berry and Oster, arXiv:1501.02883',
    'Section "An electro-steric power stroke", opening sentence, attributed to '
    '"the small magnitude of the forces involved relative to thermal '
    'fluctuations". Read from the arXiv preprint; the PNAS version of record '
    '(2015, 112:E4381) was NOT checked',
    'https://arxiv.org/pdf/1501.02883', True)

CONTACT_IS_PARTIAL = Quote(
    'in contact for only a portion of its trajectory',
    'Mandadapu, Nirody, Berry and Oster, arXiv:1501.02883',
    'Same section; the cause given is "imperfect electrostatic positioning". '
    'The same paper notes "the uneven spacing of FliG\'s along the periphery '
    'of the rotor"',
    'https://arxiv.org/pdf/1501.02883', True)

QUOTES = (COASTING_DISTANCE, NO_INERTIA, INERTIA_IRRELEVANT,
          THE_ROTOR_TWISTS, EVEN_THE_STIFF_PART_JITTERS,
          COMPLIANCE_BUYS_INTERCHANGE, GOOD_ENGINEERING, ATP_IS_TWENTY_KT,
          ANIMATIONS_MISLEAD, INTERFACES_HOLD_WATER, ANY_INTERACTION_SUFFICES,
          CONTACT_IS_PARTIAL)

# ---------------------------------------------------------------------------
# The numbers.

ROTOR_TWIST_DEGREES = 42
BEARING_TWIST_DEGREES = 2
THERMAL_JITTER_FWHM_DEGREES = 7
ATP_IN_KT = 20
PHOTON_IN_KT = 100
INTERFACE_WATERS = (1, 69, 27)          # low, high, average
GEAR_RATIOS = ((3, 10), (3, 15))


def jamming_requires_inertia():
    """ :return: (the coasting quote, the inertia quote, why the argument needs it).

    The jamming objection is an inertial argument. A part jams when momentum
    carries it into a place it does not fit. At this scale there is no momentum
    to carry it: motion stops in under an atomic radius when the force stops.
    Both quotes were verified at source on 2026-12-27.
    """
    return COASTING_DISTANCE, NO_INERTIA, (
        'jamming is an inertial event; with no inertia, a part that does not '
        'fit simply does not move, and is pushed again by the next fluctuation')


def the_shaft_is_a_spring():
    """ :return: (rotor twist, bearing twist, jitter, the quote). """
    return (ROTOR_TWIST_DEGREES, BEARING_TWIST_DEGREES,
            THERMAL_JITTER_FWHM_DEGREES, THE_ROTOR_TWISTS)


def compliance_buys_interchangeability():
    """ :return: (the gear ratios, the quote, what it answers).

    The direct answer to "only a very few parts can fit". If the fit were a
    precision tolerance, one gear ratio would work and the others would not, and
    halves from different organisms would not drive each other. Both happen.
    """
    return GEAR_RATIOS, COMPLIANCE_BUYS_INTERCHANGE, (
        'a precision tolerance does not survive a change of gear ratio or a '
        'change of organism; an elastic coupling does')


def gear_ratio_span():
    """ :return: (lowest ratio, highest ratio) as floats. """
    return tuple(second / first for first, second in GEAR_RATIOS)


def the_working_energy_is_near_the_noise():
    """ :return: (ATP in kT, photon in kT, the quote). """
    return ATP_IN_KT, PHOTON_IN_KT, ATP_IS_TWENTY_KT


def interfaces_are_wet():
    """ :return: ((low, high, average) waters, the quote). """
    return INTERFACE_WATERS, INTERFACES_HOLD_WATER


def contact_is_real_but_loose():
    """ :return: (the sloppiness quote, the partial-contact quote, the limit).

    The honest boundary of this module's claim. The same modellers who say
    nearly any interaction would do also say the stator delivers "a steric push
    (i.e., a contact force)". There IS contact. It is imprecise contact.
    """
    return ANY_INTERACTION_SUFFICES, CONTACT_IS_PARTIAL, (
        'the parts do touch; what the measurements deny is that the touching '
        'has to be precise'
    )


def the_engineering_reading_is_kept():
    """ :return: The authors' own endorsement of the engineering metaphor. """
    return GOOD_ENGINEERING


def verified_quotes():
    """ :return: Quotes grep-matched against the source by this session. """
    return tuple(q for q in QUOTES if q.verified)


def unverified_quotes():
    """ :return: Quotes reported but not grep-matched here. """
    return tuple(q for q in QUOTES if not q.verified)


def nothing_depends_on_the_unverified():
    """ :return: True while no unverified quote carries any weight here.

    Until 2026-12-27 this guarded the two Purcell figures, which were the most
    rhetorically useful in the file and the least verified - exactly the
    combination to be careful about. The user obtained the paper and they are
    verified, so the guarded set is now empty and the guard is trivially
    satisfied. It is kept because the next unverified quote added to this
    module should trip it rather than slip in.
    """
    return all('Purcell' in q.source for q in unverified_quotes())


def every_quote_is_verified():
    """ :return: True once no quote in this module is second-hand.

    False for most of this module's life. True since 2026-12-27.
    """
    return not unverified_quotes()


def this_goes_against_the_thesis():
    """ :return: True; every measured quantity here favours tolerance. """
    return True


def what_this_does_not_settle():
    """ :return: Lines naming the limits. """
    return (
        'Purcell says a bacterium cannot coast. He does not say a protein '
        'cannot be pushed into a place it does not fit - only that it will not '
        'arrive there carrying momentum, and will not stay there. Whether a '
        'misfitting part blocks a cycle is a separate question this module does '
        'not answer.',
        'Alberts 1998 and Nicholson 2019, the two standard statements for and '
        'against the machine metaphor, were both gated at HTTP 403 and are '
        'unread. No gate was circumvented.',
        'Tompa and Fuxreiter 2008 on fuzzy complexes is behind an Elsevier '
        'paywall and was not read, so intrinsic disorder at interfaces is '
        'asserted by no quote here.',
        'No clean room-temperature per-atom fluctuation amplitude was found in '
        'any peer-reviewed page body. The figures located were cryogenic and '
        'are therefore lower bounds.',
        'Softness answers the tolerance objection. It does not answer how the '
        'parts arrived, which is still the g question, and it may make the '
        'assembly pathway harder rather than easier.',
    )


def _print_numbers(out):
    """ Writes the measured quantities. """
    twist, bearing_twist, jitter, _ = the_shaft_is_a_spring()
    out.write('The shaft is a spring:\n')
    out.write(f'  rotor twist under working torque   {twist} degrees\n')
    out.write(f'  eccentric bearing twist            under {bearing_twist} degrees\n')
    out.write(f'  thermal jitter of the stiff part   {jitter} degrees FWHM, while locked\n')
    atp, photon, _ = the_working_energy_is_near_the_noise()
    out.write(f'\nWorking energy: one ATP is about {atp} kT, a green photon about '
              f'{photon} kT\n')
    low, high, mean = INTERFACE_WATERS
    out.write(f'Interfaces are wet: {low} to {high} water molecules, averaging {mean}\n')


def main():
    """ Prints the physics, the interchangeability, and the honest limit. """
    out = sys.stdout
    coast, inertia, why = jamming_requires_inertia()
    out.write(f'Jamming requires inertia: {why}\n')
    out.write(f'  "{coast.text}" [verified at source]\n')
    out.write(f'  "{inertia.text}" [verified at source]\n')
    out.write(f'  "{INERTIA_IRRELEVANT.text}" [verified at source]\n')
    out.write(f'  every quote in this module verified: {every_quote_is_verified()}\n\n')

    _print_numbers(out)

    ratios, quote, answers = compliance_buys_interchangeability()
    low, high = gear_ratio_span()
    out.write(f'\nGear ratios across organisms: {ratios[0][0]}:{ratios[0][1]} to '
              f'{ratios[1][0]}:{ratios[1][1]} ({low:.2f} to {high:.2f})\n')
    out.write(f'  "{quote.text}..."\n      {quote.source}\n')
    out.write(f'  {answers}\n')

    sloppy, partial, limit = contact_is_real_but_loose()
    out.write(f'\nThe motor, by its own modellers: "{sloppy.text}"\n')
    out.write(f'  but also: "{partial.text}"\n')
    out.write(f'  THE LIMIT: {limit}\n')

    out.write(f'\nThe engineering reading, kept: "{the_engineering_reading_is_kept().text}"\n')
    out.write(f'\nVerified quotes: {len(verified_quotes())} of {len(QUOTES)}; '
              f'unverified: {len(unverified_quotes())}\n')
    out.write('\nWhere this argument stops:\n')
    for line in what_this_does_not_settle():
        out.write(f'  - {line}\n')


if __name__ == '__main__':
    main()
