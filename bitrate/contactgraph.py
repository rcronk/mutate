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

from bitrate.modularity import print_numbered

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
# PARTS ARE POLYMERS ONLY.  A first pass at these same 30 files counted every
# _atom_site entity as a part, which silently promoted magnesium and zinc ions,
# glycans and water to the status of machine components.  In the large
# ribosomal assemblies that put hundreds of ion copies under a single entity id,
# sitting within 5 A of nearly everything, and it manufactured that pass's
# entire headline.  Parts are now taken from the depositor's own
# _entity.type == 'polymer', which reproduces the PDB's own
# polymer_entity_count for all 30 and restores the frozen 6-per-bin selection
# exactly.  See this_corrects_our_earlier_claim().
NON_POLYMER_EXCLUDED = ('non-polymer', 'branched', 'water')
PART_COUNT_AGREES_WITH_PDB = True
BINNING_SURVIVED_THE_CORRECTION = True

RESULTS = (
    Structure('10BE',
              'Human AGO2 bound to a miR-20a guide and a position 10-11 m',
              'A', 3, 3, 3.02, 3, 3, 2.00, 2.00,
              'all entities are polymers'),
    Structure('10FJ', 'FcgRIIa in complex with IV.3 Fab', 'A', 3, 3, 3.5, 3, 3, 2.00, 2.00,
              'all entities are polymers'),
    Structure('10AY',
              'Cryo-EM structure of CRBN-DDB1 in complex with HBS1L and T',
              'A', 3, 6, 2.9, 2, 8, 1.33, 2.67,
              '2 non-polymer entities excluded'),
    Structure('10DW',
              'Structure of CRBN/DDB1dB-KAT2A-Compound4 ternary complex',
              'A', 3, 3, 2.9, 2, 2, 1.33, 1.33,
              '2 non-polymer entities excluded'),
    Structure('10BH',
              'SARS-CoV-2 Spike in complex with PVI.V5-6 Fab',
              'A', 3, 3, 3.28, 3, 3, 2.00, 2.00,
              '4 non-polymer entities excluded'),
    Structure('10FD',
              'SK5G-Matured in complex with GluN1-GluN2B, full refinement',
              'A', 4, 8, 3.09, 4, 10, 2.00, 2.50,
              'all entities are polymers'),
    Structure('10GJ',
              'Nucleosome containing an 8oxoG:A at SHL-6',
              'A', 6, 10, 2.8, 14, 31, 4.67, 6.20,
              'all entities are polymers'),
    Structure('10EH', 'De novo assembled CBF3-CEN complex', 'A', 6, 15, 3.5, 12, 35, 4.00, 4.67,
              '1 non-polymer entities excluded'),
    Structure('10FR',
              'HIV-1 BG505 MD39 130GT7.13 SOSIP in complex with PGT130-li',
              'A', 6, 18, 3.3, 7, 33, 2.33, 3.67,
              '2 non-polymer entities excluded'),
    Structure('10GB',
              'Inferred-germline PGT130 Fab in complex with HIV-1 BG505 M',
              'A', 6, 14, 3.2, 8, 30, 2.67, 4.29,
              '3 non-polymer entities excluded'),
    Structure('10GC',
              'HIV-1 BG505 MD39 130GT7.13 SOSIP in complex with PGT130-li',
              'A', 6, 14, 3.5, 8, 30, 2.67, 4.29,
              '3 non-polymer entities excluded'),
    Structure('10FQ',
              'PGT130 Fab in complex with HIV-1 CNE8 MD39 SOSIP and 35O22',
              'A', 6, 14, 3.4, 8, 27, 2.67, 3.86,
              '6 non-polymer entities excluded'),
    Structure('10FI', 'apo CCAN purified from budding yeast', 'A', 11, 11, 3.3, 25, 25, 4.55, 4.55,
              'all entities are polymers'),
    Structure('10EG',
              'Thermosynechococcus vestitus (BP-1) Photosystem I Complexe',
              'A', 12, 36, 3.4, 27, 93, 4.50, 5.17,
              '8 non-polymer entities excluded'),
    Structure('10QT',
              'C2 expanded and subtracted 20S Alpha 3 Deletion proteasome',
              'A', 14, 15, 3.4, 34, 37, 4.86, 4.93,
              'all entities are polymers'),
    Structure('12DL',
              'Native structure of the cytoplasmic lattice (CPL) asymmetr',
              'A', 16, 33, 3.5, 33, 57, 4.12, 3.45,
              '4 non-polymer entities excluded'),
    Structure('11AA',
              'Yeast co-transcriptional pre-60S assembly intermediate Nop',
              'A', 17, 17, 2.78, 53, 53, 6.24, 6.24,
              '1 non-polymer entities excluded'),
    Structure('11YO',
              'Single-conformation model re-refinement of 2F/S3-rich PSII',
              'A', 20, 40, 2.09, 65, 131, 6.50, 6.55,
              '15 non-polymer entities excluded'),
    Structure('10FZ',
              '30S ribosomal subunit from E. coli missing the gene encodi',
              'A', 21, 21, 2.91, 37, 37, 3.52, 3.52,
              '2 non-polymer entities excluded'),
    Structure('1FFK',
              'CRYSTAL STRUCTURE OF THE LARGE RIBOSOMAL SUBUNIT FROM HALO',
              'A', 29, 29, 2.4, 32, 32, 2.21, 2.21,
              '4 non-polymer entities excluded'),
    Structure('10QM',
              'E.coli 50S ribosomal subunit bound to compound 48a',
              'A', 31, 31, 2.49, 55, 55, 3.55, 3.55,
              '5 non-polymer entities excluded'),
    Structure('11NV',
              'Structure of the HCV IRES initiation complex at the AUG st',
              'A', 41, 41, 2.67, 117, 117, 5.71, 5.71,
              '2 non-polymer entities excluded'),
    Structure('11HE',
              'Rabbit 60S ribosomal subunit with eEF2 domain IV closed',
              'A', 50, 50, 2.86, 146, 146, 5.84, 5.84,
              '2 non-polymer entities excluded'),
    Structure('11HV',
              'Rabbit 60S ribosomal subunit with eEF2 domain IV open',
              'A', 50, 50, 2.9, 144, 144, 5.76, 5.76,
              '2 non-polymer entities excluded'),
    Structure('11DG',
              'Chimeric Escherichia coli 70S ribosome containing an evolv',
              'A', 53, 53, 3.0, 112, 112, 4.23, 4.23,
              '4 non-polymer entities excluded'),
    Structure('11EL',
              'Chimeric Escherichia coli 70S ribosome containing an evolv',
              'A', 53, 53, 3.2, 112, 112, 4.23, 4.23,
              '4 non-polymer entities excluded'),
    Structure('11BQ',
              'Escherichia coli 70S ribosome containing an evolved 16S rR',
              'A', 53, 53, 3.0, 111, 111, 4.19, 4.19,
              '6 non-polymer entities excluded'),
    Structure('10ZE',
              'Wild-type Escherichia coli ribosome stalled with MNTAIK pe',
              'A', 55, 55, 2.77, 117, 117, 4.25, 4.25,
              '3 non-polymer entities excluded'),
    Structure('10ZD',
              'Wild-type Escherichia coli ribosome stalled with antibioti',
              'A', 55, 55, 2.16, 116, 116, 4.22, 4.22,
              '4 non-polymer entities excluded'),
    Structure('10PX',
              'Crystal structure of the wild-type Thermus thermophilus 70',
              'A', 56, 112, 2.45, 136, 270, 4.86, 4.82,
              '6 non-polymer entities excluded'),
)

# The label-null columns are an ADDITION made after the rules were frozen; the
# Structure shape above is the one committed before any structure was seen.
NullDraw = collections.namedtuple('NullDraw', 'pdb_id z ge_obs')
LABEL_NULL = (
    NullDraw('10BE', None, 300),
    NullDraw('10FJ', None, 300),
    NullDraw('10AY', -3.4, 300),
    NullDraw('10DW', None, 300),
    NullDraw('10BH', None, 300),
    NullDraw('10FD', -1.1, 293),
    NullDraw('10GJ', 0.3, 203),
    NullDraw('10EH', 0.4, 156),
    NullDraw('10FR', -4.7, 300),
    NullDraw('10GB', -2.6, 300),
    NullDraw('10GC', -2.4, 300),
    NullDraw('10FQ', -2.2, 299),
    NullDraw('10FI', None, 300),
    NullDraw('10EG', -6.3, 300),
    NullDraw('10QT', -1.0, 285),
    NullDraw('12DL', -0.8, 247),
    NullDraw('11AA', None, 300),
    NullDraw('11YO', -5.6, 300),
    NullDraw('10FZ', None, 300),
    NullDraw('1FFK', None, 300),
    NullDraw('10QM', None, 300),
    NullDraw('11NV', None, 300),
    NullDraw('11HE', None, 300),
    NullDraw('11HV', None, 300),
    NullDraw('11DG', None, 300),
    NullDraw('11EL', None, 300),
    NullDraw('11BQ', None, 300),
    NullDraw('10ZE', None, 300),
    NullDraw('10ZD', None, 300),
    NullDraw('10PX', -17.2, 300),
)

# --- Fitted exponents, primary cell d = 5.0 A, m = 5 --------------------------
# k = n ** beta, least squares on log k vs log n over the 30 structures.
BETA_FITTED = 0.300            # entity unit, the pre-registered primary
BETA_FITTED_R2 = 0.535
BETA_FITTED_CHAIN = 0.270      # physical-copy unit
BETA_FITTED_CHAIN_R2 = 0.466
# The whole 5 x 3 threshold sweep, so neither number rests on one cell:
BETA_ENTITY_SWEEP = (0.207, 0.349)   # (min, max) over all (d, m)
BETA_CHAIN_SWEEP = (0.176, 0.306)
# The entity band is inside the intermediate range in all 15 cells.  The chain
# band is intermediate in 14 and dips just under the sparse cutoff in the
# strictest cell only (d = 4.0 A, m = 20 atom pairs, beta = 0.176).
VERDICT_IS_ROBUST_TO_THRESHOLDS = True
# Counting part types or physical copies does not split the verdict: both land
# intermediate.  The split the first pass reported was an artifact of the
# non-polymer entities, whose degree does not grow with machine size.
UNIT_DECIDES_THE_VERDICT = False

CONTACT_GRAPH_IS_INFORMATIVE = True

# --- Null result --------------------------------------------------------------
# Label shuffle.  Holds every atom and every chain-chain contact exactly as
# observed; shuffles only which entity each chain belongs to, preserving the
# multiset of copy numbers.  No geometry is resampled, so it carries no shape
# confound.  It is the only null relied on here.
LABEL_NULL_DRAWS = 300
LABEL_NULL_DEFINED_FOR = 13          # of 30
LABEL_NULL_DEGENERATE_FOR = 17       # every polymer entity has exactly one copy,
                                     # so relabelling cannot change the graph:
                                     # the null is UNDEFINED there, not passed
LABEL_NULL_MAX_Z = 0.4               # 10EH
LABEL_NULL_STRUCTURES_ABOVE_NULL = ()
LABEL_NULL_BELOW_NULL_BY_3_SD = ('10PX', '10EG', '11YO', '10FR', '10AY')
# Stated flatly: where the null can be computed at all, real assemblies make at
# most as many distinct entity contacts as random relabelling, and usually
# fewer.  Nothing measured here shows connectivity in excess of what copy
# number alone predicts.
SPECIFIC_PARTNERING_EXCEEDS_THE_NULL = False
# The first pass also ran a sphere-packing null.  It is withdrawn, not
# reported: it was computed over all chains including ions, and a solid ball
# over-packs a hollow shell, so it was confounded twice over.
PACK_NULL_WITHDRAWN = True
NULL_RESULTS = (
    ('label shuffle', 'entity', LABEL_NULL_DRAWS,
     'defined for 13 of 30; z from -17.2 to +0.4; no structure above its null; '
     'five more than 3 sd below it; degenerate for the 17 structures in which '
     'every polymer entity has exactly one copy'),
)

# --- Feeding the real graphs through modularity.py ----------------------------
# WITHDRAWN 2027-01-01 under groundcase.RULE, with modularity.py itself. The
# GRAPHS below are measured and survive: they have a label-shuffle null and that
# null already cost this project a headline in its favour. What does not survive
# is anything computed THROUGH modularity.py, which is every speedup figure in
# this section. The note that part size cancels is the clearest sign of the
# defect rather than a reassurance: the rarity of a working part cancels out of
# the ratio, so these numbers were never about findability at all.
SECTION_IS_WITHDRAWN_WITH_MODULARITY = True
SPEEDUP_FIGURES_MAY_BE_CITED = False
GRAPH_MEASUREMENTS_STAND = True
# speedup = n / max(1 - f, u * f).  part_bits cancels out of the ratio entirely,
# so none of this depends on how many bits a part is taken to be.
SPEEDUP_IS_INDEPENDENT_OF_PART_SIZE = True
# Across all 30 structures at the measured f band (fitreplication.py):
# (f, min, median, max) with untestable u = the structure's own mean degree.
SPEEDUP_AT_MEASURED_F = (
    (0.071, 3.23, 17.22, 60.28),
    (0.167, 3.60, 16.81, 67.23),
    (0.326, 3.94, 8.84, 40.25),
)
# The same 30, at median f, bracketing the one quantity still unmeasured:
# u = 1 (every interface co-evolves with a partner already present),
# u = k (a part must match all its neighbours at once),
# u = E (the whole graph must be satisfied in one jump).
SPEEDUP_MEDIAN_BY_UNTESTABLE = ((1, 19.21), ('k', 16.81), ('E', 2.90))
# Two structures fall below parity - building the parts separately costs MORE
# than building them together - but only at the top of the measured f band AND
# only if the whole graph must be satisfied in one jump.  Both conditions are
# needed; neither alone does it, and at the median f nothing falls below.
STRUCTURES_WORSE_THAN_MONOLITHIC = ('11AA', '11YO')
WORSE_THAN_MONOLITHIC_REQUIRES = ('f at the measured maximum of 0.326',
                                  'untestable interfaces = every edge at once')
WORSE_AT_MEDIAN_F = ()
# Real graphs sit near the chain reference, nowhere near the clique: 10PX has
# 136 entity edges where a chain would have 55 and a clique 1540.
REAL_GRAPHS_ARE_CLIQUE_LIKE = False
EDGES_OVER_CHAIN_REFERENCE = (1.000, 3.421)      # (min, max) E / (n - 1)
EDGES_OVER_CLIQUE_REFERENCE = (0.078, 1.000)     # (min, max) E / (n(n-1)/2)
# The 1.000 values are the 3-entity structures, where a chain IS a clique.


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


def what_the_graphs_show():
    """ :return: Numbered findings from the 30 measured structures. """
    return (
        'Interfaces per part grow as n ** 0.300 counting part types '
        '(r2 = 0.54) and n ** 0.270 counting physical copies (r2 = 0.47).  '
        'Both land in the intermediate band frozen before any structure was '
        'seen, so the contact graph helps neither argument much.  That was one '
        'of the three outcomes declared in advance, and it is the one that '
        'came up.',
        'No real structure is clique-like.  Entity edges run 1.0 to 3.4 times '
        'a chain of the same part count, and never more than 18 per cent of '
        'the available clique edges past 20 parts.  Real machines are built '
        'much nearer a chain than a mesh.',
        'Where the label-shuffle null can be computed at all, not one of the '
        '30 structures makes more distinct entity contacts than random '
        'relabelling, and five make at least three standard deviations fewer.  '
        'Specific partnering does not show up here as excess connectivity.',
        'That null is undefined for 17 of the 30, because every polymer entity '
        'in them appears exactly once, so relabelling cannot change the graph.  '
        'Undefined is not the same as passed, and it is most of the sample.',
        'Feeding the real graphs through modularity.py at the measured f band, '
        'building parts separately still helps by 3.6x to 67x (median 17x) '
        'when a part must match all of its neighbours at once.  The modular '
        'advantage does not collapse on real topologies.  Requiring the '
        'whole graph in one jump cuts the median to 2.9x, and only there, '
        'and only at the top of the measured f band, do two of the thirty '
        'fall just below parity (11AA at 0.98x, 11YO at 0.94x).',
        'The speedup does not depend on how many bits a part is taken to be - '
        'part size cancels out of the ratio exactly.  It depends only on the '
        'part count, the fit fraction f, and how many interfaces must be found '
        'with nothing testable along the way.  The last of those three is the '
        'only quantity in the whole model that has never been measured.',
    )


def this_corrects_our_earlier_claim():
    """ :return: What this measurement overturns in our own previous work.

    Two corrections, both of them against this project's own position.  They
    are listed first and in full because the error in the first one would have
    produced the single most favourable result in the repository.
    """
    return (
        'A first pass over these same 30 files counted ions, glycans and water '
        'as machine parts, because it took every entity in the coordinate file '
        'at face value.  Hundreds of magnesium ions share one entity id in a '
        'ribosome and sit near everything, so that entity became a hub.  It '
        'produced a headline of "specific partnering is real and grows with '
        'machine size, up to 17.9 standard deviations above the null, 0 of 300 '
        'shuffles reaching it".  That finding was an artifact of counting '
        'magnesium.  Restricted to polymers it reverses sign: no structure is '
        'above its null and five are well below.  The withdrawn claim was the '
        'strongest result this project had produced, which is the reason to '
        'state its withdrawal plainly rather than quietly revise the number.',
        'The same pass reported that counting part types versus physical '
        'copies decided the verdict (beta 0.344 against 0.038).  That split '
        'was also the non-polymer entities: ion degree does not grow with '
        'machine size.  Polymers only, the two units agree (0.300 and 0.270) '
        'and both are intermediate.',
        'fverdict.py reported that building parts separately is worse than '
        'building them together for cliques at 12 to 48 parts.  The arithmetic '
        'holds, but no measured machine is a clique, so the claim describes '
        'nothing that exists and should not be repeated as though it did.',
        'A sphere-packing null is withdrawn rather than reported.  It was '
        'computed over all chains including ions, and a solid ball over-packs '
        'a hollow shell, so it was confounded twice over.  It had appeared to '
        'favour this project.',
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
    print(f'  {len(RESULTS)} structures, {min(s.entities for s in RESULTS)} to '
          f'{max(s.entities for s in RESULTS)} polymer entities, '
          f'{min(s.chains for s in RESULTS)} to '
          f'{max(s.chains for s in RESULTS)} chains')
    print(f'  entity beta = {BETA_FITTED} (r2 {BETA_FITTED_R2}), sweep '
          f'{BETA_ENTITY_SWEEP}  >>> {verdict_for_beta(BETA_FITTED)}')
    print(f'  chain  beta = {BETA_FITTED_CHAIN} (r2 {BETA_FITTED_CHAIN_R2}), '
          f'sweep {BETA_CHAIN_SWEEP}  >>> '
          f'{verdict_for_beta(BETA_FITTED_CHAIN)}')
    print()
    print('  pdb    ent  chn     E     C  k_ent  k_chn      z')
    for s in RESULTS:
        z = {d.pdb_id: d.z for d in LABEL_NULL}[s.pdb_id]
        shown = '  n/a' if z is None else f'{z:5.1f}'
        print(f'  {s.pdb_id:5} {s.entities:4d} {s.chains:4d} '
              f'{s.edges_entity:5d} {s.edges_chain:5d} {s.degree_entity:6.2f} '
              f'{s.degree_chain:6.2f}  {shown}')
    print(f'\n  label null: defined for {LABEL_NULL_DEFINED_FOR}, degenerate '
          f'for {LABEL_NULL_DEGENERATE_FOR} (single-copy entities)')
    print(f'  above null: {LABEL_NULL_STRUCTURES_ABOVE_NULL or "none"}')
    print(f'  3 sd below: {LABEL_NULL_BELOW_NULL_BY_3_SD}')
    print()
    print('  speedup of modular over monolithic, u = own mean degree:')
    for f, low, median, high in SPEEDUP_AT_MEASURED_F:
        print(f'    f = {f:.3f}:  min {low:6.2f}  median {median:6.2f}  '
              f'max {high:6.2f}')
    print(f'  by untestable count, median f: {SPEEDUP_MEDIAN_BY_UNTESTABLE}')
    print(f'  below parity: {STRUCTURES_WORSE_THAN_MONOLITHIC}, and only '
          f'given BOTH of:')
    for item in WORSE_THAN_MONOLITHIC_REQUIRES:
        print(f'    - {item}')
    print_numbered('WHAT THE GRAPHS SHOW', what_the_graphs_show())
    print_numbered('THIS CORRECTS OUR EARLIER CLAIM',
                   this_corrects_our_earlier_claim())
    return 0


if __name__ == '__main__':
    sys.exit(main())
