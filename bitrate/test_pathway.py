""" Tests for pathway.py. """

import unittest

from bitrate import flagellum, pathway


class TestPathway(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.stages = pathway.load()
        cls.parts = flagellum.load()

    def test_six_stages_in_order(self):
        self.assertEqual([1, 2, 3, 4, 5, 6], [stage.number for stage in self.stages])

    def test_every_named_protein_is_in_the_table(self):
        known = {part.name for part in self.parts}
        for stage in self.stages:
            self.assertFalse(set(stage.proteins) - known, stage.name)

    def test_no_protein_is_assigned_twice(self):
        named = [name for stage in self.stages for name in stage.proteins]
        self.assertEqual(len(named), len(set(named)))

    def test_only_the_motor_stage_is_mostly_sourced(self):
        scores = {s.stage.number: s for s in (pathway.score(stage, self.parts)
                                              for stage in self.stages)}
        self.assertEqual((3, 2, 1, 0), scores[5][1:])
        self.assertEqual((7, 1, 0, 6), scores[1][1:])
        self.assertEqual(0, scores[4].clear + scores[4].weak)

    def test_only_non_essential_parts_are_dropped_from_a_score(self):
        self.assertEqual(0, pathway.score(self.stages[1], self.parts).parts)

    def test_unassigned_parts(self):
        self.assertEqual(['FliE', 'FliK'], pathway.unassigned(self.stages, self.parts))


if __name__ == '__main__':
    unittest.main()
