""" flagellum.py - which flagellar parts have a relative with a job of its own?

machine.py shows that a machine of two dozen parts cannot arrive by blind trial
at once, on any published estimate of protein rarity, and that at most a few
parts can arrive together. An unguided origin therefore needs most parts to
have been reused from something that already existed and already did a job.
That is a claim about the particular machine, and it can be checked part by
part.

The checklist here is Table 1 of Pallen and Matzke (2006), "From The Origin of
Species to the origin of bacterial flagella", Nature Reviews Microbiology
4:784-790, transcribed to data/pallen_matzke_2006_table1.csv. The authors argue
for an evolutionary origin, so the table is the case as put by its proponents.
For each protein it gives whether it is indispensable and what it is related
to. Each indispensable protein is sorted here by the best relative listed:

  - OUTSIDE: related to a protein that does a different job outside the
    flagellum (for example the motor proteins and the Ton/Tol transporters).
    This is the kind of relative a reuse account needs.
  - OUTSIDE, WEAK: such a relative is listed, but the table marks it as not
    reaching significance by sequence and resting on "other structural or
    functional considerations".
  - INJECTION SYSTEM ONLY: the only relatives are in the type III injection
    system. In 2006 that system was offered as a relative of independent
    origin. Abby and Rocha (2012) found it descends from the flagellum, and
    Pallen has since written that he "was wrong on that one". A descendant
    cannot be the source of a part, so these count as having no outside
    relative.
  - FLAGELLAR ONLY: the only relatives are other flagellar proteins. This
    reduces the number of independent origins (several proteins from one
    ancestor) but does not supply the ancestor.
  - NONE: no relative listed.

FAMILIES groups the flagellar-only and each-other relatives, so the number of
independent origins without an outside relative can be counted.

Later reports. data/flagellum_later_reports.csv lists relatives reported since
2006 for indispensable parts: a magnesium transporter for FliG, the sporulation
channel for FliF and FlhB, and adhesin-like regions for the rod and hook
family. The sporulation paper (Meisner et al. 2008) has been read: the FliF
match was found only by a remote-homology search, covers one domain (78
residues at 23% identity), and the FlhB match is stated without numbers from
unpublished data; the paper says nothing on which system came first. It also
notes two sporulation proteins resemble FliP and FliQ in size and membrane
topology only, which is not counted here. The FliG and rod-and-hook reports
were seen only in search summaries. All are counted as weak. The tally is
printed both ways: the 2006 table alone, and with every later report accepted
at face value.

One later source confirms the gap directly. Abby and Rocha (2012): "of the
T3SS proteins with clear homologs between flagella and NF-T3SSs, only the
ATPase also has homologs in other cell machineries with significant sequence
similarity".

Limits, stated: "no relative known" is not "no relative exists". A relative
shows common ancestry, not that the steps from the relative's job to the
flagellar job were each useful. The later-reports list comes from two searches
and is not a complete survey.
"""

import collections
import csv
import os
import sys

from bitrate import machine, threshold

DATA = os.path.join(os.path.dirname(__file__), 'data', 'pallen_matzke_2006_table1.csv')
LATER = os.path.join(os.path.dirname(__file__), 'data', 'flagellum_later_reports.csv')
CLASSES = ('outside', 'outside, weak', 'injection system only', 'flagellar only', 'none')

Part = collections.namedtuple('Part', 'name indispensable outside injection flagellar weak')


def _names(cell):
    """ :return: Tuple of the names in a semicolon-separated cell. """
    return tuple(name for name in cell.split(';') if name)


def load(path=DATA):
    """ :return: List of Part, one per protein in the table. """
    with open(path, encoding='utf-8') as handle:
        return [Part(row['protein'], row['indispensable'] == 'yes', _names(row['outside']),
                     _names(row['injection_system']), _names(row['flagellar']),
                     _names(row['weak'])) for row in csv.DictReader(handle)]


def with_later_reports(parts, path=LATER):
    """ :return: The parts with later-reported relatives added, all as weak. """
    with open(path, encoding='utf-8') as handle:
        later = {row['protein']: _names(row['relative']) for row in csv.DictReader(handle)}
    updated = []
    for part in parts:
        extra = tuple(name for name in later.get(part.name, ()) if name not in part.outside)
        updated.append(part._replace(outside=part.outside + extra, weak=part.weak + extra))
    return updated


def classify(part):
    """ :return: The class of a part by the best relative the table lists. """
    if part.outside:
        strong = [name for name in part.outside if name not in part.weak]
        return 'outside' if strong else 'outside, weak'
    if part.injection:
        return 'injection system only'
    if part.flagellar:
        return 'flagellar only'
    return 'none'


def tally(parts):
    """ :return: Dict from class to the names of the indispensable parts in it. """
    result = {name: [] for name in CLASSES}
    for part in parts:
        if part.indispensable:
            result[classify(part)].append(part.name)
    return result


def families(parts):
    """ :return: List of sets of indispensable parts with no outside relative,

    grouped so that parts related to one another share a set. Each set is one
    independent origin that the table leaves without a source.
    """
    names = [part.name for part in parts
             if part.indispensable and not classify(part).startswith('outside')]
    groups = {name: {name} for name in names}
    for part in parts:
        if part.name in groups:
            for other in part.flagellar:
                if other in groups and groups[other] is not groups[part.name]:
                    merged = groups[part.name] | groups[other]
                    for member in merged:
                        groups[member] = merged
    unique = []
    for group in groups.values():
        if group not in unique:
            unique.append(group)
    return unique


def _report(title, parts):
    """ Prints the tally and families for one version of the table. """
    classes = tally(parts)
    print(title)
    for name in CLASSES:
        print(f'  {name:22} {len(classes[name]):2d}  {" ".join(classes[name])}')
    origins = families(parts)
    print(f'  No outside relative: {sum(len(group) for group in origins)} parts '
          f'in {len(origins)} families:')
    for group in sorted(origins, key=lambda g: (-len(g), sorted(g))):
        print(f'    {" ".join(sorted(group))}')
    print()
    return origins


def main():
    """ Prints the checklist both ways and what it means for machine.py. """
    parts = load()
    needed = sum(part.indispensable for part in parts)
    print(f'Pallen and Matzke (2006), Table 1: {len(parts)} flagellar proteins, '
          f'{needed} marked indispensable.')
    print()
    strict = _report('The 2006 table alone:', parts)
    generous = _report('With every later-reported relative accepted (all weak):',
                       with_later_reports(parts))
    limit = threshold.jump_limit(threshold.CELLS_EVER[1])
    together = machine.simultaneous_parts(limit, machine.PART_BITS[0][1])
    print(f'machine.py: at most {together} new parts can arrive together under the most')
    print(f'generous rarity estimate. {len(generous)} to {len(strict)} independent origins '
          'without a known source')
    print(f'would need at least {machine.fewest_steps(len(generous), together)} to '
          f'{machine.fewest_steps(len(strict), together)} separately useful stages, or '
          'relatives not yet')
    print('found. Under the mutate-and-extrapolate estimates no new part fits at')
    print('all, and each of these origins is unexplained.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
