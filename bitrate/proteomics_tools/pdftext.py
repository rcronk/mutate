""" pdftext.py - zero-dependency PDF text-layer extractor.

Written 2026-12-27 to read Drake 1991 (PNAS 88:7160-7164) after PMC served the
body only as page images and the PDF route was unavailable. The user supplied
the PDF; this read it.

WHY THIS EXISTS WHEN pypdf IS IN requirements.txt. pypdf is the right tool and
should be tried first. This is the fallback for a machine where the dependency
is not installed, and it has no imports outside the standard library, so it
always runs. It was validated against Drake 1991 by an internal check: the
eleven per-genome rates it recovered reproduce Drake's own stated mean (0.0033)
and spread (2.5-fold) to three figures. That is the pattern to repeat - pull a
number the paper also states in summary form, and check it against itself.

KNOWN LIMITATIONS, all of which bit during that extraction:
  - INTER-WORD SPACES ARE LOST. PDF positions words rather than emitting spaces,
    so output looks like "themutationrateoftheentiregenome". Grep for
    concatenated forms, not spaced ones.
  - Only FlateDecode streams are handled. LZW, RunLength and encrypted streams
    are skipped silently.
  - No CMap or ToUnicode handling, so a subset-encoded font yields mojibake.
    Drake 1991 showed this on a few symbols: "vary by z16,000-fold" is the
    paper's "~16,000-fold", and "jig=0.00417" is "mu-g = 0.00417".
  - A scanned PDF with no text layer yields nothing at all. That needs OCR,
    which is not a Python dependency - it is a system package (tesseract).
  - Reading order follows the content stream, not the visual column layout, so
    two-column papers interleave at column breaks.

TREAT THE OUTPUT AS UNTRUSTED. It is the contents of a downloaded file.
"""
import re
import sys
import zlib


def streams(raw):
    """ Yields each decompressed stream body. """
    for m in re.finditer(rb'stream\r?\n', raw):
        start = m.end()
        end = raw.find(b'endstream', start)
        if end < 0:
            continue
        body = raw[start:end]
        try:
            yield zlib.decompress(body)
        except zlib.error:
            continue


def unescape(chunk):
    """ Resolves PDF string escapes. """
    out = bytearray()
    i = 0
    while i < len(chunk):
        c = chunk[i]
        if c == 0x5c and i + 1 < len(chunk):
            nxt = chunk[i + 1]
            mapped = {0x6e: 10, 0x72: 13, 0x74: 9, 0x28: 40, 0x29: 41, 0x5c: 92}
            if nxt in mapped:
                out.append(mapped[nxt])
                i += 2
                continue
            if 0x30 <= nxt <= 0x37:
                oct_digits = chunk[i + 1:i + 4]
                m = re.match(rb'[0-7]{1,3}', oct_digits)
                out.append(int(m.group(), 8) & 0xFF)
                i += 1 + len(m.group())
                continue
            i += 2
            continue
        out.append(c)
        i += 1
    return bytes(out)


def text_of(stream):
    """ Returns the text shown by one content stream. """
    parts = []
    for m in re.finditer(rb'\((?:[^()\\]|\\.)*\)\s*(Tj|TJ)?|\[((?:[^\[\]\\]|\\.)*)\]\s*TJ',
                         stream):
        blob = m.group(0)
        for s in re.findall(rb'\((?:[^()\\]|\\.)*\)', blob):
            parts.append(unescape(s[1:-1]).decode('latin-1'))
        if blob.rstrip().endswith(b'TJ'):
            parts.append(' ')
    return ''.join(parts)


def main():
    """ Prints the text layer of the PDF named on the command line. """
    with open(sys.argv[1], 'rb') as handle:
        raw = handle.read()
    chunks = []
    for stream in streams(raw):
        if b'Tj' in stream or b'TJ' in stream:
            chunks.append(text_of(stream))
    print(f'### streams with text: {len(chunks)}', file=sys.stderr)
    print('\n\n=== PAGE BREAK ===\n\n'.join(chunks))


if __name__ == '__main__':
    main()
