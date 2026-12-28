""" motorclaims.py - two performance claims about the motor, checked at source.

On 2026-12-27 the user wrote: "the flagellum spins at 100000 rpm and can reverse
direction on a quarter turn - that's pretty good engineering." Both halves are
checked here against primary literature rather than accepted or waved away. One
holds with qualifiers that matter. One fails as stated and then turns out to be
closer than the failure suggests. Two gaps this repository has tracked across
three updates are also closed, and one of them inverts a popular talking point.

THE SPEED CLAIM HOLDS, AND EVERY QUALIFIER IS LOAD-BEARING. 1700 Hz is 102,000
rpm, and it is real: "The maximum recorded speed of any molecular motor, 1700 Hz
in the Na+-driven motor in V. alginolyticus at 37 xC, was measured using this
technique". But that figure belongs to ONE organism, driven by sodium rather
than protons, at 37 degrees, free-swimming, measured by laser dark-field on a
native filament. Proton-driven E. coli - the organism every flagellum animation
is actually based on - runs at about 300 Hz at zero load, which is 18,000 rpm.
And bead assays put the same Vibrio motor's zero-torque speed at about 700 Hz,
not 1700. No source located reconciles those two numbers. See `the_speed_claim`.

THE QUARTER-TURN CLAIM FAILS AS STATED. The one experiment that resolved
switching at about 1 degree and 1 ms found durations spanning "less than 2 ms"
to "more than 100 ms", peaking at 8 ms with a mean near 20 ms, and reported
plainly that "Some switches require more than one revolution for completion".
A quarter turn is not what the motor does; it is at best what the motor
sometimes does. See `the_quarter_turn_claim`.

BUT THE ARITHMETIC IS KINDER THAN THAT. The same paper's Fig. 2D anchors a
speed: a 78.4 ms switch took "almost one revolution", so that trace was turning
near 12.8 Hz. At that loading the modal 8 ms switch is about a tenth of a turn
and the mean 20 ms switch is about a quarter of one. The user's figure is
roughly the mean under that experiment's own loading. It is wrong as a
universal claim about the motor and roughly right as a description of one
measurement. That distinction is the whole point and `derived_revolutions` marks
every number it produces as this session's arithmetic, not a published figure.

EFFICIENCY, A GAP OPEN SINCE UPDATE 47, IS NOW CLOSED - AND IT INVERTS. The
measured figures are 0.5 to 0.9 near stall and 0.05 free-swimming. The famous
"the flagellar motor is nearly 100 percent efficient" is the stall limit, where
output power is zero by definition and, under tight coupling, input power is
too. At the speeds the thing actually swims at the measured figure is five
percent, which is worse than a cheap electric motor. Stated with its load
condition, the efficiency talking point argues against the engineering reading
rather than for it. See `efficiency_inverts_the_talking_point`. Note also that
Sowa and Berry's 30-page review of this motor does not contain the word
efficiency anywhere, which was checked by grep over its full text.

INTERNAL DRAG IS NOW MEASURED. BEARING DRAG STILL IS NOT. The motor's lumped
internal viscous drag is 0.10 pN nm per radian per second, five times the value
previously modelled, and the authors say the quantity "was never measured
experimentally" before. But nothing decomposes that into a rod-against-LP-ring
term, and the structural paper on the bearing says so itself: understanding the
bushing's mechanical properties "requires fully atomic molecular dynamics
simulations of the rod rotation within the LP ring". The bearing friction this
repository has looked for three times does not exist as a measured quantity,
and that is now backed by a quote instead of by failed searching.

Every quote here was fetched and grep-matched against its source by this
session. Where a grep first failed it was a character-encoding artifact, never
a fabrication, and the artifact is recorded in the quote's locator.

Run: python3 -m bitrate.motorclaims
"""

import collections
import sys

Quote = collections.namedtuple('Quote', 'text source locator url verified')

HOLDS = 'holds, with qualifiers'
FAILS = 'fails as stated'

# ---------------------------------------------------------------------------
# The speed claim.

MAXIMUM_SPEED = Quote(
    'The maximum recorded speed of any molecular motor, 1700 Hz in the Na+-driven',
    'Sowa and Berry 2008, Quarterly Reviews of Biophysics 41:103',
    'Section 2, "Measuring motor rotation", continuing "motor in V. '
    'alginolyticus at 37 xC, was measured using this technique (Magariyama et '
    'al. 1994)". REVIEW, not a primary measurement. pdftotext maps the degree '
    'sign to "x", so the page reads "37 xC" for 37 degrees C. "This technique" '
    'is laser dark-field microscopy on stuck or swimming cells, i.e. low load '
    'on a native filament',
    'https://groups.physics.ox.ac.uk/molecularmotors/pdfs%20of%20papers/'
    'QRB%20Sowa%20BFM%20review%202008.pdf', True)

ECOLI_ZERO_LOAD = Quote(
    'Zero-load speeds were all',
    'Yuan and Berg 2008, PNAS 105:1182',
    'Discussion, first paragraph, continuing "300 Hz, a value inferred earlier '
    'from experiments with tethered cells spun by electro-rotation". PRIMARY '
    'measurement, E. coli, proton-driven, 23 degrees C, 60 nm gold spheres on '
    'hooks of filamentless cells. The tilde renders as an entity',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC2234112/', True)

BEAD_ASSAYS_DISAGREE = Quote(
    'the zero-torque speeds are',
    'Lo, Sowa, Pilizota and Berry 2013, PNAS 110:E2544',
    'Introduction, second paragraph. The full clause gives 700 Hz for V. '
    'alginolyticus and 900 Hz for the chimeric motor in E. coli, against the '
    '1700 Hz dark-field figure. PRIMARY measurement at 23 degrees C. No source '
    'located reconciles 700 with 1700; the temperature difference is a partial '
    'but unquantified explanation',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3710797/', True)

THE_BEARING_MUST_BE_SMOOTH = Quote(
    'Its inner surface must be smooth to sustain high-speed rotation of the rod '
    'even up to around 1700 rps',
    'Yamaguchi et al. 2021, Nat Commun 12:4469',
    'Introduction, second paragraph. Recorded because it is the structural '
    'paper accepting the 1700 figure and drawing a bearing requirement from it',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC8298488/', True)

# ---------------------------------------------------------------------------
# The quarter-turn claim.

SWITCH_RESOLUTION = Quote(
    'with ~1° angular resolution and ~1 ms time',
    'Bai et al. 2010, Science 327:685',
    'Results, paragraph beginning "Recent technical advances". The instrument '
    'resolves both the angle and the duration, which is why this paper and not '
    'an earlier one settles the question',
    'https://groups.physics.ox.ac.uk/molecularmotors/pdfs%20of%20papers/'
    'Science%20Bai%20Conformational%20Spread%202010.pdf', True)

MORE_THAN_ONE_REVOLUTION = Quote(
    'Some switches require more than',
    'Bai et al. 2010, Science 327:685',
    'Results, continuing "one revolution for completion, and not all switches '
    'vary in speed monotonically through the event." PRIMARY measurement. This '
    'is the sentence that refutes the quarter-turn claim as a general '
    'statement. The line break falls after "more than"',
    'https://groups.physics.ox.ac.uk/molecularmotors/pdfs%20of%20papers/'
    'Science%20Bai%20Conformational%20Spread%202010.pdf', True)

THE_DURATION_SPREAD = Quote(
    'The shortest switches',
    'Bai et al. 2010, Science 327:685',
    'Results, continuing "last less than 2 ms, whereas the longest last more '
    'than 100 ms." The same paragraph gives "each with a peak at ~8 ms" and a '
    'fitted mean near 20 ms. A factor of fifty between fastest and slowest',
    'https://groups.physics.ox.ac.uk/molecularmotors/pdfs%20of%20papers/'
    'Science%20Bai%20Conformational%20Spread%202010.pdf', True)

THE_SPEED_ANCHOR = Quote(
    'taking almost one revolution to complete',
    'Bai et al. 2010, Science 327:685',
    'Figure 2 caption, panel D, describing a 78.4 ms switch. This is the only '
    'statement in the paper tying a duration to an angle, and it is the anchor '
    '`derived_revolutions` uses. The paper states no speed in Hz anywhere - '
    'grep over the full text returns zero occurrences of "Hz" - so any '
    'conversion from milliseconds to turns rests on this one caption',
    'https://groups.physics.ox.ac.uk/molecularmotors/pdfs%20of%20papers/'
    'Science%20Bai%20Conformational%20Spread%202010.pdf', True)

# ---------------------------------------------------------------------------
# Efficiency. The gap closed, and the inversion.

EFFICIENCY_SPLITS = Quote(
    'efficiency of energy conversion is close to unity at the low speeds '
    'encountered in tethered cells but only a few percent at the high speeds '
    'encountered in swimming cells',
    'Meister, Lowe and Berg 1987, Cell 49:643',
    'Abstract. PRIMARY measurement in Streptococcus, proton-driven, by stopping '
    'rotation with anti-filament antibody and measuring the proton flux '
    'difference. Read from the author lab copy; the scan OCRs imperfectly, so '
    'whitespace was normalised before grepping',
    'https://meisterlab.caltech.edu/documents/8158/meister_1987_proton_flux.pdf',
    True)

SWIMMING_EFFICIENCY = Quote(
    'we calculated the efficiency of energy conversion in glycolyzing swimming '
    'cells as 0.05',
    'Meister, Lowe and Berg 1987, Cell 49:643',
    'Results, paragraph beginning "By the same method". This is the figure that '
    'matters for a swimming cell and it is the one nobody quotes',
    'https://meisterlab.caltech.edu/documents/8158/meister_1987_proton_flux.pdf',
    True)

LOSS_IS_INTERNAL = Quote(
    'This difference appears to be due to dissipation by processes internal to '
    'the motor',
    'Meister, Lowe and Berg 1987, Cell 49:643',
    'Abstract, immediately after the efficiency split. The 95 percent that does '
    'not reach the water is lost inside the machine, not to the medium',
    'https://meisterlab.caltech.edu/documents/8158/meister_1987_proton_flux.pdf',
    True)

TIGHT_COUPLING_ASSUMED = Quote(
    '1240 protons per revolution',
    'Meister, Lowe and Berg 1987, Cell 49:643',
    'Results. The near-unity stall figure rests on an assumption the authors '
    'state: that this ratio is independent of motor speed. Recorded because '
    'the impressive half of the result is the assumed half',
    'https://meisterlab.caltech.edu/documents/8158/meister_1987_proton_flux.pdf',
    True)

# ---------------------------------------------------------------------------
# Internal drag measured; bearing drag still not.

DRAG_WAS_NEVER_MEASURED = Quote(
    'was never measured experimentally',
    'Measurement of the Internal Frictional Drag of the Bacterial Flagellar '
    'Motor by Fluctuation Analysis, Biophys J 118:11 (2020)',
    'Abstract. The preceding clause says the internal load "was roughly '
    'estimated previously by modeling it as a sphere of a radius of 20 nm '
    'rotating in a lipid of viscosity of 100 cp". PRIMARY measurement, E. coli, '
    '23 degrees C',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC7264847/', True)

DRAG_COEFFICIENT = Quote(
    'the internal viscous drag coefficient of the motor was extracted to be',
    'Measurement of the Internal Frictional Drag of the Bacterial Flagellar '
    'Motor by Fluctuation Analysis, Biophys J 118:11 (2020)',
    'Results, final paragraph of the rolloff-frequency section, following the '
    'value 616 +/- 39 Hz. The coefficient is 0.10 +/- 0.01 pN nm per radian per '
    'second, about five times the modelled estimate it replaces. PMC renders '
    'the units with spaces, as "pN nm rad -1 s -1", and the subscript of gamma '
    'as a separate token',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC7264847/', True)

BEARING_AWAITS_SIMULATION = Quote(
    'but it requires fully atomic molecular dynamics simulations of the rod '
    'rotation within the LP ring',
    'Yamaguchi et al. 2021, Nat Commun 12:4469',
    'Discussion, final paragraph, after "Understanding the mechanical and '
    'dynamic properties of the LP ring as a nanoscale bushing would also be '
    'quite interesting in physics and useful in nanotechnology applications". '
    'This is the explicit confirmation that no measured bearing friction '
    'exists, from the group that solved the bearing structure',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC8298488/', True)

SYMMETRY_MAY_MAKE_A_LANDSCAPE = Quote(
    'Because the LP ring has 26-fold symmetry, the observed steps may be caused '
    'by potential minima',
    'Yamaguchi et al. 2021, Nat Commun 12:4469',
    'Discussion. Recorded because it cuts against rotorstator.py: that module '
    'reports the ring mismatch as removing energy minima, and this sentence '
    'proposes the LP ring supplies some. Both are in the same paper',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC8298488/', True)

QUOTES = (MAXIMUM_SPEED, ECOLI_ZERO_LOAD, BEAD_ASSAYS_DISAGREE,
          THE_BEARING_MUST_BE_SMOOTH, SWITCH_RESOLUTION, MORE_THAN_ONE_REVOLUTION,
          THE_DURATION_SPREAD, THE_SPEED_ANCHOR, EFFICIENCY_SPLITS,
          SWIMMING_EFFICIENCY, LOSS_IS_INTERNAL, TIGHT_COUPLING_ASSUMED,
          DRAG_WAS_NEVER_MEASURED, DRAG_COEFFICIENT, BEARING_AWAITS_SIMULATION,
          SYMMETRY_MAY_MAKE_A_LANDSCAPE)

# ---------------------------------------------------------------------------
# The numbers, as numbers.

Speed = collections.namedtuple('Speed', 'what hz organism ion celsius method')

SPEEDS = (
    Speed('dark-field record', 1700.0, 'V. alginolyticus', 'Na+', 37.0,
          'laser dark-field, free-swimming or stuck, native filament'),
    Speed('bead-assay zero-torque', 700.0, 'V. alginolyticus', 'Na+', 23.0,
          'bead assay, extrapolated to zero torque'),
    Speed('bead-assay zero-torque, chimera', 900.0, 'E. coli chimeric', 'Na+', 23.0,
          'bead assay, extrapolated to zero torque'),
    Speed('zero-load', 300.0, 'E. coli', 'H+', 23.0,
          '60 nm gold spheres on hooks of filamentless cells'),
)

SECONDS_PER_MINUTE = 60.0

# Bai et al. 2010, measured durations in milliseconds.
SWITCH_SHORTEST_MS = 2.0
SWITCH_MODAL_MS = 8.0
SWITCH_MEAN_MS = 20.0
SWITCH_LONGEST_MS = 100.0
# Figure 2D: this duration took about one revolution. The only angle anchor.
ANCHOR_MS = 78.4
ANCHOR_REVOLUTIONS = 1.0
ANCHOR_IS_OURS = True          # the conversion is this session's arithmetic
CLAIMED_REVOLUTIONS = 0.25

# Meister, Lowe and Berg 1987, measured.
EFFICIENCY_STALL_RANGE = (0.5, 0.9)
EFFICIENCY_SWIMMING = 0.05
PROTONS_PER_REVOLUTION = 1240

# Biophys J 2020, measured. pN nm per radian per second.
INTERNAL_DRAG = 0.10
INTERNAL_DRAG_ERROR = 0.01
INTERNAL_DRAG_MODELLED_BEFORE = 0.02
BEARING_DRAG_MEASURED = False
EFFICIENCY_WAS_OPEN_UNTIL_UPDATE = 47
REVIEW_NEVER_SAYS_EFFICIENCY = True


def rpm(hz):
    """Revolutions per minute from revolutions per second."""
    return hz * SECONDS_PER_MINUTE


def fastest():
    """The record speed row, which is the one the claim refers to."""
    return max(SPEEDS, key=lambda s: s.hz)


def the_speed_claim():
    """The 100,000 rpm claim: verdict, the row, its rpm, and the qualifiers.

    It holds. Every qualifier in the returned tuple is load-bearing, because
    the organism every flagellum animation depicts is not this one and runs
    almost six times slower.
    """
    row = fastest()
    return HOLDS, row, rpm(row.hz), (
        'one organism, sodium-driven not proton-driven, 37 degrees C, '
        'free-swimming on a native filament, by laser dark-field')


def the_methods_disagree():
    """Dark-field against bead assay on the same organism: the two speeds, the ratio.

    A factor the sources do not reconcile. Reported because this repository
    treats an unexplained factor of two as a fact about the measurement, not a
    detail to average away.
    """
    dark = next(s for s in SPEEDS if s.method.startswith('laser dark-field'))
    bead = next(s for s in SPEEDS
                if s.organism == dark.organism and s is not dark)
    return dark.hz, bead.hz, dark.hz / bead.hz, BEAD_ASSAYS_DISAGREE


def the_animated_organism_is_slower():
    """E. coli against the record: its speed, its rpm, and the ratio.

    Every flagellum animation this repository has audited depicts E. coli or an
    unnamed generic bacterium, not Vibrio. 300 Hz is 18,000 rpm.
    """
    ecoli = next(s for s in SPEEDS if s.organism == 'E. coli')
    return ecoli.hz, rpm(ecoli.hz), fastest().hz / ecoli.hz


def the_quarter_turn_claim():
    """The reversal claim: verdict, the measured spread, and the refuting quote.

    Fails as stated. The motor does not have a reversal angle; it has a
    distribution of switch durations spanning a factor of fifty, and the slow
    tail exceeds a full revolution.
    """
    return FAILS, (SWITCH_SHORTEST_MS, SWITCH_MODAL_MS, SWITCH_MEAN_MS,
                   SWITCH_LONGEST_MS), MORE_THAN_ONE_REVOLUTION


def anchor_hz():
    """Rotation rate implied by Fig. 2D, in Hz. This session's arithmetic."""
    return ANCHOR_REVOLUTIONS / (ANCHOR_MS / 1000.0)


def derived_revolutions():
    """Switch durations converted to turns at the Fig. 2D speed.

    EVERY NUMBER HERE IS THIS SESSION'S ARITHMETIC, not a published figure. The
    paper reports durations and reports one duration-to-angle pair; the rest is
    division. The conversion also assumes the Fig. 2D trace's loading applies
    to the whole distribution, which the paper does not say and which is the
    weakest step in this module.

    :return: tuple of (label, milliseconds, revolutions).
    """
    hz = anchor_hz()
    rows = (('shortest', SWITCH_SHORTEST_MS), ('modal', SWITCH_MODAL_MS),
            ('mean', SWITCH_MEAN_MS), ('longest', SWITCH_LONGEST_MS))
    return tuple((what, ms, (ms / 1000.0) * hz) for what, ms in rows)


def the_claim_is_near_the_mean():
    """Whether a quarter turn lands near the mean switch under that loading.

    It does, and this is the honest other half of the refutation. The claim is
    wrong as a statement about the motor and close to right as a description of
    one measurement's average. Both halves are reported.

    :return: (claimed turns, mean turns derived, whether within a factor of two).
    """
    mean_turns = next(turns for what, _, turns in derived_revolutions()
                      if what == 'mean')
    ratio = mean_turns / CLAIMED_REVOLUTIONS
    return CLAIMED_REVOLUTIONS, mean_turns, 0.5 <= ratio <= 2.0


def efficiency_inverts_the_talking_point():
    """Stall efficiency, swimming efficiency, and why the famous number misleads.

    At stall the motor does no work, so a near-unity efficiency there is close
    to thermodynamically trivial: output power is zero and, under the tight
    coupling the authors assume, input power is zero too. The number that
    describes a swimming cell is 0.05.
    """
    return EFFICIENCY_STALL_RANGE, EFFICIENCY_SWIMMING, (
        'the near-unity figure is the stall limit, where output power is zero '
        'by definition; at swimming speed the measured figure is five percent, '
        'and the loss is internal to the motor'),  (EFFICIENCY_SPLITS,
                                                    SWIMMING_EFFICIENCY,
                                                    LOSS_IS_INTERNAL)


def efficiency_ratio():
    """How many times better the quoted stall figure is than the swimming one."""
    return min(EFFICIENCY_STALL_RANGE) / EFFICIENCY_SWIMMING


def internal_drag_is_measured_but_not_decomposed():
    """The lumped rotor drag, the estimate it replaced, and what is still absent.

    A quantity this repository looked for three times now exists. It is not the
    quantity the bearing argument needs, and the structural authors say the one
    it needs awaits atomistic simulation.
    """
    return (INTERNAL_DRAG, INTERNAL_DRAG_ERROR, INTERNAL_DRAG_MODELLED_BEFORE,
            BEARING_DRAG_MEASURED, BEARING_AWAITS_SIMULATION)


def the_estimate_was_wrong_by(factor_only=True):
    """How far the previously modelled internal drag was from the measurement.

    Recorded because the modelled value came from treating the rotor as a
    sphere in a lipid, which is exactly the kind of plausible substitute this
    repository refuses elsewhere. It was out by five times.
    """
    factor = INTERNAL_DRAG / INTERNAL_DRAG_MODELLED_BEFORE
    return factor if factor_only else (factor, DRAG_WAS_NEVER_MEASURED)


def this_cuts_against_rotorstator():
    """The one quote here that undercuts a sibling module, kept in place.

    rotorstator.py reports the 26/33/34 ring mismatch as removing energy
    minima. The same structural paper proposes the 26-fold LP ring supplies
    some. Both cannot be the whole story and neither is suppressed.
    """
    return SYMMETRY_MAY_MAKE_A_LANDSCAPE, (
        'rotorstator.py says mismatch removes minima; this says the bearing '
        'may add them. Recorded as a tension, not resolved')


def verified_quotes():
    """Quotes this session fetched and grep-matched itself."""
    return tuple(q for q in QUOTES if q.verified)


def claims_checked():
    """The two user claims and their verdicts."""
    return ((the_speed_claim()[0], 'the flagellum spins at 100000 rpm'),
            (the_quarter_turn_claim()[0], 'can reverse direction on a quarter turn'))


def what_this_does_not_settle():
    """Lines naming the limits of this module."""
    return (
        'Magariyama et al. 1994, the primary for 1700 Hz, was NOT read. '
        'nature.com returned HTTP 503 and Europe PMC holds no abstract. The '
        'figure is verified in a review and in two primary papers citing it, '
        'which is weaker than reading the measurement. No gate was circumvented.',
        'The conversion from switch duration to revolutions is this session\'s '
        'arithmetic from a single figure caption, and it assumes one trace\'s '
        'loading applies to the whole distribution. The paper states no speed '
        'in Hz anywhere. Treat every number in derived_revolutions as ours.',
        'Speed and efficiency are measured on different organisms: 1700 Hz in '
        'Vibrio, 0.05 efficiency in Streptococcus, 300 Hz and the drag '
        'coefficient in E. coli. No single organism has all four numbers.',
        'The near-unity stall efficiency rests on the authors\' stated '
        'assumption of a speed-independent 1240 protons per revolution. The '
        'impressive half of that result is the assumed half.',
        'Bearing friction specifically is still not measured, only the lumped '
        'rotor drag. Three structural studies also disagree on the direction '
        'and magnitude of the C-ring rearrangement during a switch.',
        'Fast and efficient is not the question this repository asks. A motor '
        'that performs well is not thereby a motor that arrived unguided, and '
        'nothing here prices arrival.',
    )


def _print_speed(out):
    """Writes the speed verdict and the disagreements."""
    verdict, row, revs, qualifiers = the_speed_claim()
    out.write(f'CLAIM 1, "the flagellum spins at 100000 rpm": {verdict.upper()}\n')
    out.write(f'  {row.hz:.0f} Hz = {revs:,.0f} rpm  ({row.organism}, {row.ion}, '
              f'{row.celsius:.0f} C)\n')
    out.write(f'  qualifiers that matter: {qualifiers}\n')
    dark, bead, ratio, _ = the_methods_disagree()
    out.write(f'  and the methods disagree: {dark:.0f} Hz by dark-field against '
              f'{bead:.0f} Hz by bead assay, a factor of {ratio:.1f}\n')
    hz, revs_ecoli, slower = the_animated_organism_is_slower()
    out.write(f'  the animated organism is E. coli: {hz:.0f} Hz = {revs_ecoli:,.0f} '
              f'rpm, {slower:.1f}x slower than the record\n')


def _print_switch(out):
    """Writes the reversal verdict and the derived angles."""
    verdict, spread, quote = the_quarter_turn_claim()
    out.write(f'\nCLAIM 2, "reverse direction on a quarter turn": '
              f'{verdict.upper()}\n')
    out.write(f'  measured durations: {spread[0]:.0f} to {spread[3]:.0f} ms, '
              f'modal {spread[1]:.0f}, mean {spread[2]:.0f}\n')
    out.write(f'  "{quote.text} one revolution for completion"\n')
    out.write(f'  converted at {anchor_hz():.1f} Hz [OUR ARITHMETIC, one caption]:\n')
    for what, ms, turns in derived_revolutions():
        out.write(f'    {what:<9} {ms:6.1f} ms  =  {turns:.2f} turns\n')
    claimed, mean_turns, near = the_claim_is_near_the_mean()
    out.write(f'  claimed {claimed} turns against a derived mean of '
              f'{mean_turns:.2f}: within a factor of two: {near}\n')


def _print_gaps(out):
    """Writes the two gaps this module closes."""
    stall, swimming, why, _ = efficiency_inverts_the_talking_point()
    out.write(f'\nEFFICIENCY (gap open since update '
              f'{EFFICIENCY_WAS_OPEN_UNTIL_UPDATE}, now closed):\n')
    out.write(f'  near stall    {stall[0]} to {stall[1]}\n')
    out.write(f'  swimming      {swimming}\n')
    out.write(f'  ratio         {efficiency_ratio():.0f}x\n')
    out.write(f'  {why}\n')
    out.write(f'  the 30-page review never says "efficiency": '
              f'{REVIEW_NEVER_SAYS_EFFICIENCY}\n')
    drag, err, before, bearing, quote = \
        internal_drag_is_measured_but_not_decomposed()
    out.write(f'\nINTERNAL DRAG (also closed): {drag} +/- {err} pN nm rad-1 s-1, '
              f'against {before} modelled\n')
    out.write(f'  the model was out by {the_estimate_was_wrong_by():.0f}x\n')
    out.write(f'  bearing drag specifically measured: {bearing}\n')
    out.write(f'  "{quote.text}"\n')


def main():
    """Prints both verdicts, both closed gaps, and the limits."""
    out = sys.stdout
    _print_speed(out)
    _print_switch(out)
    _print_gaps(out)
    quote, tension = this_cuts_against_rotorstator()
    out.write(f'\nAgainst a sibling module: "{quote.text}"\n  {tension}\n')
    out.write(f'\nVerified quotes: {len(verified_quotes())} of {len(QUOTES)}\n')
    limits = what_this_does_not_settle()
    out.write(f'\nWhat this does not settle ({len(limits)}), weakest first:\n')
    for index, line in enumerate(limits, start=1):
        out.write(f'  {index}. {line}\n')


if __name__ == '__main__':
    main()
