""" contactgraph.py - are real machines chains or cliques? Rules first, again.

fverdict.py closed the f line with one surviving result: the advantage of
building parts separately falls monotonically with part count. But the SIZE of
that fall depends on how many interfaces each part has, and every figure so far
came from two idealisations - a chain, where each part touches two neighbours,
and a clique, where every part touches every other. No real machine's contact
graph has been used anywhere in this project. fverdict.py says so in code.

This module closes that gap. AS BEFORE, EVERYTHING BELOW IS COMMITTED BEFORE
ANY STRUCTURE IS OPENED, with RESULTS empty. The discipline has now caught
three errors in this line of work, two of which would have favoured the
position the project argues against, so it is kept.

================================================================================
1. HOW MACHINES ARE SELECTED
================================================================================

Hand-picking machines would decide the answer. Two populations are therefore
defined, kept separate, and never pooled.

  POPULATION A, RULE-BASED AND PRIMARY. Every PDB entry meeting all of:
    - deposited as a protein-containing assembly with >= 3 distinct polymer
      entities, so there is a graph to measure at all;
    - experimental structure, resolution <= 3.5 Angstrom, to keep contacts
      meaningful;
    - the first biological assembly as deposited, not the crystal unit cell,
      since lattice contacts are not machine contacts;
    - coordinates publicly downloadable without any gate.
  Stratified by distinct-entity count into bins 3-5, 6-10, 11-20, 21-50 and
  over 50, sampling a fixed number per bin by a deterministic rule - lowest PDB
  id first within each bin - so the choice cannot drift with the result.

  POPULATION B, DECLARED HAND-PICKED, REPORTED SEPARATELY AND LABELLED. A short
  list of canonical machines named in advance here: bacterial flagellar motor,
  ATP synthase, ribosome, proteasome, RNA polymerase. These are the machines
  the objection is actually about. They are editorially chosen, which is a
  defect, and the defect is declared rather than hidden. They are NEVER pooled
  with population A and no combined statistic is reported.

  A KNOWN LIMIT OF BOTH, STATED NOW: population A is multi-subunit protein
  COMPLEXES, which is broader than MACHINES. A complex is not necessarily a
  machine. So population A is a superset of the thing in dispute, and if the
  two populations disagree, population B is the one that bears on the argument
  and population A is the one with an honest selection rule. That tension
  cannot be resolved by choosing a favourite after the fact.

================================================================================
2. WHAT COUNTS AS A CONTACT
================================================================================

Two parts are in contact when any heavy atom of one lies within d Angstrom of
any heavy atom of the other, AND at least m such atom pairs exist, so that a
single incidental brush does not create an edge.

  d swept over 4.0, 4.5, 5.0, 6.0, 8.0 Angstrom.
  m swept over 1, 5, 20 atom pairs.

Every reported number carries the (d, m) it came from, and the full sweep is
reported, never one cell of it. Hydrogens are ignored because many structures
do not have them.

================================================================================
3. WHAT COUNTS AS ONE PART
================================================================================

This is the choice most likely to decide the answer, since a symmetric ring of
thirty-four identical subunits would otherwise dominate everything.

  BY ENTITY, PRIMARY. Distinct polymer sequences. A homo-34-mer ring is ONE
  part. Chosen as primary because the objection is about SPECIFICATION: all
  thirty-four copies share one sequence, so the search has to find it once.
  For a specification argument, the entity is the unit.

  BY CHAIN, REPORTED AS A BOUND. Every deposited copy is its own part, so the
  ring is thirty-four parts. This is the right unit for an ASSEMBLY argument
  rather than a specification one.

Both are reported for every structure. Where they disagree the disagreement is
the finding, and the entity count is used for any statement about search cost.

================================================================================
4. WHAT WOULD COUNT FOR EACH SIDE
================================================================================

Not chain versus clique - real machines will fall between, and a verdict phrased
as a choice between two idealisations could be made to come out either way. The
discriminating quantity is HOW CONTACTS PER PART CHANGE WITH PART COUNT.

Fit mean degree k against part count n as k ~ n**beta over the stratified bins.

  beta < 0.2   sparse: each part touches a roughly constant number of others
               however large the machine. Interfaces grow about linearly with
               parts, the modular advantage declines slowly, and the clique
               reading does not apply to real machines.
               >>> COUNTS AGAINST THE USER.

  beta > 0.5   densifying: bigger machines have proportionally more contacts
               per part. Interfaces grow faster than parts and the advantage
               collapses, as the clique case suggested.
               >>> COUNTS FOR THE USER.

  0.2 to 0.5   intermediate, and it must be reported as intermediate rather
               than rounded toward either side. If it lands here the honest
               statement is that real machines are neither idealisation and the
               modular advantage falls at a rate between the two, which helps
               neither argument much.

Absolute mean degree is reported alongside beta, because a constant k of 2 and
a constant k of 12 are both beta ~ 0 and mean very different things.

================================================================================
5. THE NULL
================================================================================

The last statistic this project invented manufactured 72% of its own value, so
a null is registered in advance this time rather than added afterwards.

  THE WORRY: contact number in three dimensions may be fixed by PACKING, not by
  function. Objects packed into a blob have a typical neighbour count set by
  geometry, roughly independent of how many there are. If so, a sparse constant
  mean degree is a fact about 3D space and says nothing about modularity.

  THE NULL: for each structure, generate random packings of the same number of
  parts with the same size distribution in a volume matched to the real
  assembly, and compute mean degree at the same (d, m). Compare observed to
  null across the same bins and the same sweep.

  WHAT IT WOULD MEAN. If observed mean degree is indistinguishable from the
  packing null at every part count, THE CONTACT GRAPH CARRIES NO INFORMATION
  about functional organisation, the chain-versus-clique question cannot be
  settled this way at all, and this module reports that as its result rather
  than reporting beta as though it meant something. That outcome is registered
  now as a real possibility, not as a failure mode to be explained away.

================================================================================
6. WHAT THIS CANNOT DO, REGISTERED IN ADVANCE
================================================================================

  - A contact is not a force transmission. Nothing here measures whether a
    joint bears load, holds a register, or moves. The mechanical-fit limit that
    has survived every module in this line survives this one too.
  - A solved structure is a machine that already works. Nothing here says
    anything about the order it was assembled in or whether intermediates were
    selectable, which is the other limit that has never been escaped.
  - Resolution and deposition practice vary, and a contact at 3.5 Angstrom is
    less certain than one at 1.5.

Level 1 of 6 (scale.py). Run: python3 -m bitrate.contactgraph
"""

import collections
import sys

RULES_FROZEN_ON = '2026-12-29'
STRUCTURES_SEEN_BEFORE_RULES = False

MIN_ENTITIES = 3
MAX_RESOLUTION = 3.5
BINS = ((3, 5), (6, 10), (11, 20), (21, 50), (51, 10 ** 6))
PER_BIN = 6
BIN_ORDER_RULE = 'lowest PDB id first within each bin'

DISTANCE_SWEEP = (4.0, 4.5, 5.0, 6.0, 8.0)
MIN_ATOM_PAIRS_SWEEP = (1, 5, 20)
PRIMARY_DISTANCE = 5.0
PRIMARY_MIN_PAIRS = 5

BY_ENTITY = 'entity'
BY_CHAIN = 'chain'
PRIMARY_UNIT = BY_ENTITY

BETA_SPARSE_BELOW = 0.2
BETA_DENSE_ABOVE = 0.5

CANONICAL_MACHINES = ('bacterial flagellar motor', 'ATP synthase', 'ribosome',
                      'proteasome', 'RNA polymerase')
POPULATION_B_IS_HAND_PICKED = True
POPULATIONS_MAY_NOT_BE_POOLED = True

MEASURES_FORCE_TRANSMISSION = False
MEASURES_ASSEMBLY_ORDER = False

DOWNLOAD_CAP_MB = 500

Structure = collections.namedtuple(
    'Structure', 'pdb_id name population entities chains resolution '
                 'edges_entity edges_chain degree_entity degree_chain note')

# Filled in by a LATER commit. Empty here on purpose.
RESULTS = ()
NULL_RESULTS = ()
BETA_FITTED = None
CONTACT_GRAPH_IS_INFORMATIVE = None


def bin_for(entities):
    """ :return: The stratification bin an entity count falls in, or None. """
    for low, high in BINS:
        if low <= entities <= high:
            return (low, high)
    return None


def qualifies(entities, resolution, is_experimental, downloadable):
    """ :return: True if a PDB entry meets the frozen population-A rule. """
    return bool(is_experimental and downloadable
                and entities >= MIN_ENTITIES
                and resolution is not None
                and resolution <= MAX_RESOLUTION)


def mean_degree(edges, parts):
    """ :return: Average contacts per part, counting each edge at both ends. """
    if parts <= 0:
        raise ValueError('no parts')
    return 2.0 * edges / parts


def chain_degree(parts):
    """ :return: Mean degree of a chain of this many parts, for comparison. """
    return mean_degree(max(parts - 1, 0), parts) if parts else 0.0


def clique_degree(parts):
    """ :return: Mean degree of a clique of this many parts, for comparison. """
    return float(parts - 1) if parts else 0.0


def verdict_for_beta(beta):
    """ :return: Which side a fitted exponent counts for, by the frozen bands. """
    if beta is None:
        return 'not fitted'
    if beta < BETA_SPARSE_BELOW:
        return 'sparse: counts AGAINST the user'
    if beta > BETA_DENSE_ABOVE:
        return 'densifying: counts FOR the user'
    return 'intermediate: helps neither argument much'


def what_this_cannot_do():
    """ :return: The limits, registered before any structure was opened. """
    return (
        'A CONTACT IS NOT A FORCE TRANSMISSION. Nothing here measures whether '
        'a joint bears load, holds a register or moves. The mechanical-fit '
        'limit survives this module as it survived every earlier one.',
        'A SOLVED STRUCTURE IS A MACHINE THAT ALREADY WORKS. Nothing here '
        'speaks to the order it was assembled in or whether any intermediate '
        'was selectable, which is the other limit never escaped.',
        'POPULATION A IS COMPLEXES, NOT MACHINES. The rule-based population is '
        'a superset of the thing in dispute. Population B is the machines and '
        'is hand-picked, which is a defect. The two may not be pooled and a '
        'favourite may not be chosen after the fact.',
        'RESOLUTION AND DEPOSITION PRACTICE VARY. A contact at 3.5 Angstrom is '
        'less certain than one at 1.5, and deposited assemblies are a judgement '
        'by the depositor.',
        'THE PACKING NULL MAY SWALLOW THE WHOLE RESULT, and that outcome is '
        'registered in advance as a real possibility rather than a failure to '
        'be explained away.',
    )


def main():
    """ Print the frozen rules, and results once they exist. """
    print('Contact graphs of real machines. Rules frozen '
          f'{RULES_FROZEN_ON}, before any structure was opened.')
    print()
    if not RESULTS:
        print('  RESULTS is empty. This commit holds the rules only.')
        print()
        print(f'  population A: >= {MIN_ENTITIES} entities, resolution <= '
              f'{MAX_RESOLUTION} A, first biological assembly,')
        print(f'                {PER_BIN} per bin, {BIN_ORDER_RULE}')
        print(f'  bins:         {BINS}')
        print(f'  population B: {len(CANONICAL_MACHINES)} canonical machines, '
              f'HAND-PICKED, reported separately')
        print(f'  contact:      within d of {DISTANCE_SWEEP} A, '
              f'>= m of {MIN_ATOM_PAIRS_SWEEP} atom pairs')
        print(f'  primary cell: d = {PRIMARY_DISTANCE} A, m = {PRIMARY_MIN_PAIRS}')
        print(f'  unit:         {PRIMARY_UNIT} primary, {BY_CHAIN} as a bound')
        print(f'  verdict:      beta < {BETA_SPARSE_BELOW} against the user, '
              f'beta > {BETA_DENSE_ABOVE} for, between is intermediate')
        print('  null:         random packings, same part count and size')
        print('                distribution, same volume, same (d, m)')
        print()
        for index, item in enumerate(what_this_cannot_do(), 1):
            print(f'  {index}. {item}')
        return 0
    return 0


if __name__ == '__main__':
    sys.exit(main())
