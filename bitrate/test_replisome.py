""" test_replisome.py - the machine, its forced cascade, and the exception. """

import unittest

from bitrate import replisome as rp


class QuoteTest(unittest.TestCase):
    """ The delegation contract. """

    def test_most_quotes_are_verified(self):
        """ Three of twenty-eight are not, and they are named. """
        self.assertEqual(28, len(rp.QUOTES))
        self.assertEqual(3, len(rp.unverified_quotes()))
        self.assertTrue(rp.nothing_depends_on_the_unverified())

    def test_each_quote_names_its_locator_and_url(self):
        """ Text, source, locator, url for every entry. """
        for quote in rp.QUOTES:
            self.assertTrue(quote.locator)
            self.assertTrue(quote.url.startswith('https://'))

    def test_the_unverified_quotes_say_so(self):
        """ The flag travels with the quote. """
        for quote in rp.unverified_quotes():
            self.assertTrue('UNVERIFIED HERE' in quote.locator
                            or 'quoting a review' in quote.locator)

    def test_the_prime_artifact_is_recorded(self):
        """ U+2019 for a prime defeated the first grep. """
        self.assertIn('U+2019', rp.THE_CHEMICAL_CONSTRAINT.locator)
        self.assertIn('VERIFIED after a first grep failed',
                      rp.THE_CHEMICAL_CONSTRAINT.locator)

    def test_proposals_are_labelled_as_proposals(self):
        """ "A proposal:" is in the title and the locator says so. """
        self.assertIn('explicitly speculation',
                      rp.DISCONTINUITY_MAY_BE_LATE.locator)


class PartsTest(unittest.TestCase):
    """ What the machine is made of. """

    def test_the_counts_are_sourced(self):
        """ 10 distinct proteins, at least 17 subunits, at least 13 total. """
        counts, sourced = rp.the_parts()
        self.assertEqual(10, counts['Pol III distinct proteins'])
        self.assertEqual(17, counts['Pol III subunits, at least'])
        self.assertEqual(13, counts['replisome proteins, at least'])
        self.assertFalse(sourced)

    def test_no_total_is_published(self):
        """ The module refuses a number no source states. """
        self.assertFalse(rp.PARTS_TOTAL_IS_SOURCED)
        joined = ' '.join(rp.what_this_does_not_settle())
        self.assertIn('does not publish one', joined)

    def test_the_unsourced_total_is_marked_as_ours_when_asked_for(self):
        """ Even then it is None and labelled. """
        counts, _ = rp.the_parts(sourced_only=False)
        key = 'replisome plus maturation, OUR ARITHMETIC'
        self.assertIn(key, counts)
        self.assertIsNone(counts[key])

    def test_the_core_count_moved_and_is_unsettled(self):
        """ Two to three in 2010, still disputed. """
        cores, settled, quote = rp.the_parts_count_moved()
        self.assertEqual((2, 3), cores)
        self.assertFalse(settled)
        self.assertIn('historically accepted two', quote.text)

    def test_a_component_count_is_itself_variable(self):
        """ SSB runs 5 to 11 tetramers, not a fixed part. """
        low, high = rp.SSB_TETRAMERS
        self.assertEqual((5, 11), (low, high))
        self.assertGreater(high / low, 2.0)

    def test_okazaki_lengths_disagree_and_all_three_are_kept(self):
        """ 650, 1000 and 2000 nt, each with its condition. """
        self.assertEqual(3, len(rp.OKAZAKI_NT))
        for length, note in rp.OKAZAKI_NT:
            self.assertGreater(length, 500)
            self.assertTrue(note)


class CascadeTest(unittest.TestCase):
    """ The half that helps, and why it differs from the bearing argument. """

    def test_five_activities_are_forced(self):
        """ Primase, SSB, RNase, polymerase, ligase. """
        activities, extras, quotes = rp.the_cascade()
        self.assertEqual(5, len(activities))
        self.assertEqual(2, len(extras))
        self.assertEqual(3, len(quotes))

    def test_the_key_quote_is_the_odonnell_sentence(self):
        """ "none of which were anticipated from the DNA structure". """
        self.assertIn('none of which were anticipated from the DNA structure',
                      rp.THE_CASCADE_QUOTE.text)
        self.assertIn("O'Donnell", rp.THE_CASCADE_QUOTE.source)

    def test_the_dependency_is_logical_not_geometric(self):
        """ The reason softness does not dissolve it. """
        holds, why = rp.the_cascade_is_logical_not_geometric()
        self.assertTrue(holds)
        self.assertIn('missing-function objection', why)

    def test_the_conserved_clamps_are_not_hidden(self):
        """ The awkward case for both sides is recorded. """
        _, extras, _ = rp.the_cascade()
        self.assertIn('sliding clamps', extras)
        self.assertIn('ARE conserved', rp.CLAMPS_WERE_ALSO_UNEXPECTED.locator)


class ExceptionTest(unittest.TestCase):
    """ The finding that undercuts the user's premise. """

    def test_a_reverse_polymerase_exists(self):
        """ Thg1 is real, templated, and in all three domains. """
        exists, processive, on_dna, impossible, quotes = \
            rp.unidirectionality_is_not_a_necessity()
        self.assertTrue(exists)
        self.assertFalse(processive)
        self.assertFalse(on_dna)
        self.assertFalse(impossible)
        self.assertEqual(6, len(quotes))

    def test_no_impossibility_claim_was_found(self):
        """ Searched for specifically; the literature says the opposite. """
        self.assertFalse(rp.IMPOSSIBILITY_CLAIM_FOUND)
        self.assertIn('does not explain the predominance',
                      rp.ENERGETICS_DOES_NOT_EXPLAIN_IT.text)

    def test_the_accident_quote_is_kept(self):
        """ Kunkel's lab calls the polarity a possible accident. """
        self.assertIn('accident of evolution', rp.AN_ACCIDENT_OF_EVOLUTION.text)
        self.assertIn('strongest located against',
                      rp.AN_ACCIDENT_OF_EVOLUTION.locator)

    def test_the_best_case_for_the_direction_is_also_kept(self):
        """ The proofreading rationale is stated before it is weakened. """
        self.assertIn('exonucleolytic proofreading',
                      rp.PROOFREADING_IS_THE_REASON.text)

    def test_the_exception_has_stated_limits(self):
        """ It breaks necessity without supplying an alternative. """
        limits = rp.what_the_exception_does_not_show()
        self.assertEqual(4, len(limits))
        joined = ' '.join(limits)
        self.assertIn('not on DNA', joined)
        self.assertIn('without providing an alternative route', joined)

    def test_the_false_premise_is_the_first_stated_limit(self):
        """ The module leads with the thing that hurts it most. """
        first = rp.what_this_does_not_settle()[0]
        self.assertIn('is FALSE as a necessity claim', first)
        self.assertIn('Only the contingent form', first)


class ProvenanceTest(unittest.TestCase):
    """ The genuinely striking result, stated precisely. """

    def test_the_four_categories_are_recorded_in_order(self):
        """ Leipe's graded classification, not a binary. """
        categories, quotes, caution = rp.provenance()
        self.assertEqual(4, len(categories))
        self.assertEqual(6, len(quotes))
        self.assertIn('Forterre', caution)

    def test_the_contrast_with_transcription_is_the_point(self):
        """ Expression machinery conserved, copying machinery not. """
        self.assertIn('sharp contrast', rp.SHARP_CONTRAST.text)
        self.assertIn('transcription and translation', rp.SHARP_CONTRAST.text)

    def test_the_precise_claim_corrects_the_loose_one(self):
        """ Clamps and loaders are replication components and are conserved. """
        clamps, repair, conserved, precise = \
            rp.the_precise_form_of_the_striking_claim()
        self.assertIn('clamp-loader ATPases', clamps.text)
        self.assertIn('repair polymerase', repair.text)
        self.assertEqual(2, len(conserved))
        self.assertIn('stating it more broadly than that is wrong', precise)

    def test_koonins_own_softening_is_recorded(self):
        """ 1999 and 2020 differ and both are kept. """
        self.assertIn('softened', rp.provenance()[2])
        self.assertIn('both are recorded', rp.SINGLE_ANCESTRAL_REPLICASE.locator)

    def test_leipe_was_read_as_an_abstract_only(self):
        """ The body is a PDF that was not retrieved. """
        self.assertIn('abstract only', rp.NOT_HOMOLOGOUS.locator)


class SelfReferenceTest(unittest.TestCase):
    """ Real, and deliberately not leaned on. """

    def test_self_reference_is_not_claimed_to_be_absurd(self):
        """ Von Neumann settled the logic; astonishment is not evidence. """
        absurd, bound, quotes, position = \
            rp.self_reference_is_real_but_not_an_argument()
        self.assertFalse(absurd)
        self.assertFalse(bound)
        self.assertEqual(2, len(quotes))
        self.assertIn('the arithmetic in fidelity.py is', position)

    def test_no_minimal_size_bound_is_recorded_as_fact(self):
        """ The circulating figures come from a preprint. """
        self.assertFalse(rp.MINIMAL_REPLICATOR_BOUND_FOUND)
        joined = ' '.join(rp.what_this_does_not_settle())
        self.assertIn('come from a preprint', joined)

    def test_the_brenner_quotes_are_unverified_and_dispensable(self):
        """ Nothing rests on them and the module says so. """
        brenner = [q for q in rp.QUOTES if 'Brenner' in q.source]
        self.assertEqual(2, len(brenner))
        for quote in brenner:
            self.assertFalse(quote.verified)


class VerdictTest(unittest.TestCase):
    """ Four questions, four honest answers. """

    def test_all_four_questions_get_a_verdict(self):
        """ Two help, one hurts, one is unknown. """
        rows = rp.verdicts()
        self.assertEqual(4, len(rows))
        kinds = [verdict for verdict, _ in rows]
        self.assertEqual(2, kinds.count(rp.HELPS))
        self.assertEqual(1, kinds.count(rp.HURTS))
        self.assertEqual(1, kinds.count(rp.UNKNOWN))

    def test_the_unknown_is_the_origin_of_discontinuity(self):
        """ No paper is dedicated to it. """
        unknown = [what for verdict, what in rp.verdicts()
                   if verdict == rp.UNKNOWN]
        self.assertEqual(1, len(unknown))
        self.assertIn('discontinuous replication', unknown[0])


class HonestyTest(unittest.TestCase):
    """ What the module refuses to claim. """

    def test_no_gate_was_circumvented(self):
        """ reCAPTCHA and paywalls reported, not worked around. """
        joined = ' '.join(rp.what_this_does_not_settle())
        self.assertIn('reCAPTCHA', joined)
        self.assertIn('No gate was circumvented', joined)

    def test_arrival_is_not_claimed(self):
        """ A forced cascade says what parts are for, not how they came. """
        joined = ' '.join(rp.what_this_does_not_settle())
        self.assertIn('Nothing here prices arrival', joined)
        self.assertIn('fidelity.py', joined)

    def test_the_level_caveat_is_present_and_stronger_than_usual(self):
        """ One machine inside one cell is below level 1. """
        joined = ' '.join(rp.what_this_does_not_settle())
        self.assertIn('level 1 of 6', joined)
        self.assertIn('not even that', joined)

    def test_the_geometry_route_is_not_reused(self):
        """ The docstring points the argument away from shape. """
        self.assertIn('fidelity.py carries the information argument',
                      rp.__doc__)


if __name__ == '__main__':
    unittest.main()
