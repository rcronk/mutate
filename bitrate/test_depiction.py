""" test_depiction.py - tests for the audit of the animations. """

import unittest

from bitrate import depiction as dep


class QuoteTest(unittest.TestCase):
    """ Pointers and provenance. """

    def test_every_quote_is_verified(self):
        """ All fifteen were grep-matched against the source. """
        self.assertEqual(len(dep.QUOTES), len(dep.verified_quotes()))

    def test_every_quote_has_a_source_and_a_locator(self):
        """ The pointer is the point. """
        for quote in dep.QUOTES:
            self.assertTrue(quote.url.startswith('https://'), quote.source)
            self.assertTrue(quote.locator, quote.source)

    def test_every_quote_declares_what_kind_of_source_it_is(self):
        """ An interview is not a paper and must not be passed off as one. """
        kinds = (dep.PEER_REVIEWED, dep.JOURNALISM, dep.INTERVIEW, dep.TALK, dep.CHAPTER)
        for quote in dep.QUOTES:
            self.assertIn(quote.kind, kinds, quote.source)

    def test_several_quotes_are_peer_reviewed(self):
        """ The case does not rest on journalism alone. """
        self.assertGreaterEqual(len(dep.peer_reviewed_quotes()), 5)

    def test_the_second_hand_quotes_say_so(self):
        """ Alberts and Astumian are quoted from the chapter, not read at source. """
        for quote in (dep.THE_MACHINE_CLAIM, dep.WALKING_IN_A_HURRICANE):
            self.assertIn('NOT read in', quote.locator)


class SplitTest(unittest.TestCase):
    """ What is data and what is art. """

    def test_the_shapes_are_on_the_data_side(self):
        """ The part of the question that favours the objection. """
        real, _ = dep.what_is_real_and_what_is_not()
        self.assertEqual(['the shapes of the parts'], [a.what for a in real])

    def test_four_or_more_aspects_are_stylised(self):
        """ Crowding, motion, rigidity, solvent. """
        _, stylised = dep.what_is_real_and_what_is_not()
        self.assertGreaterEqual(len(stylised), 4)

    def test_every_aspect_carries_its_evidence(self):
        """ No aspect is classified without a quote behind it. """
        for aspect in dep.ASPECTS:
            self.assertTrue(aspect.evidence.text, aspect.what)
            self.assertTrue(aspect.evidence.verified, aspect.what)

    def test_the_split_partitions_the_aspects(self):
        """ Nothing is left unclassified. """
        real, stylised = dep.what_is_real_and_what_is_not()
        self.assertEqual(len(dep.ASPECTS), len(real) + len(stylised))

    def test_the_shapes_survive_the_audit(self):
        """ Derived from the PDB, in the animators' own words. """
        survives, quote = dep.the_shapes_survive_the_audit()
        self.assertTrue(survives)
        self.assertIn('structural data (PDB)', quote.text)


class VerdictTest(unittest.TestCase):
    """ The machine reading does not survive. """

    def test_the_makers_rejected_the_clock_picture(self):
        """ Springs and gears, named and denied. """
        makers, _, _ = dep.the_machine_reading_does_not()
        self.assertIn('springs and gears of a clock', makers.text)

    def test_the_field_calls_macroscopic_physics_factually_incorrect(self):
        """ From a peer-reviewed paper by animators. """
        _, field, _ = dep.the_machine_reading_does_not()
        self.assertIn('factually incorrect', field.text)
        self.assertEqual(dep.PEER_REVIEWED, field.kind)

    def test_the_metaphor_is_represented_at_its_strongest(self):
        """ Alberts, not a straw version. """
        claim, rebuttal = dep.the_metaphor_has_a_named_advocate()
        self.assertIn('highly coordinated moving parts', claim.text)
        self.assertIn('Brownian motion', rebuttal.text)

    def test_the_misconception_was_measured_not_assumed(self):
        """ 131 undergraduates, four animations. """
        finding, item = dep.the_misconception_is_documented()
        self.assertIn('randomness', finding.text)
        self.assertIn('rigid', item.text)

    def test_rigidity_is_denied_by_the_animators_own_principle_list(self):
        """ Table 1, Principle 11. """
        self.assertIn('Principle 11', dep.NOT_RIGID_BODIES.locator)


class HonestyTest(unittest.TestCase):
    """ What the module admits. """

    def test_it_states_that_it_cuts_both_ways(self):
        """ Neither simplifies the machines nor denies the fits. """
        self.assertTrue(dep.this_cuts_both_ways())

    def test_no_flagellum_specific_source_was_found(self):
        """ The generalisation is flagged, not hidden. """
        self.assertTrue(dep.NO_FLAGELLUM_SPECIFIC_SOURCE)
        self.assertIn('BACTERIAL FLAGELLUM', dep.what_this_does_not_settle()[0])

    def test_stylisation_is_not_claimed_to_settle_the_requirement(self):
        """ bearing.py prices it separately and found it severe. """
        joined = ' '.join(dep.what_this_does_not_settle())
        self.assertIn('finds the geometry severe', joined)

    def test_the_missing_phrase_is_not_used(self):
        """ The "visual hypothesis" quote was gated and is left out. """
        joined = ' '.join(q.text for q in dep.QUOTES)
        self.assertNotIn('visual hypothesis', joined)

    def test_the_chapter_is_not_passed_off_as_peer_reviewed(self):
        """ Its status is stated. """
        joined = ' '.join(dep.what_this_does_not_settle())
        self.assertIn('not a peer-reviewed article', joined)


if __name__ == '__main__':
    unittest.main()
