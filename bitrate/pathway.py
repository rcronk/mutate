""" pathway.py - scoring a proposed stepwise origin of the flagellum.

flagellum.py counts parts with no known source. The answer usually given is
that the parts did not need to arrive together, because the machine was built
in stages that were each useful. The fullest such proposal found is Matzke
(2003), "Evolution in (Brownian) space: a model for the origin of the bacterial
flagellum", a web essay (talkdesign.org) by one of the authors of the 2006
table. It is not a peer-reviewed paper; its author's 2006 update calls it "a
first attempt" by "a dedicated enthusiast rather than a professional", and says
he "would still agree with about 90%" of it.

The six stages are transcribed to data/matzke_2003_stages.csv from the essay's
text (its tables and figures are images and were not read). Each stage is
scored here against the 2006 table, which the essay's own update says
"supercedes" its homology claims:

  - PARTS: the indispensable proteins the essay assigns to the stage.
  - SOURCED: how many of those have a clear relative with its own job outside
    the flagellum, and how many a weak one.
  - PRECEDENT: whether the stage's standalone function rests on a claimed
    relative (homology) or on a different system that does a similar job
    (analogy). An analogy shows the job is useful to some bacterium. It is not
    evidence that this stage existed.

What the scoring cannot show. A stage with unsourced parts is unexplained, not
impossible. The essay makes predictions, some since met (FliH and the ATP
synthase stalk) and some withdrawn by its author (FliJ, FliO, FliP). Its
assumption that the injection system descends from the flagellum was later
supported (Abby and Rocha 2012), which removes the injection-system pilus as an
independent precedent for stage 4. No stage has direct evidence, such as an
organism carrying the intermediate; the essay states that the absence of a
free-standing export-system relative "is a valid point against the present
model".
"""

import collections
import csv
import os
import sys

from bitrate import flagellum, machine, threshold

DATA = os.path.join(os.path.dirname(__file__), 'data', 'matzke_2003_stages.csv')

Stage = collections.namedtuple('Stage', 'number name proteins function precedent kind caveat')
Score = collections.namedtuple('Score', 'stage parts clear weak unsourced')


def load(path=DATA):
    """ :return: List of Stage in the order the essay gives them. """
    with open(path, encoding='utf-8') as handle:
        return [Stage(int(row['stage']), row['name'],
                      tuple(name for name in row['proteins'].split(';') if name),
                      row['own_function'], row['precedent'], row['precedent_kind'],
                      row['author_caveat']) for row in csv.DictReader(handle)]


def score(stage, parts):
    """ :return: Score of one stage against a list of flagellum.Part. """
    table = {part.name: part for part in parts if part.indispensable}
    named = [table[name] for name in stage.proteins if name in table]
    classes = [flagellum.classify(part) for part in named]
    clear = classes.count('outside')
    weak = classes.count('outside, weak')
    return Score(stage, len(named), clear, weak, len(named) - clear - weak)


def unassigned(stages, parts):
    """ :return: Names of indispensable parts that no stage mentions. """
    placed = {name for stage in stages for name in stage.proteins}
    return [part.name for part in parts if part.indispensable and part.name not in placed]


def new_families(stage, parts):
    """ :return: Number of independent unsourced origins a stage needs. """
    wanted = set(stage.proteins)
    return sum(1 for family in flagellum.families(parts) if family & wanted)


def main():
    """ Prints each stage with its score. """
    stages = load()
    parts = flagellum.load()
    limit = threshold.jump_limit(threshold.CELLS_EVER[1])
    together = machine.simultaneous_parts(limit, machine.PART_BITS[0][1])
    print('Matzke (2003) stages scored against Pallen and Matzke (2006), Table 1')
    print()
    print('stage                     parts  clear  weak  unsourced  families  precedent')
    for stage in stages:
        result = score(stage, parts)
        origins = new_families(stage, parts)
        flag = '  over the limit' if origins > together else ''
        print(f'{stage.number} {stage.name:23} {result.parts:5d}  {result.clear:5d}  '
              f'{result.weak:4d}  {result.unsourced:9d}  {origins:8d}  {stage.kind}{flag}')
    print()
    print('parts: indispensable proteins assigned. clear / weak: with a relative outside')
    print('the flagellum. families: independent origins among the unsourced parts.')
    print(f'"over the limit": more than the {together} new parts that can arrive together')
    print('under the most generous rarity estimate (machine.py).')
    print()
    print('Indispensable parts not assigned to any stage in the text read: '
          + ' '.join(unassigned(stages, parts)))
    print()
    for stage in stages:
        print(f'{stage.number}. {stage.name}: {stage.function}. Precedent: {stage.precedent} '
              f'({stage.kind}).')
        print(f'   Caveat: {stage.caveat}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
