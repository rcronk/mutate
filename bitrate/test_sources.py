""" Tests that re-extract a number from the source PDF it was read out of.

THE PROBLEM THIS SOLVES. Numbers in this repository are read at their own
source, and several sources arrived as PDFs that may not be redistributed from a
public repository. Drake 1991's eleven per-genome mutation rates were recovered
from one of those by `bitrate/proteomics_tools/pdftext.py`, a hand-rolled
extractor that nobody has reviewed. That is a weak foundation for a figure that
`bitrate/trials.py` now depends on.

THE PATTERN, taken from `ridge/fetch_restricted.py`, which already solved this
for the restricted data tables: the test is committed, it names the file it
needs, and it SKIPS when that file is absent instead of failing. Anyone holding
a copy of the paper can run it and reproduce the extraction; nobody has to
redistribute the paper to have the check recorded.

A human has to supply the file. PMC serves this one as page images behind a
gate, so it cannot be fetched automatically, and it is not ours to publish.
Point the environment variable at your own copy:

    MUTATE_DRAKE_PDF=/path/to/pnas01066-0270.pdf \
        PYTHONPATH=. python3 -m unittest bitrate.test_sources

The SHA-256 below pins WHICH file the published numbers were read from, so a
different scan or a re-typeset reprint is reported rather than silently
accepted. It is the same role the digest plays in fetch_restricted.
"""

import hashlib
import importlib.util
import os
import re
import statistics
import unittest

from bitrate import trials

DRAKE_ENV = 'MUTATE_DRAKE_PDF'
DRAKE_SHA256 = '7745c4d41c54e3076a4de25554ccb815a01749bfe5778a331a60c5a326dbd513'
DRAKE_FILENAME = 'pnas01066-0270.pdf'

SKIP_ABSENT = (f'needs the Drake 1991 PDF, which may not be redistributed here; '
               f'set {DRAKE_ENV} to your own copy of {DRAKE_FILENAME}')
SKIP_NO_PYPDF = 'needs pypdf; run: bash scripts/setup.sh install'

# The rate that Drake reports twice. Recovering it exactly twice is the point
# of the cross-check: a duplicated value is the most likely way a hand
# transcription of eleven numbers could have gone wrong.
REPEATED_RATE = 0.00238


def drake_path():
    """ :return: The PDF's path if the environment names an existing file. """
    path = os.environ.get(DRAKE_ENV, '')
    return path if path and os.path.isfile(path) else None


def digest_of(path):
    """ :return: Hex SHA-256 of the file at path. """
    digest = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            digest.update(block)
    return digest.hexdigest()


def have_pypdf():
    """ :return: True if pypdf can be imported. """
    return importlib.util.find_spec('pypdf') is not None


def usable():
    """ :return: True if the pinned PDF and an independent parser are both here. """
    path = drake_path()
    return bool(path) and have_pypdf() and digest_of(path) == DRAKE_SHA256


def extracted_text(path):
    """ :return: The PDF's text layer, read with pypdf rather than our own parser. """
    # Imported here, not at module level, so this file loads on the bare
    # standard-library interpreter where the tests below simply skip. pylint
    # runs as a uv tool with its own environment and cannot see the project
    # venv, so it cannot resolve pypdf either; have_pypdf() is the real guard.
    # pylint: disable=import-outside-toplevel,import-error
    from pypdf import PdfReader
    return '\n'.join(page.extract_text() or '' for page in PdfReader(path).pages)


def occurrences(text, rate):
    """ :return: How many times a rate appears, tolerating split digits.

    PDF text extraction can break a number across text-showing operators, so the
    digits are matched with optional whitespace between them rather than as a
    literal string.
    """
    pattern = r'0\s*\.\s*' + r'\s*'.join(f'{rate:.5f}'.split('.')[1])
    return len(re.findall(pattern, text))


class RecordTest(unittest.TestCase):
    """ What is pinned here, checkable without the paper. """

    def test_the_digest_is_recorded_and_well_formed(self):
        self.assertEqual(len(DRAKE_SHA256), 64)
        self.assertRegex(DRAKE_SHA256, r'^[0-9a-f]{64}$')

    def test_the_skip_reason_names_the_environment_variable(self):
        """So a reader who has the paper can tell how to run this."""
        self.assertIn(DRAKE_ENV, SKIP_ABSENT)
        self.assertIn(DRAKE_FILENAME, SKIP_ABSENT)

    def test_the_rates_under_test_are_the_ones_trials_uses(self):
        """This file checks trials.py's own constant, not a copy of it."""
        self.assertEqual(len(trials.DRAKE_RATES), 11)
        self.assertEqual(trials.DRAKE_RATES.count(REPEATED_RATE), 2)

    def test_a_present_file_is_the_expected_one(self):
        """Fail loudly on a different scan rather than extracting from it."""
        path = drake_path()
        if path is None:
            self.skipTest(SKIP_ABSENT)
        self.assertEqual(
            digest_of(path), DRAKE_SHA256,
            f'{path} is not the file the published numbers were read from')


class CrossCheckTest(unittest.TestCase):
    """ pypdf, an independent parser, recovers what pdftext.py recovered. """

    @unittest.skipUnless(usable(), SKIP_ABSENT + '; and ' + SKIP_NO_PYPDF)
    def test_every_rate_is_present(self):
        """All eleven, by an implementation that shares no code with ours."""
        text = extracted_text(drake_path())
        for rate in trials.DRAKE_RATES:
            self.assertGreater(occurrences(text, rate), 0,
                               f'{rate:.5f} not found by pypdf')

    @unittest.skipUnless(usable(), SKIP_ABSENT + '; and ' + SKIP_NO_PYPDF)
    def test_the_repeated_rate_occurs_exactly_twice(self):
        """The duplicate is real, not a transcription slip."""
        text = extracted_text(drake_path())
        self.assertEqual(occurrences(text, REPEATED_RATE), 2)

    @unittest.skipUnless(usable(), SKIP_ABSENT + '; and ' + SKIP_NO_PYPDF)
    def test_the_paper_states_the_summary_we_reproduce(self):
        """Drake's own mean and spread are in the text we extracted."""
        squashed = re.sub(r'\s+', '', extracted_text(drake_path()))
        for probe in ('0.0033', '2.5-fold', 'entiregenome', 'nonfrivolous'):
            self.assertIn(probe.replace(' ', ''), squashed)

    @unittest.skipUnless(usable(), SKIP_ABSENT + '; and ' + SKIP_NO_PYPDF)
    def test_the_recovered_set_still_reproduces_drakes_summary(self):
        """Recomputed here so the check is end to end, not just a constant."""
        rates = trials.DRAKE_RATES
        self.assertAlmostEqual(statistics.fmean(rates), 0.0033, places=4)
        self.assertAlmostEqual(max(rates) / min(rates), 2.5, places=1)


class HonestyTest(unittest.TestCase):
    """ What this file does not establish. """

    def test_this_checks_extraction_not_the_measurement(self):
        """Two parsers agreeing says the digits were read correctly.

        It says nothing about whether Drake's rates are right, whether his two
        excluded outliers should have been excluded, or whether the eleven
        organisms represent anything beyond DNA microbes grown in rich media.
        Those are recorded as open items in TRACKING.md, not closed by this.
        """
        self.assertFalse(trials.DRAKE_COVERS_RNA_VIRUSES)
        self.assertFalse(trials.DRAKE_COVERS_MULTICELLULAR_EUKARYOTES)
        self.assertEqual(trials.DRAKE_OUTLIERS_EXCLUDED, 2)


if __name__ == '__main__':
    unittest.main()
