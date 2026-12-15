""" Tests for flagellum.py. """

import unittest

from bitrate import flagellum


class TestClassify(unittest.TestCase):

    def _part(self, **fields):
        base = {'name': 'X', 'indispensable': True, 'outside': (), 'injection': (),
                'flagellar': (), 'weak': ()}
        base.update(fields)
        return flagellum.Part(**base)

    def test_an_outside_relative_wins_over_the_others(self):
        part = self._part(outside=('AtpD',), injection=('YscN',))
        self.assertEqual('outside', flagellum.classify(part))

    def test_an_outside_relative_marked_weak_is_reported_as_weak(self):
        part = self._part(outside=('MgtE',), weak=('MgtE',))
        self.assertEqual('outside, weak', flagellum.classify(part))

    def test_injection_system_then_flagellar_then_none(self):
        self.assertEqual('injection system only',
                         flagellum.classify(self._part(injection=('YscU',), flagellar=('FliN',))))
        self.assertEqual('flagellar only', flagellum.classify(self._part(flagellar=('FliC',))))
        self.assertEqual('none', flagellum.classify(self._part()))

    def test_related_parts_share_a_family(self):
        parts = [self._part(name='A', flagellar=('B',)), self._part(name='B', flagellar=('A',)),
                 self._part(name='C'), self._part(name='D', outside=('Z',))]
        self.assertEqual([{'A', 'B'}, {'C'}], flagellum.families(parts))


class TestTable(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.parts = flagellum.load()
        cls.classes = flagellum.tally(cls.parts)

    def test_table_size(self):
        self.assertEqual(41, len(self.parts))
        self.assertEqual(23, sum(len(names) for names in self.classes.values()))

    def test_recorded_classes(self):
        self.assertEqual(['FliI', 'MotA', 'MotB'], self.classes['outside'])
        self.assertEqual(['FliG'], self.classes['outside, weak'])
        self.assertEqual(10, len(self.classes['injection system only']))
        self.assertEqual(7, len(self.classes['flagellar only']))
        self.assertEqual(['FlgD', 'FliE'], self.classes['none'])

    def test_recorded_families(self):
        origins = flagellum.families(self.parts)
        self.assertEqual(19, sum(len(group) for group in origins))
        self.assertEqual(12, len(origins))
        self.assertIn({'FlgB', 'FlgC', 'FlgE', 'FlgF', 'FlgG', 'FlgK'}, origins)
        self.assertIn({'FlgL', 'FliC'}, origins)
        self.assertIn({'FliM', 'FliN'}, origins)

    def test_later_reports_are_added_as_weak_and_reduce_the_families(self):
        updated = flagellum.with_later_reports(self.parts)
        classes = flagellum.tally(updated)
        self.assertEqual(['FliI', 'MotA', 'MotB'], classes['outside'])
        self.assertEqual(9, len(classes['outside, weak']))
        origins = flagellum.families(updated)
        self.assertEqual(9, len(origins))
        self.assertIn({'FliP'}, origins)
        self.assertIn({'FlhA'}, origins)


if __name__ == '__main__':
    unittest.main()
