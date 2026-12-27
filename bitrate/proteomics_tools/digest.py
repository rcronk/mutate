"""In-silico tryptic digestion and PeptideAtlas membership testing.

Used to ask whether a predicted protein has ANY observed peptide in a
PeptideAtlas build. The build files are the sanctioned static bulk downloads
(peptideatlas.org/builds/human/<YYYYMM>/APD_Hs_all.fasta); the CGI endpoints
serve an anti-bot gate that tells robots to use exactly these files instead.

Two cautions this module exists to enforce:
  * grep -oF -f <patterns> reports only NON-OVERLAPPING matches, so membership
    testing by grep undercounts whenever one peptide nests inside another. It
    undercounted by a fifth on the 2026-12-26 slice. Use exact set membership.
  * leucine and isoleucine are indistinguishable by mass, so an I/L-collapsed
    comparison is reported alongside the exact one.
"""

import re


def read_fasta(path):
    """Yield (identifier, sequence) pairs from a FASTA file."""
    ident, chunks = None, []
    with open(path, encoding='utf-8', errors='replace') as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            if line.startswith('>'):
                if ident is not None:
                    yield ident, ''.join(chunks)
                ident, chunks = line[1:], []
            else:
                chunks.append(line)
    if ident is not None:
        yield ident, ''.join(chunks)


def tryptic_peptides(seq, missed=2, min_len=6, max_len=50):
    """Peptides from trypsin cleaving after K or R but not before P.

    Returns the fully cleaved peptides plus those spanning up to `missed`
    uncleaved sites, which is what a search engine of this era would have
    looked for.
    """
    sites = [0]
    for match in re.finditer(r'[KR](?!P)', seq):
        sites.append(match.end())
    if sites[-1] != len(seq):
        sites.append(len(seq))
    out = set()
    for i in range(len(sites) - 1):
        for j in range(i + 1, min(i + 2 + missed, len(sites))):
            pep = seq[sites[i]:sites[j]]
            if min_len <= len(pep) <= max_len:
                out.add(pep)
    return out


def collapse_il(seq):
    """Replace isoleucine with leucine; the two are equal in mass."""
    return seq.replace('I', 'L')


def atlas_peptides(path):
    """Every distinct peptide sequence in a PeptideAtlas APD build."""
    return {seq for _, seq in read_fasta(path)}


def atlas_index(path):
    """Map each PeptideAtlas peptide sequence to its PAp identifier."""
    return {seq: ident.split()[0] for ident, seq in read_fasta(path)}


def test_protein(seq, atlas, atlas_il=None):
    """Which of a protein's tryptic peptides appear in an atlas build.

    `atlas` is a set of peptide sequences. Returns a dict with the exact hits
    and, when atlas_il is supplied, the I/L-collapsed hits as well.
    """
    peps = tryptic_peptides(seq)
    exact = {p for p in peps if p in atlas}
    result = {'tryptic': len(peps), 'exact': sorted(exact)}
    if atlas_il is not None:
        result['il'] = sorted(p for p in peps
                              if p not in exact and collapse_il(p) in atlas_il)
    return result


def substring_hits(seq, atlas):
    """Atlas peptides that fall entirely inside a protein sequence.

    Catches evidence a strict tryptic digest would miss: semi-tryptic hits,
    other enzymes, and peptides spanning more missed cleavages than modelled.
    """
    return sorted(pep for pep in atlas if len(pep) >= 6 and pep in seq)
