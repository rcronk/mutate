"""Tests for dispensability.py: a review used as a review, and not as a tally."""

import unittest

from bitrate import dispensability
from bitrate import tally


class ProvenanceTest(unittest.TestCase):
    """Nothing here is claimed as verified, and the rule from tally.py holds."""

    def test_every_figure_is_marked_review_reported(self):
        self.assertTrue(dispensability.all_figures_are_review_reported())

    def test_every_figure_states_the_scope_it_was_measured_in(self):
        for fig in dispensability.figures():
            self.assertGreater(len(fig.scope), 15, fig.item)

    def test_this_review_is_not_admitted_to_the_systematic_tally(self):
        self.assertFalse(dispensability.is_a_tally_source())

    def test_no_tally_screen_cites_this_review_as_its_source(self):
        for screen in tally.screens():
            self.assertNotIn('Albalat', screen.source)
            self.assertNotIn('gene loss', screen.source.lower())


class FigureTest(unittest.TestCase):
    """The numbers, and the qualifier attached to each."""

    def test_bacterial_and_yeast_fractions_are_reported(self):
        self.assertAlmostEqual(dispensability.dispensable_fraction('bacterial'), 0.90)
        self.assertAlmostEqual(dispensability.dispensable_fraction('yeast'), 0.80)

    def test_an_organism_with_no_reported_fraction_returns_none(self):
        self.assertIsNone(dispensability.dispensable_fraction('archaeal'))

    def test_every_dispensability_fraction_names_the_medium_or_screen(self):
        self.assertTrue(dispensability.laboratory_is_in_every_dispensability_scope())

    def test_the_human_loss_of_function_counts_are_both_present(self):
        items = [fig.item for fig in dispensability.figures()]
        self.assertTrue(any('homozygous' in i for i in items))
        self.assertTrue(any('heterozygous' in i for i in items))


class ParadoxTest(unittest.TestCase):
    """The review's own explanation is the scope objection."""

    def test_the_review_names_the_paradox(self):
        self.assertIn('paradox', dispensability.PARADOX)

    def test_conditional_dispensability_is_one_of_the_two_explanations(self):
        reasons = dispensability.paradox_explanations()
        self.assertEqual(len(reasons), 2)
        self.assertTrue(any('environment-dependent' in r for r in reasons))

    def test_the_scope_limit_ties_back_to_the_experimental_control(self):
        self.assertIn('Klim', dispensability.SCOPE_LIMIT)


class HoleTest(unittest.TestCase):
    """The missing denominator, now from a fourth direction."""

    def test_the_review_supplies_no_rate_for_new_function(self):
        self.assertIsNone(dispensability.new_function_rate())

    def test_the_hole_is_the_same_one_the_tally_found(self):
        self.assertIsNone(tally.gain_of_function_denominator())
        self.assertIsNone(dispensability.new_function_rate())


if __name__ == '__main__':
    unittest.main()
