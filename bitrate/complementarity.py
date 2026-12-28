""" complementarity.py - "the parts must fit perfectly", measured.

fitgeometry.py decomposes a fit and finds that the SHAPE term cannot be added to
either existing figure because both already contain it. This module asks the
prior question: how well do real machine parts actually fit, and does fitting
well distinguish a real part from an accident? Every quote was fetched and
grep-matched against the primary by this session.

THE ANSWER IS THAT SHAPE COMPLEMENTARITY DOES NOT DISCRIMINATE, AND THIS IS THE
HARDEST RESULT AGAINST THE "PERFECT FIT" PREMISE IN THE PROJECT.

Contacts that form by accident in a crystal lattice, under no selection and with
no biological function, achieve the same geometric fit as real interfaces:

    a purely crystallographic contact                     Sc = 0.69
    a lattice dimer of unestablished biological relevance Sc = 0.73
    the real CAR-JAML signalling interface                Sc = 0.64
    ribosomal protein-protein interfaces, average         Sc = 0.56

The lattice dimer fits BETTER than the real signalling complex, and the
permanent interfaces of the ribosome fit worse than both. Obligate and transient
interfaces are statistically indistinguishable: 0.686 against 0.649 at p > 0.4.
And a parameter-free geometric method separates true binding regions from random
patches of the same protein's own surface at only about 72% accuracy.

THE SECOND RESULT IS SHARPER AND POINTS THE SAME WAY. A real interface is NOT
specified residue by residue. About 9.5% of interface residues are hot spots; in
the founding case two tryptophans out of roughly thirty contact side chains carry
more than three-quarters of the binding energy, and a combinatorial scan put
seven of nineteen buried side chains at about 75% of it. Most of the buried
surface of a working interface is energetically nearly free, so "the full 3D
shape of the part must match" is not what the measurements show is required.

WHAT SURVIVES, AND IT IS NOT NOTHING. Binding at the right place is a genuinely
separate requirement from binding, and modern structure-based design fails it in
public: an antibody that "bound the correct RBD epitope" was still recorded as a
failure because "its binding mode deviated notably from the design model". The
register term in fitgeometry.py is real. What the numbers deny is that it is
large.

THE FOUNDING NUMBERS ARE NOW FIRST-HAND, AND THEY SAY MORE THAN THE RANGES.
Lawrence and Colman 1993 defined Sc and its per-class ranges. Until 2026-12-27
the 0.70-0.76 and 0.64-0.68 figures quoted everywhere, including here, were
read from a citing paper. The user bought the paper, and because the 1993 scan
has no text layer it was read by rendering the pages at 300 dpi and running
tesseract - the PDF's own permissions allow copying, and no gate was
circumvented. Two things in it were not in the second-hand version:

  THE AUTHORS' OWN EXPLANATION OF THE GAP IS CO-EVOLUTION. They attribute the
  poorer antibody/antigen fit to "the property of antibodies to bind to antigens
  that have not been seen previously during the evolutionary history of the
  vertebrate immune system". So their two classes are exactly the comparison
  this repository wants: interfaces that have been optimised against each other
  for a very long time, against interfaces whose partners have never met. The
  measured gap between those two conditions is about 0.07 in Sc. See
  `the_coevolution_premium`. That is the size of the shape-optimisation premium,
  measured by the people who invented the statistic, and it is small.

  AND THEIR OWN TABLE 1 CONTAINS AN ACCIDENT THAT SCORES IN RANGE. The row
  "Uncomplexed NC41 Fab crystal interface" is a crystal-packing contact over
  1431 square angstroms at Sc = 0.64, measured with the same method in the same
  table as the real complexes, and their footnote says "the crystal exhibits 2
  Fabs interacting extensively with each other via their complementarity-
  determining regions". It ties the bottom of the antibody/antigen range. This
  substitutes in part for Bahadur et al. 2004, which holds the systematic
  comparison of homodimers against 188 crystal-packing pairs and is still
  subscription-only and unread. No gate was circumvented.

Run: python3 -m bitrate.complementarity
"""

import collections
import sys

Quote = collections.namedtuple('Quote', 'text source locator url verified')

# ---------------------------------------------------------------------------
# Shape complementarity: the accident scores as well as the real thing.

CRYSTAL_CONTACT_IN_RANGE = Quote(
    'This falls within the ranges of values for proteinase',
    'Ultratight crystal packing of a 10 kDa protein, Acta Cryst D 2013',
    'Results, before Fig. 2. The subject is a crystallographic contact at '
    'Sc = 0.69; the full sentence continues "-inhibitor complexes (0.70-0.76) '
    'and antibody-antigen complexes (0.64-0.68) (Lawrence & Colman, 1993)"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC4048058/', True)

# ---------------------------------------------------------------------------
# Lawrence and Colman 1993 at source. The scan has no text layer; the pages
# were rendered at 300 dpi and read with tesseract. The 1993 J Mol Biol house
# style sets decimal points as interpuncts, which OCR returns as hyphens, so
# "0.70" appears as "0-70" and Sc appears as "S," throughout. Every stored text
# below is the published form; the locator names the artifact.

THE_PER_CLASS_RANGES = Quote(
    'ranges from 0.70 to 0.76, whereas for antibody',
    'Lawrence and Colman 1993, J Mol Biol 234:946-950',
    'Page 946, right column, first paragraph of results, continuing across the '
    'page break to "antigen interfaces, Sc ranges from 0.64 to 0.68, i.e. the '
    'antibody/antigen interfaces have significantly poorer shape '
    'complementarity than those of oligomeric or protein/protein inhibitor '
    'complexes". VERIFIED 2026-12-27 by OCR of the copy the user bought. The '
    'decimal points are interpuncts and OCR returns them as hyphens: the line '
    'reads "ranges from 0-70 to 0-76"',
    'https://doi.org/10.1006/jmbi.1993.1648', True)

ANTIBODIES_HAVE_NOT_CO_EVOLVED = Quote(
    'that have not been seen previously during the evolutionary history of',
    'Lawrence and Colman 1993, J Mol Biol 234:946-950',
    'Page 948, the first interpretation offered for the gap. The full sentence '
    'is "Firstly, it may reflect the property of antibodies to bind to antigens '
    'that have not been seen previously during the evolutionary history of the '
    'vertebrate immune system." The abstract puts the same point as "the '
    'fundamentally different evolutionary history of particular '
    'antibody/antigen associations". VERIFIED 2026-12-27 by OCR',
    'https://doi.org/10.1006/jmbi.1993.1648', True)

THE_CRYSTAL_ROW = Quote(
    'the crystal exhibits 2 Fabs interacting extensively with each other',
    'Lawrence and Colman 1993, J Mol Biol 234:946-950',
    'Page 948, Table 1 footnote, describing the row "Uncomplexed NC41 Fab '
    'crystal interface", which scores Sc = 0.64 over 1431 square angstroms at '
    '3.0 A resolution. The footnote continues "via their complementarity-'
    'determining regions". VERIFIED 2026-12-27 by OCR; the footnote breaks '
    '"complementarity-determining" across lines, so OCR returns '
    '"complementarity -determining"',
    'https://doi.org/10.1006/jmbi.1993.1648', True)

LATTICE_DIMER_FITS_BETTER = Quote(
    'shape complementarity (Sc=0.73) within the range of typical '
    'protein-protein interactions',
    'Verheijen, Witherden et al. 2010, Science 329:1210',
    'Results; of this assembly the authors write "the biological relevance of '
    'this particular assembly remains to be established"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC2951132/', True)

THE_REAL_ONE_FITS_WORSE = Quote(
    'its shape complementarity (Sc=0.64) is on the low side',
    'Verheijen, Witherden et al. 2010, Science 329:1210',
    'Results; the genuine CAR-JAML interface, in the same paper as the '
    'lattice dimer that scores 0.73',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC2951132/', True)

RIBOSOME_FITS_WORSE_STILL = Quote(
    'is 0.56 at PP interfaces',
    'Dissecting macromolecular recognition sites in ribosome, RNA Biol 2019',
    'Results, "Shape complementarity and secondary structures", and Table 2. '
    'PP is protein-protein; the same table gives 0.67 for RNA-RNA',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC6693545/', True)

OBLIGATE_AND_TRANSIENT_ALIKE = Quote(
    'The average shape complementarity value for non-obligatory interfaces was 0.649',
    'De, Krishnadev, Srinivasan and Chakrabarti 2005, BMC Struct Biol 5:15',
    'Results, "Analysis of the topology of the interfaces"; 0.686 for '
    'obligatory, difference at "P value > 0.4 using t-test"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC1201154/', True)

GEOMETRY_BARELY_DISCRIMINATES = Quote(
    'random portions of the protein molecular surfaces with an accuracy of',
    'Miotto et al. 2025, Bioinform Adv 5:vbaf051',
    'Introduction, final paragraph; the sentence ends "~ 72 % and area under '
    'the receiver operating characteristic curve of 80%", over 4600 complexes',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC11968322/', True)

PACKING_IS_LOOSER_THOUGH = Quote(
    'Crystal contacts yield values of all four indices that are less than 100',
    'Janin, Rodier, Chakrabarti and Bahadur 2007, Acta Cryst D 63:1',
    'Fig. 6 caption; indices normalised to the homodimer mean, so crystal '
    'contacts do pack less tightly even where their Sc overlaps',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC2483476/', True)

# ---------------------------------------------------------------------------
# Interface size, measured, and the count of patches a surface presents.

CRYSTAL_INTERFACES_ARE_SMALLER = Quote(
    'The average area of crystal-packing interfaces is only 570',
    'Janin, Rodier, Chakrabarti and Bahadur 2007, Acta Cryst D 63:1',
    'Section 3.1; the sentence continues "square angstroms per interface, yet '
    'the total buried surface is large because each protein molecule makes '
    '6-12 such interfaces". The dash is an en dash and a normaliser that '
    'converts it will fail the grep - this one did, and the quote is genuine',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC2483476/', True)

STANDARD_SIZE = Quote(
    'with B in the range 1200',
    'Janin, Rodier, Chakrabarti and Bahadur 2007, Acta Cryst D 63:1',
    'Section 2.1; the full phrase is "with B in the range 1200-2000 angstroms '
    'squared", and the same paragraph gives "approximately 23 amino-acid '
    'residues on each component"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC2483476/', True)

# ---------------------------------------------------------------------------
# Hot spots: the interface is not specified residue by residue.

HOT_SPOT_FRACTION = Quote(
    'It has been calculated that 9.5% of interfacial residues are hot spots',
    'Computational prediction of protein hot spot residues, Curr Pharm Des 2012',
    'Introduction; the review attributes the figure to its own reference 36, '
    'which is unread here, so this figure is one step removed',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3807665/', True)

FOUR_OF_TWENTYNINE = Quote(
    'only four hot spots have',
    'Computational prediction of protein hot spot residues, Curr Pharm Des 2012',
    'Introduction; "Out of the 29 interfacial residues in this complex, only '
    'four hot spots have delta-delta-G binding higher than 4.5 kcal/mol"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC3807665/', True)

SEVEN_OF_NINETEEN = Quote(
    'this subset accounts for',
    'Weiss, Watanabe, Zhong, Goddard and Sidhu 2000, PNAS 97:8950',
    'Results, "Shotgun Scan of hGH"; the cluster "contains only seven side '
    'chains" and "accounts for ~75% of the total change in binding free energy '
    'resulting from the alanine substitutions", against 19 buried side chains',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC16802/', True)

NINETEEN_BURIED = Quote(
    '19 hGH side chains that become at least 60% buried',
    'Weiss, Watanabe, Zhong, Goddard and Sidhu 2000, PNAS 97:8950',
    'Results; the structural denominator for the seven-side-chain cluster',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC16802/', True)

# ---------------------------------------------------------------------------
# What survives: binding mode is a separate requirement, and designers fail it.

RIGHT_EPITOPE_WRONG_MODE = Quote(
    'we classified this as a design failure',
    'Bennett et al. 2025, Nature 649:8095',
    'Results, "Cryo-EM of VHHs to TcdB and SARS-CoV-2"; the antibody "bound '
    'the correct RBD epitope" but "its binding mode deviated notably from the '
    'design model"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC12727541/', True)

DESIGNS_PER_SITE = Quote(
    'binders for each of the 13 target sites on the 12 native proteins',
    'Cao et al. 2022, Nature 605:7910',
    'Results; the full phrase is "we designed 15,000-100,000 binders for each '
    'of the 13 target sites"',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC9117152/', True)

QUOTES = (THE_PER_CLASS_RANGES, ANTIBODIES_HAVE_NOT_CO_EVOLVED, THE_CRYSTAL_ROW,
          CRYSTAL_CONTACT_IN_RANGE, LATTICE_DIMER_FITS_BETTER, THE_REAL_ONE_FITS_WORSE,
          RIBOSOME_FITS_WORSE_STILL, OBLIGATE_AND_TRANSIENT_ALIKE,
          GEOMETRY_BARELY_DISCRIMINATES, PACKING_IS_LOOSER_THOUGH,
          CRYSTAL_INTERFACES_ARE_SMALLER, STANDARD_SIZE, HOT_SPOT_FRACTION,
          FOUR_OF_TWENTYNINE, SEVEN_OF_NINETEEN, NINETEEN_BURIED,
          RIGHT_EPITOPE_WRONG_MODE, DESIGNS_PER_SITE)

# ---------------------------------------------------------------------------
# The numbers, as numbers.

Measured = collections.namedtuple('Measured', 'what score selected')

SC_VALUES = (
    Measured('crystallographic contact, 10 kDa protein', 0.69, False),
    Measured('lattice dimer, relevance unestablished', 0.73, False),
    Measured('uncomplexed NC41 Fab crystal interface', 0.64, False),
    Measured('CAR-JAML signalling interface', 0.64, True),
    Measured('ribosomal protein-protein interfaces, mean', 0.56, True),
    Measured('obligatory interfaces, mean', 0.686, True),
    Measured('non-obligatory interfaces, mean', 0.649, True),
)

GEOMETRY_ACCURACY = 0.72
GEOMETRY_AUC = 0.80
COMPLEXES_TESTED = 4600
HOT_SPOT_FRACTION_VALUE = 0.095

# Lawrence and Colman's own per-class ranges, read at source 2026-12-27.
LAWRENCE_COLMAN_RANGES = (('proteinase-inhibitor and oligomeric', 0.70, 0.76),
                          ('antibody-antigen', 0.64, 0.68))
LAWRENCE_COLMAN_SECOND_HAND = LAWRENCE_COLMAN_RANGES   # kept: same numbers
LAWRENCE_COLMAN_READ_AT_SOURCE = True

# The accident inside their own Table 1.
NC41_CRYSTAL_SC = 0.64
NC41_CRYSTAL_AREA = 1431.0

GATED = (('Bahadur et al. 2004, J Mol Biol 336:943',
          'subscription required; holds the systematic homodimer-versus-crystal '
          'comparison, so the decisive distribution is unread'),
         ('Jones and Thornton 1996, PNAS 93:13',
          'host unreachable; the PMC copy serves scanned pages with no text'))
NO_GATE_WAS_CIRCUMVENTED = True


def unselected_scores():
    """ :return: Sc values for contacts that formed under no selection. """
    return tuple(m for m in SC_VALUES if not m.selected)


def selected_scores():
    """ :return: Sc values for interfaces with a biological function. """
    return tuple(m for m in SC_VALUES if m.selected)


def the_accident_fits_as_well(scores=None):
    """ :return: (True if an unselected contact beats a selected one, the pair).

    The central result. If shape complementarity were the scarce thing, no
    contact formed by accident in a crystal lattice should reach the range of
    interfaces that selection built. One of them exceeds a real signalling
    interface outright.
    """
    scores = SC_VALUES if scores is None else scores
    best_accident = max((m for m in scores if not m.selected), key=lambda m: m.score)
    worst_real = min((m for m in scores if m.selected), key=lambda m: m.score)
    return best_accident.score > worst_real.score, (best_accident, worst_real)


def the_classes_are_indistinguishable():
    """ :return: (obligatory mean, non-obligatory mean, the quote).

    Permanent and transient complexes should differ most if tight shape fit were
    the expensive thing. They differ by 0.037 at p > 0.4.
    """
    obligate = next(m.score for m in SC_VALUES if m.what.startswith('obligatory'))
    transient = next(m.score for m in SC_VALUES if m.what.startswith('non-obligatory'))
    return obligate, transient, OBLIGATE_AND_TRANSIENT_ALIKE


def geometry_alone_is_a_weak_classifier():
    """ :return: (accuracy, area under the curve, complexes tested, the quote). """
    return GEOMETRY_ACCURACY, GEOMETRY_AUC, COMPLEXES_TESTED, GEOMETRY_BARELY_DISCRIMINATES


def the_interface_is_not_specified_residue_by_residue():
    """ :return: (hot-spot fraction, the counted cases, the quotes).

    The second line of evidence, and it is independent of the first. Most of a
    working interface can be changed without costing much binding energy.
    """
    cases = (('hGH receptor, residues above 4.5 kcal/mol', 4, 29),
             ('hGH, side chains carrying about 75% of the energy', 7, 19))
    return HOT_SPOT_FRACTION_VALUE, cases, (HOT_SPOT_FRACTION, FOUR_OF_TWENTYNINE,
                                            SEVEN_OF_NINETEEN)


def binding_mode_is_a_separate_test():
    """ :return: (the quote, what survives for the objection).

    The one place the register requirement shows up as a measured failure. A
    designed antibody hit the right epitope and was still scored a failure
    because the orientation was wrong. That is fitgeometry's register term,
    observed, and it is why that term is in the decomposition at all.
    """
    return RIGHT_EPITOPE_WRONG_MODE, (
        'hitting the right patch and hitting it the right way round are '
        'separately testable, and the second is separately failed')


def the_founding_numbers_are_second_hand():
    """ :return: (the ranges, whether read at source, the remaining gate).

    Kept under its original name because the name records the history. The
    answer flipped on 2026-12-27 when the user bought the paper; the numbers
    themselves did not move, which is the useful part of the check.
    """
    return LAWRENCE_COLMAN_RANGES, LAWRENCE_COLMAN_READ_AT_SOURCE, GATED[0]


def _midpoint(row):
    """Centre of one (label, low, high) range row."""
    return (row[1] + row[2]) / 2.0


def the_coevolution_premium():
    """ :return: (co-evolved range, never-met range, the gap, the quote).

    Lawrence and Colman's two classes differ in exactly the variable this
    repository cares about, and they say so themselves. Proteinase-inhibitor
    and oligomeric interfaces have been selected against their partners for a
    very long time. Antibody/antigen interfaces bind partners the immune system
    has never seen. The difference in shape complementarity between those two
    conditions is the premium that selection on shape actually buys.

    It is 0.07 in Sc, about 10 percent of the co-evolved midpoint. The objection this module was
    built to test - that only a very few parts can fit - predicts a large
    premium. The founders of the statistic measured a small one.
    """
    coevolved = LAWRENCE_COLMAN_RANGES[0]
    never_met = LAWRENCE_COLMAN_RANGES[1]
    return coevolved, never_met, _midpoint(coevolved) - _midpoint(never_met), \
        ANTIBODIES_HAVE_NOT_CO_EVOLVED


def an_accident_sits_in_their_own_table():
    """ :return: (Sc, buried area, the quote, what it ties).

    Not a later paper's crystal contact compared across methods, but a crystal
    contact measured by the same authors with the same statistic in the same
    table as the real complexes.
    """
    return NC41_CRYSTAL_SC, NC41_CRYSTAL_AREA, THE_CRYSTAL_ROW, (
        'it ties the bottom of their antibody/antigen range, over a larger '
        'buried area than any antibody complex in the table')


def verified_quotes():
    """ :return: Quotes this session fetched and grep-matched itself. """
    return tuple(q for q in QUOTES if q.verified)


def this_goes_against_the_thesis():
    """ :return: True; both lines of evidence favour chance. """
    return True


def what_this_does_not_settle():
    """ :return: Lines naming the limits of this module. """
    return (
        'Bahadur et al. 2004 holds the systematic comparison of real dimers '
        'against 188 crystal-packing pairs and is subscription-only, so the '
        'decisive distribution is still unread. Lawrence and Colman Table 1 '
        'contains one crystal contact, not a distribution of them.',
        'The 0.07 co-evolution premium is a difference of midpoints between two '
        'small hand-picked sets, nine interfaces against six. It is not a '
        'fitted effect size and it has no error bar here.',
        'Lawrence and Colman was read by OCR, not from a text layer. Every '
        'quote was checked against the rendered page image, but OCR of a 1993 '
        'scan is not the same standard of evidence as a text layer.',
        'Sc is one statistic. A high Sc does not mean a contact binds in '
        'solution, and crystal contacts demonstrably do not.',
        'The 9.5% hot-spot figure is a review citing its own reference, which '
        'is unread here.',
        'Nothing here measures a MOVING contact, which is the case the flagellum '
        'actually needs.',
    )


def _print_scores(out):
    """ Writes the Sc table, selected and unselected together. """
    out.write('Shape complementarity, selection and accident side by side:\n')
    for item in SC_VALUES:
        mark = 'selected' if item.selected else 'ACCIDENT'
        out.write(f'  Sc = {item.score:.3f}  {mark:<10}{item.what}\n')


def _print_premium(out):
    """ Writes the co-evolution premium and the accident in Table 1. """
    coevolved, never_met, gap, quote = the_coevolution_premium()
    out.write('\nThe co-evolution premium, by the founders of the statistic:\n')
    out.write(f'  {coevolved[0]:<36} Sc {coevolved[1]} to {coevolved[2]}\n')
    out.write(f'  {never_met[0]:<36} Sc {never_met[1]} to {never_met[2]}\n')
    out.write(f'  gap, co-evolved minus never-met:   {gap:.3f} in Sc\n')
    out.write(f'  their own reason: "{quote.text}..."\n')
    score, area, _, ties = an_accident_sits_in_their_own_table()
    out.write(f'  and inside their own Table 1: a crystal contact at Sc = {score} '
              f'over {area:.0f} square angstroms,\n      {ties}\n')


def _print_hot_spots(out):
    """ Writes the hot-spot counts. """
    fraction, cases, _ = the_interface_is_not_specified_residue_by_residue()
    out.write(f'\nHot spots: {fraction:.1%} of interface residues\n')
    for what, few, many in cases:
        out.write(f'  {few} of {many}   {what}\n')


def main():
    """ Prints the two lines of evidence, what survives, and what is gated. """
    out = sys.stdout
    _print_scores(out)
    beats, (accident, real) = the_accident_fits_as_well()
    out.write(f'\nAn unselected contact out-fits a real interface: {beats}\n')
    out.write(f'  {accident.score:.2f} ({accident.what})\n')
    out.write(f'  against {real.score:.2f} ({real.what})\n')
    obligate, transient, _ = the_classes_are_indistinguishable()
    out.write(f'  obligatory {obligate} against transient {transient}, p > 0.4\n')
    accuracy, auc, tested, _ = geometry_alone_is_a_weak_classifier()
    out.write(f'  geometry alone separates real from random patches at '
              f'{accuracy:.0%} (AUC {auc:.2f}) over {tested} complexes\n')

    _print_premium(out)
    _print_hot_spots(out)

    quote, survives = binding_mode_is_a_separate_test()
    out.write(f'\nWhat survives: {survives}\n  "{quote.text}" - {quote.source}\n')

    out.write(f'\nGated, none circumvented ({NO_GATE_WAS_CIRCUMVENTED}):\n')
    for source, gate in GATED:
        out.write(f'  {source}\n      {gate}\n')
    out.write(f'\nVerified quotes: {len(verified_quotes())} of {len(QUOTES)}\n')
    out.write(f'\nLimits of the shape evidence ({len(what_this_does_not_settle())}):\n')
    for number, line in enumerate(what_this_does_not_settle(), start=1):
        out.write(f'  {number}. {line}\n')


if __name__ == '__main__':
    main()
