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

Cell = collections.namedtuple('Cell', 'name what proteins unknown source read')


def load(path=DATA):
    """ :return: List of Cell from the census. """
    with open(path, encoding='utf-8') as handle:
        return [Cell(row['cell'], row['what_it_is'], int(row['proteins']),
                     int(row['unknown_function']) if row['unknown_function'] else None,
                     row['source'], row['read']) for row in csv.DictReader(handle)]


def stages(parts, per_step):
    """ :return: Fewest separately useful stages for that many parts, or None. """
    return machine.fewest_steps(parts, per_step)


def years_per_stage(parts, per_step, window_years):
    """ :return: Years available per stage if stages follow one another. """
    count = stages(parts, per_step)
    return None if count is None else window_years / count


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
    print()
    print(f'Normal division alone: {DIVISION_GENES_REQUIRED_TOGETHER} genes required together, '
          f'{DIVISION_GENES_OF_KNOWN_FUNCTION} of known function.')
    print(f'That is {math.ceil(DIVISION_GENES_REQUIRED_TOGETHER / per_step[0])} steps at '
          f'{per_step[0]} parts a step; the cell without them still divides, irregularly.')
    print()
    smallest = min(cell.proteins for cell in load())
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
