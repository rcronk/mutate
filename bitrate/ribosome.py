""" ribosome.py - how many partners does each ribosome part have, and which can be removed?

The test of slice 5: a part that must fit k neighbours at once, and is useless with fewer,
is a barrier if k is above the largest group blind trial can cover (scale.py: 3 to 6).

Data.
  - Contacts: E. coli 70S, PDB 7K00 (Watson et al. 2020, eLife, 1.98 A), counted by
    ribosome_tools/contacts.py into data/ribosome_7k00_contacts.json. Two chains touch if
    at least 10 heavy-atom pairs lie within 4 A (other thresholds in sensitivity()).
    The structure lacks L1, L10, L7/L12, L11 and S1.
  - Removal: Shoji et al. 2011, J Mol Biol 413:751 (PMC3694390, read in full): 22 of the 54
    E. coli ribosomal protein genes can be deleted ONE AT A TIME (nine by their own work,
    thirteen from the Keio collection). Cells survive; several grow badly or only at some
    temperatures. Akanuma et al. 2012 (abstract only) report 22 nonessential in Bacillus
    subtilis. Shoji also cites strains lacking L28 or S13 that they could not reproduce.

What the counts say.
  1. No ribosomal protein touches more than 6 partner molecules; the median is 2. Counted as
     neighbours, the rotor test does NOT find a protein above the 3-6 group limit.
  2. The hubs are the two large RNAs: 16S and 23S each touch many proteins. A contact count
     treats each RNA as one partner and prices none of the RNA's own sequence or shape.
  3. 32 proteins cannot be deleted one at a time (or have not been). Whether all 32 would
     have had to be there before anything worked is a different question: removing a part
     from a finished modern machine is not building one up.

No study stacking many of these deletions in one strain was found (one web search).

Run: python3 -m bitrate.ribosome
"""

import json
import os
import statistics
import sys

from bitrate import scale

DATA = os.path.join(os.path.dirname(__file__), 'data', 'ribosome_7k00_contacts.json')
PROTEIN_GENES = 54
DELETABLE = frozenset(('L15 L21 L24 L27 L29 L30 L34 S9 S17 '                  # Shoji 2011
                       'L1 L9 L11 L25 L31 L32 L33 L35 L36 S6 S15 S20 S21').split())   # Keio
THRESHOLDS = (('4.0', 1), ('4.0', 10), ('4.0', 30), ('5.0', 10))


def load():
    """ The contact counts. """
    with open(DATA, encoding='utf-8') as handle:
        return json.load(handle)


def is_protein(name):
    """ True for a ribosomal protein chain name. """
    return 'rRNA' not in name


def partners(data, cutoff='4.0', minimum=10):
    """ {chain: set of chains it touches} at this threshold. """
    out = {name: set() for name in data['chains']}
    for one, two, count in data['pairs'][cutoff]:
        if count >= minimum:
            out[one].add(two)
            out[two].add(one)
    return out


def protein_counts(data, cutoff='4.0', minimum=10):
    """ {protein: number of partner molecules, proteins and rRNAs}. """
    return {name: len(found) for name, found in partners(data, cutoff, minimum).items()
            if is_protein(name)}


def sensitivity(data):
    """ (cutoff, minimum pairs, median, maximum) across thresholds. """
    rows = []
    for cutoff, minimum in THRESHOLDS:
        counts = protein_counts(data, cutoff, minimum).values()
        rows.append((cutoff, minimum, statistics.median(counts), max(counts)))
    return rows


def permutation_p(values, chosen):
    """ Exact chance that a random set of len(chosen) values sums to as little as chosen's. """
    total = sum(chosen)
    ways = [{0: 1}] + [{} for _ in chosen]
    for value in values:
        for size in range(len(chosen), 0, -1):
            for subtotal, count in ways[size - 1].items():
                ways[size][subtotal + value] = ways[size].get(subtotal + value, 0) + count
    table = ways[len(chosen)]
    return sum(c for s, c in table.items() if s <= total) / sum(table.values())


def deletable_comparison(data):
    """ (mean partners of deletable, of the others, one-sided p that deletable have fewer). """
    counts = protein_counts(data)
    gone = [n for name, n in counts.items() if name in DELETABLE]
    kept = [n for name, n in counts.items() if name not in DELETABLE]
    return (statistics.mean(gone), statistics.mean(kept),
            permutation_p(list(counts.values()), gone))


def not_deletable():
    """ Protein genes not shown to be individually deletable. """
    return PROTEIN_GENES - len(DELETABLE)


def main():
    """ Print the counts. """
    out = sys.stdout
    data = load()
    counts = protein_counts(data)
    limits = [scale.largest_group(178, b, scale.limit_bits()) for b in scale.BITS_PER_FIT]
    out.write(f'{len(counts)} ribosomal proteins in the structure\n')
    out.write(f'Largest group that may be required (scale.py): {min(limits)} to {max(limits)}\n')
    out.write('Partner molecules per protein (cutoff A, min atom pairs: median, max)\n')
    for cutoff, minimum, median, maximum in sensitivity(data):
        out.write(f'  {cutoff}, {minimum:>2}: {median}, {maximum}\n')
    found = partners(data)
    for name in ('16S rRNA', '23S rRNA'):
        out.write(f'{name} touches {sum(map(is_protein, found[name]))} proteins\n')
    gone, kept, p_value = deletable_comparison(data)
    out.write(f'Deletable proteins average {gone:.2f} partners, others {kept:.2f} '
              f'(one-sided p = {p_value:.3f})\n')
    out.write(f'Not deletable one at a time: {not_deletable()} of {PROTEIN_GENES}\n')
    out.write('Contacts are not proof of a required fit; deletion is not assembly.\n')


if __name__ == '__main__':
    main()
