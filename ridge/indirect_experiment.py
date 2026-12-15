""" indirect_experiment.py - do detours open the valleys that block direct paths?

The earlier analyses (gb1_experiment, trpb_experiment, and kaxis/biology.py on
top of them) reported that the share of fitter variants reachable without losing
fitness falls as more sites must change together. They counted direct paths
only. This reruns the same targets with indirect paths allowed, under both step
rules in indirect.py, so the three figures sit side by side on identical targets.

It also asks the origin-of-new-function question on the ancestral steroid
receptor: is there a path from the ancestral helix to the new function (SRE)
along which the receptor is never dead, that is, active on the old element or
the new one at every step?

Run: python -m ridge.indirect_experiment
"""

import os
import sys

from ridge import gb1, indirect, paths, steroid, trpb

_DATA = os.path.join(os.path.dirname(__file__), 'data')
GB1_DATA = os.path.join(_DATA, 'gb1_wu2016_landscape.csv')
TRPB_DATA = os.path.join(_DATA, 'johnston2024_trpb_landscape.csv')
STEROID_DATA = os.path.join(_DATA, 'herrera2025_ancSR1_RH.csv.gz')
DISTANCES = (1, 2, 3, 4)


def by_distance(land):
    """ Counts, per distance from the wild type, how fitter variants are reached.

    Targets are every measured variant fitter than the wild type. "direct" is
    counted only where all intermediates are measured (as four_site does), so it
    has its own denominator.
    :return: Dict from distance to a dict of counts
    """
    wild = land.wild_type
    baseline = land.fitness(wild)
    any_step = indirect.reachable(land.values, wild)
    one_letter = indirect.reachable(land.values, wild, moves=indirect.SINGLE_NUCLEOTIDE)
    rows = {distance: {'targets': 0, 'any': 0, 'nucleotide': 0,
                       'direct_targets': 0, 'direct': 0, 'direct_one_letter': 0,
                       'direct_any': 0, 'direct_nucleotide': 0}
            for distance in DISTANCES}
    for variant, score in land.values.items():
        distance = gb1.static_hamming(wild, variant)
        if distance not in rows or score <= baseline:
            continue
        row = rows[distance]
        row['targets'] += 1
        row['any'] += variant in any_step
        row['nucleotide'] += variant in one_letter
        if land.is_complete_cube(wild, variant):
            fitness, k = land.pair_fitness(wild, variant)
            row['direct_targets'] += 1
            crossable = paths.min_valley_depth(fitness, k) == 0
            row['direct'] += crossable
            row['direct_one_letter'] += crossable and _one_letter_apart(wild, variant)
            row['direct_any'] += variant in any_step
            row['direct_nucleotide'] += variant in one_letter
    return rows


def _one_letter_apart(start, target):
    """ :return: Whether every differing site is a single-DNA-letter change. """
    return all(a == b or b in indirect.SINGLE_NUCLEOTIDE[a]
               for a, b in zip(start, target))


def global_peak(land):
    """ :return: Dict describing how the fittest variant is reached from wild type. """
    peak = max(land.values, key=land.values.get)
    any_step = indirect.reachable(land.values, land.wild_type)
    one_letter = indirect.reachable(land.values, land.wild_type,
                                    moves=indirect.SINGLE_NUCLEOTIDE)
    strict = indirect.reachable(land.values, land.wild_type, strict=True)
    return {
        'peak': peak,
        'distance': gb1.static_hamming(land.wild_type, peak),
        'any_steps': any_step.get(peak),
        'nucleotide_steps': one_letter.get(peak),
        'strict_steps': strict.get(peak),
    }


def steroid_new_function():
    """ :return: Dict on reaching the new SRE function without ever being dead. """
    data = steroid.load_ancsr1(STEROID_DATA)
    alive = data.ere_active | data.sre_active
    result = {'sre_active': len(data.sre_active), 'ere_active': len(data.ere_active),
              'both': len(data.ere_active & data.sre_active)}
    for name, moves in (('any', indirect.ANY_AMINO_ACID),
                        ('nucleotide', indirect.SINGLE_NUCLEOTIDE)):
        steps = indirect.reachable(data.sre.values, data.ancestral_rh,
                                   moves=moves, allowed=alive)
        found = [steps[helix] for helix in data.sre_active if helix in steps]
        result[name + '_reached'] = len(found)
        result[name + '_shortest'] = min(found) if found else None
    return result


def _print_landscape(title, land):
    """ Prints one landscape's direct-versus-indirect table. """
    print(title)
    print('  Same targets (all intermediates measured). Share reachable from the')
    print('  wild type without losing fitness, by step rule and path rule:')
    print('                   any amino acid per step     one DNA letter per step')
    print('  sites  targets   direct    with detours      direct    with detours')
    rows = by_distance(land)
    for distance in DISTANCES[1:]:
        row = rows[distance]
        total = row['direct_targets']
        print(f'  {distance:5d}  {total:7d}   {row["direct"] / total:6.0%}'
              f'   {row["direct_any"] / total:13.0%}'
              f'   {row["direct_one_letter"] / total:9.0%}'
              f'   {row["direct_nucleotide"] / total:13.0%}')
    print('  All fitter variants, including those with unmeasured intermediates:')
    for distance in DISTANCES:
        row = rows[distance]
        total = row['targets']
        print(f'  {distance:5d}  {total:7d}   {"":6}   {row["any"] / total:13.0%}'
              f'   {"":9}   {row["nucleotide"] / total:13.0%}')
    peak = global_peak(land)
    print(f'  Global peak {peak["peak"]}, {peak["distance"]} sites from wild type'
          f' {land.wild_type}. Fewest steps to reach it without losing fitness:')
    print(f'    any amino acid {peak["any_steps"]}, one DNA letter'
          f' {peak["nucleotide_steps"]}, strictly uphill {peak["strict_steps"]}'
          '   (None = unreachable)')
    print()


def main():
    """ Prints the comparison. """
    _print_landscape('GB1 binding (Wu et al. 2016):', gb1.load_gb1_landscape(GB1_DATA))
    _print_landscape('TrpB catalysis (Johnston et al. 2024):',
                     trpb.load_trpb_landscape(TRPB_DATA))
    new = steroid_new_function()
    print('Ancestral steroid receptor, origin of the new SRE function')
    print('(Herrera-Alvarez et al. 2025):')
    print(f'  {new["ere_active"]} helices work on the old element, {new["sre_active"]}'
          f' on the new one, {new["both"]} on both.')
    print('  New-function helices reachable from the ancestor with the receptor')
    print('  working on one element or the other at every step:')
    print(f'    any amino acid: {new["any_reached"]} of {new["sre_active"]},'
          f' shortest path {new["any_shortest"]} steps')
    print(f'    one DNA letter: {new["nucleotide_reached"]} of {new["sre_active"]},'
          f' shortest path {new["nucleotide_shortest"]} steps')
    return 0


if __name__ == '__main__':
    sys.exit(main())
