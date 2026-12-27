""" Tests for bitrate/ribosome_tools/ - that it imports, and that it is declared.

Written after the 2026-12-27 dependency audit (TRACKING.md section 8 update 34).
contacts.py imports gemmi and scipy at module level, neither was installed, and
NO TEST IMPORTED IT - so the whole suite passed while the module could not be
loaded at all. The module was not wrong to do that: its own docstring documents
invocation as `uv run --with gemmi --with scipy`, which supplies the packages
itself. What was missing was any check that the declaration and the code agree.

So the valuable test here is not the import. It is `DeclarationTest`, which
parses the source with `ast` and fails if a module imports a third-party package
that requirements.txt does not declare. That needs no third-party package to run,
so it runs on the bare standard-library interpreter where the import test skips,
and it generalises to the next import somebody adds without declaring it.
"""

import ast
import importlib.util
import os
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(REPO, 'bitrate', 'ribosome_tools')
REQUIREMENTS = os.path.join(REPO, 'requirements.txt')

# Packages that ship with CPython and therefore need no declaration. This is not
# the full standard library; it is what the modules under test actually import,
# kept short on purpose so that an unexpected import is a test failure rather
# than something a generous allowlist waves through.
STANDARD_LIBRARY = frozenset((
    'collections', 'json', 'sys', 'os', 'math', 'itertools', 'gzip', 'csv',
    're', 'statistics', 'dataclasses', 'argparse', 'hashlib', 'struct', 'zlib',
    'io', 'string', 'random', 'time', 'warnings', 'contextlib', 'ast',
    'importlib', 'unittest', 'tempfile', 'shutil', 'subprocess', 'difflib',
    'base64', 'signal', 'socket', 'select', 'urllib', 'zipfile', '__future__',
))

INSTALLED = {name: importlib.util.find_spec(name) is not None
             for name in ('gemmi', 'scipy')}
NEEDS = 'needs gemmi and scipy; run: bash scripts/setup.sh install'


def source_files():
    """ :return: Absolute paths of the Python modules under ribosome_tools. """
    if not os.path.isdir(TOOLS):
        return []
    return [os.path.join(TOOLS, name) for name in sorted(os.listdir(TOOLS))
            if name.endswith('.py')]


def imported_names(path):
    """ :return: Top-level package names imported by the module at path. """
    with open(path, encoding='utf-8') as handle:
        tree = ast.parse(handle.read(), filename=path)
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.update(alias.name.split('.')[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            names.add(node.module.split('.')[0])
    return names


def declared_packages():
    """ :return: Package names declared in requirements.txt, lowercased. """
    declared = set()
    with open(REQUIREMENTS, encoding='utf-8') as handle:
        for line in handle:
            line = line.split('#')[0].strip()
            if not line:
                continue
            for separator in ('==', '>=', '<=', '~=', '>', '<', '!='):
                line = line.split(separator)[0]
            declared.add(line.strip().lower().replace('_', '-'))
    return declared


class DeclarationTest(unittest.TestCase):
    """ Every third-party import is declared. Runs without the packages. """

    def test_there_is_something_to_check(self):
        """Guard against this file silently testing an empty directory."""
        self.assertTrue(source_files(), 'no modules found under ribosome_tools')

    def test_every_third_party_import_is_in_requirements(self):
        """The check that would have caught the 2026-12-27 audit finding."""
        declared = declared_packages()
        for path in source_files():
            for name in sorted(imported_names(path)):
                if name in STANDARD_LIBRARY or name == 'bitrate':
                    continue
                self.assertIn(
                    name.lower().replace('_', '-'), declared,
                    f'{os.path.basename(path)} imports {name!r} but '
                    'requirements.txt does not declare it')

    def test_the_audit_findings_are_declared(self):
        """Specifically gemmi and scipy, the two that were missing."""
        declared = declared_packages()
        self.assertIn('gemmi', declared)
        self.assertIn('scipy', declared)

    def test_contacts_imports_them_unguarded(self):
        """Pins the fact the skip below depends on: there is no try/except."""
        self.assertIn('gemmi', imported_names(os.path.join(TOOLS, 'contacts.py')))
        self.assertIn('scipy', imported_names(os.path.join(TOOLS, 'contacts.py')))


class ImportTest(unittest.TestCase):
    """ The module loads when its dependencies are present. """

    @unittest.skipUnless(all(INSTALLED.values()), NEEDS)
    def test_contacts_imports(self):
        """The half of update 34 that a missing venv broke outright."""
        from bitrate.ribosome_tools import contacts  # pylint: disable=import-outside-toplevel
        self.assertTrue(callable(contacts.main))

    @unittest.skipUnless(all(INSTALLED.values()), NEEDS)
    def test_the_cutoffs_are_the_two_published_ones(self):
        """4 and 5 Angstrom heavy-atom cutoffs, in that order."""
        from bitrate.ribosome_tools import contacts  # pylint: disable=import-outside-toplevel
        self.assertEqual(contacts.CUTOFFS, (4.0, 5.0))


class HonestyTest(unittest.TestCase):
    """ What this file does not establish. """

    def test_importing_is_not_running(self):
        """contacts.py has never been run on a structure here.

        So the gemmi and scipy pins are known-installable, not known-good. An
        import test cannot close that; only a contact map checked against the
        structure it came from can.
        """
        self.assertTrue(os.path.exists(os.path.join(TOOLS, 'contacts.py')))
        self.assertFalse(
            os.path.exists(os.path.join(TOOLS, 'expected_contacts.json')),
            'if a reference contact map now exists, this test should be '
            'replaced by one that compares against it')


if __name__ == '__main__':
    unittest.main()
