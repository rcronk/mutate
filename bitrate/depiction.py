""" depiction.py - are the animations correct? Asked, and answered by their makers.

The user asked on 2026-12-27 whether the animations of the flagellar motor, the
replication machinery, the walking motors and the cargo carriers are accurate,
because the argument in bearing.py rests on what those machines actually are. It
is the right question to ask before reasoning from a picture, and it has a clean
answer that the animators have published themselves. Every quote here was
fetched and grep-matched against the source by this session.

THE ANSWER SPLITS EXACTLY DOWN THE MIDDLE, AND THE SPLIT IS THE USEFUL PART.

  THE SHAPES ARE REAL. They are built from deposited structures. The animators
  say so plainly - "We derived the models from structural data (PDB)" - and Drew
  Berry's position is that he "can't make stuff up that is better than the
  reality of how we work at the molecular and cellular scale". Anyone arguing
  from the INTRICACY OF THE SHAPES is arguing from data, not from art.

  THE MOTION IS NOT REAL. Four things are stylised, and the people who made the
  best-known animation of all said so to a newspaper. They "left out just about
  all the proteins". They showed stately movement where "Real proteins, by
  contrast, are perpetually quivering". Water is omitted. And proteins are drawn
  as solids when "Proteins are not rigid bodies".

SO THE INFERENCE FROM THE ANIMATIONS SPLITS TOO. The shafts and rings and feet
are really shaped like that. What is not real is the clean, inertial, rigid,
collision-free motion in which a shaft turns inside a sleeve the way a crankshaft
turns inside a bearing. The animators' own published verdict on that reading is
that "the parts of our cells don't operate with the precise movements of the
springs and gears of a clock". See `what_is_real_and_what_is_not`.

AND THE FIELD KNOWS THIS IS THE MISCONCEPTION IT CREATES. A 2024 paper by
animators including the director of Harvard's molecular visualisation programme
states that "constraining molecular movements to macroscopic physics is not only
factually incorrect but, more importantly, misleading to novice audiences", and
a 2012 study of 131 undergraduates was built specifically to test whether adding
Brownian motion, crowding and water changes what students believe. One of its
pretest items is the proposition "Proteins are inherently rigid structures."

THIS CUTS BOTH WAYS AND IS RECORDED AS CUTTING BOTH WAYS. It does not show the
machines are simple, and it does not show the parts do not fit. It shows that
the specific intuition a viewer takes from the animation - precision tolerances,
rigid bodies, parts that would jam if mismatched - is the part the animators put
in, not the part the data put in. bearing.py prices the requirement anyway, and
finds that the geometry is severe and that symmetry pays for it.

Run: python3 -m bitrate.depiction
"""

import collections
import sys

Quote = collections.namedtuple('Quote', 'text source locator url verified kind')

PEER_REVIEWED = 'peer reviewed'
JOURNALISM = 'journalism quoting the producers'
INTERVIEW = 'interview'
TALK = 'talk transcript'
CHAPTER = 'scholarly book chapter'

# ---------------------------------------------------------------------------
# What is stylised, in the makers' own words.

CROWDING_REMOVED = Quote(
    'they left out just about all the proteins',
    'Carl Zimmer, "Watch Proteins Do the Jitterbug", New York Times, 2014',
    'Paragraph 7, on "The Inner Life of the Cell"; continues "giving the cell '
    'the look of a nearly empty ocean", then quotes XVIVO president Michael '
    'Astrachan: "The interior of a cell is incredibly crowded"',
    'https://carlzimmer.com/watch-proteins-do-the-jitterbug-181/', True, JOURNALISM)

MOTION_IS_STYLISED = Quote(
    'Real proteins, by contrast, are perpetually quivering',
    'Carl Zimmer, "Watch Proteins Do the Jitterbug", New York Times, 2014',
    'Paragraph 8; the preceding sentence says the producers "chose to show the '
    'proteins moving with a stately grace"',
    'https://carlzimmer.com/watch-proteins-do-the-jitterbug-181/', True, JOURNALISM)

NOT_SPRINGS_AND_GEARS = Quote(
    "don't operate with the precise movements of the springs and gears of a clock",
    'Carl Zimmer, "Watch Proteins Do the Jitterbug", New York Times, 2014',
    'Closing paragraphs; the full sentence begins "In reality, however, the '
    'parts of our cells". The source uses a typographic apostrophe',
    'https://carlzimmer.com/watch-proteins-do-the-jitterbug-181/', True, JOURNALISM)

THEY_FLAIL = Quote(
    'They flail blindly in the crowd',
    'Carl Zimmer, "Watch Proteins Do the Jitterbug", New York Times, 2014',
    'Closing paragraph; followed by "Our cells work almost in spite of themselves"',
    'https://carlzimmer.com/watch-proteins-do-the-jitterbug-181/', True, JOURNALISM)

MACROSCOPIC_PHYSICS_IS_WRONG = Quote(
    'constraining molecular movements to macroscopic physics is not only '
    'factually incorrect',
    'Jantzen, McGill and Jenkinson 2024, Front Bioinform 4:1353807',
    'Section 3.1; continues "but, more importantly, misleading to novice '
    'audiences". McGill directs Harvard\'s molecular visualisation programme, '
    'so this is the field assessing its own output',
    'https://www.frontiersin.org/journals/bioinformatics/articles/'
    '10.3389/fbinf.2024.1353807/full', True, PEER_REVIEWED)

NOT_RIGID_BODIES = Quote(
    'Proteins are not rigid bodies',
    'Jantzen, McGill and Jenkinson 2024, Front Bioinform 4:1353807',
    'Table 1, Principle 11; the table lists principles the authors say their '
    'own field routinely violates',
    'https://www.frontiersin.org/journals/bioinformatics/articles/'
    '10.3389/fbinf.2024.1353807/full', True, PEER_REVIEWED)

NOT_EVEN_ARCS = Quote(
    "molecules don't move in straight lines, but neither do they travel in arcs",
    'Jantzen, McGill and Jenkinson 2024, Front Bioinform 4:1353807',
    'Section 3.1, on borrowing the animation principle of "arcs"',
    'https://www.frontiersin.org/journals/bioinformatics/articles/'
    '10.3389/fbinf.2024.1353807/full', True, PEER_REVIEWED)

THERMAL_MOTION_NEGLECTED = Quote(
    'It can often be neglected in an animation',
    'Werner 2022, Front Bioinform 2:793914',
    'Section 5.1, "Thermal Motion"; the subject is thermal motion itself',
    'https://www.frontiersin.org/journals/bioinformatics/articles/'
    '10.3389/fbinf.2022.793914/full', True, PEER_REVIEWED)

# ---------------------------------------------------------------------------
# The misconception, measured.

STUDENTS_MISREAD_IT = Quote(
    'Students have trouble reconciling the perceived efficiency of biological '
    'systems with the concept of randomness',
    'Jenkinson and McGill 2012, CBE Life Sci Educ 11:103',
    'Introduction; the study ran 131 undergraduates across four animations '
    'differing only in Brownian motion, crowding and water',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3292069/', True, PEER_REVIEWED)

THE_RIGIDITY_ITEM = Quote(
    'Proteins are inherently rigid structures',
    'Jenkinson and McGill 2012, CBE Life Sci Educ 11:103',
    'Pretest assessment item, "Surface" category, posed as a true/false '
    'proposition to be explained',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3292069/', True, PEER_REVIEWED)

# ---------------------------------------------------------------------------
# The other way: the shapes are data.

SHAPES_ARE_FROM_DATA = Quote(
    'We derived the models from structural data (PDB)',
    'Jantzen, McGill and Jenkinson 2024, Front Bioinform 4:1353807',
    'Section 3.2; continues "but we also simplified the geometry representing '
    'molecular surfaces and applied bright, saturated colors"',
    'https://www.frontiersin.org/journals/bioinformatics/articles/'
    '10.3389/fbinf.2024.1353807/full', True, PEER_REVIEWED)

# ---------------------------------------------------------------------------
# The machine metaphor, stated by its strongest advocate and rebutted.

THE_MACHINE_CLAIM = Quote(
    'these protein assemblies contain highly coordinated moving parts',
    'Alberts 1998, as quoted in Nicholson, "On being the right size, revisited"',
    'Chapter page 53; the quotation continues "Within each protein assembly, '
    'intermolecular collisions are not only restricted to a small set of '
    'possibilities, but reaction C depends on reaction B, which in turn depends '
    'on reaction A - just as it would in a machine of our common experience." '
    'Quoted here from the chapter, NOT read in Alberts 1998 itself',
    'https://aaronclauset.github.io/courses/3352/readings/'
    'Nicholson_2020_OnBeingTheRightSizeRevisited_Week1Reading.pdf', True, CHAPTER)

THE_MACHINE_REBUTTAL = Quote(
    'Perfectly orchestrated mechanical movements are simply not possible in a '
    'world that is governed by Brownian motion',
    'Nicholson, "On being the right size, revisited"',
    'Chapter pages 53-54; the surrounding text argues proteins "behave more '
    'like liquids than solids"',
    'https://aaronclauset.github.io/courses/3352/readings/'
    'Nicholson_2020_OnBeingTheRightSizeRevisited_Week1Reading.pdf', True, CHAPTER)

STRUCTURE_IS_NOT_REQUIRED = Quote(
    'empirically refute the longstanding mechanical assumption',
    'Nicholson, "On being the right size, revisited"',
    'Chapter page 54, on intrinsically disordered proteins; the assumption '
    'refuted is "that a protein needs to have a clearly defined '
    'three-dimensional structure for it to perform its function"',
    'https://aaronclauset.github.io/courses/3352/readings/'
    'Nicholson_2020_OnBeingTheRightSizeRevisited_Week1Reading.pdf', True, CHAPTER)

WALKING_IN_A_HURRICANE = Quote(
    'like trying to walk in a hurricane',
    'Astumian 2001, as quoted in Nicholson, "On being the right size, revisited"',
    'Chapter page 56; the full quotation is "for molecules, moving '
    'deterministically is like trying to walk in a hurricane: the forces '
    'propelling a particle along the desired path are puny in comparison to the '
    'random forces exerted by the environment". Quoted from the chapter, NOT '
    'read in Astumian 2001 itself',
    'https://aaronclauset.github.io/courses/3352/readings/'
    'Nicholson_2020_OnBeingTheRightSizeRevisited_Week1Reading.pdf', True, CHAPTER)

QUOTES = (CROWDING_REMOVED, MOTION_IS_STYLISED, NOT_SPRINGS_AND_GEARS, THEY_FLAIL,
          MACROSCOPIC_PHYSICS_IS_WRONG, NOT_RIGID_BODIES, NOT_EVEN_ARCS,
          THERMAL_MOTION_NEGLECTED, STUDENTS_MISREAD_IT, THE_RIGIDITY_ITEM,
          SHAPES_ARE_FROM_DATA, THE_MACHINE_CLAIM, THE_MACHINE_REBUTTAL,
          STRUCTURE_IS_NOT_REQUIRED, WALKING_IN_A_HURRICANE)

# ---------------------------------------------------------------------------
# The split.

REAL = 'from deposited structures'
STYLISED = 'put in by the animator'

Aspect = collections.namedtuple('Aspect', 'what status evidence')

ASPECTS = (
    Aspect('the shapes of the parts', REAL, SHAPES_ARE_FROM_DATA),
    Aspect('the crowding of the surroundings', STYLISED, CROWDING_REMOVED),
    Aspect('smooth directed motion', STYLISED, MOTION_IS_STYLISED),
    Aspect('rigid solid bodies', STYLISED, NOT_RIGID_BODIES),
    Aspect('thermal jitter, suppressed or slowed', STYLISED, THERMAL_MOTION_NEGLECTED),
    Aspect('water and solvent', STYLISED, THERMAL_MOTION_NEGLECTED),
)

NO_FLAGELLUM_SPECIFIC_SOURCE = True


def what_is_real_and_what_is_not():
    """ :return: (aspects taken from data, aspects supplied by the animator). """
    return (tuple(a for a in ASPECTS if a.status == REAL),
            tuple(a for a in ASPECTS if a.status == STYLISED))


def the_shapes_survive_the_audit():
    """ :return: (True, the quote).

    The part of the user's question that comes back in his favour. An argument
    from the intricacy of the SHAPES is an argument from deposited structures.
    """
    return True, SHAPES_ARE_FROM_DATA


def the_machine_reading_does_not():
    """ :return: (the makers' verdict, the field's verdict, the metaphor's rebuttal).

    The part that does not. Precision tolerances, rigid parts and collision-free
    turning are the animator's contribution, and the animators say so.
    """
    return NOT_SPRINGS_AND_GEARS, MACROSCOPIC_PHYSICS_IS_WRONG, THE_MACHINE_REBUTTAL


def the_metaphor_has_a_named_advocate():
    """ :return: (the claim, the rebuttal).

    Kept so the machine reading is represented by its strongest form rather than
    by a straw version of it. Alberts put it as well as anyone has.
    """
    return THE_MACHINE_CLAIM, THE_MACHINE_REBUTTAL


def the_misconception_is_documented():
    """ :return: (the finding, the pretest item). """
    return STUDENTS_MISREAD_IT, THE_RIGIDITY_ITEM


def peer_reviewed_quotes():
    """ :return: Quotes from peer-reviewed sources only. """
    return tuple(q for q in QUOTES if q.kind == PEER_REVIEWED)


def verified_quotes():
    """ :return: Quotes fetched and grep-matched by this session. """
    return tuple(q for q in QUOTES if q.verified)


def this_cuts_both_ways():
    """ :return: True; it neither simplifies the machines nor denies the fits. """
    return True


def what_this_does_not_settle():
    """ :return: Lines naming the limits of this module. """
    return (
        'No animator or scientist statement specifically about BACTERIAL '
        'FLAGELLUM animations was found. Everything here is about molecular '
        'animation in general, and the flagellum is inferred to be the same case.',
        'Alberts 1998 and Astumian 2001 are quoted from Nicholson\'s chapter, '
        'not read at source. Both are second-hand here.',
        'Nicholson\'s chapter is a scholarly book chapter, not a peer-reviewed '
        'article, and its host volume was not confirmed.',
        'That a depiction is stylised says nothing about whether the underlying '
        'requirement is hard. bearing.py prices the requirement separately and '
        'finds the geometry severe.',
        'No quote was found for the widely repeated "visual hypothesis" phrase; '
        'the journal page returned HTTP 403 and it is not used here.',
    )


def _print_split(out):
    """ Writes which aspects come from data and which from the animator. """
    real, stylised = what_is_real_and_what_is_not()
    out.write('From deposited structures:\n')
    for aspect in real:
        out.write(f'  {aspect.what}\n      "{aspect.evidence.text}"\n')
    out.write('\nSupplied by the animator:\n')
    for aspect in stylised:
        out.write(f'  {aspect.what}\n      "{aspect.evidence.text}"\n')


def main():
    """ Prints the split, the two verdicts, and the limits. """
    out = sys.stdout
    _print_split(out)

    _, quote = the_shapes_survive_the_audit()
    out.write(f'\nThe shapes survive the audit: "{quote.text}"\n')
    makers, field, rebuttal = the_machine_reading_does_not()
    out.write('\nThe machine reading does not:\n')
    for item in (makers, field, rebuttal):
        out.write(f'  "{item.text}"\n      {item.source} [{item.kind}]\n')

    claim, _ = the_metaphor_has_a_named_advocate()
    out.write(f'\nThe metaphor at its strongest: "{claim.text}"\n')

    finding, item = the_misconception_is_documented()
    out.write(f'\nMeasured misconception: "{finding.text}"\n')
    out.write(f'  pretest item: "{item.text}"\n')

    out.write(f'\nVerified quotes: {len(verified_quotes())} of {len(QUOTES)}; '
              f'peer reviewed: {len(peer_reviewed_quotes())}\n')
    out.write(f'\nLimits of this audit ({len(what_this_does_not_settle())}):\n')
    for number, line in enumerate(what_this_does_not_settle(), start=1):
        out.write(f'  {number}. {line}\n')


if __name__ == '__main__':
    main()
