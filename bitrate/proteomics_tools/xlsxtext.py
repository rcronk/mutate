""" xlsxtext.py - read a sheet out of an .xlsx with no third-party package.

WHY THIS EXISTS. Supplementary spreadsheets are where the numbers often live.
The figure that settled the cell-free control question (TRACKING.md section 8
update 39) was not in the paper, not in the supporting-information PDF, and not
in any summary of either: it was in Table S5 of a supplementary .xlsx, and the
PDF's own caption for that table had run together with the next section's prose
during extraction, so the PDF alone was actively misleading about it.

An .xlsx is a zip of XML. Cell values are mostly integer indexes into a shared
string table, which is why unzipping and grepping gives numbers with no labels
and labels with no numbers. This reassembles them, using only zipfile and
ElementTree, so it runs on a bare interpreter exactly like pdftext.py.

Usage:
    python3 xlsxtext.py BOOK.xlsx              list the sheet names
    python3 xlsxtext.py BOOK.xlsx sheet5       dump that sheet as rows

KNOWN LIMITATIONS, recorded so they are not rediscovered:
  - Sheet FILES are named sheet1..sheetN in the archive, and that order is NOT
    guaranteed to match the displayed tab order. Always list first and match the
    name, rather than assuming sheet5 is the fifth tab.
  - Formulas are not evaluated; the cached value is returned if the file has
    one, and an empty string otherwise.
  - Dates come back as Excel serial numbers, not dates.
  - Inline strings and rich text are flattened; formatting is discarded.
  - Merged cells report their value once, in the top-left cell only.
  - No streaming: the sheet is parsed into memory, so a very large sheet will
    be slow.
"""

import re
import sys
import zipfile
from xml.etree import ElementTree as ET

NS = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'


def sheet_names(book):
    """ :return: The displayed sheet names, in workbook order. """
    root = ET.fromstring(book.read('xl/workbook.xml'))
    return [s.get('name') for s in root.iter(f'{NS}sheet')]


def shared_strings(book):
    """ :return: The shared string table most cell values index into. """
    if 'xl/sharedStrings.xml' not in book.namelist():
        return []
    root = ET.fromstring(book.read('xl/sharedStrings.xml'))
    return [''.join(t.text or '' for t in si.iter(f'{NS}t'))
            for si in root.findall(f'{NS}si')]


def rows(book, sheet, shared=None):
    """ :return: Non-empty rows of the named sheet file, as lists of strings. """
    shared = shared_strings(book) if shared is None else shared
    root = ET.fromstring(book.read(f'xl/worksheets/{sheet}.xml'))
    out = []
    for row in root.iter(f'{NS}row'):
        cells = []
        for cell in row.findall(f'{NS}c'):
            value = cell.find(f'{NS}v')
            text = '' if value is None else (value.text or '')
            if cell.get('t') == 's' and text.isdigit():
                text = shared[int(text)]
            cells.append(re.sub(r'\s+', ' ', text).strip())
        if any(cells):
            out.append(cells)
    return out


def main(argv):
    """ List sheet names, or dump one sheet. """
    if not argv:
        print(__doc__)
        return 2
    with zipfile.ZipFile(argv[0]) as book:
        if len(argv) == 1:
            files = sorted(n for n in book.namelist()
                           if n.startswith('xl/worksheets/sheet'))
            for index, name in enumerate(sheet_names(book)):
                target = files[index] if index < len(files) else '?'
                stem = target.split('/')[-1].replace('.xml', '')
                print(f'{stem:<10}{name}')
            return 0
        for row in rows(book, argv[1]):
            print(' | '.join(row))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
