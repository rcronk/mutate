"""Peptide mass arithmetic and mzData spectrum matching.

Written for the 2026-12-27 slice of denovo.py, which opened all 72 PRIDE
experiments cited by Wu, Irwin and Zhang 2011. Kept in the repository because
the scratchpad it first lived in was cleared, and because every number in
denovo.py's raw-spectra section came out of it.

Masses are DERIVED, never recalled. The five atomic monoisotopic masses below
were fetched from the NIST Atomic Weights and Isotopic Compositions table and
are combined with each residue's elemental composition. selftest() checks the
derived table against independently known residue masses.
"""

import base64
import struct

# NIST monoisotopic (most abundant isotope) atomic masses, in u.
H = 1.00782503223
C = 12.0
N = 14.00307400443
O = 15.99491461957
S = 31.9720711744
ELECTRON = 0.000548579909065
PROTON = H - ELECTRON
WATER = 2 * H + O

# Each residue is the free amino acid minus one water: (C, H, N, O, S) counts.
COMPOSITION = {
    'G': (2, 3, 1, 1, 0), 'A': (3, 5, 1, 1, 0), 'S': (3, 5, 1, 2, 0),
    'P': (5, 7, 1, 1, 0), 'V': (5, 9, 1, 1, 0), 'T': (4, 7, 1, 2, 0),
    'C': (3, 5, 1, 1, 1), 'L': (6, 11, 1, 1, 0), 'I': (6, 11, 1, 1, 0),
    'N': (4, 6, 2, 2, 0), 'D': (4, 5, 1, 3, 0), 'Q': (5, 8, 2, 2, 0),
    'K': (6, 12, 2, 1, 0), 'E': (5, 7, 1, 4, 0), 'M': (5, 9, 1, 1, 1),
    'H': (6, 7, 3, 1, 0), 'F': (9, 9, 1, 1, 0), 'R': (6, 12, 4, 1, 0),
    'Y': (9, 9, 1, 2, 0), 'W': (11, 10, 2, 1, 0),
}
RESIDUE = {aa: c * C + h * H + n * N + o * O + s * S
           for aa, (c, h, n, o, s) in COMPOSITION.items()}

# Iodoacetamide on cysteine, derived the same way.
CARBAMIDOMETHYL = 2 * C + 3 * H + N + O

# Washburn, Wolters & Yates 2001, Nat Biotechnol 19:242, read at source.
WASHBURN_DELTA_CN = 0.1
WASHBURN_XCORR = {'1': 1.9, '2': 2.2, '3': 3.75}


def decode_array(b64, precision, endian):
    """Decode one mzData binary array into a list of floats."""
    raw = base64.b64decode(b64)
    code = 'f' if str(precision) == '32' else 'd'
    width = 4 if code == 'f' else 8
    prefix = '>' if str(endian).lower().startswith('b') else '<'
    count = len(raw) // width
    return list(struct.unpack(f'{prefix}{count}{code}', raw[:count * width]))


def peptide_mass(seq, cys_mod=0.0):
    """Neutral monoisotopic mass of a peptide, or None for unknown residues."""
    total = WATER
    for aa in seq:
        if aa not in RESIDUE:
            return None
        total += RESIDUE[aa] + (cys_mod if aa == 'C' else 0.0)
    return total


def by_ions(seq, cys_mod=0.0, max_charge=1):
    """b and y ion m/z values for a peptide, up to max_charge."""
    masses = []
    for aa in seq:
        if aa not in RESIDUE:
            return []
        masses.append(RESIDUE[aa] + (cys_mod if aa == 'C' else 0.0))
    ions = []
    run = 0.0
    for mass in masses[:-1]:
        run += mass
        ions.extend((run + z * PROTON) / z for z in range(1, max_charge + 1))
    run = 0.0
    for mass in reversed(masses[1:]):
        run += mass
        ions.extend((run + WATER + z * PROTON) / z for z in range(1, max_charge + 1))
    return ions


def _near(sorted_vals, target, tol):
    """True if sorted_vals holds a value within tol of target."""
    lo, hi = 0, len(sorted_vals)
    while lo < hi:
        mid = (lo + hi) // 2
        if sorted_vals[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return any(abs(target - sorted_vals[i]) <= tol
               for i in (lo - 1, lo) if 0 <= i < len(sorted_vals))


# pylint: disable=too-many-positional-arguments,too-many-arguments
# Every argument here is a scoring parameter that was varied during the
# 2026-12-26 PeptideAtlas work (tolerance, peak depth, cysteine
# modification, charge). Bundling them into an object would hide exactly
# the knobs a reader needs to see to judge a reported match rate.
def match_rate(seq, mzs, intens, tol=0.5, top_n=50, cys_mod=0.0, max_charge=1):
    """How much of a spectrum a sequence explains.

    Returns (matched_peaks, considered_peaks, matched_ions, total_ions), or
    None when the peptide or the spectrum cannot be scored.
    """
    ions = by_ions(seq, cys_mod, max_charge)
    if not ions or not mzs:
        return None
    sorted_ions = sorted(ions)
    peaks = [mz for _, mz in sorted(zip(intens, mzs), reverse=True)[:top_n]]
    matched = sum(1 for mz in peaks if _near(sorted_ions, mz, tol))
    sorted_peaks = sorted(mzs)
    hit = sum(1 for ion in ions if _near(sorted_peaks, ion, tol))
    return matched, len(peaks), hit, len(ions)


def washburn_pass(xcorr, delta_cn, charge):
    """Whether one PSM meets Washburn 2001, or None when unscorable.

    Tryptic status is not required, so this is the most lenient reading of
    those criteria and any failure count it produces is a lower bound.
    """
    if xcorr is None or delta_cn is None or str(charge) not in WASHBURN_XCORR:
        return None
    return delta_cn >= WASHBURN_DELTA_CN and xcorr >= WASHBURN_XCORR[str(charge)]


def selftest():
    """Check the derived residue table against known values to 1e-4 u."""
    known = {'G': 57.02146, 'A': 71.03711, 'C': 103.00919,
             'W': 186.07931, 'R': 156.10111, 'K': 128.09496}
    bad = {aa: (RESIDUE[aa], want) for aa, want in known.items()
           if abs(RESIDUE[aa] - want) > 1e-4}
    return not bad, bad


if __name__ == '__main__':
    OK, BAD = selftest()
    print(f'derived residue table: {"OK" if OK else f"MISMATCH {BAD}"}')
    print(f'water {WATER:.6f}  proton {PROTON:.6f}  '
          f'carbamidomethyl {CARBAMIDOMETHYL:.6f}')
