"""Download the measurement tables this repository may not redistribute.

Every other table under `ridge/data` ships with the repository. These two do
not, because their publishers grant use but not redistribution. The licences
were checked at source on 2026-12-16:

- `sarkisyan2016_gfp.tsv.gz`. The figshare record (doi 10.6084/m9.figshare.3102154)
  carries NO licence: the API returns `{"value": null, "name": null, "url": null}`,
  so nothing is granted beyond the publisher's own terms. Those terms, as they
  appear on the PubMed Central copy of the paper, read: "Users may view, print,
  copy, and download text and data-mine the content in such documents, for the
  purposes of academic research, subject always to the full Conditions of use."
  That permits downloading and mining. It does not permit republishing.

- `somermeyer2022_gfps.tsv.gz`. The article (eLife 11:e75842) is CC BY 4.0, but
  this table is not the article's deposit. It comes from the authors' GitHub
  repository, whose LICENSE is GPL-3.0, and it differs from the CC BY deposit
  (eLife Source Data 3): of the genotypes in both, 23,926 carry a different
  brightness, 1,605 appear only in the repository file and 3,142 only in the
  deposit. So the CC BY grant cannot be borrowed for it; see SOURCE.md.

- `lite2020_pard3.csv.gz`. GEO series GSE153897 (Lite et al. 2020, eLife
  9:e60924). NCBI's own policy says it "places no restrictions on the use or
  distribution of the data" and does not accept data with requested
  restrictions, but adds that submitters "may claim patent, copyright, or other
  intellectual property rights" and that NCBI has no rights to transfer. The
  deposit carries no licence of its own, and, as with the Somermeyer table, the
  article's CC BY licence is not assumed to cover it. Kept out of the repository
  until the authors' terms are confirmed.

All three files are listed in `.gitignore`. Run this module to put them in place:

    python3 -m ridge.fetch_restricted

It rebuilds each file from its source with the transformations recorded in
`ridge/data/SOURCE.md`, then checks the uncompressed bytes against the digest
of the file the published analysis ran on. A digest mismatch means the source
changed under us, and the analysis should not be trusted until that is
explained.
"""

import collections
import gzip
import hashlib
import os
import sys
import urllib.request

DATA = os.path.join(os.path.dirname(__file__), 'data')
TIMEOUT = 120
WILD_TYPE = 'wt'

Restricted = collections.namedtuple('Restricted', 'name url filename rows digest')

SARKISYAN = Restricted(
    'Sarkisyan 2016 avGFP',
    'https://ndownloader.figshare.com/files/4820647',
    'sarkisyan2016_gfp.tsv.gz',
    54025,
    '3f7287476d8bfb39895a65213998c02c')

SOMERMEYER = Restricted(
    'Gonzalez Somermeyer 2022 orthologous GFPs',
    'https://raw.githubusercontent.com/aequorea238/Orthologous_GFP_Fitness_Peaks'
    '/master/analysis/ML/_02_RawData/'
    'amac_cgre_pplu_aa_genotype_indexed_clean_CDF_april2020.txt',
    'somermeyer2022_gfps.tsv.gz',
    92388,
    '49191bd63fb326703ef2a3a3f93421d6')

LITE = Restricted(
    'Lite 2020 ParD3 interface library',
    'https://ftp.ncbi.nlm.nih.gov/geo/series/GSE153nnn/GSE153897/suppl/'
    'GSE153897_Variant_fitness.csv.gz',
    'lite2020_pard3.csv.gz',
    7882,
    '00bfe0b8a7ab183ab7560c430960bb43')

GFP_TABLES = (SARKISYAN, SOMERMEYER)
RESTRICTED = GFP_TABLES + (LITE,)
SKIP_REASON = ('needs a table this repository may not redistribute; run '
               'python3 -m ridge.fetch_restricted')


def path_of(item):
    """ :return: Where the given table belongs on disk. """
    return os.path.join(DATA, item.filename)


def present(item):
    """ :return: True if the table is already on disk. """
    return os.path.exists(path_of(item))


def all_present(items=GFP_TABLES):
    """ :return: True if every given table (default: the two GFP tables) is on disk. """
    return all(present(item) for item in items)


def download(url):
    """ :return: The source file as text, fetched over the network. """
    with urllib.request.urlopen(url, timeout=TIMEOUT) as handle:
        raw = handle.read()
    if url.endswith('.gz'):
        raw = gzip.decompress(raw)
    return raw.decode('utf-8')


def _columns(text):
    """ :return: The header list and an iterator of field lists for the body.

    The Somermeyer source uses CRLF line endings, which would otherwise leave a
    carriage return on the last field of every line, including the header.
    """
    lines = text.replace('\r\n', '\n').split('\n')
    header = lines[0].split('\t')
    rows = (line.split('\t') for line in lines[1:] if line)
    return header, rows


def build_sarkisyan(text):
    """ :return: Lines of the reduced Sarkisyan table.

    The `std` column is dropped, brightness is rounded to four decimals, and
    the columns are renamed. Brightness is log10; the empty first row is the
    wild type.
    """
    header, rows = _columns(text)
    want = [header.index(name) for name in
            ('aaMutations', 'uniqueBarcodes', 'medianBrightness')]
    out = ['mutations\tbarcodes\tbrightness']
    for row in rows:
        mutations, barcodes, brightness = (row[i] for i in want)
        out.append(f'{mutations}\t{barcodes}\t{float(brightness):.4f}')
    return out


def build_somermeyer(text):
    """ :return: Lines of the reduced Somermeyer table.

    Four columns are kept and renamed; brightness is linear and rounded to one
    decimal. A `*` in a mutation marks a stop codon, and those variants are
    dropped by the analysis rather than here. The source writes `wt` for each
    protein's wild type; that becomes an empty field, so the loader reads the
    wild type as the empty set of mutations rather than as one mutation named
    `wt`.
    """
    header, rows = _columns(text)
    want = [header.index(name) for name in
            ('gene', 'aa_genotype_native', 'n_replicates',
             'replicates_mean_brightness')]
    out = ['gene\tmutations\treplicates\tbrightness']
    for row in rows:
        gene, mutations, replicates, brightness = (row[i] for i in want)
        mutations = '' if mutations == WILD_TYPE else mutations
        out.append(f'{gene}\t{mutations}\t{int(float(replicates))}'
                   f'\t{float(brightness):.1f}')
    return out


def build_lite(text):
    """ :return: Lines of the Lite table: variant, fitness on ParE3, on ParE2.

    The GEO supplementary file is kept as it is, apart from the line endings
    (the source uses CRLF) and the missing final newline.
    """
    header, rows = _columns(text)
    return ['\t'.join(header)] + ['\t'.join(row) for row in rows]


BUILDERS = {SARKISYAN.filename: build_sarkisyan,
            SOMERMEYER.filename: build_somermeyer,
            LITE.filename: build_lite}


def digest_of(lines):
    """ :return: The md5 of the uncompressed table, as the repository records it. """
    body = '\n'.join(lines) + '\n'
    return hashlib.md5(body.encode('utf-8')).hexdigest()


def fetch(item):
    """ :return: (rows written, digest, whether the digest matched).

    Writes the table to disk gzipped, whatever the digest says, so that a
    changed source can be inspected rather than silently discarded.
    """
    lines = BUILDERS[item.filename](download(item.url))
    found = digest_of(lines)
    with gzip.open(path_of(item), 'wt', encoding='utf-8', newline='\n') as handle:
        handle.write('\n'.join(lines) + '\n')
    return len(lines) - 1, found, found == item.digest


def verify(item):
    """ :return: (rows, digest, whether the digest matched) for a file on disk. """
    with gzip.open(path_of(item), 'rt', encoding='utf-8') as handle:
        lines = handle.read().rstrip('\n').split('\n')
    found = digest_of(lines)
    return len(lines) - 1, found, found == item.digest


def missing_message(filename):
    """ :return: What to tell someone whose checkout lacks a restricted table. """
    return (f'{filename} is not in this repository: its publisher grants use '
            f'but not redistribution.\nRun `python3 -m ridge.fetch_restricted` '
            f'to download it, then run this again.\nSee ridge/data/SOURCE.md '
            f'for what each publisher does and does not grant.')


def require(path):
    """ :return: The path, or raises FileNotFoundError naming the fetch step. """
    if not os.path.exists(path):
        raise FileNotFoundError(missing_message(os.path.basename(path)))
    return path


def main(argv=None):
    """ :return: 0 if every table is in place and matches, 1 otherwise. """
    argv = sys.argv[1:] if argv is None else argv
    check_only = '--check' in argv
    bad = 0
    for item in RESTRICTED:
        if check_only or present(item):
            if not present(item):
                print(f'MISSING  {item.filename}  ({item.name})')
                bad += 1
                continue
            rows, found, matched = verify(item)
            state = 'ok' if matched else 'DIGEST CHANGED'
            print(f'{state:>14}  {item.filename}  {rows} rows  {found}')
        else:
            print(f'fetching {item.filename} ({item.name})')
            rows, found, matched = fetch(item)
            state = 'written' if matched else 'WRITTEN, DIGEST CHANGED'
            print(f'{state:>14}  {item.filename}  {rows} rows  {found}')
        if not matched:
            print(f'{"":>14}  expected {item.digest}, {item.rows} rows')
            bad += 1
    if bad:
        print(f'\n{bad} of {len(RESTRICTED)} tables are missing or changed.')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
