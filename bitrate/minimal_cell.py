""" minimal_cell.py - how many parts does a cell that divides need?

A flagellum is only useful to a cell that already lives and divides, so the
cell comes first. This module sets out what is known about the smallest cells
and the earliest dated cell, and runs the machine.py bookkeeping on them.

The census (data/minimal_cells.csv), each number from the paper named there:

  - JCVI-syn3.0 (Hutchison et al. 2016): the smallest genome yet built that
    grows on its own, 473 genes, of which 149 had unknown function. It "depends
    on the rich medium to supply almost all" of its amino acids, lipids,
    nucleotides and vitamins. Its cells divide irregularly.
  - JCVI-syn3A (Breuer et al. 2019; Pelletier et al. 2021): 19 genes added
    back, 493 genes, 452 for proteins. Seven of the 19 are "required together"
    for normal division; two are known division genes (ftsZ, sepF) and five
    are of unknown function or unknown substrate. Of the 452, 384 are essential
    or quasi-essential (271 and 113), and 62 of those 384 are of unclear
    function. No defined minimal medium has been found for it.
  - The last universal common ancestor (Moody et al. 2024): dated to 4.2
    billion years ago, at most 0.31 billion years after the Moon-forming
    impact. Inferred to encode about 2,657 proteins (2,451 to 2,855), with 399
    gene families at high confidence, and to be "prokaryote grade", with ATP
    synthase, most of the translation machinery and an early immune system.
    The authors write that the interval was "surprisingly short" and that how
    evolution got there "remains an open question".

What these are not. The JCVI cells are a parasite's genome cut down by
engineers, fed a rich broth. Nobody claims the first cell looked like them,
and the usual view is that the first dividing compartments had no protein
machinery at all (see below). They are a floor for a cell built the modern
way, not for the first cell. The universal ancestor is an inference from
modern genomes, and its gene count is a model estimate.

CORRECTION, 2026-12-25, AFTER READING THE GENE-LOSS REVIEW AT SOURCE. This
module treated 473 genes as a floor, full stop. That understates what the number
is conditional on, and the condition is now carried in the census itself rather
than left in this prose.

Albalat and Canestro 2016 name the "gene knockout paradox" and give
environment-dependent conditional dispensability as one of its two explanations:
"genes appear to be dispensable if they are involved in processes that are only
required under specific untested environmental conditions". Essentiality is not
a property of a gene. It is a property of a gene in an environment, and the
environment used to score it was the most permissive one available.

Hutchison's own paper says so. Their earlier work showed M. genitalium "contains
many genes that are nonessential for growth IN THE LABORATORY" - their emphasis
of scope, not mine. Of syn3.0 they write: "Because our minimal cell is largely
lacking in biosynthesis of amino acids, lipids, nucleotides, and vitamins, it
depends on the rich medium to supply almost all of these required small
molecules." And their own summary of what 473 means: "JCVI-syn3.0 is a working
approximation of a minimal cellular genome, a compromise between small genome
size and a workable growth rate for an experimental organism."

So 473 is a floor for a cell that is fed, warmed, protected from competitors and
scored on whether it grows in a flask. Every biosynthetic pathway it does not
carry is a pathway something else is carrying for it. For a cell that must make
its own small molecules, the floor is higher by an amount nobody here has
measured, and this module does not invent one. What it does instead is refuse to
report any count without the environment it was measured in.

The simpler-start view and its state. Fatty-acid vesicles can be made to grow
and divide without proteins. The one such paper read in full here (Zambrano et
al. 2024) states its own limits: "The division is not self-division but
triggered by an external supply of fuel", it "does not produce new
amphiphiles", "the vesicles become smaller with each division cycle", and the
system "does not couple growth and division". No genetic material was copied
inside. Other limits reported in search summaries (contents lost on division,
conditions incompatible with copying a genome) were not read at source.

What the bookkeeping can and cannot say. machine.py counts cells as trials.
Before the first dividing cell there are no cells, so no limit in bits can be
computed for this stage from anything in this package; that needs a count of
prebiotic trials, and none has been found and checked here. What can be
computed is conditional: IF something already reproduces, so that selection
works, and IF at most a few new parts can arrive in one step, THEN the number
of separately useful stages needed is the part count divided by that few.
"""

import collections
import csv
import math
import os
import sys

from bitrate import machine, threshold, window

DATA = os.path.join(os.path.dirname(__file__), 'data', 'minimal_cells.csv')
DIVISION_GENES_REQUIRED_TOGETHER = 7
DIVISION_GENES_OF_KNOWN_FUNCTION = 2

Cell = collections.namedtuple('Cell', 'name what proteins unknown kind environment source read')

# Hutchison et al. 2016, read in full.
AUTHORS_OWN_HEDGE = ('a working approximation of a minimal cellular genome, a compromise '
                     'between small genome size and a workable growth rate for an '
                     'experimental organism')
SUPPLIED_BY_THE_MEDIUM = ('amino acids', 'lipids', 'nucleotides', 'vitamins')
SYN3_GENES = 473
MEMBRANE_GENES = 84
COMPARATIVE_CORE = 250   # "a conserved core of about 250 essential genes", 1990s estimate

# Albalat and Canestro 2016, read at source; see dispensability.py.
CONDITIONAL_DISPENSABILITY = ('genes appear to be dispensable if they are involved in '
                              'processes that are only required under specific untested '
                              'environmental conditions')
LABORATORY_MARKERS = ('rich medium', 'laboratory')

# Gislason et al. 2017, J Bacteriol 199:e00260-17, read in full from the PMC page.
# The same organism, the same method, three environments. This is the measurement
# that floor_for_a_cell_that_feeds_itself() said did not exist for syn3.0, made in
# an organism that does feed itself.
BURKHOLDERIA = 'Gislason et al. 2017, J Bacteriol 199:e00260-17'
ESSENTIAL_IN_RICH = 398
ESSENTIAL_IN_MINIMAL = 522        # the body's figure; the abstract says 526
ESSENTIAL_IN_MINIMAL_ABSTRACT = 526
ESSENTIAL_IN_MICROOXIC = 434
CORE_ESSENTIAL_ALL_CONDITIONS = 339
MINIMAL_MEDIUM_SPECIFIC = 156     # "specific for autonomous growth in minimal medium"
ANABOLIC_CATEGORIES = ('amino acid', 'fatty acid', 'purine', 'pyrimidine')
BUILT = 'built'
GENE_CLASS = 'gene class'
INFERRED = 'inferred'
KINDS = (BUILT, GENE_CLASS, INFERRED)


def load(path=DATA):
    """ :return: List of Cell from the census. """
    with open(path, encoding='utf-8') as handle:
        return [Cell(row['cell'], row['what_it_is'], int(row['proteins']),
                     int(row['unknown_function']) if row['unknown_function'] else None,
                     row['kind'], row['environment'], row['source'], row['read'])
                for row in csv.DictReader(handle)]


def is_laboratory_scored(cell):
    """Whether this count was measured in a fed, protected laboratory environment."""
    return any(marker in cell.environment for marker in LABORATORY_MARKERS)


def laboratory_scored():
    """Census rows whose gene count is conditional on laboratory conditions."""
    return tuple(cell for cell in load() if is_laboratory_scored(cell))


def inferred_rather_than_measured():
    """Census rows that come from inference, where no environment was reconstructed."""
    return tuple(cell for cell in load() if cell.kind == INFERRED)


def of_kind(kind):
    """Census rows of one kind. A built organism and a gene class are not the same thing."""
    if kind not in KINDS:
        raise ValueError(f'unknown kind: {kind}')
    return tuple(cell for cell in load() if cell.kind == kind)


def built_organisms():
    """Rows that are cells somebody actually built and grew."""
    return of_kind(BUILT)


def gene_classes_were_never_built_as_cells():
    """A count of essential genes is not a cell.

    The 384 essential-or-quasi-essential figure is a class within syn3A, not an
    organism. No cell carrying only those genes has been made, so it must not be
    used as the smallest cell. This module used to take the minimum across every
    row, which picked exactly that number.
    """
    return tuple(cell.name for cell in of_kind(GENE_CLASS))


def every_count_carries_its_environment():
    """No row may report a gene count without naming what it was measured in."""
    return all(cell.environment.strip() for cell in load())


def smallest_measured_floor():
    """The smallest engineered count, with the condition it holds under.

    Returned as a pair on purpose. The number alone is the thing this module
    used to report, and reporting it alone is what had to be corrected.
    """
    cell = min(built_organisms(), key=lambda row: row.proteins)
    return cell.proteins, cell.environment


def environment_effect_measured():
    """How much the gene requirement rises in a defined medium, same organism.

    Rich medium, minimal medium, and the genes that only the latter needs.
    """
    return ESSENTIAL_IN_RICH, ESSENTIAL_IN_MINIMAL, MINIMAL_MEDIUM_SPECIFIC


def environment_effect_ratio():
    """The requirement in minimal medium as a multiple of the requirement in broth."""
    return ESSENTIAL_IN_MINIMAL / ESSENTIAL_IN_RICH


def what_the_extra_genes_do():
    """The 156 are not miscellaneous: they are biosynthesis."""
    return ANABOLIC_CATEGORIES


def counts_disagree_between_abstract_and_body():
    """Recorded rather than smoothed over: the paper gives two figures."""
    return ESSENTIAL_IN_MINIMAL, ESSENTIAL_IN_MINIMAL_ABSTRACT


def the_intersection_is_not_a_viable_genome():
    """MINE, not theirs. The core essential set describes no organism that lives.

    Their 339 is the intersection of three condition-specific sets. Rich medium
    alone needs 398, so a cell carrying only the 339 lacks 59 genes it needs to
    grow in broth, and more than that to grow in minimal medium. The intersection
    is smaller than every one of the environments it was taken across, so nothing
    can live on it. They do not claim otherwise; they offer it as a drug-target
    list. It is recorded here because the smallest number in a table is the one
    that gets quoted, which is the same error this module already had to fix.
    """
    shortfall = ESSENTIAL_IN_RICH - CORE_ESSENTIAL_ALL_CONDITIONS
    return CORE_ESSENTIAL_ALL_CONDITIONS, shortfall


def floor_for_a_cell_that_feeds_itself():
    """No such figure. Stated as None rather than estimated.

    Every biosynthetic pathway syn3.0 lacks is one the medium carries for it, so
    a cell making its own small molecules needs more genes by an amount nothing
    read here measures. This package does not invent the difference.
    """
    return None, ('the medium supplies ' + ', '.join(SUPPLIED_BY_THE_MEDIUM) +
                  '; no count exists for a Mycoplasma that makes them itself. In the one '
                  'organism where the comparison was run, B. cenocepacia, a defined medium '
                  f'needed {MINIMAL_MEDIUM_SPECIFIC} genes more than broth, but that figure '
                  'belongs to that organism and is not transferable to this one')


def what_the_medium_supplies():
    """The small molecules syn3.0 does not make for itself."""
    return SUPPLIED_BY_THE_MEDIUM


def authors_own_description():
    """Hutchison et al. on what their own 473 figure is."""
    return AUTHORS_OWN_HEDGE


def essentiality_is_environment_indexed():
    """Whether a gene can be called essential without naming an environment."""
    return False, CONDITIONAL_DISPENSABILITY


def engineered_floor_against_inferred_ancestor():
    """The engineered compromise beside the model inference, as a ratio.

    Not a correction factor. One is a genome cut down by engineers and scored in
    a flask; the other is a model estimate for a cell nobody has seen. The ratio
    is reported because the smaller number is the one that gets quoted.
    """
    engineered, _ = smallest_measured_floor()
    inferred = max(cell.proteins for cell in inferred_rather_than_measured())
    return inferred / engineered


def stages(parts, per_step):
    """ :return: Fewest separately useful stages for that many parts, or None. """
    return machine.fewest_steps(parts, per_step)


def years_per_stage(parts, per_step, window_years):
    """ :return: Years available per stage if stages follow one another. """
    count = stages(parts, per_step)
    return None if count is None else window_years / count


def _print_environment_effect():
    """The Burkholderia comparison, kept out of main to hold its local count down."""
    rich, minimal, extra = environment_effect_measured()
    print('Measured in B. cenocepacia, one organism, one method, two media:')
    print(f'  {rich} genes in broth, {minimal} in a defined medium, a factor of '
          f'{environment_effect_ratio():.2f}')
    print(f'  {extra} of them needed only in the defined medium, mostly '
          f'{", ".join(what_the_extra_genes_do())} biosynthesis')
    core, shortfall = the_intersection_is_not_a_viable_genome()
    print(f'  their core essential set is {core}, which is {shortfall} short of broth alone')
    print('  so the intersection describes no organism that lives (MINE, not theirs)')


def main():
    """ Prints the census and the conditional stage count. """
    limit = threshold.jump_limit(threshold.CELLS_EVER[1])
    per_step = [machine.simultaneous_parts(limit, bits) for _, bits in machine.PART_BITS]
    span = (window.MOON_FORMING_IMPACT - window.UNIVERSAL_ANCESTOR) * 1e9
    print('Parts of a dividing cell, and the stages needed IF selection already works')
    print(f'(parts per step under each rarity estimate: {per_step})')
    print()
    print(f'{"cell":42} proteins  unknown  stages at {per_step[0]}/step  at {per_step[1]}/step')
    for cell in load():
        unknown = '' if cell.unknown is None else str(cell.unknown)
        print(f'{cell.name:42} {cell.proteins:8d}  {unknown:>7}  '
              f'{stages(cell.proteins, per_step[0]):16d}  {stages(cell.proteins, per_step[1]):9d}')
        print(f'{"":42} measured in: {cell.environment}')
    print()
    print(f'Normal division alone: {DIVISION_GENES_REQUIRED_TOGETHER} genes required together, '
          f'{DIVISION_GENES_OF_KNOWN_FUNCTION} of known function.')
    print(f'That is {math.ceil(DIVISION_GENES_REQUIRED_TOGETHER / per_step[0])} steps at '
          f'{per_step[0]} parts a step; the cell without them still divides, irregularly.')
    print()
    smallest, condition = smallest_measured_floor()
    print(f'Smallest engineered count: {smallest} proteins, and it holds only under')
    print(f'  {condition}.')
    print(f'Its authors call 473 genes {authors_own_description()}.')
    _, missing = floor_for_a_cell_that_feeds_itself()
    print(f'Floor for a cell that feeds itself: none. {missing}.')
    _print_environment_effect()
    print(f'Engineered floor against the inferred ancestor: a factor of '
          f'{engineered_floor_against_inferred_ancestor():.1f}, and the smaller one is quoted.')
    print()
    print(f'Time before the universal ancestor: at most {span / 1e9:.2f} billion years.')
    print(f'For the smallest count here ({smallest}) at {per_step[0]} parts a step, one after '
          f'another: {years_per_stage(smallest, per_step[0], span) / 1e6:.1f} million years '
          'a stage.')
    print('Stages need not be one after another, so this is not a limit; it is the')
    print('average pace a strictly serial account would have to keep.')
    print()
    print('No limit in bits is given for this stage: before cells there is no count of')
    print('trials to take a logarithm of.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
