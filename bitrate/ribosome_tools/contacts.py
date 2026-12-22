""" contacts.py - which polymer chains of a structure touch which.

Usage: uv run -q --no-project --with gemmi --with scipy python contacts.py FILE.cif.gz
Prints one JSON object: chain descriptions, and for each touching pair of polymer chains the
number of heavy-atom pairs within each cutoff. Hydrogens, waters, ions and ligands are left out.
"""

import collections
import json
import sys

import gemmi
from scipy.spatial import cKDTree

CUTOFFS = (4.0, 5.0)


def main(path):
    """ Count atom pairs between polymer chains. """
    structure = gemmi.read_structure(path)
    structure.setup_entities()
    names = {e.name: e for e in structure.entities}
    block = gemmi.cif.read(path).sole_block()
    described = {row[0]: gemmi.cif.as_string(row[1])
                 for row in block.find('_entity.', ['id', 'pdbx_description'])}
    coords, owner, chains = [], [], {}
    for chain in structure[0]:
        polymer = chain.get_polymer()
        if len(polymer) == 0:
            continue
        entity = structure.get_entity_of(polymer)
        chains[chain.name] = described.get(entity.name if entity else '', '?')
        for residue in polymer:
            for atom in residue:
                if not atom.is_hydrogen():
                    coords.append(atom.pos.tolist())
                    owner.append(chain.name)
    del names
    tree = cKDTree(coords)
    pairs = {}
    for cutoff in CUTOFFS:
        count = collections.Counter()
        for i, j in tree.query_pairs(cutoff, output_type='ndarray'):
            if owner[i] != owner[j]:
                count['|'.join(sorted((owner[i], owner[j])))] += 1
        pairs[str(cutoff)] = count
    json.dump({'chains': chains, 'pairs': pairs}, sys.stdout)


if __name__ == '__main__':
    main(sys.argv[1])
